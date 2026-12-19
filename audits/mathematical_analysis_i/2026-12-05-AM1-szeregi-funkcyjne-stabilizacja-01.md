# Ciągi i szeregi funkcyjne — pierwszy czysty odczyt stabilizacyjny

Data 05.12.2026. Projekt rozdziału: 61b585fe2af4a3753679e4d8f7e4445cf19a7034. Projekt połączeń po odrębnej korekcie interpunkcyjnej: 441f8ba4cf89708e339df3a0a53f8eb346383627. Zależności: migawka 8785f2873567bdaaec83552dee2be963859ff8b5. Odczyt po zakończonych poprawkach, bez dalszej zmiany treści.

## Dowody — 14/14
- uniform-supremum: obie implikacje, epsilon/2 w konieczności, nieskończone supremum dopuszczalne tylko w początkowych indeksach przy zbieżności; właściwe użycie negacji kwantyfikatorów.
- uniform-cauchy: konieczność przez trójkąt, punktowa zupełność R/C, przejście m→∞ przy ustalonych x,n i zachowanie wspólnego N. Zweryfikowany ma1:cor:euclidean-complete rzeczywiście obejmuje C z metryką modułu.
- uniform-continuity-limit: wybór jednej funkcji przy epsilon/3; w punkcie x0 oraz dla dowolnej pary w przypadku jednostajnej ciągłości. Nie wymaga ograniczoności X.
- local-compact-uniform: negacja jednostajności na K, podciąg x_jk z granicą należącą do K, n_jk→∞. Dla ciągłości K złożony z wyrazów dowolnego ciągu z granicą; przypadek nieskończonych powtórzeń i wybór kolejnych m_k spoza skończonych zbiorów poprawne. Na otwartym X kula domknięta zawarta w X, zwartość ciągowa przez BW, domkniętość przez ciągłość modułu. Nie użyto późniejszych twierdzeń.
- dini: dla rosnącego ciągu g_n≥0 i g_n nierosnące; dolna granica g_m(x*)≥epsilon0 dla każdego ustalonego m, sprzeczność z g_m(x*)→0. Zmiana znaku w przypadku malejącym zachowuje wszystkie hipotezy.
- function-series-cauchy: S_q−S_(p−1), przesunięcie progu N o 1, p=q daje jednostajny zanik wyrazów. Uwzględniono m=n i zamianę m,n.
- weierstrass-test: jednolity ogon liczbowych majorant, Cauchy dla u_n i modułów; przejście q→∞ w nieostrej nierówności daje resztę. Normalna równoważna sumowalnym majorantom dla niepustej dziedziny.
- continuous-function-series: sumy skończone ciągłe w R i C (ma1:thm:continuity-algebra), na zbiorach ciągowo zwartych zastosowano odpowiednio poprzednie twierdzenie.
- summation-parts: indeks po zmianie n→n−1, składnik A_(p−1)=0, A_q b_q bez drugiego składnika; p=q.
- uniform-dirichlet: A_k=P_k−P_(p−1), moduł ≤2M; nieujemny nierosnący mnożnik daje teleskopowanie wariacji do b_p; przypadek M=0 i próg wspólny dla x.
- uniform-abel: dla B>0 wariacja ≤2B dla obu kierunków monotoniczności; moduł ogona ≤3B·epsilon/(6B)=epsilon/2. B=0 osobno, nie zakłada się ciągłości mnożników.
- cauchy-hadamard: n≥1; z prawa pierwiastków i definicji limsup wynika rho L dla rho>0; zero środka osobno, L=0/∞ oraz R=0/∞; normalność z porównania supremów z |a_n|r^n; r=0, skończone r<R; ciągłość i jednostajność na zbiorach ciągowo zwartych.
- power-ratio: dodatni rho, współczynniki od pewnego indeksu niezerowe, granica ilorazu rho ell; porównanie promieni wyklucza różnicę także w przypadkach skrajnych.
- power-abel-boundary: c_n stałe, mnożniki t^n, t∈[0,1], oddzielony wyraz zerowy, jednostajna granica ciągłych sum częściowych w t; wartość w t=1 i reprezentacja przy t<1; nie potrzebuje granicy pełnej w z.

## Przykłady 8/8 i rysunek 1/1
Potęgi x^n: supremum=1 przy x→1−, w punkcie 1 różnica zerowa, na [0,r] r^n, także r=0. Dini: 0≤x/(1+nx)≤1/n; kontrprzykłady ciągłości granicy i zwartości. Geometryczny: suma, ogon r^(N+1)/(1−r), supremum wyrazów na (-1,1) równe 1. Rozróżnienie typów: suma teleskopowa 1−x^N, w x=1 zero; delta_nk/n: maksimum ogona w k=N+1; naprzemienny stały przez kryterium Leibniza (zweryfikowane rzeczywiste hipotezy), harmoniczny rozbieżny. Dirichlet: sumy początkowe 0/1, b_n dodatni malejący, supremum 1/n, dla n≥x majoranta dolna 1/(2n). Abel: t^n nierosnące i ograniczone na [0,1], punkt 1 warunkowy. Promienie: 1 dla trzech szeregów, rozbieżność/warunkowa/normalna na brzegu zgodnie z przykładami, promienie 0 i ∞ dla n! i 1/n!. Kontrprzykład radialny: granica 1/2, sumy częściowe w z=1 to 1,0. Rysunek: x, x^4, x^12, dokładne punkty podpisów 0.8^4=0.4096 i 0.94^12≈0.47592; poprawne otwarte/zamknięte punkty granicy i zakres r. Nie oceniano finalnego renderingu.

Pomocnicza kontrola liczbowa: 4254 sprawdzenia tożsamości teleskopowej, ograniczenia w przykładzie Diniego, ogona geometrycznego, oszacowania Dirichleta i sumowania przez części (tolerancja 1e-12); 0 niezgodności. Nie zastępuje dowodów.

## Powiązania i kontrola źródłowa
27 różnych deklaracji etykiet, 12 różnych odsyłaczy zewnętrznych rozstrzygniętych w AM1-03/07/09/15, zero wewnętrznych odsyłaczy do późniejszych deklaracji, zrównoważone środowiska. Właściciele sprawdzeni na aktualnych źródłach. Preambuły książki i aplikacji mają makra N,R,C,K, TikZ i arrows.meta. Odczyt naprawczy potwierdził brak kolizji z 36 aktywnymi rozdziałami; porównanie jego migawki z obecną nie wykazało zmian aktywnych źródeł.

Exp: 1/(n+1)→0, R szeregu =∞, ogon od N+1 z ilorazem ≤1/2 przy N+2≥2R, zachowany dowód Lipschitza i prawa algebraiczne. Sin/cos: podszeregi dodatnich majorant, normalność na każdym [-R,R], ciągłość na R; bez użycia późniejszych pochodnych lub całek. Bloki nie są jeszcze zintegrowane. Plan późniejszych twierdzeń sprawdzony pod kątem kierunku zależności, nie przyznajemy odbioru nieopracowanym jeszcze blokom różniczkowania i aproksymacji.

Wynik: pierwszy czysty odczyt 1/2. Brak koniecznych poprawek. Drugi czysty odczyt oraz oddzielny sceptyczny odbiór E3/DG-01 nadal otwarte. Brak integracji, CI, PDF i formalnych statusów.