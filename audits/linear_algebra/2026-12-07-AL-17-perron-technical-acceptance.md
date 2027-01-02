# AL-17 — odbiór techniczny i formalny uzupełnienia Perrona

Data: 2026-12-07. Zweryfikowany commit: b7431b88d7bf804e510087e8f7ce7c9202eb80e8. Blob: 9a4e07619eda64faff518ce4a0813e0aefd56146.

- Zachowano wcześniejsze odbiory merytoryczne, 2+1 teorii i 1+1 przykładów nowego zakresu; bez powtórnego liczenia.
- CI AL/TS 47864374498: success, kompilacja do stabilizacji plików pomocniczych, manifesty, regresje, odsyłacze PASS. Notacja 47864374490, terminologia 47864374494, Algebra books 47864374304: success.
- Artefakt 16079736633: pełny AL 308 stron, TS 75 stron. Eksport samodzielny dotyczy AL-27, więc pobrano pełny PDF i wizualnie sprawdzono strony 220–222 obejmujące całość sekcji 17.8–17.9. Brak obcięć, nakładania i uszkodzonych wzorów. Końcowe logi AL/TS bez undefined i overfull; al-ts-references.log pusty.
- Z archiwum CI obliczono SHA-1 blobu źródła i pięciu zależności (AL-02, 03, 06, 14, 16); wszystkie zgodne z rejestrem sceptycznego odbioru. Porównanie z gałęzią przed odbiorem wykazało wyłącznie równoległe zmiany AT i rejestrów, bez zmian źródeł AL.
- Lokalny odbiór E3/DG-01 PASS; pełny globalny resolver, spójność i globalne testy aplikacji nie były ponawiane zgodnie z odłożeniem globalnego audytu. Nie zmieniano TeX ani workflow eksportu.
