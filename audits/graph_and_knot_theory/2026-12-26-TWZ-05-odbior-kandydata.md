# TWZ-05 — powierzchnie Seiferta, rodzaj i macierze

Nieaktywny kandydat, blob
`c7a3a378ffb9ebefd92b368d8c213d02d0a8cd6f`.
Z GW-18 (5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412)
przeniesiono 1118–1279 i 1283–1337.
Zachowano 2 stare etykiety, 8 nowych, 6 dowodów,
2 przykłady, 2 stare TikZ. Sekcja sec:kt-alexander
(1280–1281 plus 1339–1607) zostaje do TWZ06,
przy czym macierz i postać przecięcia już tutaj.
Dodano algorytm dla splotu, dowód nierówności
rodzaju czterowymiarowego, reguły zmiany
bazy, orientacji, odbicia dla macierzy Seiferta.

M1: orientowane wygładzenie przy każdym
skrzyżowaniu jest określone jednoznacznie.
Zagnieżdżone okręgi mają dyski na poziomach
ustawionych malejąco dla okręgów zewnętrznych,
co daje rozłączne dyski i pionowe kołnierze,
również wobec okręgów nieporównywalnych.
Pasma w rozłącznych otoczeniach skrzyżowań
nad płaszczyzną, odpowiedni znak półskrętu
i przeciwne orientacje wspólnych odcinków
odtwarzają diagram i orientację brzegu.
TWZ02 i TWZ01 uzasadniają przeniesienie
brzegu na dokładnie K. Graf dysków i pasm
spójny dla spójnego diagramu; każde pasmo
uchwytem indeksu jeden i zmniejsza chi o 1,
dlatego chi=s-c; jeden brzeg daje g=(1-s+c)/2,
r brzegów daje g=(2-r-s+c)/2.
Trójlistnik i ósemka oba g<=1, nie są
trywialne z wyznaczników TWZ04 i kryterium
dysku TWZ01, zatem g=1. Splot Hopfa
spójny z dwoma dyskami i dwoma pasmami,
chi=0 i r=2 daje pierścień.
Dopełniono dowód g4<=g: wybór minimalnej
powierzchni Seiferta, kołnierz w B4;
zastąpienie mniejszego kołnierza iloczynem
z łukiem w (r,t) o niemalejących
współrzędnych i niezerowej pochodnej.
Znormalizowane całki z gładkich nieujemnych
prędkości dają dodatnie mianowniki,
początek pionowy i koniec poziomy;
regularność, iniektywność i standardowy
kołnierz produktu przy brzegu, gładkie
sklejenie na poziomie delta, ten sam rodzaj.
W szczególności zbiór powierzchni
definiujących g4 jest niepusty.

M2: forma Seiferta jest dwuliniowa
na klasach H1, przesunięcie łańcucha
ograniczającego jest rozłączne z F.
Wspólne przesunięcie krzywych o -eta i
symetria lk dają lk(alpha_i^-,alpha_j)
=lk(alpha_j^+,alpha_i). Cylinder z
orientacją (normalna,styczna alpha_i)
ma brzeg alpha_i^+ - alpha_i^-;
przecięcie z alpha_j daje dokładnie
postać przecięcia F w tej konwencji.
W bazie symplektycznej macierz J ma
wyznacznik 1, zmiana bazy całkowita
unimodularna zachowuje wyznacznik.
Dwuliniowość daje P^T VP.
Zmiana orientacji F zmienia stronę
przesunięcia, daje V^T; odbicie
otoczenia z przeniesioną orientacją F
daje -V^T przez odwrócenie normalnej
i zmianę znaku liczby splecenia.
Nie utożsamiamy odwrócenia orientacji
węzła z odbiciem otoczenia.

DG-01 dwa przejścia: istnienie i warunki
powierzchni Seiferta, liczba brzegów,
typ zanurzenia i kołnierz, orientacje,
całki w dowodzie (4 znaki, zakres,
zmienna v, dv), całkowite klasy homologii
i wybór normalnej, typ macierzy.
R3/S3/E3: zachowanie etykiet,
wszystkie odsyłacze lokalne rozwiązane,
nie powtarza się dowodów TWZ01–04;
słownictwo i rysunki sprawdzone.
test_twz05_seifert.py: 3 zliczenia
Eulera z warkoczy, 120 dokładnych
kongruencji form Seiferta, 1001 próbek
funkcji prędkości kołnierza PASS.
Kompilacja skumulowana 30 stron, SHA256
32d08ce0467ad84ed4f924bc4cd9058adbeecc36681b7e34cffcca7dcb45760b,
brak ostrzeżeń i overfull. Obejrzano
4 nowe strony, oba historyczne TikZ
na właściwych miejscach, orientowane
wygładzenie i schemat skręconego pasma.
Nie wysyłano częściowego PDF.
