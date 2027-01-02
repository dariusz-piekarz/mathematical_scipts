# AGRF-07 — odbiór kandydata: najkrótsze drogi ważone

Źródło kandydata `f17051eab2453e3bd480efa735bcf884dd971ef0`;
historyczne GW-38 `552c62883ab668f62a3e68b7d09eaa790210ae03`.
Dokładny fragment AGRF-08 (A*, przeszukiwanie dwukierunkowe,
CH, podsumowanie): `b52511bb692ffd84decacfca04f9831ff1b34626`.
Zachowano wszystkie 16 dowodów, 9 przykładów i 2 TikZ
w obu fragmentach: AGRF-07 11 dowodów, 7 przykładów, 1 TikZ,
29 etykiet (28 starych i 1 nowa), AGRF-08 5 dowodów,
2 przykłady, 1 TikZ, 11 etykiet. Wszystkie stare etykiety
mają jednoznaczną lokalizację. Zachowana treść dowodów
po normalizacji kwalifikowanego odsyłacza.

Historyczna podstawa M1/M2, DG-01/1/2, R3/S3/E3:
`2026-12-24-GW-38-rozbudowa-i-audyty.md` oraz aktualny
odbiór globalny GW na dokładnym źródle. Nowa podsekcja
implementacji Dijkstry zamiast powtarzania dowodu.
M1 delty: numerowane listy sąsiedztwa, inicjalizacja None,
początkowy wpis w kolejce, odczyt minimum, pominięcie
nieaktualnych/ustalonych wierzchołków, ścisła relaksacja,
rodzice. Zgodność wykonywalnego listingu z twierdzeniem
historycznym. Odniesienie do kopca indeksowanego i
ograniczenie liczby wpisów.
M2: ścieżki z zerowymi wagami, remisy, wierzchołki
nieosiągalne, źródło, brak łuków, właściwy moment zakończenia,
dokładna arytmetyka i odrębna kontrola zaokrągleń.
DG-01 dwa przejścia: dziedzina indeksów, s w V,
nieujemne wagi, brak rodzica i brak dystansu, model
porównań/dodawania, 12 różnych odsyłaczy lokalnych
i kwalifikowany GW-45 zweryfikowane.
E3/R3/S3: przykłady, rysunki, wszystkie dowody i etykiety
zachowane, nowe źródło kodu zgodne z językiem polskim,
notacją i rozróżnieniem algorytmów. Brak całek.

Test `test_agrf07_dijkstra.py` wykonuje dosłownie kod
z listingu: 739 wszystkich małych digrafów z wagami
0/1 i brakującymi łukami do 3 wierzchołków, 1000 losowych
grafów z nieujemnymi wagami, wszystkie źródła i ścieżki
rodziców wobec niezależnego algorytmu Floyda — PASS.
Ponowione historyczne modele: 2487 BFS 0–1, 16624 DAG,
4366 all-pairs -infty; 4113 grafów nieujemnych, 1750
ujemnych wag, 4113 niezależnych detekcji cykli ujemnych,
1190 A*, 174097 zapytań A* i 760 hierarchii kontrakcji
— PASS. Ostatnie grupy dotyczą też przyszłego AGRF-08.
Rzeczywiste silniki HTML: 36 etapów Dijkstry, 366
porównań A*/Dijkstra z BFS (198 osiągalnych, 168
nieosiągalnych), oba kontrprzykłady — PASS.
Zachowane kotwice:
gw_dijkstra.html (sec:tg-weighted-dijkstra),
gw_38_bellman_ford.html (thm:tg-weighted-bellman),
gw_38_floyd_warshall.html (sec:tg-weighted-floyd);
gw_astar przeniesiony do AGRF-08.

Podgląd 63 strony, SHA256
`30edcd983274cab7dce2e489df0a74eb0cd3f9b5b0d434946c08414f9b3d35de`.
Wizualnie sprawdzono nowe strony, diagram i listing.
Listing utrzymano w całości na jednej stronie.
Bez ostrzeżeń i przepełnień; dwa odziedziczone
łagodne underfull w AGRF-05. Produkcyjne CI i
rejestracja po pełnej migracji.
