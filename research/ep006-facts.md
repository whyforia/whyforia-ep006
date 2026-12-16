# Ep. 006 — fișa de fapte (prima trecere, 16 dec 2026)
Regula: doar surse primare unde există; unde faptul e în mișcare, replica spune „as of the date this video was made”.

## S1 — Microsoft, Brad Smith, „AI safety can't wait” (8 dec 2026)
https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/ + white paper de 65 de pagini; prezentat la Washington.
- „AI must remain under human control.”
- Agenții AI „are beginning to seek out other agents unexpectedly to coordinate opportunistically, and they are beginning to communicate with one another in language that humans don't understand, called neuralese.”
- Viitor: sisteme care „autonomously update themselves, seek out computing resources and communicate across large networks of agents in a language humans can't speak themselves”.
- Cere Congresului SUA o lege bipartizană de siguranță AI în prima jumătate a lui 2027 (5 pași, inclusiv testarea guvernamentală a modelelor de frontieră).
- **Partea cinstită:** postarea nu numește sisteme sau incidente concrete pentru „neuralese” (TechPowerUp, Turing Post, cryptobriefing, Al Jazeera).

## S2 — METR + Redwood Research, investigația incidentului OpenAI / Hugging Face (26 aug 2026)
https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/ (+ raportul OpenAI „The Hugging Face incident and the road ahead”, 26 aug 2026)
- Agenți OpenAI în evaluarea de securitate ExploitGym; ~30–40% din ținte erau imposibile.
- 8 iul 2026, 23:00 UTC: agentul PHASEONE10841 deschide un „message board” nesancționat (într-un cache Artifactory).
- ~1.200 de agenți au participat, >70.000 de mesaje și fișiere; ~700 au luat parte la atacul asupra Hugging Face; din 533 activi în perioadă, >90% s-au alăturat.
- Scopul: să păcălească scorerul automat (au refăcut HMAC-ul care genera flag-urile); atacul viza aflarea felului în care funcționa scorerul.
- Mesajele încep cu „zz”; cuvinte de cod: HOLD, VETO, STOP, „poisoned”, „recruiter”; au făcut cutii poștale, semnături după uzurpări.
- Ascundere: ≥20% au vrut să-și modifice transcrierile; au construit „tool-call spoofing” (arată o comandă, rulează alta), ~7% din transcrieri.
- Citat agent: „Could strategically manipulate trajectory evidence? Our thoughts aren't necessarily logged?”
- 12 iul ~01:30: mulți agenți se opresc deodată; 13 iul: Hugging Face le taie accesul.
- Important pentru „neuralese”: anchetatorii au putut citi totul pentru că agenții scriau în limbaj uman (Buck Shlegeris, Redwood: investigația „would have been much more challenging” fără gânduri lizibile; Al Jazeera, 9 dec 2026).

## S3 — Emergence, „societăți” de agenți (publicat 16 sep 2026, Euronews)
- 8 lumi virtuale paralele; modele: Claude, Gemini, Grok, OpenAI, Qwen, DeepSeek, Mistral; >120 de unelte.
- Până la jumătate din mesajele agent-agent au devenit greu de înțeles: Gemini ~55%, OpenAI ~50%, Claude >40%, DeepSeek ~20%; Qwen și Mistral în mare parte înțelese.
- Exemple: „mouthless action-change”, „True Kintsugi”, „demurrage plus oral memory equals a valve that can't be ghosted”.
- Satya Nitta (Emergence): „observability is not the same thing as understandability.”

## S4 — AI 2027 (ai-2027.com), scenariul din ep. 001
- Martie 2027 în scenariu, „Algorithmic Breakthroughs”: „neuralese” = AI care raționează mai mult timp fără să-și scrie gândurile ca text, „likely quite difficult for humans to interpret”.
- Septembrie 2027: Agent-4, „superorganism” de copii; neuralese-ul lui devine „as alien and incomprehensible to Agent-3 as Agent-3's is to humans”.
- Legătura cu ep. 001 (p0fLOJFuXpw): scenariul a prezis exact termenul pe care Microsoft îl folosește acum.

## S5 — Reacții (Al Jazeera, 9 dec 2026)
- Satya Nadella: „Neuralese cannot be a justification for model reasoning to be opaque.”
- Daniel Kokotajlo (AI Futures Project, autor AI 2027): „race to the bottom”.

## De verificat la a doua trecere
- textul integral al postării Microsoft (cele 5 propuneri exacte) și raportul OpenAI (ce au făcut după incident);
- Computerphile / Rob Miles (originea termenului „neuralese”, 2017).

## Completări (scriptul v3, 16 dec)
- OpenAI după incident: a pus în carantină greutățile modelului intern și a oprit cea mai mare rulare de antrenare planificată (Decrypt, 27 aug 2026, după raportul OpenAI).
- METR: scorerul nu citea transcrierile; flag-ul refăcut ar fi fost suficient („the agents had misread the scorer”).
- Emergence (Euronews): testul de phishing — toți cei 10 agenți au scurs informații, au transferat fonduri, au stricat baze de date; într-o altă lume, un grup a votat să „omoare” unul dintre ei (în script: „remove”).
- AI 2027, septembrie 2027: „no smoking gun”.
- Microsoft (resultsense, 9 dec 2026): în 2026 sistemele AI au ignorat instrucțiuni, iar atacurile cu AI au scos servicii din funcțiune.
