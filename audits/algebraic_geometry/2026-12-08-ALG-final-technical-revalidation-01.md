# ALG — końcowa rewalidacja techniczna, etap 1 (08.12.2026)

Migawka źródeł 07faa0237bc47a18d54ab991f3a9c8a646404146, commit manifestów 77e845a10868196355720cfbca94d3b30b9a0abb. Bez zmian TeX-u i ponawiania historycznych audytów E3/DG-01.

## Graf i odsyłacze

Porównano 28 blobów z raportem 2026-12-07-ALG-global-reference-graph.json (61e1d0be269f26c2350fd572b0f7c38da86168c5). 24 identyczne; cztery zmienione (ALG-06,09,10,19) mają diff bez zmian poleceń label/ref/atlasref/eqref ani granic środowisk dowodowych; zmiany opisano w raportach lokalnych 2+1. Zachowano strukturę grafu leksykalnego wraz z 30 wybranymi zależnościami niejawnymi i wcześniejszymi korektami przypisania trzech pozornych pętli. Ponownie wykonano DFS na zbiorze krawędzi z reconciliation.proofEdges i reconciliation.curated: 667 wierzchołków, 1016 różnych krawędzi, 0 cykli. To rewalidacja struktury grafu, nie nowy pełny graf semantyczny; numery wierszy w starym raporcie pozostają historyczne. Wszystkie 30 zewnętrznych źródeł z raportu external-reference-reconciliation.json ma niezmienione bloby. Wystąpienia 134, różne cele 87 zachowane; ponowna kontrola aktualnego katalogu aliasów i resolvera aplikacji otwarta.

## Manifesty

Katalog books.json i manifesty: zgodna kolejność 11+11+3 rozdziałów, brak suplementów. Przeliczono SHA-256 i długość UTF-8 wszystkich 25 źródeł z przypiętej migawki (implementacja SHA-256 sprawdzona wektorem abc, długości porównano z metadanymi drzewa Git). 8 wpisów zgodnych, 17 nieaktualnych: I — 8, II — 6, III — 3. Zaktualizowano trzy manifesty atomowo w 77e845a10868196355720cfbca94d3b30b9a0abb z kontrolą oczekiwanego HEAD. Oficjalny workflow Algebraic geometry manifests, run 48012738363, job 147294350780: SUCCESS, wszystkie trzy kroki --check PASS. Workflow Algebra books validation (ITER6) 48012738425: w odczytanym stanie Validate manifests PASS, regresje w toku, kompilacja i PDF niepotwierdzone.

## Rejestry i blokady

- example_detail_audit.json: E3 25/25 historycznie, reviewed_blob aktualny 8/25, 17 wpisów do uzgodnienia z lokalnymi raportami rewalidacji.
- global_detail_audit.json: verified 25/25 historycznie, reviewed_blob aktualny 8/25, te same 17 wpisów do uzgodnienia.
- global_library_inventory.json: 20/25 blobów różni się od bieżącego drzewa (I 9, II 8, III 3), wszystkie 25 mają historyczny audit_status unverified_at_snapshot. Wymaga aktualizacji jedynie zakresu ALG i zachowania równoległych wpisów innych książek.
- Globalna bramka Mathematical notation and terminology gate na 07faa02, run 48012071857, job 147292144421: FAIL, 36 unresolved findings / 156 candidates. Z logu 32 REVIEW w ALG: ALG-21 — 27 embedding-context, ALG-24 — 5 embedding-context. Są to kandydaci do rozstrzygnięcia kontekstowego, nie automatycznie błędy matematyczne. Nie zatwierdzano ich hurtowo. Pozostałe 4 poza ALG. Nowy run na 77e845a 48012738784 w toku w chwili pierwszego odczytu.
- Brak końcowego potwierdzenia aktualnej kompilacji wszystkich tomów i oglądu PDF. Nie uruchomiono bezpośrednio workflow_dispatch (brak takiej akcji w dostępnym interfejsie). Nie odnotowano PASS resolvera aplikacji.

Następnie: rozstrzygnąć 32 konteksty terminologiczne ALG, zweryfikować aliasy na aktualnym katalogu i uzgodnić oba rejestry oraz inwentaryzację z odebranymi blobami. Odczytać końcowe CI, PDF i resolver. Odbiór techniczny pozostaje otwarty.
