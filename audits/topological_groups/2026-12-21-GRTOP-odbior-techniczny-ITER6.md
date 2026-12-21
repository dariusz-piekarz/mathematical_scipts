# GRTOP — odbiór techniczny i migracja ME-23 względem ITER6

Data: 2026-12-21. Gałąź robocza 349513016831aec8a623e571df79a7f9742195fd; baza ITER6 828fd8b312cd568984a9eedad319bcddb265cf1b. Lokalny wynik próbnego scalenia: 5f47b31496bd3539feacdf0c20bfc9e60bca626a, drzewo 5e61ce2afd9d3d4e1f7906e1b46230811b7131e3. Bez zmian na ITER6, bez PR i bez formalnego awansu statusów.

## Wyniki na próbnym scaleniu

- Git scalił wejścia bez konfliktów, 67 zmienionych ścieżek w porównaniu z bazą. Oba manifesty zgodne. 30 testów ME/GRTOP oraz 74 testy routingu przeszły.
- Oficjalna bramka lokalna z dwoma pełnymi indeksami kanonicznego źródła: PASS dla zakresu, odsyłaczy i terminologii; 823 dokumenty w zakresie, 0 regresji odsyłaczy i 0 blokujących uwag terminologicznych. Wszystkie 40 aliasów ME-23 mają cele w GRTOP-07. Bezpośrednie odczyty grafu: GT-24 (1), HA-25 (7), ME-20 (1), ME-21 (1), RTPC-12 (1) — wszystkie 11 wiąże się z GRTOP-07.
- Testy Reader na niezmienionym kandydacie: 2 przeszły, 1 wykazał brak etykiety grtop:ex:ilorazy-r w indeksie testowym eksportu. Produkcyjny indeks zawiera GRTOP-03, ale test wybierał tylko GRTOP-02, 04 i 05 jako lokalne zależności GRTOP-07. W próbie z dodanym GRTOP-03 wszystkie 3 testy przeszły. Próba nie zmieniła gałęzi roboczej.
- Kompilacje na kandydacie: GRTOP 61 stron, sam GRTOP-07 23 (5 poprawnie zaimportowanych etykiet spoza rozdziału, 40 etykiet własnych), ME 196, GT 189, DT 263, HA 302, RTPC 421, AF 102, AM I 368. Brak nierozwiązanych odsyłaczy i powielonych etykiet. GRTOP i izolowany rozdział bez przepełnień; w HA 5 ostrzeżeń o przepełnieniu poza zmienionymi fragmentami (HA-05:643, HA-09:223–235, HA-11:344–361, HA-17:728, HA-20:685–692). To obserwacja z kandydata, nie wynik porównania ostrzeżeń z identycznym przebiegiem bazowym.
- Odczyt wizualny próbki GRTOP: okładka, spis treści, środek tomu, strona normalizacji i strona indeksu; bez zauważonego obcięcia ani kolizji w tej próbce. Na okładce wciąż widnieje znacznik szkicu do recenzji. Nie deklarowano przeglądu wszystkich stron ani pełnej kompilacji wszystkich 38 tomów.

## Otwarte przed centralnym odbiorem

1. Naprawić fixture eksportu, dodając GRTOP-03 i asercję na import odsyłacza; usunąć jedną końcową spację w raporcie GRTOP-05-S3-R3 (wynik git diff --check).
2. Router rozpoznaje wszystkie ścieżki, ale wysyła wszystkie 38 tomów do kompilacji z powodu shared/pl/distribution_theory/33-splot-na-grupach.tex. Wyszukanie dokładnej ścieżki i nazwy pliku pokazało wpis źródła historycznego w katalogu migracji DT, bez bezpośredniego włączenia tego pliku w aktywnych książkach. Przed zawężeniem kolejnym krokiem jest udokumentowanie wpływu tego jednego pliku i test routingu z zachowaniem pełnej walidacji odsyłaczy dla zmienionego parsera. Nie wyłączać zachowawczego zachowania dla innych ścieżek shared/pl.
3. ITER6 przesunął się w czasie kontroli do 3faf4d786cf125f6e5e55936657e3d5bf47142c9. Jeden nowy commit obejmuje m.in. źródło HA-23, plan HA i rejestry szczegółowości. Sprawdzono próbne scalenie z tym stanem: bez konfliktów, drzewo f6ae29e43516c6e9fd0c398410a27c4f8f756118. Nie przypisujemy temu drzewu wyników PDF ani walidacji z poprzedniej bazy. Po poprawkach odświeżyć zakresowe dowody na aktualnym kandydacie, bez ponawiania matematyki GRTOP.
