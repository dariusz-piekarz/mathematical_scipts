# AT — konsolidacja, etap 11: punktowa rewalidacja AT-00–08
2026-12-08. Źródła 3b0a80547fa52fd346b1f41fd88768517c1e3b82. Bez ponownego audytu niezmienionych dowodów i przykładów.

## Wyniki CI
47942646372 PASS (globalne CI, pełna kompilacja), 47942646344 PASS (migracja i PDF), 47943631871 PASS (kanoniczny resolver). Resolver: 32 rozdziały, 956 odsyłaczy wychodzących i 62 przychodzące; 835 resolved, 178 external_resolved, 3 alias_resolved, 2 included_resolved. Zero błędów i zero niejednoznacznych zewnętrznych odsyłaczy z kandydatami TOP w zakresie raportu. PDF artefakt 16114833885, wizualny odbiór aktualnej wersji otwarty.

## Porównanie blobów
Odczytano pełne różnice siedmiu zmienionych rozdziałów z odebranymi źródłami E3 i DG-01; oba rejestry mają te same historyczne bloby dla AT-00–08. 2 źródła niezmienione. Porównanie: 1/1/8/1/3/4/4 grup różnic w AT-00/02/04/05/06/07/08. Weryfikacja hipotez i celu GT-03::thm:topog-sklejanie-domkniete na blobie 0a54f9566d13b77080081455128136ff00e2b864: skończone pokrycie domknięte, zgodne ciągłe ograniczenia, dowód przez skończoną sumę przeciwobrazów domkniętych. Nie stwierdzono zmiany matematycznej wymagającej ponownego pełnego audytu E3/DG-01.

- AT-00: 47f6e7d8f59a0abc2b114d61bb11991818e84b26 -> af0668b25e4e7d6dbc966666d1d6fba76bd3ce78. Aktualizacja zakresu i numeracji po dodaniu AT-17; bez dowodów i przykładów.
- AT-01: 0105de9aa9e49163ae1c6035e6f41b8c7fb2cf90 -> 0105de9aa9e49163ae1c6035e6f41b8c7fb2cf90. Blob identyczny z odebranym; nie ponawiano odczytu dowodów.
- AT-02: 69d9dd642d3a91b2a6b6658116cee357b7777a6f -> 8dc1e70c99d47b034fc27f3aadfafbc31463f3d1. Jedna nowa etykieta w istniejącej definicji wolnej prezentacji; dowód podgrupy wolnej dowolnej rangi sprawdzony punktowo: największy indeks skończonego nośnika, wybór generatora d_i, zakończenie redukcji przez dobre uporządkowanie.
- AT-03: 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1 -> 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1. Blob identyczny z odebranym; nie ponawiano odczytu dowodów.
- AT-04: 2e080724ae143e5f8b4e33b263ef2477f37d8011 -> c121a2d27a0a95276f4cfdc0dbe512fd38261c2f. Wydzielono istniejący dowód liczby Lebesgue'a w lemat bez zmiany hipotez. Dodatnia delta to minimum skończonej rodziny promieni; trójkątna nierówność zapewnia zawarcie zbioru w podwojonej kuli. Skończone pokrycia domknięte przy sklejaniu homotopii, podniesień i retrakcji spełniają GT-03.
- AT-05: 2370b297ad4a2e0351d371fddbe26125bbf408d0 -> 42ddcff91f02a599ad1d6c18f847254cea8a827f. Jedynie odsyłacz do liczby Lebesgue'a dla zwartego sympleksu Delta^n; argument małych łańcuchów i przykłady niezmienione.
- AT-06: e29201d1235449b53bb754c635a94b369a58175e -> e4e8fee73a5edffeaa50fbe308e8e6fb59e60416. Trzy doprecyzowania sklejania: połówki kostki, podzbiory wyznaczone przez rho oraz kołnierz z a_t>=1/2; wszystkie pokrycia skończone i domknięte, zgodność na częściach wspólnych pozostaje udowodniona.
- AT-07: 981ef2e6018ca22f7bcc2a867d9fcf0d45a0fd18 -> a186c4026ff3b0f15a9a78bd763bab9709914a7c. Cztery odsyłacze: liczba Lebesgue'a dla odcinka i kostki, sklejanie nad skończonymi domkniętymi przedziałami i kostkami. W rodzinie podniesień nie zakłada się metryzowalności całej przestrzeni parametru Z; stosuje się zwartość odcinka i otoczenia punktu z_0.
- AT-08: 4d21d81f7bc6e4206c7dbaf5c1a4a5ba5f62f107 -> a0b3aa521a2b6eba7f6ddd57062f4decd47dc606. Trzy odsyłacze do istniejącego dowodu wolności podgrupy w AT-02 oraz nowa etykieta sekcji współczynników uniwersalnych. Wykorzystywana wolność B_{n-1}, F_1 oraz rozszczepienie kompleksu są poprawnie uzasadnione; bez zmiany rachunków.

## Status
Lokalna rewalidacja różnic 9/9 (7 zmienionych, 2 niezmienione). Uzupełniono pola consolidation_revalidation w E3, DG-01 i inwentaryzacji; w inwentaryzacji aktualne source_blob. Zachowano formalne reviewed_blob historycznych odbiorów do czasu końcowego odbioru technicznego i wizualnego; nie deklarujemy pełnego aktualnego formalnego PASS na podstawie samego CI. TeX niezmieniony. Scalenie i pełne uzgodnienie zależności między gałęziami pozostają otwarte. Następnie AT-09–16.
