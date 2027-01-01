# AN — Analiza numeryczna

**Plan 26 rozdziałów zatwierdzony 1 I 2027, 00:52:57 CET,
zaktualizowany na polecenie autora 1 I 2027, 23:40:24 CET.**
Kolejność: TA, RC, AN, następnie NRC.
AN obejmuje rzeczywistą migrację materiału numerycznego z innych
skryptów. Do AN przechodzą ogólne algorytmy i ich analiza błędu;
do odrębnego NRC przechodzą metody numeryczne rozwiązywania
równań różniczkowych zwyczajnych, cząstkowych oraz całkowych.
Ogólne twierdzenia teoretyczne pozostają u kanonicznych właścicieli.
Przeniesienie materiału dopiero po rejestracji docelowych etykiet,
z zachowaniem dowodów, przykładów, ilustracji, audytów i odsyłaczy;
w źródle pozostawić precyzyjny odsyłacz do nowego właściciela.
Zanim rozpocznie się AN, przygotować mapę fragmentów źródło→cel
i plan NRC na podstawie aktualnego katalogu: nie przenosić
całych rozdziałów, w których część teoretyczna nadal należy do
dotychczasowego skryptu.

## Mapa istniejących właścicieli

Przegląd ITER6 95b38fc: AM2-12 posiada twierdzenia o Lagrange'u,
Newtonie, różnicach dzielonych, reszcie, stałych Lebesgue'a,
węzłach Czebyszewa, postaci barycentrycznej i zjawisku Rungego;
AM1-37 podstawowe kwadratury i 2-punktowy Gauss.
AL-05/15/17/18 eliminacja, faktoryzacje LU/PLU/Cholesky/QR (także
Householder), SVD/Eckart–Young/pseudoodwrotność i uwarunkowanie.
PMO-03 normowy błąd wsteczny i residuum, PMO-20 CG i jego tempo,
PMO-21 LS/Tichonow/Gauss–Newton/LM. PMO-17–19 i 22+ optymalizacja.
HA-07/08 DFT, FFT, złożoność i aliasing; RP4-23 Monte Carlo,
CLT i redukcja wariancji, RP4-24 MCMC. TA zawiera teorię
aproksymacji, w tym interpolację i splajny, nie obliczeniowe
algorytmy i kontrolę ich błędów. RRZ-30–34, RRC i OP-05 mają
podstawy dla przyszłych numerycznych ODE/PDE/równań całkowych.
AGRF zawiera ogólne algorytmy grafowe — nie powielać.

Konieczne uzupełnienia w innych skryptach: nie zakładamy nowych
rozdziałów. Sprawdzić etykiety, hipotezy i konkretne braki
przed każdym rozdziałem; dodawać dwukierunkowe odsyłacze do
AL-15/18, PMO-03/20/21, AM1-37, AM2-12, HA-07/08,
RP4-23 i TA po ustabilizowaniu AN. Nowej arytmetyki,
Kryłowa i algorytmów nie rozpraszać po innych tomach.

## I. Arytmetyka i analiza błędów (01–04)

1. Model błędów, arytmetyka zmiennoprzecinkowa IEEE 754,
   zaokrąglanie, podnormale, underflow, overflow, FMA.
   Model względny z jawnym wyłączeniem underflow/overflow,
   tryby zaokrągleń, ties-to-even.
2. Propagacja błędów, γ_n, kasowanie cyfr, sumowanie parami
   i kompensowane (Kahana), schemat Hornera z oceną błędu.
3. Uwarunkowanie, stabilność w przód i wstecz, normowe i
   składowe błędy, residuum, skalowanie, oceny a posteriori.
   Wykorzystywać PMO-03 i AL-18, poszerzyć o obliczenia.
4. Arytmetyka przedziałowa z zaokrąglaniem na zewnątrz,
   weryfikowane obliczenia, testy zatrzymania, granice certyfikacji.

## II. Numeryczna algebra liniowa (05–13)

5. Algorytm LU z wyborem elementu głównego, czynnik wzrostu,
   dokładny błąd wsteczny.
6. Cholesky i LDLᵀ z wyborem bloku, układy pasmowe i
   trójdiagonalne, iteracyjne poprawianie, mieszana precyzja.
7. QR przez Householdera, Givensa i modyfikację Grama–Schmidta;
   stabilność i obliczeniowe najmniejsze kwadraty bez normal equations.
8. SVD algorytmicznie, obliczeniowa ranga, rank-revealing QR,
   TSVD i regularyzacja Tichonowa (odsyłacz PMO-21).
9. Macierze rzadkie, CSR/CSC, uporządkowanie i fill-in,
   iteracje Jacobiego, Gaussa–Seidla i SOR, warunki zbieżności.
10. Metody Kryłowa: Arnoldi, GMRES z restartem, Lanczos,
    CG/PCG, preconditioning, residua (kanoniczne twierdzenia CG w PMO-20).
11. Symetryczne zagadnienia własne: metoda potęgowa, odwrotna,
    Rayleigha, bisekcja/Sturm i algorytm QR.
12. Niesymetryczne zagadnienia własne: Hessenberg, QR/Schur,
    Bauer–Fike i pseudospektrum; zbieżność tylko pod właściwymi hipotezami.
13. Obliczeniowe funkcje macierzy: exp, scaling-and-squaring/Padé,
    działanie exp na wektorze, oceny błędu. Teoria w AL/OP.

## III. Zera funkcji i układy nieliniowe (14–16)

14. Zera skalarne: bisekcja, regula falsi, kontrakcje, Newton i
    metoda siecznych; rzędy zbieżności, wielokrotne zera.
15. Metody hybrydowe Brenta/Dekkera, przedziały certyfikowane,
    izolacja pierwiastków wielomianu i uwarunkowanie.
16. Układy F(x)=0: Newton–Kantorowicz, inexact Newton, metoda
    Broydena, tłumienie kroku i certyfikacja przedziałowa.
    Nie powtarzać metod minimalizacji PMO.

## IV. Interpolacja i aproksymacja obliczeniowa (17–21)

17. Algorytmy Lagrange'a i Newtona: postać barycentryczna,
    Neville, tablice różnic, kolejność i koszt, wpływ węzłów.
18. Hermite i wielokrotne węzły; obliczeniowa interpolacja
    wielowymiarowa i tensorowa.
19. Funkcje sklejane: algorytm de Boora, trójdiagonalny układ
    kubiczny; warunki naturalne/clamped/not-a-knot, wstawianie
    węzłów i PCHIP. Teoria aproksymacji pozostaje w TA.
20. Algorytm Remeza, dolne i górne certyfikaty minimaksu,
    Clenshaw/Czebyszew, fit QR/SVD, dyskretna vs ciągła.
    Maksimum na siatce nie jest certyfikatem maksimum ciągłego.
21. Obliczeniowa aproksymacja wymierna: Padé, problemy rangi,
    pseudobieguny, barycentryczna Floatera–Hormanna i AAA
    z jawnym rozróżnieniem twierdzeń od heurystyk.

## V. Różniczkowanie, całkowanie i weryfikacja (22–26)

22. Różniczkowanie numeryczne: różnice dowolnego rzędu,
    węzły nieregularne (Fornberg), optymalny krok z balansu
    obcięcia i zaokrągleń, Richardson, complex-step i AD dla porównania.
23. Ogólne kwadratury interpolacyjne Newtona–Cotesa,
    jądro Peano, Euler–Maclaurin, Romberg i Clenshaw–Curtis.
24. Kwadratury Gaussa z n węzłami, macierz Jacobiego,
    Golub–Welsch, Radau/Lobatto, adaptacja Gauss–Kronrod
    z warunkami istnienia; estymator ≠ ścisła gwarancja,
    osobliwości i przedziały nieskończone.
25. Kubatury i całkowanie wielowymiarowe: tensor, Smolyak,
    koszt wymiaru, odsyłacz MC do RP4, QMC: rozbieżność,
    Koksma–Hlawka przy BV Hardy'ego–Krausego, Halton/Sobol i randomized QMC.
26. Laboratorium porównawcze/reprodukowalność: testy
    obliczeniowe wszystkich bloków w Pythonie, NumPy/SciPy/mpmath,
    jawne seedy, wysokoprecyzyjne referencje,
    tabele błędów i kosztu oraz ograniczenia takich testów.

## Źródła i odbiory

- IEEE 754-2019 https://standards.ieee.org/ieee/754/6210/
- Higham, *Accuracy and Stability*, 2nd ed. (SIAM 2002),
  https://doi.org/10.1137/1.9780898718027
- Trefethen–Bau, *Numerical Linear Algebra* (SIAM 1997),
  https://doi.org/10.1137/1.9780898719574
- Saad, *Iterative Methods for Sparse Linear Systems*, 2nd ed.,
  https://doi.org/10.1137/1.9780898718003
- Berrut–Trefethen, barycentric Lagrange interpolation,
  https://doi.org/10.1137/S0036144502417715
- Brent, oryginalny raport https://maths-people.anu.edu.au/brent/pub/pub006.html
- Niederreiter, *Random Number Generation and Quasi-Monte Carlo Methods*
  (1992), https://doi.org/10.1137/1.9781611970081.ch2 i rozdz.4.
- Nakatsukasa–Sète–Trefethen, AAA (2018), https://doi.org/10.1137/16M1106122
- Golub–Welsch (1969), *Calculation of Gauss Quadrature Rules*,
  Math. Comp. 23, 221–230.
- Fornberg (1988), *Generation of finite difference formulas on arbitrarily
  spaced grids*, Math. Comp. 51, 699–706.

Wszystkie algorytmy z jawnymi założeniami, dowodami poprawności,
oceną kosztu, stabilności i zbieżności, przypadkami niepowodzeń.
Regresje numeryczne nie zastępują dowodów. Weryfikacja IEEE i
wersji bibliotek przy realizacji. DG-01/S3/R3/E3 dla każdego
rozdziału; po jednym rozdziale, jeden meldunek zakończenie
+ rozpoczęcie, pełny produkcyjny PDF dopiero po całym tomie.
