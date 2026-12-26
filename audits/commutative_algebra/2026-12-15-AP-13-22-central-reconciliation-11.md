# AP-13–22 — wspólny kandydat centralny 11

Data: 2026-12-15. Rewizja bazowa ITER6 8f784864d1ddb236bab7c168df871d3a812da8f9, stos AP 2081e38aca206b38186059e829ba198c04391ef4, wspólny przodek 44bea9c214e9d0ac70f2feb80f501c518e4af1d3. Wykonano porównanie pełnych drzew Git (bez obcięcia listy), wraz z trybem i typem obiektu, nie ograniczone do 300 plików zwracanych przez compare.

374 ścieżki zmienione centralnie i 164 w stosie; 6 wspólnych ścieżek, 368 wyłącznie centralnych, 158 wyłącznie AP. Nie ma wspólnej zmienionej ścieżki źródła matematycznego, mastera, manifestu, aliasów ani pliku testowego. Po zbudowaniu wspólnego drzewa 12bec01bb3c1baf0cef3efe25e3dc54e81c271c9 potwierdzono wszystkie 368 centralnych i 158 AP obiektów identyczne (sha, mode, type), brak niezamierzonych zmian poza sześcioma rozstrzygniętymi ścieżkami. Uwzględniono także przyrost ITER6 w toku pracy: dwa commity RTPC, 2 ścieżki rozłączne z AP. Zmiany AP wobec ITER6: 139 nowych ścieżek, 25 modyfikowanych, bez usunięć.

## Rozstrzygnięcie sześciu wspólnych plików
- books.json: zmiana centralna wyłącznie complex_analysis_i, stos wyłącznie commutative_algebra; zachowane oba rekordy. AP 22/22, AZ I 34 rozdziały na przypiętej bazie.
- audit_registry.json: rozłączne zmiany książek (centralnie AT, RTPC, AZ I; w stosie AP i trzy tomy ALG), scalone rekordy bez awansu statusów.
- example_detail_audit.json, global_detail_audit.json, global_library_inventory.json: wspólna książka ALG-I, ale rozłączne rekordy rozdziałów (centralnie ALG-06/10, AP ALG-04); pozostałe zmiany książek rozłączne. Scalanie trzystronne po identyfikatorze książki i ścieżce rozdziału, bez nadpisywania historycznych odbiorów. Porównanie zbiorów ścieżek książek i czterech rejestrów: 4/4 zgodne, zero brakujących i nadmiarowych ścieżek. W E aktualizacja catalog_blob do rzeczywistego blobu wspólnego katalogu 94d7a01ea29d2cae1ea78d55941d3c3c754b966a po potwierdzeniu zgodności zbiorów; nie oznacza nowego odbioru E. Historyczne metadane migawek zachowano.
- docs/pl/plan_geometrii_algebraicznej.md: obie strony dopisały treść do identycznego wspólnego dokumentu; zachowano oba sufiksy (centralny, następnie AP).

PR #54 na odczycie pozostaje open/dirty; nie modyfikowano go i nie zamknięto. Wspólny kandydat na osobnej gałęzi, rodzice: przypięty ITER6 oraz pełny stos AP-13–22. Nie nadpisano żadnego źródła innych skryptów. Bez ponawiania matematyki, E3/DG-01 i kompilacji.

## Bramki
Lokalny preflight AP-22 na 05ce9694: 20/20 migracji, dokładny graf 1/1, trzy manifesty, zakresowy resolver 1175/1175, 0 nierozwiązanych. Nie jest to dowód wykonawczy dla zmienionej centralnej bazy. Wspólna gałąź wymaga jednego odbioru CI/PDF AP oraz zmienionych tomów ALG (I, II, III — stos AP-13–22), manifestów i resolvera na przypiętych wejściach; wykorzystać lokalne świadectwa na identycznych wejściach. Klasyfikacja metadanych skanu i formalizacja pozostają otwarte. Nie scalać ITER6 przed końcowymi bramkami i sprawdzeniem aktualnej bazy.
