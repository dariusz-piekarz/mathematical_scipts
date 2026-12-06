# AM2-10–12 — bezpośredni pełny odbiór przykładów (04.12.2026)

Zakres: 20 formalnych przykładów, nieoznaczone konstrukcje przykładowe, uwagi, podpisy i rysunki źródłowe. Krytyczna ocena bez obowiązkowej stabilizacji przykładów już spełniających E3. Odbiór techniczny i ogólny audyt dowodów pozostają odrębne.

## AM2-10 — 5fe65acaa24675ccb1dbbb11ccf5dd762b0bbe34

Jeden przykład formalny: ruchomy trójkątny impuls dla n≥2. Sprawdzono zgodność wzorów na końcach odcinków (wartości n w 1/n i 0 w 2/n), przypadek n=2, ciągłość i całkowalność Riemanna, zbieżność punktową również w t=0 oraz pole trójkąta o podstawie 2/n i wysokości n, równe 1. Granica całek różni się od całki granicy. W tekście ciągłym kontrprzykład x^n na [0,1) poprawnie rozróżnia iterowane granice 1 i 0, bez założenia jednostajności. Sprawdzono istnienie wskazanych etykiet w AM1-32 i RTPC-19.

## AM2-11 — e44d2457e289f3ddaf34a90d937859e61bdc5c70

Pięć przykładów formalnych:
- Promienie: n!, 1, 1/n! dają ilorazy n+1, 1, 1/(n+1), promienie 0, 1, ∞. Wielomian ma promień ∞ także w przypadku zerowym. Dla parzystych indeksów współczynników 4^k pierwiastek stopnia 2k ma wartość 2, dla nieparzystych 0; limsup 2 i R=1/2.
- Trzy zachowania na brzegu: szereg geometryczny nie spełnia warunku koniecznego, szereg z n^-2 jest normalnie zbieżny, a z n^-1 warunkowo zbieżny poza z=1. Mianownik oszacowania Dirichleta nie znika na D_delta, stała 2/delta i reszta 4/(delta(N+1)) są poprawne. Dla z_p=2^(-1/(2p)) każdy wyraz potęgi w bloku p..2p jest ≥1/2, zatem blok ma sumę ≥1/4; brak jednostajności na otwartym kole. Ciągłość sumy na domkniętym kole poza 1 wynika z lokalnego ograniczenia do D_delta.
- Wektorowy szereg w l²: norma kwadratu skończonego ogona jest sumą kwadratów modułów, kontrolowaną przez ogon n^-2 niezależnie od z i q; zupełność i jednostajne kryterium Cauchy'ego dają wniosek. Na brzegu harmoniczny szereg norm rozbieżny.
- Kasowanie współczynników: (1-z) razy szereg geometryczny ma współczynnik stały 1 i wszystkie dalsze 0; promień rośnie do ∞. Różnica f-f również.
- Arcus tangens i logarytm: całkowanie geometrycznych szeregów na odcinku wewnątrz promienia, także dla x<0 z orientacją odwrotną. Wzory pochodnych, wartości w zerze, Newton–Leibniz, równość promieni z szeregiem pochodnym, Leibniz i Abel na x=1 uzasadniają π/4 i log 2. Wszystkie wskazane źródła twierdzeń i przykładu w RTPC istnieją.
Nieoznaczone przykłady: radialna granica 1/(1+z) w 1 nie implikuje zbieżności szeregu (-1)^n; szereg pochodny z^n/n² jest rozbieżny w 1 mimo normalnej zbieżności pierwotnego na brzegu. Rysunki: wzór modułu sumy oraz skończonych sum geometrycznych odpowiada |1-z| i |1-z^(N+1)| dla |z|≤0,97; statyczne panele zachowują wspólną skalę. Rysunek koła i trzy zachowania na brzegu są zgodne z przykładem. Listing nie wychodzi poza koło zbieżności.

## AM2-12 — e2c393eca3541c8ffcfe522b6210ec6bcfa23289

Czternaście przykładów formalnych:
1. Bernstein dla x²: drugi moment z pierwszego i wariancji, maksimum x(1-x)=1/4, błąd 1/(4n); najlepsza aproksymacja dla n≥2 ma błąd 0.
2. Lipschitz: oszacowanie ważone przez nierówność Cauchy'ego–Schwarza i wariancję, L/(2√n); |x-1/2| ma L=1.
3. Bernstein wielu zmiennych: faktoryzacja momentów, maksimum sumy dwóch błędów w (1/2,1/2) i norma 1/(2n).
4. Okrąg: aproksymacja |y| z Weierstrassa, wielomiany w samym x nie rozdzielają (0,±1); dolna granica błędu 1.
5. Algebra bez stałych: zamknięta na operacje algebraiczne, zawiera x, lecz w 0 nie może przybliżyć jedynki z błędem <1.
6. Zespolona algebra bez sprzężenia: N>deg p+1 zapewnia znikanie wszystkich średnich odpowiednich potęg pierwiastków jednostkowych, także p=0; nierówność dla ||conj(z)-p||≥1. Dopuszczenie obu zmiennych daje domknięcie na sprzężenie, stałe, rozdzielanie punktów; hipotezy Stone'a–Weierstrassa spełnione.
7. Niejednoznaczność w normie maksimum: odległość od osi wynosi max(|t|,1), zbiór minimizerów dokładnie [-1,1].
8. Jednomian x³: T3=4x³-3x, p=3x/4, błąd 1/4 i cztery naprzemienne ekstrema w podanych punktach.
9. |x|: p=1/2, trzy punkty alternansu dla n=1, f nie jest wielomianem stopnia ≤1; jednoznaczność i błąd 1/2. Rysunek odpowiada trzem wartościom.
10. x⁴: p=x²-1/8, reszta T4/8, pięć ekstremów; wystarcza dla n=2 oraz n=3, w obu przypadkach f nie należy do przestrzeni aproksymującej.
11. Różnice dzielone dla x³: tabela 0,1,8; pierwsze różnice 1,7, druga 3, interpolant 3x²-2x. Po dodaniu 3 nowe różnice 19,6,1, poprawka x(x-1)(x-2), suma x³.
12. Interpolacja x² w dwóch końcach daje 1 i błąd 1, w zerach T2 daje 1/2 i błąd 1/2; zgodność z twierdzeniem o jednomianie.
13. Dokładna reszta Rungego: parzystość interpolantu z jednoznaczności, symetria W, podzielność R przez W; dla n parzystego iloraz Cx, dla nieparzystego C (stopnie i parzystość). W(i/5)≠0, podstawienie daje właściwy czynnik 5|x| w pierwszym przypadku. Dla n=1 i n=2 mechanizm także działa. Nie wymaga analizy zespolonej.
14. Tabela Rungego: niezależne obliczenie wzorem barycentrycznym na 4001 punktach, dla obu układów węzłów i wszystkich pięciu stopni. Wszystkie 10 wartości zgadza się po zaokrągleniu do 5 miejsc. Dodatkowo przeliczono 322 punkty rysunku interpolantów stopnia 10: maksymalne odchylenia od danych źródłowych odpowiednio 4.9897e-8 i 4.9919e-8, zgodne z zaokrągleniem do 7 miejsc. Tabela jest maksimum na siatce, nie ścisłą normą supremum.
Nieoznaczone obliczenia: pierwsze T2,T3,T4 zgodne z rekurencją i wykresem; dla x^(n+1) moniczna reszta interpolacyjna równa W, więc węzły Czebyszewa realizują najlepszą aproksymację, nie zaś dla każdej dowolnej funkcji. Wykład obejmuje potrzebne kontrprzykłady. Zewnętrzne etykiety AM1-16,21,25,29,30 sprawdzone w źródłach.

## Wynik

20/20 formalnych przykładów i wskazane konstrukcje nieoznaczone spełniają standard E3 merytorycznie. Nie stwierdzono potrzeby poprawek ani bezwzględnej potrzeby nowego przykładu. Rysunki sprawdzone w źródłach; nie jest to finalny odbiór wizualny PDF. Bezpośredni odbiór merytoryczny, CI i PDF nadal wymagane. Bloby zależności zapisano w rejestrze E.
