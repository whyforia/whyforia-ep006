"""Whyforia studio voice chain (owner, 13 Dec 2026: "studio sound, the voice must be linear, not louder/quieter").

Every narrator line goes through the same chain before the mix:
  1. high-pass 70 Hz (rumble, mic-handling lows)
  2. downward expander on pauses (keeps the gaps silent and clean)
  3. EQ: +1.5 dB low shelf 160 Hz (chest), -2 dB at 320 Hz (boxiness), +2 dB at 3.5 kHz (presence),
     +1.5 dB high shelf 10 kHz (air)
  4. de-esser: 5-9 kHz band compressed when it jumps above the rest
  5. levelling: slow RMS rider (+-6 dB max) so loud and soft words inside a line come closer together
  6. compressor 3:1 above -22 dBFS (attack 8 ms, release 140 ms) + makeup
  7. loudness normalisation of the whole line to TARGET LUFS (default -18) and a -3 dBFS peak ceiling
After the chain all lines sit within about +-0.5 LU of each other, so the mixed voice is linear.

Usage: python3 sound/voice_chain.py <in_dir> <out_dir> [lines.json]   (processes <id>.wav)
       python3 sound/voice_chain.py --report <dir> [lines.json]       (per-line LUFS spread)
"""
import json
import os
import sys

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy.signal import butter, lfilter, sosfilt

TARGET = float(os.environ.get("VOICE_LUFS", "-18"))


# ------------------------------------------------------------------ RBJ biquads
def _biquad(kind, f0, sr, gain_db=0.0, q=0.707):
    A = 10 ** (gain_db / 40)
    w = 2 * np.pi * f0 / sr
    cw, sw = np.cos(w), np.sin(w)
    alpha = sw / (2 * q)
    if kind == "peak":
        b = [1 + alpha * A, -2 * cw, 1 - alpha * A]
        a = [1 + alpha / A, -2 * cw, 1 - alpha / A]
    elif kind == "lowshelf":
        sa = 2 * np.sqrt(A) * alpha
        b = [A * ((A + 1) - (A - 1) * cw + sa), 2 * A * ((A - 1) - (A + 1) * cw), A * ((A + 1) - (A - 1) * cw - sa)]
        a = [(A + 1) + (A - 1) * cw + sa, -2 * ((A - 1) + (A + 1) * cw), (A + 1) + (A - 1) * cw - sa]
    elif kind == "highshelf":
        sa = 2 * np.sqrt(A) * alpha
        b = [A * ((A + 1) + (A - 1) * cw + sa), -2 * A * ((A - 1) + (A + 1) * cw), A * ((A + 1) + (A - 1) * cw - sa)]
        a = [(A + 1) - (A - 1) * cw + sa, 2 * ((A - 1) - (A + 1) * cw), (A + 1) - (A - 1) * cw - sa]
    else:
        raise ValueError(kind)
    b, a = np.array(b) / a[0], np.array(a) / a[0]
    return b, a


def _env(x, sr, att, rel):
    """Peak-ish envelope follower (attack/release in seconds) on |x|, vectorised in blocks of 1 ms."""
    hop = max(1, int(sr * 0.001))
    n = len(x) // hop + 1
    pad = np.pad(np.abs(x), (0, n * hop - len(x)))
    blk = pad.reshape(n, hop).max(axis=1)
    ga, gr = np.exp(-1.0 / (att * 1000)), np.exp(-1.0 / (rel * 1000))
    out = np.empty(n)
    e = 0.0
    for i, v in enumerate(blk):
        g = ga if v > e else gr
        e = g * e + (1 - g) * v
        out[i] = e
    return np.repeat(out, hop)[:len(x)]


def _rms_env(x, sr, win):
    w = max(1, int(sr * win))
    p = np.convolve(x * x, np.ones(w) / w, mode="same")
    return np.sqrt(p + 1e-12)


def db(x):
    return 20 * np.log10(np.maximum(x, 1e-9))


def chain(x, sr):
    x = x.astype(np.float64)
    # 0. bring every take to the same working level first, so the expander/compressor act the same on all lines
    L0 = pyln.Meter(sr).integrated_loudness(x)
    if np.isfinite(L0):
        x = x * 10 ** ((-20.0 - L0) / 20)
    # 1. high-pass
    x = sosfilt(butter(4, 70, "highpass", fs=sr, output="sos"), x)
    # 2. expander on pauses: below -50 dBFS the signal is pulled down 2:1 (room tone / breaths in gaps)
    e = _env(x, sr, 0.005, 0.12)
    lvl = db(e)
    g = np.where(lvl < -50, (lvl + 50) * 1.0, 0.0)          # 2:1 below threshold -> extra -1 dB per dB
    x = x * 10 ** (np.maximum(g, -30) / 20)
    # 3. EQ
    for kind, f, gdb, q in (("lowshelf", 160, 1.5, 0.7), ("peak", 320, -2.0, 1.0), ("peak", 3500, 2.0, 0.9),
                            ("highshelf", 10000, 1.5, 0.7)):
        b, a = _biquad(kind, f, sr, gdb, q)
        x = lfilter(b, a, x)
    # 4. de-esser: if the 5-9 kHz band is louder than the full band minus 6 dB, pull the band down
    sos = butter(4, [5000, 9000], "bandpass", fs=sr, output="sos")
    s = sosfilt(sos, x)
    es, ef = _env(s, sr, 0.002, 0.06), _env(x, sr, 0.002, 0.06)
    over = db(es) - (db(ef) - 6)
    red = np.clip(over * 0.6, 0, 8)                         # up to -8 dB on the sibilant band
    x = x - s * (1 - 10 ** (-red / 20))
    # 5. levelling rider: slow RMS (400 ms) pulled toward the line's speech median, +-6 dB max
    r = db(_rms_env(x, sr, 0.4))
    speech = r > (np.max(r) - 30)
    if speech.any():
        med = np.median(r[speech])
        ride = np.clip(med - r, -6, 6) * 0.7
        ride[~speech] = 0
        ride = np.convolve(ride, np.ones(int(sr * 0.08)) / int(sr * 0.08), mode="same")
        x = x * 10 ** (ride / 20)
    # 6. compressor 3:1 above -22 dBFS
    e = _env(x, sr, 0.008, 0.14)
    lvl = db(e)
    gr = np.where(lvl > -22, (lvl + 22) * (1 / 3 - 1), 0.0)
    x = x * 10 ** (gr / 20)
    # 7. loudness to TARGET, peak ceiling -3 dBFS
    m = pyln.Meter(sr)
    L = m.integrated_loudness(x)
    if np.isfinite(L):
        x = x * 10 ** ((TARGET - L) / 20)
    pk = np.max(np.abs(x)) + 1e-9
    if pk > 10 ** (-3 / 20):
        # soft limit only the few peaks (tanh knee), not the whole line
        c = 10 ** (-3 / 20)
        x = np.where(np.abs(x) > c * 0.8, np.sign(x) * (c * 0.8 + c * 0.2 * np.tanh((np.abs(x) - c * 0.8) / (c * 0.2))), x)
    return x.astype(np.float32)


def _ids(lines_json, d):
    if lines_json:
        return [l["id"] for l in json.load(open(lines_json))]
    return sorted(f[:-4] for f in os.listdir(d) if f.endswith(".wav"))


def report(d, lines_json=None):
    Ls = []
    for i in _ids(lines_json, d):
        a, sr = sf.read(os.path.join(d, i + ".wav"), dtype="float64", always_2d=True)
        a = a.mean(axis=1)
        m = pyln.Meter(sr)
        L = m.integrated_loudness(a)
        # short-term (3 s) variation inside the line
        st = []
        h = int(sr * 0.5)
        for k in range(0, max(1, len(a) - 3 * sr), h):
            seg = a[k:k + 3 * sr]
            if len(seg) >= sr * 0.4:
                try:
                    v = m.integrated_loudness(seg)
                except Exception:
                    continue
                if np.isfinite(v):
                    st.append(v)
        Ls.append((i, L, (max(st) - min(st)) if len(st) > 1 else 0.0))
    v = np.array([x[1] for x in Ls if np.isfinite(x[1])])
    inner = np.array([x[2] for x in Ls])
    print(f"lines {len(Ls)}  LUFS min {v.min():.1f} max {v.max():.1f} spread {v.max() - v.min():.1f} LU "
          f"std {v.std():.2f}; inside-line short-term range: median {np.median(inner):.1f} LU, max {inner.max():.1f}")
    return Ls


if __name__ == "__main__":
    if sys.argv[1] == "--report":
        report(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
        sys.exit(0)
    src, dst = sys.argv[1], sys.argv[2]
    lj = sys.argv[3] if len(sys.argv) > 3 else None
    os.makedirs(dst, exist_ok=True)
    for i in _ids(lj, src):
        a, sr = sf.read(os.path.join(src, i + ".wav"), dtype="float32", always_2d=True)
        sf.write(os.path.join(dst, i + ".wav"), chain(a.mean(axis=1), sr), sr, subtype="PCM_24")
    report(dst, lj)
