# TWZ-14 — geometria hiperboliczna uzupełnień

Nieaktywny kandydat, blob `710b1226812d6a20bcbcfa811ee8a1dabee33c4e`.
Przeniesiono GW-20 (blob 9bb76572d3910d96b5d0c8c8adb07488091e3cc0),
linie 328–830 i 1802–1840, oraz pełny GW-64 (blob
d29df93b2ebd10224a5fa62019c3f79c9b70f016).
39 historycznych etykiet, 1 nowa, 19 dowodów, 5 przykładów, 3 TikZ.
HTML gw_20_figure_eight.html przy sec:kt-hyperbolic zachowany do
aktywacji (blob ecddc191c3d002ff394e6501ec88addc4a52c0de).
Dodano ścisłą wklęsłość objętości na otwartym sympleksie kątów.

M1: trójpodział Thurstona i sztywność Mostowa–Prasada
jawnie jako twierdzenia klasyczne, rozróżnienie zwartego
zewnętrza i zupełnego wnętrza. Metryka końca z h=h0 e^t,
element pola e^{-2t}, całka objętości od zera do nieskończoności.
Ucinanie idealnych naroży zgodnymi współrzędnymi barycentrycznymi,
ogniwa krawędzi i brak odwrócenia ich końców, torusowy brzeg;
Euler c-E+N=c z podwojenia zwartej rozmaitości.
Tabela dwóch czworościanów ósemki, wspólne klasy krawędzi,
jedno ogniwo z 8 trójkątów; identyfikacja konkretnego uzupełnienia
pozostaje klasycznym wynikiem z notatek Thurstona.
Homologia peryferyjna: baza gdy det=±1, odróżnienie właściwych
meridianu i długości od dowolnej bazy komórkowej.
Długość |pu+qv|/h0 i pole |u|² Im(tau)/h0², skalowanie
oraz transformacja tau'=(c+d tau)/(a+b tau), Im tau'>0.
Ograniczona długość daje skończoność kratowych nachyleń.
Dwustosunek, parametry z,1/(1-z),(z-1)/z, iloczyn -1,
rozpoznanie kątów z trójkąta horosferycznego i przeciwległych
krawędzi. Wzór objętości: Tonelli przed skończonością,
1/2 całki nad rzutem trójkąta, redukcja skali i całka polar
ze współczynnikiem r; symetria log sin, identyczność
duplikacyjna Łobaczewskiego, osobne przypadki ostro-,
prosto- i rozwartokątne. Maksimum regularne z dodatnią
objętością i zerowym brzegiem.

M2: nowy ujemny hesjan w zmiennych alpha,beta:
pierwszy minor cot alpha+cot gamma=sin beta/(sin alpha sin gamma)>0;
wyznacznik cot alpha cot beta+cot gamma(cot alpha+cot beta)=1
z cosinusa sumy, zatem ściśle dodatnio określony.
Równania krawędziowe: produkt jeden kontroluje dylatację i
obrót, suma argumentów 2pi zapobiega nadmiernemu nawinięciu.
Lokalna geometria po sklejeniu sektorów ma otoczenie kuli.
N równania algebraiczne zależne przez iloczyn, bez twierdzenia
o niezależności pozostałych. Na ogniwie holonomia liniowa
jako homomorfizm, zgodne skale trójkątów z trywialnej holonomii,
zwarty płaski torus i translacyjne nakrycie dają zupełny
koniec. Kierunek konieczny używa klasycznego twierdzenia
o końcach parabolicznych, objętości skończone z całek.
Ósemka: dwie klasy po 6 wystąpień, oba parametry zeta,
produkt zeta^6=1, kąty 6pi/3, torus z równobocznych
trójkątów i zupełność. Objętość 6 Lambda(pi/3).
Dane peryferyjne identyfikowane w przyjętej klasycznej
triangulacji: X=-4,Y=zeta, mu=Y,lambda=X+2Y,
tau=2i sqrt3; nie wnioskujemy o nachyleniach wyłącznie
z kształtu płaskiego torusa. Holonomia z odczytu
boków Thurstona, H(mu)=y(1-x), H(lambda)=x²(1-x)²,
zupełne dodatnie rozwiązanie jedyne w tej triangulacji.
Funkcja uwikłana, y'=-1, u'=-1, v'=-2i sqrt3;
v(u)=tau u+O(u²). Rouché na okręgu R/|p+q tau|,
R>2pi, jednostajny błąd O(|p+q tau|^{-2}),
wyjaśnienie sensu dokładnego logarytmicznego równania.
Twierdzenie o geometrycznym wypełnieniach pozostaje
jawnym wynikiem zewnętrznym. Granica objętości od dołu,
nie założono monotoniczności.

DG-01 dwa przejścia: orientacje, dziedziny dwustosunku,
gałęzie i dodatnie argumenty, miary i wszystkie granice
całek w źródle, jawne zmienne, warunki Tonellego,
typy macierzy brzegowych, baza i norma na końcu,
założenia funkcji uwikłanej i Rouchégo.
E3/R3/S3: wszystkie 39 etykiet zachowane, kwalifikowane
GW-13::ch:tg-triangulacje i GW-16::ch:tg-most-geometria
odpowiadają rzeczywistym historycznym właścicielom;
brak nieokreślonych lokalnych odsyłaczy; ujednolicono
zupełność i ogniwa. Historyczny audyt GW-64 z 25 XII
zachowany jako evidence, nie zastępuje niniejszego sprawdzenia.
Test test_twz14_hyperbolic.py PASS: 500 losowych
kształtów i hesjanów, 5 niezależnych całek polar,
objętość regularna, niezmienniczość długości
dla pierwotnych nachyleń, tabela sklejeń i pochodna
holonomii. Skumulowana kompilacja 117 stron bez ostrzeżeń
i overfull; SHA256 aed6150d7d69df68b394d87dc2761b27e6eea9bf0de1f67710adcf1ca6c1edaf.
Wszystkie nowe strony 103–117 obejrzane, trzy rysunki
zachowane; 102 przelew poprzedniego rozdziału przy
wydłużonym spisie treści. Brak częściowego PDF dla użytkownika.
