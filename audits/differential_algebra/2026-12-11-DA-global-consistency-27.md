# DA — globalny audyt spójności, partia 27 (11.12.2026)

Migawka 792e1d7b1b0646a41dec53a99a4f4367aa239b33, produkcyjny run 48765993589 (#500), ZIP 16513746520, lokalnie obliczony SHA256 1348cf0cbbddeea300e50a84151ffc2021576cd94507f3a5b11780ff10a98bd2. Względem migawki partii 26 zmiany merytoryczne w AT-11; ponowny odczyt produkcyjnego grafu, nie założenie o niezmienności. 735 dokumentów, 18464 etykiety, 23909 rozwiązanych wystąpień, 0 nierozwiązanych, 0 niejednoznacznych, 1783 kwalifikowane atlasref i 0 nieprawidłowych. Run nadal FAIL, poza zakresem odbioru pełnej aplikacji.

## Graf i przekrój wszystkich jawnych ścieżek powrotnych
NetworkX na graph_coverage.json; kierunek użytkownik wyniku → właściciel. 3196 krawędzi, 287 SCC; jedyna wieloelementowa SCC z DA liczy 420 wierzchołków (DA-01–09), 1936 krawędzi. Osiągalność zewnętrzna z DA 488, do DA 622, przecięcie 440. Bez atlasref: 2338 krawędzi, 34/22/0, 503 SCC, zero wieloelementowych SCC z DA. Tylko atlasref: 884 krawędzi, 175/0/0, 596 SCC. Wewnętrzny graf DA-01–19 (54 krawędzie) jest DAG.

Jedyna krawędź z zewnętrznego rozdziału do DA to AA-25 → DA-09 (3 wystąpienia, zero atlasref). Jej usunięcie *wyłącznie z grafu analitycznego* daje 3195 krawędzi, 299 SCC, 488/0/0 i żadnej wieloelementowej SCC z DA. Zatem wszystkie jawne międzydziedzinowe cykle przez DA muszą korzystać z tej krawędzi. Nie wymaga to enumerowania wszystkich prostych cykli. Nie zmieniano źródeł.

## Znaczenie krawędzi na świadku z partii 26
- DA-09 → DA-05: w. 134 (wronskian, wynik dowodowy), 587 (definicja), 938 (analiza przykładu Airy'ego).
- DA-05 → DA-01: m.in. w. 503/506/538/586/736 (przestępność, stałe, reszty), 679 (definicja); rzeczywiste zależności merytoryczne.
- DA-01 → TG-01: w. 164, rozdzielczość w charakterystyce zero; przesłanka dowodowa.
- TG-01 → AA-17: w. 514, klasyfikacja skończenie generowanych grup abelowych w dowodzie cykliczności grupy multiplikatywnej ciała skończonego.
- AA-17 → AA-16: w. 8, prezentacja modułu jako ilorazu wolnego, kontekst merytoryczny.
- AA-16 → DG-05: w. 166, jawne porównanie po własnym dowodzie pierwszego twierdzenia o izomorfizmie modułów; DG-05 w. 1186 odwzajemnia porównanie.
- DG-05 → DG-04: m.in. w. 13/733/1059, kontekst i przykład modułu spinorów.
- DG-04 → LA-27: graf produkcyjny, jedna krawędź wyłącznie atlasref; w. 1899 źródła oznacza powiązanie tematyczne ze strukturą spinową (w tekście identyfikator LA-31). Nie jest przesłanką dowodu. Nie potwierdzono niezależnie konkretnego mechanizmu migracji identyfikatora w pliku aliasów; właściciel w grafie pochodzi z resolvera.
- LA-27 → AA-26: w. 402, macierzowa realizacja kwaternionów jednostkowych jako SU(2); przykład w. 404 i dalsze ma własny rachunek w algebrze Clifforda. AA-26 w. 435 odsyła odwrotnie jako porównanie, po czym podaje własne stwierdzenie.
- AA-26 → AA-25: m.in. w. 177 (klasyfikacja PGL2), 196 (modele grup obrotów), 218 (izomorfizmy ilorazów); zależność dowodowa.
- AA-25 → DA-09: w. 7 i 507 (odsyłacz do rozdziału, kontekst zastosowania), w. 486 (definicja aa:def:kov3-primitive). AA-25 w treści wniosku w. 483–490 przytacza pełny warunek prymitywności, a w. 493–503 dowodzi go niezależnie przez orbity i własną klasyfikację. DA-09 w. 71–90 podaje definicję bez zależności od twierdzeń AA-25; w. 92–116 przytacza klasyczny wynik zewnętrzny. Wszystkie trzy wystąpienia powrotne są definicyjne/dydaktyczne, żadne nie odsyła do twierdzenia DA-09. Właściciele i zakresy wyników zgodne: klasyfikacja typów izomorfizmu i długości orbit nie zastępuje list lokalnych algorytmu Kovacica.

## Wniosek
Jawne międzyrozdziałowe cykle dowodowe przez DA: nie stwierdzono; przekrój obejmuje wszystkie krawędzie powrotne, nie tylko świadek. Nie jest to dowód globalnej acykliczności wszystkich twierdzeń, w szczególności niejawnych zależności i wewnątrzrozdziałowych odwołań. 678 krawędzi z atlasref w dużej SCC nie było osobno audytowanych, bo przekrój wystarcza do rozstrzygnięcia jawnych cykli przez DA. Bez ponawiania historycznych E3/DG-01, bez zmian TeX, bez zmian statusów rejestrów. Następnie: kontrola niejawnych zależności powrotnych poza dotychczasowym słownikiem, w pierwszej kolejności AA-25/26 i pozostałe bezpośrednie cele DA, uzgodnienie DA-02 oraz rejestrów i aktualny CI/PDF. AP po zakończeniu DA.
