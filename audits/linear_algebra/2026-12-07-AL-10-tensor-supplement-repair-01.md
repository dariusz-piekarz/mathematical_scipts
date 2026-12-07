# AL-10 — audyt naprawczy uzupełnień tensorowych (07.12.2026)

Migawka 6c58c73a11f80814a4a9172c389266c8fbad139b. Szkic wejściowy d3b4c757057f5a36f93d3104ab1b6bd114b5ed87, aktywny AL-10 91f14ea934623c83a80989c2553ced96b55fa759; AL-06 c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508, AL-07 a46d4d5447752bef389a711697654c8de3bd95e0.

## Odczyt 3/3 sekcji, 4/4 dowodów
1. Wektoryzacja: prawidłowe indeksy i kolejność czynników, rozmiary sr×nm; doprecyzowano dziedzinę i porządek wierszowy. Puste wymiary obejmuje dowód.
2. Niezmienniki Kroneckera: uzupełniono tożsamość przeplatającą z zamianą czynników, uzasadnienie rozdzielenia znaków i sumy Leibniza oraz odsyłacze do AL-06. Wzory skalarne rozciągają się na zerowe wymiary z konwencją pustego iloczynu; równoważność odwracalności wymaga dodatnich rozmiarów.
3. Ślad częściowy: jawna dziedzina obu map i kwantyfikacja wzoru bazowego; dopisano dwuliniowość mapy tensorowej i odniesienia do jednostki tensorowej oraz liniowości śladu. Jednostki macierzowe dają bazę również w przypadku pustej rodziny.
4. Rachunek śladów częściowych: sprawdzono trzy równości na generatorach, oba indeksy macierzowe i przypadki zerowych wymiarów; cykliczność śladu odsyła do kanonicznego twierdzenia AL-07 zamiast powtarzać dowód. Rozbito szeroki wzór macierzowy.

## Umiejscowienie i kontrola strukturalna
Sekcja wektoryzacji po sekcji o przestawianiu czynników i łączności, przed wieloma czynnikami (usunięcie zależności do przodu od zamiany); dwie sekcje o śladzie częściowym po kontrakcji, przed podsumowaniem. Wirtualna integracja bez zapisu aktywnego pliku: 9 nowych etykiet, 12 różnych celów odsyłaczy; brak kolizji z AL-10, brak nierozwiązanych celów w AL-06/07/10, brak odsyłaczy do przodu w tym zakresie. Bilans środowisk PASS. Nie jest to globalna kontrola etykiet ani kompilacja.

Audyt naprawczy 3/3 sekcji zakończony. Wszystkie 4 dowody wymagają odczytów stabilizacyjnych 2+1 na poprawionej wersji; przykładów nie dodano ani nie przeliczano, oczekują na wyraźną akceptację. Aktywny TeX, manifest i rejestr formalny pozostają niezmienione; CI/PDF nie uruchomiono.
