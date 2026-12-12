# DA — globalny audyt spójności, partia 26 (11.12.2026)

Migawka produkcyjna 736a531afaf51a6bcefe293af068a42b8f711099, run 48764749781 (#499), artefakt 16511876841 (reference-provenance-audit-content-only), SHA256 ZIP według metadanych GitHub 0a93514932a3a3bb419b4ea906309fd85542834bf737c677a5454bff519f6e8f. Odczyt lokalny ZIP: graph_coverage.json i reference_provenance_audit.json. Porównanie z a884f5d3808b0af88434beed6a4b602521e8d966: jeden commit, wyłącznie raport AM1 i catalog/math_standards_reviews.json; brak zmian wejść grafu. Bez zmian TeX i historycznych E3/DG-01.

## Resolver
735/735 dokumentów, 33 dziedziny, 18464 etykiety, 23906 rozwiązanych wystąpień (128 aliasów), zero nierozwiązanych i niejednoznacznych; 353 nazwy współdzielone między skryptami, zero kolizji wewnątrz skryptu; 1782 kwalifikowane atlasref, zero nieprawidłowych. Katalog bez braków, nadmiarów, rozbieżności ścieżek i duplikatów. DA-01–19 obecne. DG 20/36, zakres przyszłego importu niekompletny. CI content-only zakończone FAIL z powodu dwóch wystąpień „karcie” w AT-36 (kanoniczne źródło i sources/pl/algebraic_topology_candidate, wiersz 1113); nie w DA. Nie jest to pełny odbiór aplikacji.

## Graf skierowany
Sprawdzono implementację application/backend/graph_coverage.py: source = dokument używający, target = właściciel odsyłacza; pomijane pętle własne. Pole components opisuje słabe składowe, nie SCC. Obliczono NetworkX descendants/ancestors i strongly_connected_components dla 735 wierzchołków. Zewnętrzne zbiory osiągalności liczone jako suma po wszystkich 19 DA, z odjęciem DA; ich przecięcie nie musi być jedną SCC. Filtr nie-atlasref: weight > reading, atlasref: reading > 0 (26 krawędzi mieszanych).

| Graf | Krawędzie | DA → zewn. | zewn. → DA | Przecięcie zewn. | SCC łącznie | SCC wieloelementowe z DA |
|---|---:|---:|---:|---:|---:|---:|
| Wszystkie | 3196 | 488 | 622 | 440 | 287 | 1 (420) |
| Bez atlasref | 2338 | 34 | 22 | 0 | 503 | 0 |
| Tylko atlasref | 884 | 175 | 0 | 0 | 596 | 0 |

Pełny graf: jedna SCC wielkości 420 zawiera DA-01–09 oraz 411 innych rozdziałów; DA-10–19 w osobnych jednoelementowych SCC. 54 krawędzie wewnątrz DA. Jedyna bezpośrednia krawędź przychodząca spoza DA: AA-25 → DA-09 (waga 3, reading 0). Bezpośrednio 17 zewnętrznych celów DA, w tym 9 nie-atlasref. Świadek najkrótszego cyklu przez krawędź powrotną: DA-09 → DA-05 → DA-01 → TG-01 → AA-17 → AA-16 → DG-05 → DG-04 → LA-27 → AA-26 → AA-25 → DA-09. Krawędzie AA-16 → DG-05, DG-04 → LA-27, LA-27 → AA-26 wyłącznie atlasref. Po odjęciu atlasref wszystkie 19 DA są jednoelementowymi SCC; brak zewnętrznego wierzchołka osiągalnego w obu kierunkach. Nie oznacza to automatycznie acykliczności dowodów: zwykły ref może być dydaktyczny, atlasref może mieć znaczenie merytoryczne, zależności niejawne i wewnątrzrozdziałowe nie są modelowane.

## Krawędź AA-25 → DA-09
Odczyt AA-25 i DA-09 na migawce: AA-25 wstęp i zakończenie wiążą klasyfikację skończonych podgrup PGL2 z przypadkiem Kovacica; wniosek o prymitywności odsyła do definicji aa:def:kov3-primitive w DA-09 (definicja, nie twierdzenie o klasyfikacji). DA-09 podaje klasyfikację jako klasyczny wynik zewnętrzny, a nie dowodzi jej przez AA-25; AA-25 samodzielnie wyprowadza klasyfikację typów izomorfizmu i długości orbit, nie pełne lokalne listy Kovacica. Nie stwierdzono cyklu dowodowego w tym konkretnym powiązaniu. Krawędź powrotna jest rzeczywista i nie była wykryta przez ograniczony skan 86 źródeł z partii 25. Nie usuwać jej mechanicznie.

Otwarte: semantyczna ocena atlasref na ścieżkach powrotnych, niejawne zależności poza słownikiem, rejestry i CI/PDF na DA-02 oraz pełny odbiór aplikacji. AP dopiero po DA.