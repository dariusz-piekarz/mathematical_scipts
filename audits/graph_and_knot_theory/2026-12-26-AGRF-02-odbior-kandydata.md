# AGRF-02 — odbiór kandydata: BFS, DFS, silna spójność i bloki

Kandydat nieaktywny. Źródło końcowe `0075dc678a971cfe820f19a029b535d707ac1168`;
GW-37 `c76d6472ea05ed56479555ee2b8f34828234839b`, wydzielony
fragment `7408e94f8bd76cd4849c2b0bcb7c06c93b6c74c0`.
40 starych etykiet, jedna nowa sekcja konwencji, 20 dowodów,
9 przykładów i 1 TikZ. Po normalizacji nowych odsyłaczy i pojedynczej
korekcie gramatycznej wszystkie 20 dowodów identyczne; TikZ identyczny.
Weryfikacja 14 kwalifikowanych wystąpień odsyłaczy względem inwentaryzacji
dokładnych historycznych właścicieli; wszystkie pozostałe lokalne.

Historyczne audyty M1/M2, DG-01/1/2, E3/R3/S3:
`2026-12-24-GW-37-rozbudowa-i-audyty.md`. Nie ponawiamy całego
audytu niezmienionych dowodów. Ponowna kontrola delty:
M1: jawny model grafu, zakres n,m,N(v), odkrycie/przetworzenie,
krawędź a łuk rodzica, warunki list sąsiedztwa; brak zmiany
niezmiennika BFS/DFS lub algorytmów.
M2: na styku rozdziałów sprawdzono zakres grafów nieskierowanych,
łuki wychodzące, odrębne identyfikatory multigrafu; w twierdzeniu
o algorytmie Kosaraju jawnie określono D=(V,A).
DG-01 dwa przejścia: definicja modelu przed użyciem, typy grafu,
rodzice i przetworzenie, odsyłacze do definicji artykulacji/bloku,
DAG, porządku topologicznego i kondensacji. E3: przykłady
niezmienione i modele wykonane ponownie. R3/S3: sprawdzono
zachowanie dowodów/etykiet, jednolity język, zakres notacji,
korektę gramatyczną w dowodzie BFS, dwa złamania wierszy.
Brak całek w rozdziale.

Modele historyczne uruchomione ponownie:
1099 prostych grafów nieskierowanych, 4165 skierowanych bez pętli,
761 multigrafów bez pętli (mosty i artykulacja), 5027 digrafów
(40695 łuków, SCC/Kahn), 1280 grafów (bloki, niezależna enumeracja).
Wszystkie PASS.

Trzy zachowane interaktywne zasoby i kotwice:
- gw_37_bfs_dfs_archive.html — def:tg-algo-bfs
- gw_topological.html — sec:tg-algo-dag
- gw_37_tarjan_low.html — thm:tg-dfs-bridge

Lokalny podgląd kumulacyjny: 21 stron, SHA256
`c8c3a21a93178fea25229b035412611a8ab13ee9ba8b6abc74e3c8340f668cb2`.
Wizualna kontrola stron, spisu, ilustracji; końcowy log bez ostrzeżeń
i przepełnień. Produkcyjna rejestracja i CI po pięciu tomach.
