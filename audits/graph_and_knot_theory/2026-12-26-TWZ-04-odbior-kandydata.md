# TWZ-04 — grupa węzła i rachunek Foxa

Nieaktywny kandydat, blob
`b16106fc6da47d9af2979b41a2b202ce11663c00`.
Z GW-18 (5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412)
przeniesiono 754–889, 1608–1797, 977–1117,
3 historyczne etykiety, 7 nowych, 8 bloków dowodowych
i 5 przykładów. Fragment 890–975 (def:kt-peripheral,
thm:kt-peripheral-homology) zachowany w historycznym
źródle i przydzielony TWZ-13 zgodnie z mapą planu,
nie utracony ani dublowany.
Dodano niezależną definicję modułu Alexandera,
dowód niezmienniczości ideału wyznacznikowego,
niezerowości oraz dokładną liczbę kolorowań.

M1: dla prezentacji Wirtingera wyraźnie wskazano
użycie klasycznego geometrycznego lematu o
sferycznej identyczności między relatorami,
a następnie z tej identyczności wywnioskowano
redundancję dowolnej jednej relacji przez
domknięcie normalne innych. Lokalny van Kampen
i sprzężenie meridianów zgodne z konwencją
skrzyżowań. Eliminacja c i przemnożenie przez ba
dają aba=bab; x=aba,y=ab i podstawienia odwrotne
a=y^{-1}x,b=x^{-1}y² sprawdzone w obie strony;
x²=y³ centralny, iloraz C2*C3 nieprzemienny.
Abelianizacja według TWZ-03 H1, dodatnie
meridiany mają obraz 1.
Pochodna Foxa: redukcja x x^{-1} anuluje wkłady,
Leibniz dla słów oraz augmentacja na pierścieniu,
fundamentalna identyczność przez indukcję względem
długości słowa. Macierz Foxa–Alexandera ma
wiersze dla relatorów i kolumny dla generatorów.
Brzeg podniesionej komórki czyta prefiksy:
x_j z wagą t^h, odwrotność z -t^{h-1}.
Kernel brzegu 1 to wektory o zerowej sumie,
brakującą współrzędną odzyskuje się liniowo,
więc transpozycja minora prezentuje H1.
Identyfikacja abelianizacji ker phi wraz ze
sprzężeniem daje izomorfizm jako moduł Laurenta,
nie fałszywe utożsamienie kompleksów w homotopii.

M2: ideał pełnych minorów nie zmienia się przy
dodaniu liniowej kombinacji wierszy i przy
dopisaniu generatora z relacją definiującą
(macierz blokowa, rozwinięcie ostatniej kolumny).
Dwie prezentacje przechodzą przez wspólny zbiór
generatorów i relatorów; jądra odwzorowania
na moduł są identyczne, więc relacje wzajemnie
wyrażają się przez kombinacje liniowe.
Stąd niezmienniczość I0. Przy t=1 pochodne
dają wykładniki i macierz incydencji cyklicznej
kolejności łuków; usunięcie jednego relatora
prowadzi do drzewa. Kolejne rozwinięcia
według kolumn liści różnych od skreślonej
kolumny dają ±1; przypadek n=1 minor pusty.
Zatem ideał główny oraz niezerowy dla węzłów,
wielomian ma wartość ±1 w 1 i nieparzystą,
niezerową w -1. Symetrię i zgodność z macierzą
Seiferta jawnie odroczono do TWZ06, nie
założono ich w definicji ani dowodzie.
Obie pochodne trójlistnika obliczono niezależnie.
Przy -1 dla obu znaków sprzężenia współczynniki
są 2,-1,-1. RII inwolucja R_b; RIII identyczność
R_c R_b=R_{R_c(b)} R_c, bez dzielenia przez dwa.
Reprezentacja do grupy półprostej z Z/n
uzasadnia redundancję równania również
dla modułów złożonych i dla n=2.
Odjęcie stałego koloru daje rozkład na jedną
kopię Z/n i jądro minora; postać Smitha
nad Z ma dodatnie czynniki (det niezerowy),
redukcja macierzy unimodularnych modulo n
pozostaje odwracalna. Każdy warunek d_i x=0
ma gcd(n,d_i) rozwiązań. W trójlistniku 9
3-kolorowań. W ósemce domknięcie standardowego
warkocza (sigma1 sigma2^{-1})² narzuca
(4a-2b-c,2c-a,4c-4a+b)=(a,b,c).
Po odjęciu a mamy c=-2b i 5b=0.
Liczba n*gcd(n,5) i wybór n wspólnej
wielokrotności wyznacznika i 5 dają det=5.

DG-01 dwa przejścia: dziedziny i kodziedziny,
warunki wolnych grup i modułów, orientacja
meridianów, typy macierzy i niezdegenerowany
minor, odróżnienie grupowego Leibniza i prawa
augmentacji, podstawienie t=1,-1, hipotezy
postaci Smitha. R3/S3/E3: zachowanie etykiet,
kwalifikowane odsyłacze do istniejących
GW-18::def:kt-peripheral i sec:kt-alexander
(odpowiednio TWZ13 i TWZ06), brak nieokreślonych
lokalnych odsyłaczy i całek.
Usunięto błędny znak kontrolny w roboczej
wersji przed finalną kompilacją.

test_twz04_fox.py: 1500 dokładnych słów Foxa
z redukcją i identycznością, 203 minory
incydencji, 29240 trójek RII/RIII,
48 zliczeń kolorowań PASS. Kompilacja
skumulowana 26 stron, SHA256
c80692db35802c5e6dbaf0f9fd0372c03e9d72caa354e081521e4575d9b53968,
brak ostrzeżeń i overfull. Obejrzano wszystkie
7 nowych stron; nie wysłano częściowego PDF.
