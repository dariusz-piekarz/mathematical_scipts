# AZ1-13 — sceptyczny odbiór przykładów

Źródło 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85, niezmienione od pierwszego odczytu. Odbiór 4/4 przykładów po 1+1. R3/S3 bez nowych usterek.

## Niezależne rachunki
1. Dla f=1/((z−1)(z−2)) rozkład na ułamki proste sprawdzono przez wspólny mianownik. Dla |z|<1 współczynniki 1−2^(−n−1); pierwsze wyrazy potwierdzone niezależnym rozwinięciem symbolicznym SymPy: 1/2, 3/4, 7/8, 15/16, 31/32, 63/64, 127/128. Dla 1<|z|<2 rozwinięcie −1/(z−1)=−sum_{k≥1}z^(−k) i 1/(z−2)=−sum_{n≥0}2^(−n−1)z^n daje podane znaki i promienie. Dla |z|>2 po podstawieniu w=1/z funkcja staje się w²/((1−w)(1−2w)). Współczynniki można niezależnie otrzymać z iloczynu dwóch szeregów geometrycznych: przy w^k, k≥2, suma 1+2+...+2^(k−2)=2^(k−1)−1. SymPy potwierdził w²+3w³+7w⁴+15w⁵+31w⁶. Promienie (0,1), (1,2), (2,+∞) poprawne; brak przypisywania zbieżności na brzegach.
2. Dla exp(1/z) podstawienie w=1/z w całym szeregu wykładniczej daje 1/k!, część regularna 1, promienie 0 i +∞. Pierwsze siedem współczynników potwierdzone symbolicznym rozwinięciem exp(w); granica części osobliwej wynika z ciągłości wykładniczej w zerze.
3. Dla f z przykładu 1 odczytano a_−1=0,−1,0. Niezależna kontrola numeryczna: 8192 równoodległe punkty parametryzacji każdego okręgu o promieniach 0.5, 1.5, 3; całka podzielona przez 2πi dała odpowiednio −2.78e−17+1.39e−17i, −0.9999999999999998−6.94e−18i, −3.47e−17. To kontrola pomocnicza, nie dowód. Ścisłe wyniki wynikają także z liniowości i wzoru całki jądra Cauchy'ego dla w=1,2: −2πi·1_{ρ>1}+2πi·1_{ρ>2}. Zróżniczkowanie podanej pierwotnej daje (2^(k−1)−1)z^−k dla k≥2; czynnik −(k−1) dokładnie skraca mianownik i znosi minus. Brak wyrazu k=1 zgodny z a_−1=0.
4. Dla exp(1/z) niezależne różniczkowanie symboliczne daje −exp(1/z)/z². Szereg pochodnej zaczyna się od potęgi −2, a k/k!=1/(k−1)!. Funkcja ma a_−1=1, stąd całka 2πi po każdym dodatnim okręgu o skończonym promieniu; pochodna ma pierwotną f i współczynnik przy potędze −1 równy zero.

Wszystkie cztery przykłady zachowane bez zmian. Formalny E3 jeszcze nie nadany; brak kompilacji, aktywacji i zmian ITER6.
