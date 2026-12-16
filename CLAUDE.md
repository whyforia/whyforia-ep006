# CLAUDE.md — Whyforia ep. 006 (AI 2027: It's Already Happening)

Regulile generale, vocea, uneltele și istoricul: `whyforia/whyforia-core`, `CLAUDE.md` (sursa de adevăr). Aici: deciziile episodului.

## 0. Episodul
| | |
|---|---|
| Subiect (ales de proprietar, 16 dec 2026, 10:45) | **continuarea lui ep. 001 (AI 2027): „It's already happening”** — neuralese (Microsoft, 8 dec 2026), cei ~1.200 de agenți OpenAI pe „message board” și atacul asupra Hugging Face, limba inventată de agenți (Emergence) |
| De ce | diagnostic ep. 003/004 + cererea și căutarea de acum: `research/ep006-topic.md` |
| Fapte | `research/ep006-facts.md` (S1–S5, prima trecere) |
| Titlu (ales de proprietar, 16 dec 2026, 10:50) | **AI 2027 Predicted This. It's Already Happening.** |
| Thumbnail (final, proprietarul, 16 dec 2026, 20:55) | **„2027 / CAME EARLY.”** — Nora speriată, cer extraterestru, roboți umanoizi mari (`thumbnails/final/ep006_thumb_final_2027_came_early.png`, `make_ep006_v6.py`); un singur thumbnail, fără test A/B. (A1 „WE CAN'T READ IT.” respins: deja folosit de TheAIGRID) |
| Publicare | **public în seara de 16 dec 2026** (proprietarul, 20:55), înaintea ep. 005; pachetul: `episodes/publish/006-youtube.md` |
| Regulă de ambalaj | titlul pornește de la „AI 2027” (căutat acum), nu de la „neuralese” (căutarea s-a stins); thumbnail diferit clar de ep. 001 |

## Jurnal
| Data | Ce |
|---|---|
| 2026-12-16 | Repo pornit (era gol); diagnostic + research de subiect + ce se caută acum; fișa de fapte, prima trecere |
| 2026-12-16 | 3 schițe de thumbnail (`thumbnails/make_ep006_sketch.py`, personajele din ep. 001 + regulile din 15 dec): A1 „WE CAN'T READ IT.”, A2 „“IT'S HAPPENING.””, B „700 AGENTS. ONE PLAN.”; titluri propuse, de ales de proprietar |
| 2026-12-16 | **Titlul 1 + thumbnail A1 aleși** (proprietarul, 10:50); A2 și B pentru testul A/B |
| 2026-12-16 | Voce: a2/c6/d2 refăcute (seed 31; ASR ok pe ambele modele: „neural ease”, „phase one”, „z z”). Mix 8:05,6, −14,1 LUFS. Grafică: `scenes_ep006.py` (149 de cadre, toate ≤ 4,89 s, 0 reframe-uri), `ep006.py`; foi de contact verificate, corecturi (calendare, podiumuri, ✓ desenat). **1080p: Release `ep006-render-1`** (+ 720p), verificat: 8:05,6, −14,1 LUFS. 4K așteaptă acordul proprietarului |
| 2026-12-16 | **Refacere după observațiile proprietarului (18:58):** oamenii trecuți de pe `kit27.Person` pe `kit02.Char` (gură, coate doar în față, mers legat de sol cu `walk`, mâini pe lângă corp unde nu e nevoie de gest), agenții kit27 au gură (`agent_mouth`, `talk=` cât vorbesc), etichetele de calendar se micșorează să încapă, `scripts/audit_text_boxes.py` nou (0 texte reale ieșite din chenar). Vocea: 3 dube pe tot scriptul (v1/v2/v3), aleasă per replică cea mai clară după QA pe două modele + cuvinte cu încredere mică (`lines/ep006-best`, `picks.json`); a0 refăcută mai rar (`delivery.tempo` 2, override per replică în `tts_lines.py`), c10 reformulată („They had their own short commands”). Cuvintele de pe ecran apar când sunt rostite (`said()`). Mix 8:10, −14,1 LUFS; QA pe mix: doar diferențe de scriere. **1080p: Release `ep006-render-2`** |
| 2026-12-16 | **4K: Release `ep006-render-3`** (`whyforia_ep006_scale2.mp4`, 905 MB). Thumbnail în lucru cu proprietarul: „2027 / CAME EARLY.”, Nora speriată, cer extraterestru, armată de roboți umanoizi (`thumbnails/make_ep006_v6.py`, `v6/`). Respinse pe parcurs: A1 („WE CAN'T READ IT.” e deja folosit de TheAIGRID), ochiul uriaș, afișajul cu 2026, „IT'S ALREADY HERE.” (prea aproape de „IT BEGINS. 2027” din ep. 001) |
| 2026-12-16 | **Ep. 006 PUBLIC (~21:05):** video `idvFqLYmm0M` (https://youtu.be/idvFqLYmm0M), 4K `ep006-render-3`, urcat de proprietar. Completat: titlul, descrierea (capitole + surse), thumbnail-ul „2027 / CAME EARLY.” (fără A/B), 15 tag-uri, playlist „Predictions, Checked”, nu e pentru copii, fără promovare plătită, AI use = Yes, locuri/concepte automate oprite, Education + English (UK), ecran de final (abonare + ep. 001, 7:50–8:10), subtitrare EN + **14 limbi** (titlu + descriere + subtitrare, toate publicate; `captions006/`, `006-translations*.json`). Verificat pe pagina publică: isUnlisted=false, endscreen CHANNEL + VIDEO, 15 piste manuale |
| 2026-12-16 | **Ecran de final mutat (proprietarul, 21:29):** pe telefon nu apărea cardul cu ep. 001 sub săgeata galbenă; cardul video mutat jos, la mijloc, sub săgeată; adăugat și un info card către ep. 001 la 7:50 („Watch this one next”), care apare și pe mobil. Regulă: săgeata/indicația din video arată exact unde stă cardul ecranului de final |
