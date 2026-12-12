# AA-13–16 — naprawy R3/S3 i jednorazowa rewalidacja

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście 720d98b0d2f07fc1f24b12efdf44ad98b3a77561. Diagnostyka 56c11d9fa74e8ebabb1c258eb6615089236b2170 (blob e5846be5c4be755ca2144d751ea41008ab4ed6b8). Oba rejestry na wejściu potwierdzają E3 i verified dokładnie na wszystkich czterech blobach diagnostycznych. Stosujemy AGENTS.md §5.1: jedna lokalna rewalidacja po naprawie, bez ponawiania historycznych E3/DG-01 i bez stabilizacji 2+1/1+1.

| Rozdział | Blob uprzednio odebrany | Blob końcowy | Commity źródłowe |
|---|---|---|---|
| AA-13 | b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 | 8745f0b833ee65bba44655ce8f905f966d85a425 | 3d8ef0c7cf387cbde192504c5ef91cb6835d0321 |
| AA-14 | 68b8a9a6a5e45767d19f72b2d3af2e955952ac21 | d84ca5e5115dc8455d5a306845e085b260f85e7e | cdc5dcb35d54635f5d4fb896fff7f8554c32176e, 939cde27928925afb1b958a1cb921fc367f7fc07 |
| AA-15 | 466b858b938d36245160d3d6e019f0d8878e2d1d | 19bf1b22781d3e440d7963e5824959e8530512a3 | 81e6d64b6290dfa89e5781a24699c7f5563781f2, fee30d2ff952e779a43964956f538b4ae689642e |
| AA-16 | c0ccd6903a604d28fa98c2e536dae5643c2561ef | a814f9d6e56f33f7d7f580702c134fde3919cf07 | a60e65c04c886896b693fa24e1b76a3a77007dc5 |

## Lokalny odczyt zmienionych jednostek

PASS oznacza usunięcie konkretnego zgłoszenia i sprawdzenie dalszej poprawności matematycznej zmienionego zakresu, nie nowy pełny audyt DK-01. Zakresy wierszy odnoszą się do odczytu na a60e65c04c886896b693fa24e1b76a3a77007dc5, chyba że podano późniejszy commit. W AA-14 i AA-15 późniejsze lokalne poprawki przesunęły dalsze wiersze.

| ID | Odczyt | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| AA13-01 | 138–211,229–255 | PASS | PASS | Podmoduł, współrzędny lewy moduł R^r i standardowe wektory, r=0 osobno. Indukcja, przeciwobraz, surjekcja i prezentacja nadal poprawne. |
| AA13-02 | 257–275 | PASS | PASS | Dokładność i moduł zerowy jawne; torsja Z/6Z odróżnia go od regularnego modułu Z. |
| AA13-03 | 280–349 | PASS | PASS | Usuwanie zerowych generatorów i renumeracja obu rodzin przed określeniem stopni; D istnieje. Redukcja kończy się zerem albo obniżeniem stopnia, nie przypisuje stopnia zeru. |
| AA13-04 | 351–367,407–430 | PASS | PASS | n całkowite, n=0 oznacza R, indukcja. Podpierścienie K[t] i działanie przez mnożenie; wykładniki całkowite nieujemne, rozkład według parzystości b zachowany. |
| AA13-05 | 457–527 | PASS | PASS | Dodatni całkowity wykładnik w definicji, homomorfizm do K[x]/(x²) ma wskazane jądro i obrazy; warunek pierwotności przenosi się na przedstawicieli. |
| AA14-01 | 18–27,282–368; na fee30d2 282–302,305–371 | PASS | PASS | Dodatnie indeksy, kompletna lista różnych ideałów maksymalnych, potęga zerowa ideału. Przy review uzupełniono r=1 w dwóch zastosowaniach CRT; tylko poprawione zastosowania sprawdzono ponownie. |
| AA14-02 | 182–211,370–409 | PASS | PASS | Klasy stałych i t, jednoznaczna postać elementów; ideał w ilorazie. R=Z/12Z jawne, odwrotność CRT na dowolnych reprezentantach dobrze określona. |
| AA14-03 | 410–455,511–564,632–658 | PASS | PASS | IM jako zbiór skończonych sum i podmoduł. W obu wersjach Nakayamy grupowanie współczynników w ideale oraz przejście do ilorazu nadal poprawne. |
| AA14-04 | 568–603 | PASS | PASS | Działanie R/m na M/mM i niezależność obu przedstawicieli; d=0 i pusty układ. |
| AA14-05 | 660–692 | PASS | PASS | F=Frac(K[x]), R jako podpierścień i podmoduł, działanie na F/R, n,N całkowite nieujemne; kontrprzykład nadal poprawny. |
| AA15-01 | 93–111 | PASS | PASS | K ciało, jednostki macierzowe jawne; wcześniejszy rachunek potwierdza właściwą stronę ideałów. |
| AA15-02 | 150–230,248–271 | PASS | PASS | Kanoniczna mapa izomorfizmu i całkowite indeksy jednostek, macierz jednostkowa. Rachunki idealowe i centrum zachowane także n=1. |
| AA15-03 | 289–327; na fee30d2 301–328 | PASS | PASS | Typy argumentów w R^op i działanie na M; istniejący dowód zachowany, dodano kierunek odwrotny do dowodu zamiast powtarzać argument w sformułowaniu. Równość (ma)b=m(ab) i zgodność homomorfizmów. |
| AA15-04 | 330–392 | PASS | PASS | Rodziny o skończonym nośniku, [g], równość, splot po nośnikach. Dowód aksjomatów i przemienności nadal poprawny. |
| AA15-05 | 330–354,428–481 | PASS | PASS | Skalary i centralne zanurzenie K, reprezentant zerowy lub stopnia <n, zakres j, osobne u i v w dwóch charakterystykach; rachunki zachowane. |
| AA15-06 | 484–573 | PASS | PASS | W(X), skończone rodziny, słowo puste, zanurzenia K i X. Własność uniwersalna i iloraz przez komutator nadal poprawne; różne litery i nieujemne całkowite wykładniki. |
| AA16-01 | 119–147,165–213 | PASS | PASS | Typy Hom, działanie skalarne; moduł ilorazowy określony przed pierwszym izomorfizmem, niezależność reprezentanta i argument jądro/obraz zachowane. |
| AA16-02 | 243–261,289–301,362–386 | PASS | PASS | Zbiory indeksów, wektory w odpowiednich modułach, typy d,p, nośniki, przypadek pustej rodziny; konstrukcje współrzędne zachowane. |
| AA16-03 | 388–489 | PASS | PASS | Typy modułów i map w krótkim ciągu; zgodność izomorfizmu z i,p zapisana równaniami. Dowód przez przekrój/retrakcję i kontrprzykład nad Z zgodne z nowym zapisem. |
| AA16-04 | 540–600,829–908 | PASS | PASS | R/L jako lewy moduł, typy prostych modułów jako zbiór klas maksymalnych właściwych ideałów lewostronnych, liniowość f. Dowód Jordana–Höldera posługuje się ustalonym zbiorem typów. |
| AA16-05 | 806–827,910–918,962–996 | PASS | PASS | M przed użyciem długości, indeksy warunków łańcucha, rozkład półprosty i skończony/pusty przypadek. Argument długości przez szeregi zachowany. |
| AA16-06 | 1060–1079,1099–1116 | PASS | PASS | K ciało, działanie regularne, P jako składnik modułu, typ h i znaczenie lewego modułu regularnego. Rachunki macierzowe bez zmiany. |

22/22 zgłoszeń pierwotnych z poprawkami i lokalnym odczytem. Dwa dodatkowe lokalne doprecyzowania AA-14 i AA-15 podczas odczytu zapisano i sprawdzono na końcowych źródłach, nie resetowano pozostałych jednostek. Dwie próby zapisu AA-16 zakończyły się przed wykonaniem z powodu błędu składni skryptu pomocniczego (interpolacja literału TeX); trzecia poprawna, z kontrolą wejściowego bloba, nie doszło do częściowego zapisu. Na fee30d2ff952e779a43964956f538b4ae689642e porównanie sekwencji label/begin/end z wejściem: zgodne 4/4 rozdziały, 107 etykiet (21+25+25+36). Nie dodano nowych etykiet. Nie uruchomiono CI/PDF, nie zmieniono manifestów ani formalnych rejestrów; wcześniejsze merytoryczne E3/DG-01 zachowano, techniczne wejścia rozliczyć zbiorczo. Brak nowego formalnego pełnego DK-01.

Globalnie 92/145 pierwotnych zgłoszeń z zastosowanymi naprawami. Następna partia AA-17–20 (20 zgłoszeń); naprawa i jeden lokalny odczyt.