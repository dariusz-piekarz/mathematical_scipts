# AP-07 — pokrycie DK-01 i granica migracji, partia 06

AP-owner; nieaktywny szkic. Wejście 7eca87fc6424ea795df5e7354725d768a130ac24, wyjście 65a88b9cf166cad7f943664ca1cd16389f6f3db9, commit a51c1781a16c11aef4269c94b79887b42d6fdc6f. AGENTS i plan odczytane. Wykorzystano wcześniejsze odczyty i raporty partii 01–05 zamiast ponawiać odebrane dowody i rachunki. Sześć lokalnych uzupełnień odsyłaczy/przypomnienia oznaczenia Frac przed pierwszym użyciem, bez zmiany argumentacji matematycznej. Odczyt po zapisie identyczny, 660 wierszy, 19 etykiet, 9 dowodów, 7 przykładów, 13 ref i 8 atlasref, zbilansowane środowiska.

## Pokrycie jednostkowe R3/S3

Zakresy na blobie wyjściowym; tabela rozlicza kompletność twierdzeń i konstrukcji, korzystając z udokumentowanych odczytów i lokalnych napraw. Nie jest kolejnym pełnym audytem dowodów.

| Jednostka / wiersze | R3 | S3 | Podstawa |
|---|---|---|---|
| Kontekst i motywacja 8–28 | PASS | PASS | wspólna jedynka, kontekst wieży i modułu, B/A jako rozszerzenie, jawne odsyłacze TG-01 i AA-11 |
| aa:def:integral-element 29–41 | PASS | PASS | n dodatnie, suma, m nieujemne, pusta suma, przypadek zerowego pierścienia |
| aa:prz:integral-sqrt 42–56 | PASS | PASS | Z w R, Q, równania moniczne i typy elementów; historyczny rachunek |
| aa:lem:integrality-determinant 57–114 | PASS | PASS | trzy warunki, M tylko A-podmodułem B, r>=1, macierz nad B, jedynka; odczyty 03/04 |
| aa:tw:integrality-transitive 115–157 | PASS | PASS | wieża, skończona podalgebra współczynników, iloczyny generatorów |
| aa:tw:integral-finite-type-finite-module 158–189 | PASS | PASS | b_i w B, m>=0, m=0, redukcja potęg, nie zakłada wolności |
| aa:prz:integral-infinite-extension 190–220 | PASS | PASS | F2 i domknięcie algebraiczne, m i m0 całkowite, istnienie TG-02; bez ponownego rachunku |
| Leżenie nad i kontrakcja 222–225 | PASS | PASS | typy obu ideałów, przeciwobraz przez zanurzenie |
| lem:field-integral 226–244 | PASS | PASS | wspólna jedynka, L ciało, r niezerowe, suma o nieujemnych wykładnikach; odczyt 04 |
| aa:lem:integral-maximal 245–294 | PASS | PASS | q pierwsze, kontrakcja pierwsza, homomorfizm ilorazów i obie implikacje; odczyt 04 |
| aa:tw:integral-lying-over 295–345 | PASS | PASS | S, lokalność z AP-02, injekcja nawet przy dzielnikach zera, niezerowa lokalizacja, kontrakcja |
| aa:tw:integral-going-up 346–373 | PASS | PASS | r>=0, obie rodziny w odpowiednich pierścieniach, ilorazy i ścisłość |
| aa:tw:integral-incomparability 374–401 | PASS | PASS | wspólna kontrakcja, dziedziny ilorazowe, przypadek n=1 rozliczony w 05 |
| aa:tw:integral-finite-fibers 402–501 | PASS | PASS | m i r dodatnie całkowite, ciało reszt, tensor i jego mnożenie, obie mapy, skończony wymiar, CRT dla r>=2, iloraz dla r=1 |
| aa:uw:integral-fibers-finite-module 502–509 | PASS | PASS | odróżnienie całkowitości od skończoności modułowej |
| aa:prz:integral-gaussian-five 511–551 | PASS | PASS | Z[i], F5, dwie jawne surjekcje i kontrakcje |
| aa:prz:integral-gaussian-three 552–580 | PASS | PASS | homomorfizm wielomianowy, iloraz i kontrakcja, historyczny rachunek |
| aa:prz:integral-gaussian-two 581–613 | PASS | PASS | (2)B odróżnione od (2) w Z, epsilon, jedyny ideał i kwadrat |
| aa:prz:integral-localization-failure 614–630 | PASS | PASS | Z w Z[1/2], niecałkowitość i brak ideału nad (2) |
| Domknięcie całkowite 632–638 | PASS | PASS | podpierścień zawiera A i jedynkę, zamknięcie na działania |
| Normalna dziedzina 639–645 | PASS | PASS | Frac(A), naturalne zanurzenie i odróżnienie normalizacji Noether |
| aa:prz:integral-nonexample 647–659 | PASS | PASS | rozszerzenie dziedzin, kanoniczne zanurzenie ciał ułamków, brak implikacji |

22/22 grup jednostek R3 i S3 na szkicu; pokrycie obejmuje 18 środowisk teorii/przykładów/uwagi i cztery zakresy tekstu ciągłego. Formalny E3/DG-01 i wpis produkcyjny nie nadane. Uzupełnienia odsyłaczy sprawdzone na rzeczywistych tezach: TG-01 aa:def:algebraic-element (7f5a40d32455edb3dd1958b3f1561892d33b8218), TG-02 aa:tw:algebraic-closure-exists (ffacce6e06954c0ab4a43cb297027befc0f6515f), AA-11 aa:def:fracfield (b8c48771938d580e89fa2ee156f26ee61efec402), AA-09 aa:tw:crt-ring (8942c64cfaeb7bff5570e19f5d1052242afff12d), AA-22 aa:tw:noether-normalization (c87712ec3e972fa36b1d9f7bfc748eefdb8eec7f), AP-02 aa:tw:localization-at-prime oraz aa:tw:prime-local-correspondence (8e3db6109456cea2e30f50360be24672cff09d8e), AA-18 aa:tw:tensor-commutative-module (5bf65800d31da64c174159418d994a9b58e75e5d). AA-22 jest odniesieniem porównawczym, nie przesłanką dowodu. Po migracji AA-22 do AP-08/09 należy zachować jego cel. Nie oznaczać statycznej kontroli jako produkcyjnego resolvera.

## Importerzy
Migawka a034b3779b6d43ca214174738a7888e85b4bf108: DA 19/19 i TG 16/16 źródeł odczytanych; brak trafień do etykiet AP-07 lub wskazanych celów AP-09 / AA-24. Trafienie DA-05 aa:ch:nonelementary-integrals z szerszego wzorca jest niepowiązane. Wraz z 57 źródłami AA/ALG/AP z partii 05: 92 sprawdzone rozdziały w dwóch przypiętych migawkach. Pozostałe skrypty i wykonawczy resolver nieobjęte skanem.

## Granica atomowej migracji
AA-24 blob 49e3e0dcebe71906fce364886758af8818248e56: 18/18 etykiet wspólnych ze szkicem, 5 pozostających w AA do AP-09:
- aa:cor:integral-dimension
- aa:tw:polynomial-krull-dimension
- aa:cor:finite-type-dimension
- aa:prz:integral-cusp
- aa:prz:integral-cusp-normalization

Nie usuwać całego AA-24 przy aktywacji AP-07. Zachować te pięć jednostek z pełnymi dowodami/przykładami (w.472–492 oraz 614–713 i 726–799 z uwzględnieniem dokładnych granic środowisk); odsyłacze do przenoszonego rdzenia kwalifikować do AP-07. Sprawdzić również nieetykietowany kontekst i definicje potrzebne reszcie. Zachować osiem historycznych celów ALG według mapy 02; lokalne ref do wycofywanych jednostek trzeba zastąpić kwalifikowanymi atlasref, dostosować tekst odsyłacza, pozostawić geometrię. Nie przekierowywać etykiet AP-09, dopóki ten rozdział nie jest aktywny. W jednym kandydacie: AP-07 aktywacja i master/katalog, wydzielenie AA-24, zastąpienie zduplikowanych jednostek ALG odsyłaczami z zachowaniem zastosowań, aliasy AA-24/AA-40 i ALG, manifesty, rejestry oraz testy regresji/resolver/PDF. Przed zapisem aktywnych AA/ALG potrzebne przekazanie zakresu zgodnie z przydziałem; nie wykonano tych edycji w tej partii. Going-down pozostaje opcjonalną propozycją, nie blokuje uzgodnionego zakresu.

Następnie: przygotować centralnego kandydata migracji i uzgodnić przydział zmian aktywnych AA/ALG, wykonać odbiór techniczny na przypiętych wejściach. Nie ponawiać DK-01 ani odebranych rachunków i dowodów przy zgodności materiału.
