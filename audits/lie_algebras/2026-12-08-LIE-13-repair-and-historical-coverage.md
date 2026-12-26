# LIE-13 — audyt naprawczy i zachowanie historycznych dowodów (08.12.2026)

Wejściowy blob 8929ead0ee2f498d02ca8ac68e80f9a40a2706e2, historyczny AA-68 3189372249d8768dc9ea731fa3518d8e8cb35800, identyczność poza komentarzem potwierdzona w przeglądzie. 31 lokalnych zamian, commit ddb8b30d573e65c78ee93b35b84a938378c8ea6c; końcowy blob 2724674d68c5462a79866207f1c88cd988eea182. Nie zmieniono etykiet, metod dowodowych ani zestawu przykładów. R3/S3 osobno:

| Jednostka | R3 | S3 | Naprawa i kontrola |
|---|---|---|---|
| Kontekst i wstęp | doprecyzowano | defekt naprawiony | Stabilny odsyłacz zamiast AA-67, h_i, Phi, W jako grupa odbić na h*, działania i przestrzenie wagowe, liczby całkowite w K. |
| Definicja aa:def:lie-formal-character | defekt naprawiony | defekt naprawiony | Jawne elementy i nośnik, działanie dwuliniowe i jedynka, łączność i przemienność na bazie; rozkład wagowy i całkowitość, także V=0. |
| Izomorfizm Laurenta | doprecyzowano | defekt naprawiony | Formalne zmienne, indeksy z Z^r, rozszerzenie Z-liniowe i bijekcja baz. |
| Teza aa:tw:lie-character-operations | defekt naprawiony | defekt naprawiony | Jawne wspólne h, Delta, moduły, działania na sumie, tensorze i przestrzeni sprzężonej przed użyciem, niezmienniki i augmentacja. |
| Dowód działań | defekt naprawiony | defekt naprawiony | Dobrze określony tensor przez dwuliniowość i komutatory, przestrzeń sprzężona przez zmianę znaku i kolejności; zakres sumy tensorowej, krotności, przynależność korzeni do P z reprezentacji dołączonej, automorfizmy W i jedynka augmentacji. |
| Teza aa:lem:lie-character-triangular | doprecyzowano | defekt naprawiony | Zakres mu w P, współczynniki jako wymiary, ustalony kontekst. |
| Dowód trójkątności | defekt naprawiony | defekt naprawiony | Projekcje zachowują R(lambda), jawny iloraz każdej przestrzeni, argument z N przeniesiony na R, zachowanie najwyższej składowej. |
| Teza aa:tw:lie-character-basis | doprecyzowano | defekt naprawiony | Jawna wspólna h, Delta i odpowiadające P/P+/W. |
| Dowód bazy | defekt naprawiony | defekt naprawiony | Jawne E=P tensor R, zanurzenie P, niezerowy wyznacznik całkowity w obu ciałach; dobrze określona wysokość, zakres porównania w Z, nie w K; przynależność charakterów do niezmienników i zero; dyskretna eliminacja, skończona kombinacja całkowita i niezależność. |
| Teza aa:cor:lie-character-determines | doprecyzowano | defekt naprawiony | K, g, h, Delta, U,V jawnie ustalone, równość w tym samym pierścieniu. |
| Dowód jednoznaczności | bez koniecznej korekty | kontekst uzupełniony w tezie | Weyl i klasyfikacja, równe krotności przez niezależność, przypadek zera; zachowany dowód. |
| Przykład aa:prz:lie-character-sl2 | defekt naprawiony | defekt naprawiony | Standardowe generatory, h, omega, P, formalne x, odsyłacz do modelu 12, całkowite m,a,b,k,i,j; liczba indeksów z przecięcia przedziałów i obie gałęzie; b=0, a=0, izomorfizm zamiany czynników i zgodność działania. |
| Zakończenie | bez koniecznej korekty | bez koniecznej korekty | Algorytm warunkowy na znajomość charakterów prostych; nie zakłada wzoru Weyla. |

Kontrole statyczne: 7/7 etykiet zachowanych, 16/16 różnych celów ref jednoznacznych w odczytanych źródłach, stos środowisk zrównoważony. Bez pełnego resolvera i kompilacji. Zależności: 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994; 12 9bc75d67cb910f72920df49aa20a638275be8075. Historyczne CH-01–04 zachowane, nie uruchamiano ponownie; zmiany nie zmieniają danych ani metod rachunkowych. To audyt naprawczy, nie czysty odczyt ani formalna DK-01. Cztery dowody i jednostki ciągłe wymagają 2+1, przykład 1+1. Manifest do aktualizacji po stabilizacji; brak lokalnego checkoutu, wykonawczego P2, CI/PDF. M/E i inwentaryzacja do uzgodnienia z nowym blobem. Odbiór techniczny 10–12 odroczony do usunięcia blokady AA.
