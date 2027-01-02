# DGR-12 — aproksymacja geometryczna i granice rekonstrukcji

Nieaktywny kandydat, blob
`23ccdc57fa08212897652d36752786bfcf719006`.
Podstawa dokładny fragment
GW-16-DGR-12-granice-rekonstrukcji.tex,
wszystkie 4 dawne etykiety, skalowanie,
dwa przykłady metryki czworościanu i zawiasu
oraz oryginalny TikZ. 17 etykiet
(4 historyczne, 13 nowych), 7 dowodów,
3 przykłady, 1 TikZ.
Dodano kontrolę kształtu, lokalne błędy
interpolacji, zgodność przestrzeni elementów
skończonych, jej asymptotyczną gęstość,
zbieżność wartości własnych laplasjanu
Dirichleta z dwiema macierzami masy.

M1 ponowna kontrola historyczna: skalowanie
kątów niezależne od s, pola s², wagi
kotangensowe niezmienione, widmo s^{-2}.
Dwie metryki czworościanu dają poprawne
defekty 7pi/6,7pi/6,5pi/6,5pi/6 i sumę 4pi;
wierzchołki realizacji są afinicznie
niezależne i mają zadane długości.
Zawias zachowuje długości i sklejenie
przy różnych kątach dwuściennych,
bez wniosku o dowolnych zamkniętych powierzchniach.
Taylor przy ustalonym x: wszystkie
reszty <=M h²/2, barycentryczne
wagi sumują się do jeden i odtwarzają
x, co daje błąd wartości.
Aby uzyskać gradient, rozpatrujemy
interpolant i funkcję afiniczną z taylorem
przy ustalonym x jako funkcje y;
współczynniki reszt stałe względem y.
Różniczkujemy po y, dopiero potem
podstawiamy y=x. Norma gradientu lambda
jest odwrotnością wysokości, więc
błąd <=3Mh/(2rho).
Kontrprzykład chudego trójkąta:
interpolant x² = h x−y/(4h), przy
średnicy h i wysokości h³ gradient
rośnie mimo zbieżności wartości;
nie wnioskujemy stąd o każdej normie całkowej.

M2: zgodność FEM. Zerowe przedłużenie
ciągłej odcinkowo afinicznej funkcji
jest globalnie Lipschitzowskie przez
skończenie wiele fragmentów odcinka
w trójkątach i na zewnątrz; gradient
na wnętrzach jest klasyczny prawie wszędzie.
Mollifikacje zbiegają w H1 i jednostajnie;
ciągłość śladu i zerowe wartości brzegowe
dają zerowy ślad, a zweryfikowane
twierdzenie PDE10 implikuje H0^1.
Interpolacja funkcji testowych o zwartym
nośniku i jednostajny parametr rho
dają oszacowania L2 i gradientu
po zsumowaniu i mierze obszaru;
gęstość C_c^infty daje aproksymację
ogólnego u w H0^1.
Zbieżność widm: rzeczywisty model
operatora Dirichleta A=I, V=0 i
zasada min-max z PDE18. Formy a i m
na podprzestrzeni FEM to rzeczywiście
sztywność kotangensowa i dokładna masa.
Dolna granica przez inkluzję przestrzeni.
Przybliżamy pierwszych k funkcji własnych
w H1, macierze A_j, B_j zbieżne
do diag(lambda_l), I; oszacowania
jednostajne na sferze współczynników
gwarantują niezależność liniową i
górny limit, bez założenia gładkości
funkcji własnych aż do brzegu wielokąta.
Skupienie masy: różnica lokalna A/12(3I−J)
i suma po trzech parach dają
|m_l−m_c|<=h²/4 ||∇u||_2||∇v||_2
oraz nieujemność dla u=v.
Mianowniki dodatnie, porównanie
Rayleigha przez rosnącą funkcję
r/(1+h²r/4) i zasada min-max dają
zbieżność widma skupionej masy do tego
samego widma. Są to wyniki dla
jednego płaskiego obszaru z warunkiem
Dirichleta; nie przenosimy automatycznie
na zmienne powierzchnie lub niekontrolowane
siatki, ani na punktową zbieżność krzywizn.

DG-01 dwa przejścia: zamknięte trójkąty
niezdegenerowane, s>0, h>0, wysokości
i rho>0, wspólne rho_0 i h_j→0;
ograniczony spójny obszar wielokątny
Lipschitzowski, triangulacje dokładnie
tego samego obszaru, zero na brzegu,
kontrola klasy C² i supremum hesjanu,
H0^1 i słaby gradient, k ustalone i
dostatecznie duża przestrzeń dyskretna,
dodatnie macierze masy i zgodność
z formą PDE18. Zewnętrzne PDE10/PDE18
cele i hipotezy sprawdzono w rzeczywistych
aktywnych źródłach. E3/R3/S3: pełne
nazwy, niezdegenerowanie, identyczność,
rozróżniona geometria wewnętrzna i osadzenie,
rozróżnione normalizacje, jawne granice
zbieżności. Obie całki mają obszar Omega,
zmienną x i miarę λ_2(x).
Brak kolizji etykiet i nierozwiązanych lokalnych.
Test test_dgr12_fem_convergence.py:
600 modeli lokalnego oszacowania,
57 dokładnych chudych trójkątów,
5 siatek kwadratu i 20 porównań widm.
Ostatnia siatka: lambda1 dokładnej masy
19,823830, skupionej 19,711039, ciągła
19,739209 (kontrola numeryczna, nie dowód).
Wszystkie oszacowania PASS.

Skład kumulatywny 110 stron, SHA256
`4054dd0e53ac9ca334dd627518eb769d7b67278088425cfeb314b8eeb5798a9c`.
Oględziny 105–110, 4 odziedziczone
underfull, brak overfull i ostrzeżeń
referencji. Bez częściowego PDF.

Globalna delta R3: korekta terminologii bez zmian matematycznych.
Blob przed korektą: 26ab9b8834adb2c71db088de2a0d00cd9ecc2497; obecny blob podano wyżej.
