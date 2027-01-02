# DGR-02 — dyskretna krzywizna Gaussa i Gauss–Bonnet

Nieaktywny kandydat, blob
`feb1186542c0081c97a4b73c88766b923aa1e77b`.
Podstawa: GW54 blob
`e0659b154532056d50b4f0d6991ace9f20b8f287`,
cała pierwsza sekcja z zachowanymi 4 etykietami,
defektami wnętrza i brzegu, polem barycentrycznym,
Gauss–Bonnetem i konkretnymi modelami. Nowy wstęp,
dowiązanie do DGR01 ogólnej konstrukcji metryki
i kwalifikacja zewnętrznych referencji. Dalsze
sekcje GW54 należą odpowiednio do DGR03/04.
10 etykiet (4 historyczne, 6 nowych), 4 dowody,
3 przykłady, 1 odziedziczony TikZ.

M1 ponowny audyt rachunku Gaussa–Bonneta.
Sprawdzone warunki ogniw wewnętrznych i brzegowych,
incydencje krawędzi i boków 3f=2m-m_boundary,
m_boundary=n_boundary, także dla pustego brzegu.
Suma kątów trójkąta pi i charakterystyka Eulera
dają 2pi chi bez orientowalności czy osadzenia.
Pole barycentryczne dodatnie z niezdegenerowania,
skalowanie długości s daje A_v razy s² i K_v razy
s^{-2}, nie zmienia defektu. Płaski stożek, powierzchnia
z brzegiem oraz wspólne modele DGR01 zweryfikowane.
Miary Diraca skończonego zbioru dają skończone miary
ze znakiem; oddzielono krzywiznę wnętrza i brzegową.
Dowód niezależności od zgodnego podziału: łamane
stare dzielą się na skończenie wiele odcinków
nowych bez zmiany długości, a każda nowa jest
dopuszczalna w starej metryce. Dawne kąty to
sumy nowych kątów; nowe wierzchołki wnętrza
mają kąt 2pi, nowe wierzchołki brzegu pi.
Niezerowe współczynniki miar pozostają identyczne.
Gęstość barycentryczna nie jest niezmiennikiem:
podział czworościanu przez środki boków zachowuje
liczbę incydentnych ścian przy starych wierzchołkach,
ale ich pola dzieli przez cztery.

M2: kontrola holonomii na nakłutym stożku.
Lokalna orientacja nie wymaga orientowalności
powierzchni; promień >0, R poniżej promienia
modelu. Rozwinięcie na pokryciu z kątem rzeczywistym
jest lokalną izometrią, nie postulujemy, że jest
globalnie iniektywne. Stałe współrzędne równolegle
transportowanego wektora względem ramy euklidesowej;
rama biegunowa po w okrążeniach obrócona o w theta.
Współrzędne stałego wektora względem tej nowej ramy
zmieniają się o -w theta, czyli w(2pi-theta)
modulo 2pi. Rozróżniona rzeczywista miara krzywizny
i klasowy kąt holonomii. Kąt 4pi, defekt -2pi
i holonomia identycznościowa zgodne. Model siedmiu
trójkątów: jeden defekt -pi/3 i siedem +pi/3
na brzegu, suma 2pi dla dysku.

DG-01 dwa przejścia: czystość, warunek ogniwa
dla brzegu i wnętrza, skończoność, niepustość
długości, przestrzeń borelowska i miary ze znakiem,
ciągła funkcja testowa na zwartym M,
zgodny geometryczny (nie dowolny kombinatoryczny)
podział; dziedzina nakłutego stożka, lokalny wybór
orientacji, kawałkami gładka droga, całkowity
indeks okrążenia, transport i rozwinięcie.
Lokalne cele wszystkie istnieją, zewnętrzne
GW13/GW51 zweryfikowane względem bazowych właścicieli.
E3/R3/S3: pełne nazwy, niezdegenerowanie, identyczność,
rozróżnienie defektu, gęstości i miary.
Obie całki mają jawny obszar M, zmienną x
oraz dmu_K(x) lub deta_K(x).

Test test_dgr02_curvature.py: 88 dokładnych modeli
kompleksów i ich środkowych podziałów, 3360
porównań kątów holonomii modulo 2pi PASS.
Skład kumulatywny 12 stron, SHA256
`11d7074110b3cdd43841947b0d744aedd249d3e8a328f1c07bd08b436a152132`.
Oględziny 8–12, brak underfull/overfull i ostrzeżeń
referencji; mapy fontów środowiskowe jak w TGRF.
Bez częściowego PDF.
