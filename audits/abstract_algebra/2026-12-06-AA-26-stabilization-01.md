# AA-26 — pierwsza stabilizacja E/DG-01 (2026-12-06)

Pełny odrębny odczyt źródła na 443beabaedd4e04b0f5a314cf1a0e646f2ee0411, blob dd704a1e9f89ad89955ea00130e0502b2b832c25. Bez koniecznych poprawek, bez zmian TeX, bez nowych przykładów. Stabilizacja 1/2, nie jest to jeszcze sceptyczne +1 ani formalny odbiór.

## Dowody (12)
1. Unitarność: dodatnia określoność A wynika z odwracalności h i niepustości grupy; permutacja składników hg, hermitowski pierwiastek, rachunek sprzężenia oraz skalar det(P)^(-1/2) w wymiarze 2 poprawne.
2. Inwolucja: wielomian T²−1 ma proste pierwiastki nad C, wyznacznik wymusza ±I. Cauchy daje -I dla parzystego rzędu; pełny przeciwobraz przez jądro. Dla nieparzystego rzędu jądro trywialne (Lagrange), obraz cykliczny.
3. Dic_n: relacje macierzowe, redukcja ujemnych potęg i postać normalna, rozłączność macierzy diagonalnych i antydiagonalnych; iloraz ma 2n elementów, także n=2.
4. Przeciwobrazy C_n/D_n: n=1 osobno, dwa punkty stałe, warunek lambda^(2n)=1; orbita dwupunktowa z AA-25, normalizacja c przez d²=c^(-1), obrazy generatorów i obecność jądra. Reprezentant sprzężenia o det 1 istnieje nad C.
5. Rzędy podniesień: m=1, ogólny m, rząd wielokrotnością m i dzielnikiem 2m; dla parzystego m k nieparzyste, dla nieparzystego m znaki potęg przeciwne.
6. Charakter obrotów: ślady dla rzędów 1–4, centralizator 5-cyklu i wielkości dwóch klas w A5, parzystość afinicznej permutacji x->2x+b, różne ślady c,c² oraz zamiana klas przez nieparzyste sprzężenie.
7. Rzeczywisty operator splatający: p(i) != 0 zapewnia odwracalny X+tY; D dodatnia, komutuje z r1, jej funkcja D^(-1/2) również. Q0 ortogonalna, -Q0 zmienia znak det w wymiarze 3 bez zmiany sprzężenia. Podstawa: Maschke i baza charakterów TR-02.
8. Klasyfikacja: rozdzielenie parzystości, pełne przeciwobrazy i sprzężenie w SU(2); rodziny nieizomorficzne przez cykliczność, rzędy grup i elementów 12/24/60.
9. Kwaterniony: macierze i,j antykomutują, ich iloczyn daje k, wzór na wyznacznik i M* M, postać ogólna SU(2). Sprawdzono też rachunek -i M(x), zmianę b,c,d na d,c,b i sprzężenie przez -P o det 1; wzór kolumn obrotu z mnożenia kwaternionów.
10. Prymitywność: wspólny wektor własny dla generatora, ortogonalne dopełnienie niezmiennicze po unitarności. Skończona podgrupa C* zawiera się w pierwiastkach z jedności stopnia jej rzędu, więc cykliczna. Dic_n zachowuje parę osi, pozostałe grupy mają minimalne orbity 4,6,12.
11. Forma orbity: funkcjonały z jądrami hL są proporcjonalne, produkt niezerowy, działanie przez h^(-1) jest reprezentacją, skalar multiplikatywny, znak -I z jednorodności.
12. Minimalny stopień: orbita daje formę, F(z,1) nie jest identycznie zerowy dla niezerowej jednorodnej F; brakujące czynniki odpowiadają osi y=0. Zera tworzą niepusty niezmienniczy zbiór co najwyżej d prostych, zawierający orbitę. Nie utożsamia się półniezmiennika z niezmiennikiem.

Argumenty poza proof: nierozszczepialność wszystkich czterech rozszerzeń przez C2, rzędy 24/48/120, ograniczony wniosek o związku z Kovacicem bez twierdzenia o pełnym algorytmie.

## Przykłady (4)
Q8: osiem różnych macierzy, jedna inwolucja vs siedem w C2^3. Tabele rzędów A4,S4,A5 i grup binarnych: sprawdzono liczności typów cykli, parzystość m, sumy. Generatory kwaternionowe: h cyklicznie permutuje osie, i,j dają cztery zmiany znaków; r ma r^4=-1, generuje z h pełny obraz rzędu 24. Dla u jednostkowość z phi²=phi+1 i dokładna kontrola macierzy R na v oraz wszystkich pięciu w_i w arytmetyce par całkowitych (a,b) reprezentujących a+b*phi: 6/6 PASS. Przechodniość na 12 wierzchołkach, stabilizator rzędu co najmniej 5, zawieranie w grupie rzędu 60. Para osi: A zachowuje xy, J zmienia znak, kwadrat niezmienniczy. Bez nowych przykładów.

## Zależności i kontrola statyczna
18 etykiet, 22 wystąpienia zwykłych odsyłaczy (17 różnych celów), wszystkie rozstrzygnięte jednoznacznie w sprawdzonym zbiorze źródeł. Bilans i zagnieżdżenie środowisk PASS. Cel dodatkowego atlasref LA-31::prz:lin31-spin3 istnieje w AL-24; historyczny identyfikator zachowany, runtime aliasu nie testowano.
- chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex: e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e
- chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex: 2423971275a161e72b43a34fa15c80d47a1af6e7
- chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex: 46d02659ef36db23bcc2cc68f95999673a5ad36a
- chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex: 570163973a744a4221fd8122b90efccaaaa0ec6c
- chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex: 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3
- chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex: 31086ba7943f63da334cfdf746db8b6ef6f23caf
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 667e439d8792bb6b55a2c0ceabb278fa7fe83533
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: 55315dd98593584d2a002ac253c0caf29512d136
- chapters/pl/representation_theory/01-reprezentacje-grup-i-twierdzenie-maschkego.tex: d6dbcf78b50258aa8470a86bf55a42bb3834e55e
- chapters/pl/representation_theory/02-lemat-schura-charaktery-i-ortogonalnosc.tex: 5b9d126cab593842c802073f5c3b501912bbc695
- chapters/pl/linear_algebra/24-grupy-pin-spin-i-spinory.tex: 74651f84d04e3d2df49fa82301aa1faffe265eef (odsyłacz tematyczny)
- chapters/pl/differential_algebra/08-trzeci-przypadek-kovacica-i-skonczone-grupy-galois.tex: 68b9b66d9722f2d4904373dd6493146f4c2458ce (kontekst zastosowania).

## CI
Run 47584523858, job 145876345801, commit 96db233aac0fa49ba0186f227e229f75aa295a9e: manifesty, 3724 testy (OK), kompilacja do stabilizacji, upload PASS; bramka notacyjna 47584523957 PASS; AL/TS 47584523999 PASS. Końcowy AA PDF 215 stron, artefakt 15959729379. Nie wykonano wizualnego odbioru PDF w tym przebiegu, nie przypisuje się formalnego E3/DG-01. Następnie drugi pełny odczyt stabilizacyjny, później +1, odbiór techniczny na zgodnych wejściach.
