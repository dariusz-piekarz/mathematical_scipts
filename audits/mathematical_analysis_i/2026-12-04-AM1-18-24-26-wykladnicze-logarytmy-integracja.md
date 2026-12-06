# AM1-18, AM1-24, AM1-26 — integracja funkcji wykładniczych i logarytmicznych (2026-12-04)

## Zakres
- AM1-18: trzy jednostki (prawa logarytmowania, granice brzegowe, hierarchia wzrostu), dowody bez rachunku różniczkowego. Wstawienie przed sekcją Sinus, cosinus i wzory dodawania.
- AM1-24: skrócenie istniejącego dowodu granicy x^2 exp(-x) przy +nieskończoności.
- AM1-26: zachowanie czterech tez i etykiety twierdzenia o hierarchii wzrostu; dowód przez odsyłacz do AM1-18 i kryterium ilorazowe Landaua.
- Nowe etykiety: ma1:cor:logarithm-laws, ma1:cor:exp-log-boundary-limits, ma1:thm:elementary-growth-limits.

## Zgodność projektu
Projekt AM1-wykladnicze-logarytmy-projekt-v2.tex: SHA-256 eeabc9c09f81f199faecaf6834e63e41f71edd5d572fab53cd39fa99c4c2ff10, Git blob b5a49ca45c76489b5716372d021e361f4ab44784 (według lokalnego raportu 2+1).
Przenoszone fragmenty z jednym końcowym LF odtworzono i potwierdzono identycznymi skrótami obiektów Git:
- AM1-18 e11ce680be122bfe94124040f675f2bcd3e298b4
- AM1-26 fd60f5d658dbc40c1b4c8dff8e4503b57c24e317
- AM1-24 d77644f9eef537270c2d66bf1ff96a96c7b836ff
Zachowano wszystkie etykiety; AM1-18: 23 → 26, AM1-24: 12 → 12, AM1-26: 13 → 13.

## Bloby
- 18-funkcje-elementarne.tex: f53e67746d8c7c65e69423f5ca2fad1695558bdb → 948fdfc9400a00bd7fb1516c188b2e18ef22028d
- 24-przebieg-zmiennosci-funkcji.tex: 4d84a9a9553840effbb34985839a781e3f51bf1a → 1aa724c58f092acaaa2faf6072277a0c7d68c119
- 26-asymptotyka.tex: 1c95d1d9ec7d036cc379f7bfcc1f579747690472 → 2e4567508faa19b732d8f3a6701154ce05c5d168
Zależności matematyczne:
- 03-ciala-uporzadkowane-i-zupelnosc.tex: 605063206c9afbd7f28583d7be827f38d2f81607
- 07-podciagi-ciagi-cauchyego-i-zupelnosc.tex: f9e23f4fff1c6f56e3aab607902115f3438ddfa3
- 14-granica-funkcji.tex: 2c5802f765dac22176d1ea2def07fba9c1794af7
- 15-funkcje-ciagle.tex: 976f21e09e69ae92832803d885163b666896f0dc

## Dowody i audyty
Lokalne raporty AM1-wykladnicze-logarytmy-audyt-v2-01.md oraz AM1-wykladnicze-logarytmy-audyt-v2-02-03.md dokumentują dwa czyste odczyty i kontrolę sceptyczną projektu, bez niezależnej recenzji ludzkiej. Sprawdzono znaki przy podstawach a<1, przypadki stałe, dowolne rzeczywiste wykładniki, oszacowanie szeregu i dziedziny podstawień. Zmiany odtworzono bez modyfikacji treści zatwierdzonych fragmentów. Wcześniejszy raport AM1-18: audits/mathematical_analysis_i/2026-12-04-AM1-18-podstawowe-granice-integracja.md.

## Ograniczenia
Nie jest to formalny odbiór całych rozdziałów. Przykłady obliczeniowe do nowych jednostek oczekują uzgodnienia z użytkownikiem. Nie nadano E3, nie uruchomiono pełnego CI ani kontroli PDF, nie sprawdzono globalnej unikatowości etykiet ani osobnego lokalnego planu. Rejestry szczegółowości i inwentarza zaktualizowano wyłącznie w trzech wpisach AM1, E0 pozostawiono bez zmian.
