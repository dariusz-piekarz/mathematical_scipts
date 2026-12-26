# TGRF-01 — realizacja geometryczna grafu i kompleks CW

Kandydat nieaktywny, źródło `092dfbf8aaea4a36b77282b08d98e1b080b6e47b`.
GW-07 historyczny `8a4704e90156142bc0fd4159625e2816b5dd6c79`.
Rozdzielono dokładnie: część CW i zwiń drzewo w TGRF01
(4 historyczne etykiety, 2 dowody, 1 TikZ); część pi1/nakryć
`c6c2e4748dd947771965d55ff63332184981b0f8` do TGRF02
(9 etykiet); metryka `59e196f4cf7fc86172de8d993b795716cfe941a6`
do TGRF03 (4 etykiety). Komplet 17 etykiet GW-07.
Zachowano oba dawne dowody po normalizacji kwalifikowanego
odsyłacza do lematu HEP, rysunek i tezy.
Dodano definicję ilorazu, pięć dowodów, schemat gwiazd,
wyjaśnienie rozmaitości 0/1 i wymiaru CW. Razem
7 dowodów, 2 TikZ, 12 etykiet.

M1: skończona suma rozłączna topologiczna i dokładne
klasy relacji równoważności, pętle i krawędzie równoległe,
niezależność parametryzacji. Zwartość ilorazu;
Hausdorff przez rozłączne otwarte nasycenia; skończony
CW i słaba topologia poprzez przeciwobrazy na skończenie
wielu składnikach. Składowe odpowiadają składowym
grafowym, realizacjom otwartym i domkniętym, łukowej
spójności po odpowiednich podziałach krawędzi.
Baza małych gwiazd, liczba gałęzi równa stopniowi
wraz z dwukrotnymi incydencjami pętli. Lokalny model
rozmaitości 0/1 i brzeg; wykluczenie stopnia ≥3
przez liczność składowych otoczenia po usunięciu punktu.
Klasyfikacja składowych stopnia ≤2 przez ciąg
krawędzi aż do końca lub pierwszego powtórzenia.

M2: odrębna kontrola grafu pustego, wierzchołków
izolowanych, pętli i cyklu z dwu równoległych
krawędzi, nieregularnej komórki CW; przecięcia
rysunku bez identyfikacji, odwrócenie parametrów,
podpodziały, wymiar CW a wymiar przestrzeni
otaczającej. Dla dowolnej mapy można zmniejszyć
dziedzinę do lokalnej gwiazdy; otoczenie zawiera
wszystkie gałęzie, a przy d=1 otoczenie spójne
w półprzedziale po usunięciu środka jest spójne.
W dowodzie klasyfikacji brak natychmiastowego
cofania, pierwsze powtórzenie nie zużywa tej samej
krawędzi po wcześniejszym powtórzeniu innego
wierzchołka. Spójność wyklucza krawędzie poza
odtworzoną ścieżką/cyklem. Przypadek d=0 nie
jest rozmaitością jednowymiarową.
Historyczne dowody zwijania i bukietu oparte na
pełnym odbiorze GW-07 z 24 XII, HEP jawnie z AT-06.

DG-01 dwa przejścia: dziedzina Z, końce, relacja
ilorazu, nasycenie, topologia, typy komórek,
T_v/stopnie, lokalne modele i mapa, interpretacja
brzegu, założenia HEP. E3/R3/S3: sprawdzono dwa
rysunki; nowe lokalne gwiazdy d=1,2,3 odpowiadają
trzem typom punktów. Odsyłacze: GW-01, AT-04, AT-06
na dokładnych właścicielach, trzy różne lokalne cele.
Poprawny zapis sumy rozłącznej \sqcup/\bigsqcup,
pojęcie „mapa” tylko dla rozmaitości, brak całek.

Test `test_tgrf01_realization.py`: 760 wyczerpujących
multigrafów z pętlami i krawędziami równoległymi
na 0–3 wierzchołkach, 1000 losowych multigrafów,
niezależna poddywizja do grafu prostego (liczność
incydencji, Euler, składowe, klasyfikacja
odcinek/okrąg/punkt) PASS. Zachowanie starych dowodów
i etykiet PASS. Historyczny model radialnej
kontrakcji 4554 przypadki uruchomiony ponownie PASS.
Podgląd 7 stron, SHA256
`94bf7a5ca451b274dd0339451aeef9b022339b11746ccf1b3274b98689afffa4`.
Wizualnie wszystkie strony, rysunki i spis,
końcowy log bez ostrzeżeń. Nie wysyłamy
cząstkowych PDF-ów; finalny PDF po TGRF-20.
