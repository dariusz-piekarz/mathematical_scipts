# TWZ-01 — węzły, sploty i izotopie

Odbiór nieaktywnego kandydata, źródło
`2a4939b59f684ddbd6b18f90050e39ed9a4ee4e5`.
Podstawa GW-18, blob `5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412`,
pierwsza sekcja (32–138), zachowane 2 etykiety, 6 nowych,
4 dowody, przykład i ilustracja. Wstęp dostosowany do tomu.

M1: graf rodziny zanurzeń w M×I jest iniektywnym
zanurzeniem (ostatnia współrzędna jest czasem), zwartość
daje osadzenie. Pole prędkości wzdłuż grafu rozszerza się
lokalnie w mapach, również przy końcach przedziału,
a następnie przez rozkład jedności z ustalonym zwartym
nośnikiem przestrzennym. Przepływ istnieje na całym
przedziale, unikatowość daje właściwy ruch na obrazie.
Dysk ograniczający węzeł daje izotopię obwodów
wzdłuż koncentrycznych okręgów do małego obwodu.
W mapie przy środku pochodna jest bliska iniektywnemu
różniczkowaniu w środku, więc przez oszacowanie na
odcinkach afiniczna homotopia zachowuje iniektywność
i immersję. Dekompozycja polarna deformuje elipsę
do okręgu. Przeciwny kierunek przez obraz standardowego
dysku pod dyfeomorfizmem otoczenia.

M2: dla rozłącznych dysków konstrukcje lokalne mają
rozłączne otoczenia, po skurczeniu i wyprostowaniu
okręgi można transportować kolejno w dopełnieniu
pozostałych kul, stosując poprzednie twierdzenie.
Parametryzacja torusowa daje iniektywność z identyczności
Bézouta i pochodną niezerową; gdy |p|=1 lub |q|=1,
zmniejszanie odpowiedniego promienia zachowuje zanurzenie
i prowadzi do wielkiego okręgu ograniczającego półsferę.
Jednoczesne sprzężenie obu współrzędnych zespolonych
jest obrotem o pi w płaszczyźnie urojonej SO(4)
i odwraca parametr. Sprzężenie jednej współrzędnej
odwraca orientację S³ i daje T(p,-q); sprzężenie
izotopii otoczenia przez tę samą refleksję dowodzi
dobrego określenia na klasach. Bez twierdzenia
o dowolnych dyfeomorfizmach odwracających orientację.

DG-01 (dwa przejścia): typy obiektów, zwartość źródła,
gładkość rodziny do brzegu, istnienie przepływu,
parametr i orientacja, własności różniczki oraz
warunki zastosowania rozszerzania izotopii sprawdzone.
R3/S3/E3: zachowanie historycznych treści i etykiet,
jednoznaczne konwencje, brak nieokreślonych lokalnych
odsyłaczy i całek, poprawny język (identyczność,
odwzorowanie, zanurzenie).

Regresja `test_twz01_embeddings.py`:
672 dokładne modularne przypadki torusowe,
1500 oszacowań afinicznej homotopii PASS.
Nie zastępuje dowodów. Kompilacja dwukrotna:
7 stron, SHA256 e4f862ff603fd15b9117f55b4bf921c3623d1e92ee244e0453f813398a0817dc,
brak ostrzeżeń i overfull, wszystkie strony obejrzane
(spis, ilustracja, ciągłość dowodów i wzorów).
PDF pozostaje roboczy, nie wysyłany.
