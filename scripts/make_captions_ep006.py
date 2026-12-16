"""English captions (.srt) from the mix timeline: one cue per sentence chunk, timed on the spoken words.
Usage: python3 scripts/make_captions.py <timeline.json> <out.srt>
Numbers are written as people read them (2027, 65%), not as spoken words."""
import json
import re
import sys

tl = json.load(open(sys.argv[1]))
WRITE = [
    (r"\bNeural-ese\b", "Neuralese"), (r"\bzed zed\b", "zz"),
    (r"\btwenty twenty-seven\b", "2027"), (r"\btwenty twenty-six\b", "2026"),
    (r"\btwelve hundred\b", "1,200"), (r"\bseventy thousand\b", "70,000"), (r"\bseven hundred\b", "700"),
    (r"\bDecember the eighth\b", "December 8"), (r"\bJuly the eighth\b", "July 8"), (r"\bJuly the twelfth\b", "July 12"),
    (r"\beleven at night\b", "11 p.m."), (r"\bfifty-five percent\b", "55%"), (r"\bten minutes\b", "10 minutes"),
    (r"\bPhase One\b", "PHASEONE"),
]


def written(s):
    for a, b in WRITE:
        s = re.sub(a, b, s, flags=re.I)
    return s


def ts(x):
    h, r = divmod(max(0.0, x), 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}".replace(",1000", ",999")


cues = []
for l in tl["lines"]:
    text = written(l["text"])
    parts = [p.strip() for p in re.split(r"(?<=[.?!])\s+", text) if p.strip()]
    words = l.get("words") or []
    n_total = max(1, len(re.findall(r"\S+", l["text"])))
    t0, t1 = l["start"], l["end"]
    spoken = re.split(r"(?<=[.?!])\s+", l["text"])
    k = 0
    for i, p in enumerate(parts):
        nw = len(re.findall(r"\S+", spoken[i] if i < len(spoken) else p))
        a = t0 + (t1 - t0) * k / n_total
        b = t0 + (t1 - t0) * (k + nw) / n_total
        if words:
            wi = min(len(words) - 1, k)
            wj = min(len(words) - 1, k + nw - 1)
            a, b = words[wi][1], words[wj][2]
        k += nw
        # wrap to <= 42 chars per line, max 2 lines
        lines, cur = [], ""
        for w in p.split():
            if len(cur) + len(w) + 1 > 42 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        cues.append((a, max(b, a + 0.9), "\n".join(lines[:2]) if len(lines) <= 2 else "\n".join([" ".join(lines[:len(lines) // 2]), " ".join(lines[len(lines) // 2:])])))
def _wrap(p):
    lines, cur = [], ""
    for w in p.split():
        if len(cur) + len(w) + 1 > 42 and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


# long cues (> 2 lines of 42) are split at the comma or space nearest the middle, time shared by length
split = []
for a, b, s in cues:
    flat = s.replace("\n", " ")
    todo = [(a, b, flat)]
    while todo:
        x, y, t = todo.pop(0)
        if len(_wrap(t)) <= 2:
            split.append((x, y, "\n".join(_wrap(t)))); continue
        mid = len(t) / 2
        cand = [m.end() for m in re.finditer(r",\s", t)] or [m.start() for m in re.finditer(r"\s", t)]
        c = min(cand, key=lambda k: abs(k - mid))
        t1, t2 = t[:c].strip(), t[c:].strip()
        m = x + (y - x) * len(t1) / max(1, len(t1) + len(t2))
        todo[0:0] = [(x, m, t1), (m, y, t2)]
cues = split
out = []
for n, (a, b, s) in enumerate(cues, 1):
    if n < len(cues):
        b = min(b, cues[n][0] - 0.02)
    out.append(f"{n}\n{ts(a)} --> {ts(b)}\n{s}\n")
open(sys.argv[2], "w").write("\n".join(out))
print(len(cues), "cues")


# hold each cue until the next one starts (up to the time a viewer needs to read it, ~17 chars/s)
def _secs(t):
    h, m, x = t.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


_bl = open(sys.argv[2]).read().strip().split("\n\n")
_out = []
for i, b in enumerate(_bl):
    L = b.split("\n")
    a, c = [_secs(x) for x in L[1].split(" --> ")]
    nxt = _secs(_bl[i + 1].split("\n")[1].split(" --> ")[0]) if i + 1 < len(_bl) else c + 2.0
    need = a + max(c - a, len(" ".join(L[2:])) / 17.0, 1.0)
    c = max(c, min(need, nxt - 0.04)) if i + 1 < len(_bl) else max(c, need)
    _out.append("\n".join([L[0], f"{ts(a)} --> {ts(c)}"] + L[2:]))
open(sys.argv[2], "w").write("\n\n".join(_out) + "\n")
