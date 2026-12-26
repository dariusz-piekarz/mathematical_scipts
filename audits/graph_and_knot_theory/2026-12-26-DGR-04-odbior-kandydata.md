# DGR-04 — laplasjan kotangensowy, energia i krzywizna średnia

Nieaktywny kandydat, blob
`1470f280e81b58b5469f9c6ef2e2c6e56330ef0b`.
Podstawy: pozostałe trzy sekcje GW54
(blob `e0659b154532056d50b4f0d6991ace9f20b8f287`)
i fragment GW16 GW-16-DGR-05-laplasjan-metryczny.tex.
Właściciel według zatwierdzonego planu to DGR04
(laplasjan kotangensowy); oznaczenie DGR05 w roboczej
nazwie fragmentu nie wyznacza numeru docelowego.
10 etykiet GW54 i 3 GW16 oraz 7 nowych,
łącznie 20 etykiet, 11 dowodów, 4 przykłady, 1 nowy TikZ.
Dodano pojęcia C^0, C^1, d_0 i sprzężenia, rozdzielono
operator i jego macierz; nowa sekcja dokładnej
i diagonalnej macierzy masy oraz jawny kontrprzykład
zasady maksimum mimo dodatniości energii.
Trzy odziedziczone działy GW54 zachowano w całości.

M1 ponowna kontrola dowodów historycznych: długości
i kąty gradientów barycentrycznych, pozadiagonalny
współczynnik -cot(gamma)/2 oraz zerowe sumy wierszy.
Suma lokalnych energii daje globalną symetryczną
macierz L=D_0^T W D_0 niezależnie od orientacji.
Dodatniość energii przez całkę kwadratu gradientu,
nie przez znak wag; jądro to stałe przez spójność.
Ważona normalizacja M^{-1}L jest samoadiungowana
w iloczynie z M. Jeżeli W dodatnio określona,
operator jest Hodge'a w stopniu zero, dla wag
niedodatnich nie wolno utożsamiać W z macierzą Grama.
Na im d_0 forma W jest dodatnio określona przez
energię, jej ortogonalne przedłużenie do C^1 daje
ten sam d_0^*d_0, ale nie jest kanoniczne i nie
wyznacza geometrii wyższych stopni.
Problem Dirichleta: niepusty brzeg, forma na
funkcjach znikających na brzegu dodatnio określona,
w tym jawny przypadek braku wierzchołków wewnętrznych.
Zasada maksimum przy wagach nieujemnych na
krawędziach incydentnych do wnętrza; argument z
funkcją wskaźnikową zbioru ekstremum działa
także przy wagach zerowych. Dokładność funkcji
afinicznych przez teleskopowanie zorientowanych
ramion, a wariacja pola przez różniczkowanie
wyznacznika Grama, daje LX i H=(Delta_h X)/2;
globalne zanurzenie nie jest wymagane do
różniczkowania sumy pól, lecz niezdegenerowanie
wszystkich trójkątów jest niezbędne.

M2: ponowne obliczenie masy na T:
jakobian 2A, całki s² i st dają A/6 i A/12.
Permutacje wierzchołków zachowują miarę, suma wiersza
A/3. Widmo lokalnej macierzy A(I+J)/12 to A/3
na stałych i A/12 na dopełnieniu, stąd
M_c<=M_l<=4M_c. Po sumowaniu form na ograniczeniach
wektora do sympleksów zachowana nierówność.
Czystość daje dodatnią określoność obu mas.
Uogólnione zagadnienie z B>0 redukuje się do
symetrycznego B^{-1/2}LB^{-1/2}; dowód zasady
min-max przez przecięcie j-wymiarowej podprzestrzeni
z rozpiętością ostatnich N-j+1 wektorów własnych.
Porównanie mianowników ilorazu Rayleigha i L>=0
daje lambda_l<=lambda_c<=4lambda_l, nie wniosek
o zbieżności przy zagęszczaniu.
Kontrprzykład pięciokąta z o=(0,0):
wagi -1/3,3/2,1,1,3/2; suma 14/3,
b(p0)=1, reszta 0; f(o)=-1/14<0.
Naruszenie zasady maksimum mimo jednoznacznego
wariacyjnego rozwiązania i nieujemnej energii.

DG-01 dwa przejścia: spójna czysta metryczna
triangulacja i warunki ogniw, V,E,F,A_v, funkcje
i ich jednoznaczne przedłużenia; odróżniona
macierz operatora od samego operatora,
C^p i orientacje, rzeczywistą transpozycję od
odwzorowania sprzężonego, iloczyn na im d_0,
dodatnie masy, przestrzenie dopuszczalnych
funkcji Dirichleta, typy zaburzeń położeń i znak H.
E3/R3/S3: pełne nazwy, identyczność, nie
utożsamiamy operatora Hodge'a z macierzą wag
niedodatnio określoną. 12 całek (w tym 4 w
dwóch iterowanych całkach Riemanna); wszystkie
mają wskazane sigma i x,dλ_{2,sigma}(x) lub
zakresy s od 0 do 1 i t od 0 do 1-s,
różniczki odpowiednio ds,dt. Zewnętrzni
właściciele GW08/GW16/GW55 i wszystkie lokalne
cele potwierdzone, brak duplikatów etykiet.
Test test_dgr04_cotan_mass.py: 600 dokładnych
modeli sztywności/masy, 1036 niezależnych
porównań widm uogólnionych, jawna kontrola
pięciokątnego kontrprzykładu — PASS.

Skład kumulatywny 30 stron, SHA256
`06c6932fcb91924d05e0a0464b274688ad752e1d44e5621581cfd50f71a93fb1`.
Oględziny 22–30, brak underfull/overfull
i ostrzeżeń referencji; mapy fontów środowiskowe.
Bez częściowego PDF.
