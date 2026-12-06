# AT-19 — pierwszy audyt naprawczy, część 1 (2026-12-06)

Źródło wejściowe 713d235e04a9c9fa3a7d5f1ffce6c9a355c7ed8b; wyjściowe 3227cdfc23b9ef09015127d34c7fe21b298037ba (b30b004). Odczytano cały rozdział w celu inwentaryzacji; szczegółowy audyt objął pierwsze cztery dowody i definicję liczby Lefschetza. Stan E0, DG-01 w toku, stabilizacja 0/2.

- Definicja L(f): skończoność grup wynika z homologii komórkowej; całkowitość z zachowania torsji, naturalnej dokładności lokalizacji i macierzy na ilorazie przez torsję, nie z dowolnego wyboru wolnego składnika. Pusta przestrzeń daje L=0.
- Lemat śladu Hopfa: blokowa trójkątność i zgodność działania ilorazowego C_k/Z_k z F_{k-1} na B_{k-1}. Rozszczepienie nie musi być niezmiennicze.
- Homotopijna niezmienniczość, Euler i przypadek niepustej przestrzeni ściągalnej: odczyt bez koniecznej poprawki.
- Lefschetz: pusta przestrzeń, jawna definicja otwartej gwiazdy, pokrycie przeciwobrazami gwiazd, liczba Lebesgue'a, drobny podział barycentryczny dziedziny, konstrukcja g na wierzchołkach, wspólny sympleks dla f(x), g(x), homotopia liniowa i kontrola błędu przez średnicę celu. Podział łańcuchów i jego zgodność z identycznością w homologii singularnej przez AT-05. Zachowano argument o retrakcie otoczenia jako osobny przywołany wynik ANR; jego kanoniczne źródło wymaga dalszej kontroli. Wniosek Brouwera poprawny dla n>=1.
- Potwierdzono 5 nowych celów ref w AT-05 (blob 2370b297ad4a2e0351d371fddbe26125bbf408d0) i AT-18 (dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328). Nie zmieniano tych rozdziałów. Odczytano wcześniejszą formułę indeksową w AT-11 (739627de81c28127018f6d79883524c405fc19b5), by nie powielać dowodu i sprawdzić konwencje w kolejnej części. Przeszukano drzewo aktywnej gałęzi pod kątem źródeł i wcześniejszych raportów AT-19; pełne przeszukanie archiwalnych treści nie jest jeszcze zakończone.

## Stan
643 wiersze, 6 dowodów, 5 przykładów, 2 schematy, 1 listing, 7 zachowanych etykiet. Kontrola strukturalna PASS, 5/5 nowych celów istnieje. Nie zmieniano przykładów, listingu, schematów ani innych rozdziałów. CI b30b004: AT19–20 47647538950 i notacja 47647539086 w toku, globalny AT 47647538954 FAIL. Nie wykonano odbioru PDF.
Następnie indeks lokalny (w tym stopień w wymiarze 1), addytywność i niezmienniczość, formuła Lefschetza–Hopfa z konwencjami AT-11 i osobnym przypadkiem nieorientowalnym, a potem E3 wszystkich pięciu przykładów i test listingu.
