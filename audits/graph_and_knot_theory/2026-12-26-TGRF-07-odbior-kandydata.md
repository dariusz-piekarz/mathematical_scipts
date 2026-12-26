# TGRF-07 — dualność komórkowa i homologia powierzchni

Kandydat nieaktywny, źródło `74e684bb60a77fedab34a0fe2ad6a46bab5dcd99`.
Migracja dokładnych fragmentów GW-09 (kolorowanie ścian),
GW-11 (dualne grafy, metryczne grafy wstęgowe, homologia),
GW-12 (Tutte i dualność przepływów).
Bilans etykiet: GW-09 15/15 (13 TGRF04, 2 TGRF07);
GW-11 25/25 (6 TGRF06, 19 TGRF07);
GW-12 32/32 (28 GRF12, 4 TGRF07).
Bez kolizji. Rozdział zawiera 25 historycznych i 7 nowych etykiet;
18 dowodów odziedziczonych, 4 nowe, razem 22;
6 przykładów i 4 zachowane schematy. Osiem wystąpień kwalifikowanych
odsyłaczy sprawdzone w rzeczywistych źródłach historycznych,
wszystkie lokalne odsyłacze rozwiązują się.
Historyczne audyty GW09/11/12 z 24 XII zachowane.

M1 delty: konstrukcja dualna działa także w nieorientowanej
powierzchni, naroża sklejają się wokół wierzchołków,
spójność przez sektory i spójność grafu pierwotnego,
dwukrotna dualizacja może wybrać dokładnie krawędzie
pierwotne. Modulo dwa znaki obchodu są nieistotne,
również dwukrotny wkład jednego pasa. Przekroje dualne
są brzegami, rozkład na dwa drzewa działa dla każdej
zamkniętej powierzchni, liczba pozostałych krawędzi
wynosi 2-chi. W homologicznym rachunku ogólnym orientacje
ścian dobieramy wzdłuż drzewa dualnego; operator różnic
na B jest surjekcją, jądro to stałe rodziny. Cykl całkowity
w będący brzegiem sumy ścian ma przy L współczynniki 0, ±2.
Gdyby były zerowe, w wsparty na T musiałby znikać,
a zgodność wszystkich orientacji ścian przez krawędzie
i przebite dyski przy wierzchołkach dawałaby orientację
powierzchni. Zatem co najmniej jedna współrzędna ma ±2,
co pozwala odwracalną operacją całkowitą sprowadzić relację
do jednego 2a. Warunek jądra H2 to 2a=0.

M2: odróżniono orientacje lokalne i globalne, h dodatnie
dla nieorientowalnych; przy m=0 osobno sfera. Uzasadniono
izomorfizm rzutu cykli przez drzewo, nie używa się dzielenia
w grupie współczynników, nawet dla złożonego modułu.
Brzeg w ma współczynniki ±2 albo 0 także dla ściany
występującej dwukrotnie. Dla A=Z, F2, R i Z/q sprawdzone
wyniki, płaszczyzna rzutowa i butelka Kleina jako przykłady.
Kryterium dwukolorowania: suma wszystkich krawędzi musi
być brzegiem modulo 2; sama parzystość nie wystarcza.
Zachowano sferyczną dualność Tutte'a i przepływów, wraz
z kontrprzykładem na torusie.
DG-01 dwa przejścia: dziedziny grup i operatorów, orientacje,
typy grafów, wyjątek m=0, skończoność, hipotezy komórkowości,
różnica grup a przestrzeni wektorowych. E3/R3/S3: zachowane
historyczne rysunki, pełne nazwy, brak całek, odsyłacze
między tomami kwalifikowane. Bez powtarzania teorii matroidów.

Test test_tgrf07_signed_homology.py: 5 jawnych modeli,
2500 losowych multigrafów (2178 nieorientowalnych, 322
orientowalne), sprawdzenie warunku łańcuchowego,
drzew, resztowej relacji i niezależnie rzędy nad F2/F3/F5:
7500 porównań; 300 wyczerpujących obliczeń obrazów
macierzy modulo 4 i 6 — PASS.
Regresje GW11: 350 ważonych rotacji, 969 orbit ścian,
22 dwudzielne grafy dualne, 2907 wzorów geometrycznych,
2100 modeli grupowych rozkładu drzewo–kodrzewo — PASS.
Historyczne Tutte/chromatyczne i lasy (1100,3300),
rotacje i homologia (715,5784,715,715,1),
planarność zewnętrzna/pięciokolorowanie (715,644) — PASS.

Skład kumulatywny 75 stron, SHA256
`0f6895f018c7dddf474c3865f44db7e754f8b5bfc19bc9ff16c1dea264150116`.
Strony 59–75 sprawdzone wizualnie; zero ostrzeżeń i przepełnień,
siedem łagodnych underfull, pięć odziedziczonych.
Bez cząstkowej wysyłki PDF.
