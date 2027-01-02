# ANI1 — końcowy odbiór produkcyjny (31.12.2026)

Kandydat: ee75a782e22d2af07921134b75021ba1a92674cf, drzewo e4a6b758de66e0bd5f3f6f448d6dd2351cac664b na ITER6. 38 rozdziałów i wprowadzenie (39 aktywnych źródeł), 364 dowody, 176 przykładów, 1198 odsyłaczy (1040 wewnętrznych i 158 kwalifikowanych, 39 zewnętrznych właścicieli). Globalna macierz i raport spójności aktualne; rewalidacje 12/13 (notacja), 23/28 (końcowa pusta linia) i 17/38 (skład). Lokalne audyty E3/DG-01/S3/R3 rozliczone w raportach z aktualnymi blobami i zależnościami; nie powtarzano niezmienionych dowodów. Manifest i kopie robocze identyczne bajtowo z kanonicznymi źródłami.

## CI — 8/8 SUCCESS na ee75a78

- Nonarchimedean analysis I book 52947985813, 38/38 regresje, Reader 3/3, struktura 2/2, manifest, listingi, skład i kontrola logu.
- Canonical content index and reference checks 52947985912.
- Linear and control theory manifest validation 52947985620.
- Mathematical notation and terminology gate 52947985633.
- Polish mathematical terminology 52947985855.
- Sequential compactness terminology 52947985809.
- Grading and highest-weight terminology 52947985933.
- Chart terminology — mapa 52947985826.

Lokalne regresje 1 171 822 dokładne przypadki, 38/38 skryptów zaliczone. Routing 23/23, lokalne testy TCN Reader 3/3, synchronizacja 138 preambuł po aktywacji PASS. Pierwszy przebieg 7cc6ce9 zakończył się błędem brakującego SymPy, naprawiono jawnie na 4f63a28. Dedykowane CI 52945777952 SUCCESS, lecz kontrola składu ujawniła dwie osierocone końcówki (s. 138 i 316), dlatego przeprowadzono korektę techniczną bez zmiany matematyki i powtórzono końcowe CI.

Wspólne automatyczne bramki wyzwolone przy aktywacji obejmowały także starsze testy niezwiązane z ANI1: 52945508566 i 52945509509 zgłosiły nieaktualny licznik dowodów w teście AA13/AP05 (8 zamiast aktualnych 11). Źródła AP i test niezmienione przez ANI1, nie otwierano odrębnych audytów. Nie oznacza to pełnego odbioru całej biblioteki; wskazane powyżej osiem bramek właściwego kandydata ANI1 jest zakończonych SUCCESS.

## PDF

Artefakt ANI1-PDF 18323311415 z workflow 52947985813. ZIP SHA256 da9c226a042ff06a07a2a9cdfbdb00baab3a70868fc7f3459342f6887937bd97, PDF 316 stron SHA256 0461b57a4b15da320028788c9e55f890686a2eb9633b3ab5f5536e7d23b27a34. 1257 odsyłaczy wewnętrznych, 1217 nazwanych celów i 217 zakładek (39 zakładek rozdziałów z wprowadzeniem). Brak nieprawidłowych celów, tekstu poza stroną, przepełnień, niezdefiniowanych odsyłaczy, powielonych etykiet, brakujących znaków lub ostrzeżeń o zakładkach. Jedyna strona z <=10 liniami to zamierzona tytułowa. Wstępny produkcyjny PDF 4f63a28 obejrzano 316/316 na 20 arkuszach kontaktowych; po korekcie 311/316 stron identycznego renderowania i ponowna wizualna kontrola stron 8, 137, 138, 315, 316. Osierocone zakończenia usunięte bez zmiany liczby stron. Długi wpis spisu rozdziału 25 zbliża się do numeru strony, nie nachodzi na niego.

Pełny PDF dostarczony użytkownikowi na jego bezpośrednią prośbę 31 XII o 11:35 CET. Rejestry przyrostowe pozostają oddzielnym etapem.
