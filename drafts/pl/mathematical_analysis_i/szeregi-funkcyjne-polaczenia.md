# AM1 — połączenia nowego rozdziału z istniejącą teorią

Stan: projekt, 05.12.2026. Nie integrować przed dwoma czystymi odczytami i odbiorem merytorycznym E3/DG-01. Aktywny rozdział o funkcjach elementarnych ma blob 700edfac32eea16abe0d7fd14eedafaee480d434. Nowy projekt: ciagi-i-szeregi-funkcyjne.tex, blob 1c0ef87c31b6abfa8286c5d6dac1deefd6982bc9. Numerację podano według obecnego katalogu (36 rozdziałów).

## 1. Funkcje elementarne — dotychczasowy AM1-18

Nie zmieniamy definicji exp, sin, cos, twierdzeń o ich własnościach, etykiet ani dowodów iloczynu Cauchy'ego. Zastępujemy lokalne uzasadnienie samej zbieżności przez ogólny wynik, zachowujemy oszacowanie lipschitzowskie exp (przydatne niezależnie od ciągłości).

Po definicji ma1:def:exponential-series proponowany blok zastępujący istniejący akapit o majorantach:

~~~tex
Na mocy kryterium ilorazowego dla promienia
(twierdzenie \ref{ma1:cor:power-ratio}) szereg ma
promień zbieżności równy $+\infty$, gdyż iloraz
kolejnych współczynników wynosi $1/(n+1)\to0$.
Z twierdzenia \ref{ma1:thm:cauchy-hadamard}
otrzymujemy bezwzględną zbieżność dla każdego $z\in\C$,
zbieżność normalną na każdej domkniętej kuli o środku
$0$ oraz ciągłość funkcji $\exp$.
Dla $|z|\le R$, $R>0$, i $n+1\ge2R$ iloraz
kolejnych majorant $R^n/n!$ nie przekracza $1/2$.
W szczególności gdy $N+2\ge2R$, oszacowanie reszty
z twierdzenia \ref{ma1:thm:weierstrass-test} daje
\[
 \left|\exp z-\sum_{n=0}^N\frac{z^n}{n!}\right|
 \le\sum_{n=N+1}^\infty\frac{R^n}{n!}
 \le 2\frac{R^{N+1}}{(N+1)!}.
\]
~~~

Początek dowodu ma1:thm:exp-addition: przy zachowanym rachunku różnicy potęg zaznaczyć, że ciągłość wynika już z powyższej konstrukcji, a rachunek daje dodatkowo ograniczenie Lipschitza na każdej domkniętej kuli; nie usuwać samego rachunku.

Po definicji ma1:def:trig-series, zamiast dowodu bezwzględnej zbieżności opartego wyłącznie na monotoniczności sum częściowych modułów (zachować dotychczasowy wzór Eulera i jego dowód):

~~~tex
Dla $R>0$ i $|t|\le R$ moduły wyrazów szeregów
cosinusa i sinusa są ograniczone odpowiednio przez
$R^{2n}/(2n)!$ i $R^{2n+1}/(2n+1)!$.
Każdy z dwóch szeregów majorant jest zbieżny,
ponieważ jest podszeregiem nieujemnego zbieżnego
szeregu $\sum_{n=0}^\infty R^n/n!$.
Kryterium Weierstrassa \ref{ma1:thm:weierstrass-test}
daje zbieżność normalną na każdym $[-R,R]$,
w szczególności bezwzględną w każdym punkcie
i lokalnie jednostajną na $\R$.
Z wniosku \ref{ma1:cor:continuous-function-series}
wynika ciągłość obu funkcji.
~~~

Uwaga: w pierwszym bloku ma1:cor:power-ratio jest wnioskiem; w ostatecznej redakcji nazywać go wnioskiem, nie twierdzeniem. Zastąpienie akapitu w dowodzie exp i zbieżności szeregów trygonometrycznych wymaga odrębnego odbioru zmienionych fragmentów przed integracją. Nie powtarzać audytu niezmienionych 27 dowodów ani nowego przykładu pierwiastków zespolonych.

## 2. Późniejsze twierdzenia, bez cyklu logicznego

### Różniczkowanie (po obecnym AM1-21)

Przygotować odrębny blok: jeżeli f_n są ciągłe na [a,b] i różniczkowalne na (a,b), f_n(x_0) zbiega dla pewnego x_0 w [a,b], a f_n' zbiega jednostajnie na (a,b) do g, to f_n zbiega jednostajnie na [a,b] do różniczkowalnej wewnątrz f i f'=g. Dowód najpierw przez twierdzenie o wartości średniej dla f_n-f_m oraz jednostajne kryterium Cauchy'ego; następnie dla ustalonego x wewnętrznego i y≠x, oszacowanie ilorazu różnicowego (f-f_N)(y)-(f-f_N)(x) podzielonego przez y-x przez sup|g-f_N'|, uzyskane z oszacowania dla f_m-f_N po m→∞. Ostatnie przejście y→x i N→∞ uzasadnia istnienie pochodnej. Wersja rzeczywista; zespolone różniczkowanie należy do odpowiedniego późniejszego skryptu. Wniosek dla szeregów przez sumy częściowe. Przykład f_n(x)=x/(1+n²x²) na [-1,1]: granica jednostajna zero (|f_n|≤1/(2n)), lecz f_n'(0)=1, pokazuje konieczność kontroli pochodnych.

Dla szeregów potęgowych na przedziale |x-x_0|<R: promień szeregu pochodnych równy R przez porównanie na 0<r<s<R z ograniczonym czynnikiem n(r/s)^(n-1)/s, w przeciwnym kierunku przez |a_n|r^n=(r/n)n|a_n|r^(n-1). Następnie twierdzenie o różniczkowaniu ciągów na zwartych podprzedziałach. Zachować obecne dowody pochodnych funkcji elementarnych; nowa metoda jako późniejszy wniosek, nie podstawa ich konstrukcji.

### Całka Riemanna (obecne AM1-29 i AM1-32)

Obecny dowód ma1:thm:riemann-uniform-limit w AM1-32 jest poprawnie usytuowany przed twierdzeniami o parametrach, ale ogólny wynik przyda się od razu po własnościach całki w AM1-29. Przenieść istniejący blok z zachowaniem etykiety, bez drugiego dowodu. W AM1-32 pozostawić wniosek ma1:cor:parameter-uniform-limit, przykład wędrującego piku i odwołanie do wcześniejszego twierdzenia. Przed przeniesieniem wyszukać wszystkie referencje identyfikatorowe Atlasu i ustalić przekierowania (numery rozdziałów się zmienią).

Po tym twierdzeniu dodać następujący wniosek:

~~~tex
\begin{wniosek}[Całkowanie szeregu wyraz po wyrazie]
\label{ma1:cor:riemann-series}
Niech $a<b$, a $u_n:[a,b]\to\R$ będą całkowalne
w sensie Riemanna. Jeżeli szereg $\sum_{n=1}^\infty u_n$
jest jednostajnie zbieżny na $[a,b]$ do $S$, to
$S$ jest całkowalna i
\[
 \int_a^b S(x)\,\dd x
 =\sum_{n=1}^\infty\int_a^b u_n(x)\,\dd x.
\]
Ponadto dla $S_N=\sum_{n=1}^N u_n$ mamy
\[
 \left|\int_a^b S(x)\,\dd x-
 \sum_{n=1}^N\int_a^b u_n(x)\,\dd x\right|
 \le (b-a)\sup_{x\in[a,b]}|S(x)-S_N(x)|.
\]
\end{wniosek}
\begin{proof}
Z liniowości całki Riemanna $S_N$ jest całkowalna,
a jej całka jest sumą całek wyrazów od $1$ do $N$.
Z jednostajnej zbieżności $S_N$ do $S$ i twierdzenia
\ref{ma1:thm:riemann-uniform-limit} wynika całkowalność
$S$ oraz zbieżność ciągu całek $S_N$ do całki $S$.
Zatem szereg całek jest zbieżny i ma wskazaną sumę.
Liniowość i oszacowanie modułu całki
(twierdzenie \ref{ma1:thm:riemann-order})
dają nierówność.
\end{proof}
~~~

Przykład do pełnego opracowania: dla 0≤r<1 szereg geometryczny na [0,r] jest normalnie zbieżny, a całkowanie daje -log(1-r)=sum od n=1 r^n/n, korzystając z wcześniej dowiedzionej pochodnej log. W r=0 obie strony 0. Na brzegu r=1 nie można zastosować twierdzenia; nie przenosić automatycznie wniosku na całki niewłaściwe. W rozdziale AM1-29 jest już dowód szeregu Leibniza dla pi bez całkowania nieskończonego szeregu; nie zastępować go niedozwolonym całkowaniem szeregu geometrycznego na [0,1] bez kontroli jednostajnej.

### Lebesgue (obecne AM1-35)

Ma już twierdzenia ma1:thm:lebesgue-series-positive i ma1:thm:lebesgue-series-absolute. Dodać co najwyżej odsyłacz porównawczy do nowego wniosku Riemanna; nie powielać tych dowodów.

## 3. Aproksymacja

AM2-12 posiada już twierdzenie Weierstrassa z dowodem Bernsteina oraz twierdzenie Stone'a--Weierstrassa w wersjach rzeczywistej i zespolonej. Osobna planowana migracja jednowymiarowego wyniku Bernsteina do AM1 po ciągach funkcyjnych (z aktualizacją identyfikatorów i odsyłaczy w AM2, bez usuwania potrzebnych lematów dla wersji wielowymiarowej). Nie rozpoczynać jej przed odbiorem obecnego rozdziału. Nie dodawać drugi raz Stone'a--Weierstrassa.

## 4. Integracja

- Najpierw pełny audyt naprawczy, stabilizacja 2/2 oraz odrębny odbiór E3/DG-01 projektu i gotowych fragmentów funkcji elementarnych.
- Dopiero potem wstawić nowy rozdział przed dotychczasowym AM1-18 i przygotować atomową mapę ścieżek/ID, zgodną z katalogiem i generatorem. Nie przesuwać numeracji jednostronnie: wszystkie zależne od identyfikatorów wpisy Atlasu, linki, testy, pliki główne, katalogi, rejestry i manifesty wymagają sprawdzenia. Zachować etykiety LaTeX.
- Wykonać techniczny odbiór finalnych źródeł; stare statusy uznawać tylko w zakresie niezmienionych dowodów i zgodnych zależności.
- Globalny audyt spójności dopiero po całej uzgodnionej rozbudowie i formalnych E3/DG-01 wszystkich rozdziałów.
