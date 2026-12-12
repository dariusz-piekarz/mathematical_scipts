# DA-03 — pierwsza stabilizacja korekt i odbiór przykładów (1/1)

2026-12-07. Źródło 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f; DA-01 88b323410312d10d60d9fd39bf99ce2b6f4002b7. Wykorzystano historyczny audyt AA-44 (ch44_iteration_03.md), raport DA-03-repair i porównanie aktualnego źródła z rewizją 0ca1b84. Wszystkie 5 środowisk proof identyczne; wszystkie 21 etykiet w tej samej kolejności.

## Odczyt zmienionego zakresu
1. Norma: w C(x) wartościowanie w i jest całkowite; v_i(x²+1)=1, zaś v_i(q²)=2v_i(q). Brak pierwiastka w K daje nierozkładalność wielomianu stopnia 2, stopień rozszerzenia 2 i nietrywialny automorfizm alfa -> -alfa; norma to iloczyn sprzężeń. Hipotezy charakterystyki zero i wcześniejszego twierdzenia o śladzie/normie są spełnione.
2. Krok logarytmiczny: w rozwinięciu Laurenta pochodnej funkcji wymiernej współczynnik przy (x-a)^(-1) jest zerowy, ponieważ jedynym potencjalnym źródłem jest wyraz stały, którego pochodna znika. Dla 1/x współczynnik jest 1. Lemat DA-01 o braku nowych stałych stosuje się dokładnie do transcendentalnego t z Dt=1/x.
3. Nowe stałe: przy Dt=Dx=1 świadek t-x jest stałą, ale nie leży w K, gdyż inaczej t należałby do K. Jest to rozszerzenie pierwotne z nową stałą; nie jest to dozwolony krok w wieży bez nowych stałych. Poprawione zdanie nie wyklucza innych przypadków rozszerzeń pierwotnych.
4. Reszty: dla niezerowego u, lokalnie u=(x-a)^m h, h holomorficzna i niezerowa w a. Wzór Du/u=m/(x-a)+Dh/h działa także dla m=0 i m<0; reszta jest całkowita. W przykładzie K=Q(x) stałe kombinacje tych reszt są wymierne, podczas gdy 1/(2i) nie jest wymierne. Nie zmieniono historycznych rachunków.
5. Odesłanie do lematu DA-01 zastępuje nieaktualny numer AA-43. 23 wystąpienia ref/eqref, 15 różnych celów, wszystkie rozwiązane w DA-01/03; brak jawnego odsyłacza DA-01 z powrotem do DA-03. Nie jest to globalny audyt zależności niejawnych.

Pierwsza stabilizacja zmienionego zakresu: PASS bez zmian TeX. Pierwszy audyt przykładów: 4 zmienione uzasadnienia PASS; 2 niezmienione przykłady zachowują historyczną weryfikację rachunkową (nie przeliczano ich ponownie). Druga stabilizacja i sceptyczny odbiór pozostają otwarte.

## CI
47922954597, rewizja 628e70e60ec0e1a6a1c2ccfca2cd7eb37ea9854c: manifesty PASS, 3730 testów regresji PASS, kompilacja do stabilizacji plików pomocniczych PASS. Artefakt 16106547181; differential_algebra.pdf 65 stron. Nie wykonano jeszcze wizualnego odbioru tego PDF. Globalne bramki osobno.
