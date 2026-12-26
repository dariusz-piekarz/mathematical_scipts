# TWZ-15 — geometria różniczkowa węzłów

Nieaktywny kandydat, blob `5947290893e4e5ac0d537d123d3f539438c2e4db`.
Przeniesiono pełny GW-58, blob `696a3abf09ea4533a452f624be408097aa0e02f9`.
32 historyczne etykiety, 3 nowe, 17 dowodów, 3 przykłady, 2 TikZ.
Dodano grubość tubularną, ograniczenia i stosunek długości do grubości.

M1: odczytano dowody historyczne z GW-58 z uwzględnieniem
audytu z 24 XII. Parametryzacja naturalna, reper Freneta
na odcinkach dodatniej krzywizny; reper Bishopa także
w punktach zerowej krzywizny; wzory dla dowolnego parametru.
Formuła Milnora z krotnością funkcji wysokości, zbiory
wyjątkowych kierunków miary zero, porównanie krzywizny
wielokąta i krzywej, ścisły spadek, wygładzanie w otoczeniu
tubularnym zachowujące typ. Dowód dolnej granicy
Fáry'ego–Milnora poprzez liczbę mostów; rozróżnienie
nierówności ostrej od kresu dolnego, przypadek równości
twierdzenia Fenchela i przykład torusowy.

M2: kontrola nowych wniosków niezależnie od rachunku
współrzędnych Freneta. Dodatniość promienia rurki:
twierdzenie o otoczeniu tubularnym zwartego osadzenia.
Gdy krzywizna maksymalna dodatnia, w lokalnym reperze
Bishopa różniczka odwzorowania normalnego ma kolumny
(1-a k1-b k2)T, E1, E2. Przy a=k1/kappa^2,
b=k2/kappa^2 rząd spada, więc każdy większy promień
jest niedopuszczalny. Środek podwójnie prostopadłej
cięciwy daje dwa różne przeciwobrazy. Wynika
L/rho >= L*kappa_max >= całka krzywizny >= 2pi b(K).
W drugim ograniczeniu ostra nierówność dla typu
nietrywialnego według wcześniejszego twierdzenia.
Okrąg: odzyskanie argumentu modulo 2pi i a,b
dla a^2+b^2<R^2 zapewnia gładką odwrotność.
Skalowanie przez c>0 zachowuje iloraz L/rho.
Nie utożsamiono dwóch ograniczeń z pełnym wzorem
na grubość ani z twierdzeniem o najbliższym punkcie.

DG-01 dwa przejścia: kontrola regularności, założeń
parametryzacji, dziedzin reperów, prostopadłości,
zwartej dziedziny i różniczkowania; 26 wystąpień
całek mają jawne dziedziny, zmienne i różniczki/miary.
E3/R3/S3: zachowane 32 historyczne etykiety; poprawiono
odsyłacz do TWZ-04 zamiast mylącego „poprzedniego
rozdziału”, ujednolicono sformułowania i usunięto
przepełnienie wiersza. Brak nieznanych lokalnych odsyłaczy.
test_twz15_geometry.py PASS: 500 prób krzywizny,
torsji, normalnych współrzędnych i ogniska; 4 krzywizny
wielokątów, 2 kwadratury przykładu torusowego.
Skumulowany podgląd 130 stron, SHA256
ca3f9c1fd944076ea2760a62e4d6f9e2cbe6e69f40c3635b634b630e91b62617.
Bez ostrzeżeń i overfull. Przejrzano render stron
118–130, oba nowe rysunki widoczne i poprawnie rozmieszczone.
Nie zwracano częściowego PDF.
