# DA — globalny odbiór, partia 32 (11.12.2026)

DA-owner. Migawka aplikacyjna fa844fa1cb070643d7cf69417bc71f37a9b71f6f, run 48773781929, artefakt 16517353930. ZIP pobrany i odczytany lokalnie, SHA256 7ee921c6f6311729d12a10e94e84a5403bdaa0b9e70f291bcf5027db3f8d7ecb.

## Rejestry
Wykonana kontrola JS pięciu plików JSON na przypiętej migawce (katalog i cztery rejestry), 735/735 zgodnych ścieżek w każdym, schema_version 1, 0 duplikatów ścieżek, braków, nadmiarów i złych właścicieli. Dodatkowo odczyt GitHub Contents katalogu chapters/pl/differential_algebra na dokładnej migawce: 19 rzeczywistych blobów. M, E, CI, PDF i inwentarz zgodne z rzeczywistym źródłem 19/19, statusy verified/E3/pass/pass 19/19, brak unknown w linkach M/E DA. Natywny walidator Python na pełnym checkoutcie nadal osobna bramka. Lokalny git ls-remote niedostępny z powodu DNS.

Rozszerzono istniejący read-only workflow audit-registry-view o obsługę osobnego markera CI oraz sprawdzenie tożsamości żądania istniejącym validate_ci_request.py. Commit 925e87efb5b8d3a9fc9125797a5c162c399af87b, run 48774351139 queued w chwili odczytu. Nie zmieniono algorytmu widoku ani kryteriów odbioru.

## Produkcyjny resolver
735 dokumentów, 18464 etykiety, 23915 rozwiązanych wystąpień (128 aliasów, 1778 external_resolved, 4 included_resolved, 22005 resolved), 0 nierozwiązanych i niejednoznacznych, 1784 kwalifikowanych atlasref, 0 nieprawidłowych. Brak rozbieżności katalogu. DG 20/36, zakres importu niekompletny. 

NetworkX na graph_coverage.json z aktualnego ZIP. Kierunek użytkownik → właściciel. Zewnętrzna osiągalność liczona jako suma po wszystkich 19 DA, z odjęciem DA.

| Graf | Krawędzie | DA → zewn. | zewn. → DA | Przecięcie | SCC | Wieloelementowe SCC z DA |
|---|---:|---:|---:|---:|---:|---|
| Wszystkie | 3197 | 488 | 622 | 440 | 287 | 1 (420, DA-01–09) |
| Bez atlasref | 2338 | 34 | 22 | 0 | 503 | 0 |
| Tylko atlasref | 885 | 175 | 0 | 0 | 596 | 0 |
| Bez AA-25 → DA-09 | 3196 | 488 | 0 | 0 | 299 | 0 |

54 krawędzie wewnątrz DA, DAG. Jedyna bezpośrednia zewnętrzna krawędź przychodząca AA-25 → DA-09; semantyka rozliczona w partiach 27–28 (definicja/kontekst, nie powrotny dowód). Usunięcie tylko w grafie analitycznym, bez zmian źródeł. Wniosek o braku stwierdzonego jawnego cyklu dowodowego przez DA podtrzymany, nie twierdzenie o dowolnych niejawnych zależnościach.

## Aplikacja
request-identity SUCCESS, index-and-test FAIL wyłącznie na chart terminology: 2 wystąpienia „karcie” w AT-36, wiersz 1113, źródło kanoniczne i kopia sources/pl/algebraic_topology_candidate. Indeks, resolver, pokrycie grafu oraz upload dowodów SUCCESS; późniejsze testy Linux/Chromium i końcowy triage w tym jobie SKIPPED, nie PASS. Windows i reader-ui nadal in_progress; kompilacja lokalnego środowiska twierdzenia w pdfLaTeX i indeks obu platform SUCCESS. Nie zmieniono AT-36 ani historycznej kopii z uwagi na odrębny zakres właściciela AT. Pełny odbiór aplikacyjny pozostaje otwarty. AP po DA, bez ponawiania E3/DG-01.
