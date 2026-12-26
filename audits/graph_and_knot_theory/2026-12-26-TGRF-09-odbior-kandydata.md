# TGRF-09 — grafy kolorowane jako kody kompleksów dowolnego wymiaru

Nowy rozdział, nieaktywny kandydat.
Blob `0716caa65bacefd864c4d8319cfd0d789eed58cb`.
15 nowych etykiet, 6 dowodów, 3 przykłady, 1 ilustracja.
Zdefiniowano grafy kolorowane bez pętli, po jednej
krawędzi każdego koloru, oraz reszty dowolnego
podzbioru kolorów. Nie powtarzamy teorii
skompletowanych triangulacji z TGRF08 ani
homologii komórkowej z AT.

M1: ścisłe kryterium równoważności punktów przez
współrzędne barycentryczne i ścieżki w kolorach
spoza nośnika; domkniętość relacji przez skończoną
sumę domkniętych zbiorów odpowiadających ścianom;
każda kopia sympleksu zanurza się w ilorazie.
Komórki indeksuje zbiór etykiet i odpowiednia
reszta komplementu. Incydencje przez powiększenie
zbioru kolorów, f-wektor i charakterystyka Eulera;
brzeg regularnej komórki ma standardowe znaki
usuwania etykiet, dwukrotne usunięcie pary
kasuje się. Rozróżnienie regularnego kompleksu
CW od abstrakcyjnego kompleksu symplicjalnego.
Podział barycentryczny przez łańcuchy komórek
usuwa niejednoznaczność zbioru wierzchołków.
Pseudorozmaitość: w łańcuchu brakującego wymiaru
następują dokładnie dwa przedłużenia; spójność
pełnych łańcuchów przez transpozycje i sklejenia.
Orientacja: na wspólnej ścianie oba standardowe
znaki są równe, więc trzeba nadać przeciwne
orientacje sąsiadom. Jądro najwyższego brzegu
wyznaczają równania a_u+a_v=0; nad Z odpowiednio
Z albo 0, nad F2 jeden wymiar na składową.

M2: odróżniono topologiczne rozmaitości od
pseudorozmaitości, a orientację kombinatoryczną
od globalnej orientacji. W przypadku rozmaitości
bez brzegu bezpośrednio wykazano zgodność lokalnych
generatorów homologii przez excision do mapy,
homologię dopełnienia domkniętej kuli i punktu;
rzut radialny większej sfery z y jest homeomorfizmem.
Klasa cyklu ma współczynnik ±1 we wnętrzu każdej
n-komórki, a ich wnętrza są gęste. Stąd lokalny
generator w każdej mapie i orientacja topologiczna,
bez ukrytego założenia gładkości. Przykłady:
podwojony sympleks S^n, K3,3 z cyklicznymi
skojarzeniami daje torus, K4 z faktoryzacją daje
RP^2. W odwrotnym kodowaniu wyraźnie potrzebna
jest spójność ogniw kowymiaru co najmniej dwa.
Indukcja względem wymiaru ogniwa uzasadnia
spójność sąsiedztwa maksymalnych sympleksów;
pełne łańcuchy zawierające zadane ściany
są połączone przez transpozycje w blokach.
To zapewnia iniektywność ilorazu do triangulacji.
Nie używa się twierdzenia Pezzany o krystalizacjach
(przypada na dalszą teorię).

DG-01 dwa przejścia: n>=1, skończoność, niepustość,
brak pętli, inwolucje bez punktów stałych,
I=empty i nośniki niepuste, poprawność definicji
składowych, poprawność klas komórek, warunek
spójności i właściwa topologia. Spójność ogniw
jako dodatkowa hipoteza dla odwrotnej rekonstrukcji.
R3/S3/E3: pełne nazwy, indukcja względem wymiaru,
etykiety i cele odsyłaczy sprawdzone, brak całek;
ilustracja dwóch grafów 3-kolorowanych,
nie sugeruje planarnego zanurzenia grafu.

Test test_tgrf09_colored_codes.py — PASS:
9 jawnych kodów (S^1–S^7, torus, RP^2),
5 modeli barycentrycznych (sfery wymiarów 1–4
i triangulowany torus), 1600 losowych grafów
kolorowanych wymiarów 1–5. Niezależne DSU
klas ścian, liczenie komórek, incydencje,
warunek brzegu kwadratowego, kontrola najwyższej
homologii nad F2 i F3 poprzez niezależną eliminację
rzadką, bicolored graph i spójność.

Skład kumulatywny 97 stron, SHA256
`d78f987317336059832fdc243404e4e1627f8bf6aada7258d4219477a269f398`.
Strony 91–97 sprawdzone wizualnie, 7 odziedziczonych
łagodnych underfull, brak ostrzeżeń i przepełnień.
Bez cząstkowej wysyłki PDF.
