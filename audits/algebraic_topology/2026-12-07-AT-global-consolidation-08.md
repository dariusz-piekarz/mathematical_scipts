# AT — konsolidacja, etap 8: regresje, C11 i zgodność migracji

Stan wejścia 4176cebc47b3d3efa4ae09db6f57575552aa4b9b. TeX i test 7de122ab910e7e0ab40211c4913d4363f793229b; metadane i bramka migracji 623449815f49f39fb93686630955cffe358a07fb.

## Regresje
CI 47939492202: źródłowy audyt globalny PASS (846 odsyłaczy, zero błędów i ostrzeżeń), regresje 219 testów, 5 FAIL. Trzy dotyczyły zapowiedzi późniejszych rozdziałów w testach ograniczonych do wcześniejszych tomów, jedna rozróżnienia mapy współrzędnych i odwzorowania w AT-21, jedna liczby odsyłaczy TOP-18 -> DG-16 do otoczenia tubularnego. Zmieniono odsyłacze porównawcze w AT-16/19/24/25 na kwalifikowane atlasref z kanonicznym TOP. W AT-21 poprawiono określenia współrzędnych i parametryzacji. W teście grafu dodano ścisłe oczekiwanie dwóch odsyłaczy, ponieważ pierwszy jest mostem tematycznym, drugi przesłanką w dowodzie. Zachowano wszystkie etykiety, nie wyłączano testów.
CI 47939492215: preflight zatrzymał się na nieaktualnym blobie kandydata AT-17. Zachowano historyczny blob w original_migration_blob, aktualne nazwy 28 etykiet kandydata w current_label_names oraz aktualne bloby 14 przesuniętych rozdziałów. Wszystkie 201 historycznych etykiet zachowane; 402/402 historycznych kluczy aliasów zgodne z planem. Jedna dodatkowa etykieta w przesuniętych rozdziałach (AT-26 thm:at-ehresmann) zapisana oddzielnie od etykiet historycznych; bramka sprawdza dokładną sumę obu zbiorów i nie przypisuje nowej etykiecie fikcyjnego aliasu.

## C11 i C06
AT-24: kanoniczny prefiks KAT zgodny z module_id w latex_parser; sprawdzono 6 celów KAT-24/25 (derived-well-defined, derived-les, acyclic-resolution, derived-category, total-derived-functor, derived-functors). Odsyłacze do AT-28 mają status porównawczy. Wdrożenie C11 zakończone; niezależna weryfikacja źródeł zewnętrznych Iversena/Holsteina oraz pełny resolver aplikacji pozostają otwarte. C06: nie potwierdzono kompletnych wewnętrznych dowodów czterech wejść symplicjalnych. Zachować jawne przyjęcie wyników, nie dopisywać pełnych dowodów bez rozszerzenia zakresu. C06 pozostaje częściowe do ostatecznego ustalenia źródeł.

## Aktualne CI (stan odczytu)
- 47940095889 (7de122a): audyt źródłowy, testy audytora i regresje topologiczne PASS; instalacja TeX w toku, kompilacja niepotwierdzona.
- 47940200745 (6234498): preflight migracji i globalny audyt strukturalny PASS; kompilacja PDF w toku.
- Nie wykonano scalenia, pełnego globalnego audytu logicznego, ręcznej inspekcji PDF ani formalnej rewalidacji zmienionych wpisów E3/DG-01. Historyczne zaliczenia zachowano, nie deklarujemy aktualnego formalnego PASS dla zmienionych fragmentów na podstawie samych testów.

Wdrożenie 13/15 grup (C06 częściowe, C15 otwarte). Następnie kontrola C06 i grafu semantycznego zależności, następnie odbiór techniczny i uzgodnienie gałęzi. Nie powtarzać pełnych audytów niezmienionego materiału.
