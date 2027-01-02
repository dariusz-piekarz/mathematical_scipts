# AM1-03, AM1-14, AM1-15 — integracja wielomianów (2026-12-04)

## Zakres
- AM1-03: 12 zamian lokalnych w sekcji wielomianów. Dowolne ciało, jawne indeksy naturalne, rozróżnienie ciał skończonych i nieskończonych, możliwość pustej dziedziny ilorazu.
- AM1-14: dwa twierdzenia o granicach w nieskończoności z dowodami, przypadki m<n, m=n, m>n, znaki i parzystość, wielomian zerowy. Etykiety ma1:thm:polynomial-infinity-limits i ma1:thm:rational-infinity-limits.
- AM1-15: pełna indukcja dla potęg i sum częściowych oraz jawne hipotezy ciągłości ilorazu w istniejącym przykładzie.
- Nie powielano teorii dzielenia wielomianów ani konstrukcji ciał ułamków z AA.

## Zgodność projektu i źródeł
Lokalny projekt v2 i skrypt integracyjny zweryfikowano względem sum SHA-256 z raportu poprzedniego audytu:
- TeX: 9741dfa7d5cbb401f3f1be3764c7d392e433bb7bdc588862d02faef3d78d3206
- Python: be509300714a47c30c557a2013a464e290f686d05c43e9f38eb08ae51fadf931

Zgodność bajtową przenoszonych fragmentów potwierdzono identycznymi skrótami obiektów Git (pary zamian 03 z separatorem NUL, fragmenty 14 i 15):
- 01bfee46b0945ad72f418b73ec74512d3cfe89d7
- 22b1a55e9c053b9cca503b3ab13227fac6574d9b
- e315b90ff5e3a0d5c759ba9e6335b15157a4aad9

Bloby przed i po integracji:
- 03-ciala-uporzadkowane-i-zupelnosc.tex: 52c71bc1d79fafd7be79c27646a4bc2288466f76 → 605063206c9afbd7f28583d7be827f38d2f81607
- 14-granica-funkcji.tex: e2eb1166a58294d49782e5ca568f68ea33b01290 → 2c5802f765dac22176d1ea2def07fba9c1794af7
- 15-funkcje-ciagle.tex: 5a5c2521cb77109af14e9040ab6ed9901525cc45 → 976f21e09e69ae92832803d885163b666896f0dc
Zależności AM1-01 i AM1-06:
- 01-konstrukcja-systemow-liczbowych.tex: 75488e7e0ab4f72fe260628ad1c234bcd0c36f78
- 06-ciagi-w-przestrzeniach-metrycznych.tex: f4719cef06416ff93dc5240b54610ffa682e562d

## Status
Poprzednie iteracje: dwa czyste odczyty i kontrola sceptyczna projektu (2+1), weryfikacja przypadków granicznych i zgodności skryptu; raport lokalny AM1-wielomiany-audyt-v2.md odnotował testy 3397 wielomianów i 200 kombinacji granic. Nie jest to formalny odbiór całych rozdziałów. Zachowano wcześniejsze etykiety, dodano dwie w AM1-14. Rejestr E0 pozostaje bez zmian. Nowe twierdzenia nie mają jeszcze własnych przykładów obliczeniowych. Pełne CI, PDF, globalna kontrola etykiet i formalny odbiór pozostają otwarte. Nie uruchomiono lokalnego skryptu na pełnym checkout; jego zamiany odtworzono na zweryfikowanych źródłach przez GitHub.

Poprzedni raport AM1-03: audits/mathematical_analysis_i/2026-12-04-AM1-03-potegi-wymierne-audyt-3-integracja.md.
