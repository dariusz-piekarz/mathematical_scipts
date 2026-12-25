# AGRF-11 — odbiór kandydata: przepływy maksymalne i cyrkulacje

Kandydat nieaktywny, źródło `23ffc8e9fca42e79335b1b62f5c92916213df589`.
Historyczne GW-40 `e0fcf852837d25d59e8acddc59b087521bf7260c`.
Wszystkie 13 historycznych dowodów, 7 przykładów, 3 TikZ
i 34 etykiety zachowane po normalizacji kwalifikowanych
odsyłaczy. Dodano podsekcję implementacji Dinica
(35 etykiet). 12 różnych lokalnych celów oraz wszystkie
odsyłacze kwalifikowane do GW-04 i GW-48 sprawdzone
na dokładnych właścicielach historycznych.

Podstawa historyczna: `2026-12-24-GW-40-rozbudowa-i-audyty.md`
(pełne M/DG-01/E/R/S oraz późniejszy globalny odbiór).
M1 delty: implementacja z osobnymi rekordami
resztowymi sprzężonymi przez indeksy, zachowanie
oryginalnych łuków równoległych i przeciwległych,
poziomy BFS, rosnąca głębokość DFS i wskaźnik
current arc. Przy zerowym przepływie początkowym
proste ścieżki nie zwiększają przepływu na łuku
wchodzącym do s, stąd suma pojemności łuków
wychodzących ze źródła wystarcza jako ograniczenie
wysyłanej wartości w każdej próbie.
Odwrócenia resztowe, zachowanie pojemności,
przepływ blokujący, certyfikat ostatniego BFS
i odtworzenie wartości oryginalnego łuku.
M2: odrębne indeksy dla przeciwnych/równoległych łuków,
zero przepustowości, brak drogi, skierowany model,
dokładne pojemności wymierne, węzły nieosiągalne,
brak cofania wskaźnika w fazie, poprawność
wartości na każdym łuku i przekroju końcowym.
DG-01 dwa przejścia: n, różne s,t, brak pętli,
lista arcs, typy zewnętrznych identyfikatorów,
wartości i pojemności, zakres level=-1, model
arytmetyki, rekurencja i skończoność. E3/R3/S3:
przykłady, dowody, etykiety i wykresy zachowane,
nowy listing i odsyłacze spójne. Brak całek.

Test `test_agrf11_dinic.py` wykonuje dokładny listing:
4392 wyczerpujące sieci i pary źródło–ujście do 3
wierzchołków, 2000 losowych multigrafów z całkowitymi
i wymiernymi pojemnościami, niezależna enumeracja
wszystkich przekrojów, bilans i pojemności każdego
oryginalnego łuku, wartość i certyfikat — PASS.
Ponowione testy historyczne: 6600 przypadków granic
dolnych (1723 wykonalne), 5438 par różnic resztowych,
1467 małych/1050 losowych sieci/680 wymiernych,
7 harmonogramów, 661 rozkładów i inwarianty
Edmondsa–Karpa/Dinica — PASS.

Zachowane trzy interaktywne ilustracje i kotwice:
gw_maxflow.html (sec:tg-flow-ff),
gw_40_edmonds_karp.html (sec:tg-flow-ek),
gw_40_dinic.html (sec:tg-flow-dinic).
Rejestracja i produkcyjny CI po podziale.

Podgląd 108 stron kumulacyjnie; SHA256
`13248b1e72aa31febe2e7354f4b67a905d1533b981cda4531d5af09e89846c1e`.
Przejrzano nowe strony, diagramy i listing w całości
na jednej stronie; bez ostrzeżeń i przepełnień,
dziewięć łagodnych odziedziczonych underfull.
