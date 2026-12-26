# DGR-09 — dyskretna teoria Morse'a i filtrowana eliminacja

Nieaktywny kandydat, blob
`b8b89824a326d662876f1f5ff943f8175c9f7cf9`.
Podstawa cały GW15 (blob
`5ffe5656dc21b4548525decf8d467a3c28d9890d`),
z zachowaniem 16 historycznych etykiet,
wszystkich dowodów, przykładów i rysunków.
Ukwalifikowano odsyłacze do innych właścicieli.
Dodano filtrowaną eliminację, względną
homologię i kontrprzykład nierównych poziomów.
20 etykiet (16 dawne, 4 nowe), 11 dowodów,
6 przykładów, 3 TikZ.

M1 ponowna kontrola historyczna: częściowe
parowanie w diagramie Hassego z odwróconymi
sparowanymi incydencjami, równoważność
acykliczności i funkcji dyskretnej Morse'a.
Graf i drzewo rozpinające: warunek krytycznych
wierzchołków i gradient bez cykli. Elementarny
kolaps poprzez wolną ścianę; nie utożsamiamy
każdej pary z kolapsem. Topologiczne twierdzenie
Formana przyjęte jako wynik zewnętrzny z podanym
źródłem; algebraiczna część ma dowód przez
eliminację pary o niezerowym współczynniku.
Po zmianach baz a'=lambda^{-1} ∂b oraz
x'=x−mu_x lambda^{-1}b sprawdzono brak
składowej a' w pozostałych brzegach
i brak b w brzegu wyższego stopnia z ∂²=0.
Rozkład na kontrakcyjny kompleks pary
i dopełnienie, jawna homotopia oraz
składanie. Acykliczny graf zależności
par daje uporządkowanie trójkątne i
niezerowe współczynniki ±1 po kolejnych
eliminacjach, a kasowanie w sąsiednich
stopniach nie zmienia współczynników
pozostałych par. Nad Z odwracalne jednostki,
nad dowolnym ciałem. Silne i słabe
nierówności Morse'a przez rangi brzegów,
konstrukcja drzewa–drzewa dualnego,
przykłady sfery, torusa i pierścienia,
rozróżnienie ciągłej i dyskretnej teorii.

M2: nowa filtrowana eliminacja.
Warunek b(a)=b(b')=t0: wszystkie współczynniki
brzegu b' mają poziom <=t0. Zmiana
a na a'=lambda^{-1}∂b' i jej odwrotność
zachowują każdą przestrzeń filtracji.
Dla x z niezerowym współczynnikiem a
w brzegu poziom x >=t0, zatem zmiana
x'=x−mu_x lambda^{-1}b' i odwrotna
zmiana także zachowują filtrację.
Niezerowe pivoty z historycznego dowodu
przez porządek topologiczny, etykiety
pozostałych generatorów zachowują poziomy.
Kontrakcja h(a')=lambda^{-1}b' zachowuje
filtrację dzięki równości poziomów.
Rzuty, inkluzje i złożone homotopie
zachowują filtrację; przy ograniczeniu do
dowolnego poziomu dają równoważność
łańcuchową, a wspólne mapy komutują
z mapami inkluzji. Przejście do ilorazu
dwóch poziomów daje względną homologię.
Kontrprzykład krawędzi o wartości 1
i obu wierzchołkach 0: nierównopoziomowa
para usuwa przedwcześnie jedną klasę
H0. Nie mieszamy homotopii całego K
z zachowaniem homologii trwałej.

DG-01 dwa przejścia: skończony kompleks
simplicjalny lub regularny CW w odpowiednim
twierdzeniu, niepusta ściana kowymiaru 1,
częściowe parowanie, acykliczność,
warunek odwracalnego współczynnika, stopnie
i przestrzenie bazowe, ciało F lub Z tylko
gdy jednostki, dowód trójkątności i homotopii.
Filtracja monotoniczna względem ścian,
możliwość pustego K_t, baza degenerowana
tylko przez dozwolone odwracalne zmiany,
równość poziomów pary, diagram dla s<=t,
ilorazy względne. E3/R3/S3: pełne nazwy,
identyczność, indukowane odwzorowania
w poprawnym znaczeniu, odróżnienie
parowania od rzeczywistego kolapsu.
Brak całek, brak kolizji etykiet i
nierozwiązanych lokalnych odsyłaczy;
zewnętrzni właściciele GW07,11,13,56
potwierdzeni według inwentaryzacji.

Test test_dgr09_filtered_morse.py: 140
filtrowanych kompleksów, 840 eliminacji
tego samego poziomu, 5925 dokładnych
porównań rang map trwałości nad F2,
oraz kontrprzykład pary nierównopoziomowej PASS.
Historyczny test GW15: 241 pierścieni
i losowych kompleksów, 2779 znakowanych
współczynników eliminacji oraz 4804
malejących kroków ścieżek gradientowych PASS.
Skład kumulatywny 87 stron, SHA256
`257b06e8ca3c0b4877e268efeceebc46f774ed8e5fcb3188671c3aa6019ac469`.
Wizualnie sprawdzono 74–87, 3 odziedziczone
underfull, brak overfull i ostrzeżeń referencji.
Bez częściowego PDF.
