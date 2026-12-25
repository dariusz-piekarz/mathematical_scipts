# AGRF-05 — odbiór kandydata: drzewa AVL, B i B+

Kandydat nieaktywny, źródło `131cb528b363479ea27e25cb3005defcb350a9ad`.
GW-44 historyczny `82fd47106b3f9ff16b4d5ac45eda2f680805f36c`.
Pozostały dokładny fragment LCA i drzew przedziałowych do AGRF-06:
`649c7b8016d7b729ac544613038f428810d7df63`.
Zachowano wszystkie 19 dowodów i wszystkie 3 TikZ w obu
fragmentach, bez zmian: 15 dowodów, 7 przykładów, 3 TikZ
i 31 etykiet w AGRF-05 (30 historycznych i 1 nowa),
4 dowody i 9 historycznych etykiet w pozostałym fragmencie.
Zbiory starych etykiet rozłączne i kompletne.

Historyczny pełny M1/M2, DG-01/1/2, R3/S3/E3:
`2026-12-24-GW-44-rozbudowa-i-audyty.md`.
Delta M1: porównanie kosztów RAM i odczytów/zapisów bloku,
jednostajna wysokość logarytmiczna AVL/RB, ograniczona
liczba poziomów B i B+ zależna od t; koszt działań
wewnątrz bloku nie jest utożsamiony z I/O.
M2: odróżnienie założenia o pamięci zewnętrznej,
danych w liściach B+, indeksów/separatorów i kosztu
zwrócenia wyników zakresowych. Tabela nie utożsamia
algorytmów naprawy ani jednostek kosztu.
DG-01 dwa przejścia: granica n>=1 w tabeli, stopień t
z istniejących definicji, model kosztu, odsyłacze do
poprzednich rozdziałów BST/RB; 9 różnych celów lokalnych
sprawdzone. E3/R3/S3: wszystkie dotychczasowe dowody
i TikZ zachowano dosłownie, podział sekcji i etykiet
bez zmian znaczenia, nowa tabela, polski język.
Rozdział bez całek.

Test `tools/tests/test_graph_and_knot_balanced.py`
ponownie: 8640 operacji AVL, 5800 wspólnych stanów AVL/B/B+
i zapytań zakresowych, pokrycie 10/8/9 przypadków naprawy,
6300 LCA i 3000 porównań przedziałów (fragment AGRF-06)
PASS. Istniejący interaktywny gw_44_avl_rotations.html,
kotwica sec:gw-avl-repair, dokładny blob
`e03b17b0eabb2e41a6efe7b239ab425472e0d4f1`: 6 przypadków
rzeczywistego silnika, niezależne kontrole porządku,
równowagi i zmiany wysokości PASS; bez nowego testu
przeglądarkowego w tym przebiegu.

Podgląd 47 stron kumulacyjnie, SHA256
`97b5fa6bf044c29ec7bd411ef0e824146b9553369b4d7020e000c81cddeca8e9`.
Nowe strony, rysunki, tabele wizualnie sprawdzone.
Końcowy skład bez ostrzeżeń i przepełnień; dwa łagodne
underfull w zachowanej treści, nie utrudniają czytania.
Kontrolny PDF po AGRF-05; CI i routing po migracji.

## Delta w globalnym odbiorze AGRF (26 XII)
Źródło po korekcie leksykalnej: `0e30b22745c3016843bbee835dc7ca413843817a`.
Wyrażenie „zachować tożsamość starego liścia jako lewego”
zastąpiono „pozostawić stary liść jako lewy”. Bez zmiany
konstrukcji, niezmiennika listy liści, dowodu rozszczepienia
ani odsyłaczy. Test balanced.py uruchomiony ponownie.
