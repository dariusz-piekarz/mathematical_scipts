# TGRF-05 — kryteria planarności i grafy zewnętrznie planarne

Kandydat nieaktywny, źródło `4caf2fa5109eec5178289b24a6538a98c754a521`.
GW-10 historyczny `ec5f27cc45d35582af09d62a7b8271ae1463b58d`.
Fragmenty planarności i kolorowania: `cae3bd6a91f039923f1d021685ed7269205ac439`,
`e59d7f1978b726720895d397a67b957f9b945b39`.
Z 21 historycznych dowodów tych fragmentów zachowano 20;
dowód modelu minora jest już w GRF-14. Dodano jeden dowód.
Ogółem 21 dowodów, 2 przykłady, 1 TikZ i 23 etykiety.
Definicja minora w GRF-13, twierdzenie o modelu w GRF-14;
nie powielono materiału kombinatorycznego.

Historyczne audyty M/DG-01/R3/S3/E3:
`2026-12-24-GW-10-rozbudowa-i-audyty.md`.
M1 delty: certyfikat subdywizji wymaga różnych końców,
prostych ścieżek, rozłącznych wnętrz i sprawdzenia
wszystkich identyfikatorów w V(G). Dodatkowe krawędzie
nie zmieniają istnienia podgrafu. Dla modelu minora
sprawdzane są rozłączność, spójność oraz wymagane
sąsiedztwa. O(n) identyfikatorów, po O(log(n+1)) bitów.
Istnienie obu typów wynika z odpowiednich twierdzeń.
M2: odróżniono wielomianową weryfikację od wyszukiwania;
weryfikacja obejmuje pełny wzorzec K5/K3,3, nie tylko
pojedyncze ścieżki. BFS i przegląd krawędzi wystarczają
dla modelu. Jawny zapis grafu zapewnia wielomianowy
koszt również po uwzględnieniu budowy macierzy.
Dwa przejścia DG-01: typy grafu, końce i wnętrza,
identyfikatory, ograniczenia rozmiaru i lokalne cele.
R3/S3/E3: zachowane pełne dowody twierdzeń
Kuratowskiego i Wagnera i pięciokolorowania;
sprawdzono rzeczywiste cele 16 różnych lokalnych
odsyłaczy oraz cele kwalifikowane. Bez całek.
Historyczne osadzenia gw_coloring.html przy sec:tg-five-color,
gw_10_kuratowski.html przy thm:tg-kuratowski; gw_10_minor.html
należy do GRF-14.

Test test_tgrf05_certificates.py: 1000 poprawnych
subdywizji i modeli, 4000 mutacji niepoprawnych — PASS.
Ponowione modele GW10: Brooks 1080; Vizing 1449,
gałęzie 9778/1419/104; klasa I 1016, König 250;
minory/subdywizje/3-spójność 33867/1795/698,
79455 cyklicznych konfiguracji sąsiadów,
99220 rozmieszczeń terminali, 1100 grafów
zewnętrznie planarnych (968/132); dodatkowo 715/644
kontroli zewnętrznej planarności/pięciokolorowania — PASS.

Skład kumulatywny 50 stron, SHA256
`8e66ab413457eca47bad2c28242c4583aa6bc6d2b8c4a54c47932dcdd26e18b9`.
Sprawdzono wizualnie strony 35–49, stronę 50 odczytano;
bez przepełnień i ostrzeżeń, cztery łagodne underfull.
Bez cząstkowej wysyłki PDF.
