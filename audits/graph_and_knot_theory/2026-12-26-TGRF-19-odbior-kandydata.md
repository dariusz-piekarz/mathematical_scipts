# TGRF-19 — geometria grup i hiperboliczność

Nieaktywny kandydat, blob `4752b9d9c056b2b93e4a5f4ace420b1db1b48a0d`.
Cały GW57 przeniesiony z dokładnie odebranego bloba
`0e0b8fea0626b1ad9c2556f171adb7d137d0a87c`
(por. 2026-12-24-GW-57-rozbudowa-i-audyty.md).
Dodano zdanie we wstępie i sekcję 19.7 o końcach.
28 zachowanych etykiet, 5 nowych, 19 dowodów,
4 przykłady, 1 TikZ; brak nierozwiązanych lokalnych
odsyłaczy i duplikatów etykiet TGRF.

M1 ponowna kontrola zależności historycznych:
quasiizometrie nie muszą być iniektywne ani ciągłe;
szacunki dla quasiodwrotności i złożenia;
lokalna skończoność i orbitowy lemat Švarca–Milnora;
cienkość trójkątów, czworokątów, oszacowanie rzutów,
dobór R=32aδ+1 w lemacie Morse'a, obustronna bliskość
oraz niezmienniczość hiperboliczności. Zwartość
przestrzeni promieni, relacja o jednolitej ograniczonej
odległości i zwarty graf odwzorowania brzegów.
Sprawdzono rzeczywiste zależności w TGRF03 i TGRF18
(etykiety bez zmian) i zewnętrzne twierdzenie
porównawcze w geometrii riemannowskiej.

Nowa sekcja — M1: dla właściwych dróg każdy ogon po
usunięciu skończonego F jest w jednej składowej.
Przecięcia otoczeń obsługuje F unia F'; zbiory
bazowe są otwarto-domknięte. Diagonalny wybór
najkrótszych dróg do oddalających się wierzchołków
daje promień; od indeksu r+1 wszystkie dalsze
wierzchołki najkrótszej drogi są poza kulą
o promieniu r i w składowej jej punktu końcowego.
Składowa promienia jest więc ta sama co składowa
pierwotnej drogi dla każdej kuli. Zwartość przestrzeni
promieni przez domknięte warunki sąsiedztwa na
produkcie skończonych sfer; odwzorowanie na końce
jest ciągłe, bo przynależność do składowej po
usunięciu F kontroluje jedna współrzędna po kuli.

M2: dla quasiizometrii wierzchołkowej łączniki mają
długość <=K=ceil(lambda+epsilon). Powtórzenie przy
zerowej długości zachowuje nieskończoność ciągu,
a dolna nierówność i ograniczona długość łączników
gwarantują właściwość. Preobraz skończonego
K-otoczenia F jest ograniczony, więc skończony.
Każdy łącznik obrazu drogi w dopełnieniu tego
preobrazu omija F. W ten sposób dowiedziono
dobrego określenia, niezależności od łączników
i ciągłości. Dwa bliskie punktowo odwzorowania
dają ten sam koniec, złożenie zachowuje wspólny
właściwy ogon próbek, quasiodwrotność daje
obustronną odwrotność. W przykładzie Z^d
dla d>=2 dopełnienie kostki jest spójne:
normalizacja współrzędnych bez wejścia do kostki,
spójność jej zewnętrznej powierzchni. Dla drzew
cylindry słów odpowiadają składowym po usunięciu
kul; dla rzędu >=2 brak izolowanych punktów.
Surjekcja brzegu Gromowa na końce wynika z
równoważności promieni z ograniczoną odległością
Hausdorffa i topologii ilorazowej; nie utożsamia
tych dwóch pojęć dla ogólnego grafu.

DG-01 dwa przejścia: niepustość, spójność, lokalna
skończoność i grafowa metryka wierzchołkowa;
F=zbiór pusty, graf skończony (pusta przestrzeń
promieni), kulowe wyczerpanie, definicja właściwej
drogi, hipotezy quasiizometrii, domeny i kodomeny
indukowanych odwzorowań; dla brzegu Gromowa
prosty graf z jednostkowymi krawędziami oraz
hiperboliczność, dla homeomorfizmu drzewo.
R3/S3/E3: zachowane pełne nazwy, indukowane
odwzorowanie w poprawnym znaczeniu, odróżniona
metryka grafowa od metryki słownej. Dwie
zagnieżdżone całki historyczne mają oba zakresy,
zmienne u, theta i różniczki du, dtheta.
Nowa sekcja bez całek; przykład i porównanie
z brzegiem uzupełniają teorię bez kopiowania.

Testy PASS:
- GW57: 2160 modeli drzew, rzutów i quasi-geodezyjnych,
  50 trójkątów kratowych, 1720 orbit/promieni;
- test_tgrf19_ends.py: 42 skończone modele powłok
  kratowych i 147 dopełnień kul podzielonych drzew.
Testy nie zastępują dowodów ogólnych.

Skład kumulatywny 208 stron, SHA256
`247f493fc0989da824e4a8a2ee5b7e7a0775699d4907f3cb4907ae7660413748`.
Wizualnie sprawdzono 196–208; brak overfull,
20 łagodnych underfull, brak ostrzeżeń o referencjach.
93 odziedziczone komunikaty lokalnego środowiska map
fontów (brak domyślnej mapy, ignorowane duplikaty
w mapach zastępczych, również 93 w TGRF18).
Fonty osadzone i tekst czytelny. Nie deklarujemy
odbioru produkcyjnego CI na etapie kandydata.
Bez cząstkowej wysyłki PDF.
