# AA-24 — pierwsza stabilizacja po naprawie, 2026-12-05

Pełny odczyt źródła chapters/pl/abstract_algebra/24-calokowitosc-i-twierdzenia-o-idealach-pierwszych.tex na 5bf47819b48a51c5827089a5486ba5fbab164903, blob 5966b50b98f2de8ae8c857f15af6707a38968f8a. Zapis na 2e7b14b86488a9989951dcb36b022b3886ddfb3f. Wszystkie 12 zależności porównano z drugim odczytem sprzed naprawy; zgodne. Uwzględniono aktualne standardy DG-01, E i AGENTS.md. Bez zmian TeX i bez nowych przykładów.

## Pokrycie
- Elementy całkowite: sprawdzono oddzielny przypadek A=B=0, b=0 i n=1 w sensie definicji, M={0} generowany przez 1=0. Dla A≠0 jedynka jest niezerowa i r≥1; macierz dołączona działa nad B, relacje stabilizują M względem A[b], wyznacznik ma współczynnik wiodący 1, anihiluje 1 bez założenia wolności M. Redukcja potęg, domknięcie na -b,b+c,bc i przechodniość przez skończenie wiele współczynników, przypadek m=0. Przykłady sqrt(2), 3+2sqrt(2), 1/2 oraz algebraiczne domknięcie F2 (pochodna -1, wszystkie działania, brak skończoności modułowej).
- Wznoszenie i nieporównywalność: obie implikacje maksymalności, kontrakcja ideału pierwszego, równanie odwrotności po przemnożeniu przez a^{n-1}, poprawiony wzór b(-b^{n-1}-Σc_j b^{j-1})=c_0, dla n=1 pustą sumę zastępuje 0, c_0 odwracalny. Lying over: niezerowość lokalizacji, iniekcja nawet przy dzielnikach zera, moniczność po podzieleniu przez jednostkę s^n. Going up przez iloraz i ścisłość kontrakcji; nieporównywalność przez minimalne równanie i skrócenie b, gdy stopień 1 uzyskuje się sprzeczność 1=0. Włókno: oba wzory izomorfizmu tensor/lokalizacja, zbilansowanie i reprezentanci, parami współmaksymalne ideały, CRT i r≤m. Uwaga oddziela skończoność modułową od całkowitości. Równość wymiarów przez podnoszenie i kontrakcję ścisłych łańcuchów.
- Przykłady Gaussa: 5 (równanie moniczne, oba jądra i różność), 3 (reszty 1,2,2; iloraz jest ciałem), 2 (nilpotent, jednostki, (1+i)^2=2i); lokalizacja Z[1/2] niecałkowita i nie ma ideału nad (2).
- Wymiar: n=0 i n=1, dolny łańcuch, wybór f z p_1, moniczność, iniekcja pierścienia n-1 zmiennych i skrócenie łańcucha o 1. Normalizacja Noether daje r niezależnych parametrów, wynik o stopniu transcendencji tylko w dziedzinie. Przykład ostrza: redukcja przez y²=x³, niezależność x, wymiar 1; drugi przykład: parzyste/nieparzyste potęgi, dokładne jądro, t=t³/t², całkowite domknięcie K[t], niegłówność przez wykładnik 1, kontrakcja (t). Kontrprzykład Q i Z[1/2]. Brak cyklu dowodowego z AA-22/23.

11 dowodów, 9 przykładów, 1 uwaga; 23 etykiety, 25/25 wystąpień odsyłaczy jednoznacznych w sprawdzonych 13 źródłach, środowiska zbilansowane. Nie stwierdzono koniecznej korekty matematycznej. Zależności:
- chapters/pl/abstract_algebra/09-pierscienie-idealy-i-homomorfizmy.tex: ee2571b14268c5b02146afc91da7cea83eb03fa7
- chapters/pl/abstract_algebra/10-podzielnosc-dziedziny-euklidesowe-i-idealy-glowne.tex: 5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc
- chapters/pl/abstract_algebra/11-pierscienie-wielomianow-i-kryteria-nierozkladalnosci.tex: 2f2acd42686a863c26294c0dcdf44ccad76a0954
- chapters/pl/abstract_algebra/12-pierwiastniki-idealow-i-lokalizacja-pierscieni.tex: 3b434de8c555b8ed7c86141e4f25947a94a77f74
- chapters/pl/abstract_algebra/16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex: c5875d5f80df3dfc69a7842c8afc1b8c22c1a794
- chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex: f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f
- chapters/pl/abstract_algebra/19-ciala-ulamkow-i-konstrukcje-liczb.tex: 6c3168fdb5170625112b35f855137f31011dc7ee
- chapters/pl/abstract_algebra/22-lemat-normalizacyjny-noether.tex: bdc116b28c4518d16167e295ef5fd15c055cdb9d
- chapters/pl/abstract_algebra/23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex: 89246f6082d4d103f9d43dcc6c9c5c628983b21e
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: ca2041609035de1bbe8ce390ccc23c0369d726fb
- chapters/pl/galois_theory/01-rozszerzenia-cial-i-ciala-rozkladu-wielomianow.tex: 7f5a40d32455edb3dd1958b3f1561892d33b8218
- chapters/pl/algebraic_geometry/03-punkty-osobliwe-i-geometria-lokalna-krzywych-algebraicznych.tex: 0c592cd50458d9d4b24101e242012de536a46bf3

Pierwsza czysta stabilizacja 1/2. AA-22,23,25 zachowują 2+1. Pozostały drugi odczyt AA-24, sceptyczne +1 i techniczna kontrola manifestu, CI oraz PDF. Bez formalnego E3/DG-01; globalny audyt odłożony.
