# AP-07 — DK-01 i mapa importerów AA/ALG/AP, partia 05

AP-owner; szkic nieaktywny. Wejście 5ed6cdc472840e5124bddac06fb811ecab17217b, wyjście 7eca87fc6424ea795df5e7354725d768a130ac24, commit 7ef42efec64e20347e106f49606263f9c8b55f36. Odczyt AGENTS i kampanii DK-01. Bez ponawiania historycznych audytów.

## Uzupełnienie brakującej kompletności
Dziewięć lokalnych zastąpień tekstu w sześciu zakresach, bez nowego twierdzenia lub przykładu. Kontrola odczytu po zapisie i zmienionych fragmentów:

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| Kontekst rozdziału | PASS | PASS | B/A jawnie oznacza rozszerzenie, nie iloraz |
| aa:def:integral-element | PASS | PASS | suma indeksowana, n=1 zapisany jawnie |
| aa:tw:integral-finite-type-finite-module | PASS | PASS | m nieujemne całkowite, generatory w B, m=0 obsłużone w zachowanym dowodzie |
| aa:prz:integral-infinite-extension | PASS | PASS | m dodatnie całkowite, m0 nieujemne całkowite; rachunek i dane przykładu bez zmian |
| aa:tw:integral-incomparability | PASS | PASS | wspólna kontrakcja bez niezwiązanego indeksu, n=1 daje 1=0, n>=2 sprzeczność z minimalnością |
| aa:tw:integral-finite-fibers | PASS | PASS | m,r dodatnie całkowite, dla r=1 kanoniczny homomorfizm ilorazowy zamiast odwołania do CRT dla r>=2 |

PASS dotyczy wskazanych napraw, nie nowego pełnego formalnego DK-01 ani DG-01. 655 wierszy, 19 etykiet, 9 dowodów, 7 przykładów, 13 lokalnych ref prowadzących do istniejących etykiet, dwa kwalifikowane cele niezmienione; stos środowisk zbilansowany; odczyt po zapisie identyczny. Dotychczasowy dowód rewalidacji pozostałych jednostek zachować. Pełne rozliczenie wszystkich jednostek i nieetykietowanych konstrukcji nadal otwarte.

## Mapa odsyłaczy — migawka 42789bf944fd4740a6b2db8ab1d1de55d308b0ca
Odczytano 57/57 aktywnych rozdziałów z katalogu (AA 26, ALG 25, AP 6). Skan jawnych makr ref, eqref, autoref, pageref, atlasref z etykietami rdzenia całkowitości, wymiaru i ostrza. 45 wystąpień w 7 rozdziałach; pozostałe 50 bez trafień. Skan leksykalny, nie wykonawczy resolver; nie obejmuje makr o innej składni ani pozostałych skryptów.

| Źródło | Wiersze | Decyzja |
|---|---|---|
| AA-24 49e3e0dcebe71906fce364886758af8818248e56 | 66,115,173,300,333,377,380,538,586,587,604,717 | 12 odsyłaczy wewnątrz przenoszonego rdzenia AP-07 |
| AA-24 | 479,480,488,663,690 | 5 odsyłaczy z przyszłego AP-09 do AP-07: zachować aktualne cele w AA do czasu atomowej migracji i użyć kwalifikowanych AP-07 przy podziale |
| AA-24 | 664,692 | 2 odsyłacze wewnętrzne do aa:cor:integral-dimension (AP-09) |
| ALG-01 da7675e758248f007579117ca24aac2ca5d0e860 | 1000,1002,1003,1011,1014 | 5 wystąpień lem:integral-finite, lem:determinant-integral, lem:field-integral; przyszłe cele według mapy partii 02 |
| ALG-03 0c592cd50458d9d4b24101e242012de536a46bf3 | 455 | lem:determinant-integral → AP-07 |
| ALG-03 | 408 | AA-24::aa:prz:integral-cusp-normalization → przyszły AP-09, nie zmieniać przed aktywacją |
| ALG-04 9e933296573b0d0bba354304302295250625f8bf | 556,679,861,982,1039,1053,1054,1063,1090 | 9 odsyłaczy do AP-07: rozdział całkowitości, kryterium modułowe, lemat o ciele, lying-over, going-up i nieporównywalność |
| ALG-04 | 1121,1157,1160,1283,2046,4204 | 6 odsyłaczy do wn:dim-integral i prz:normalizacja-ostrza; przyszłe AP-09, zachować zastosowania geometryczne |
| ALG-05 3e6550eeaff1942188b22827456573dda1904f56 | 1351 | AA-24::aa:prz:integral-cusp-normalization, przyszły AP-09 |
| ALG-12 92b4f89e6d47824a582eef0b80eaba39c3f188b6 | 800,831 | AA-24::aa:lem:integrality-determinant i AA-24::aa:tw:integral-lying-over → AP-07 |
| ALG-16 9a550408185710ac8361c158683d2cd7cbcfe3c4 | 1316 | ALG-04::wn:dim-integral, przyszły AP-09 |

Rozliczenie: 19 wystąpień AA-24 (12 wewnętrznych AP-07, 5 z przyszłego AP-09 do AP-07, 2 wewnętrzne AP-09); 26 wystąpień ALG (17 przyszłych celów AP-07, 9 AP-09). AP-01–06 brak trafień i wszystkie sześć blobów zgodne z odbiorem. Etykiety sekcji mieszanych nie są automatycznie aliasowane. Nie przenoszono aktywnych właścicieli, nie zmieniano aliasów ani importerów. Potrzebne jeszcze sprawdzenie pozostałych skryptów i mechanizmu importów, a przy aktywacji centralny produkcyjny resolver. Pierwsze zbyt duże wywołania skanu przekroczyły limit narzędzia; ponowienie w mniejszych partiach dało pełny wynik dla wskazanych 57 źródeł.

Następnie AP-07: domknięcie jednostkowego pokrycia DK-01 i skan pozostałych importerów (szczególnie DA/TG), uzgodnienie atomowej granicy z AA-24/ALG i AP-09 przed aktywacją. Going-down pozostaje propozycją bez nowych zmian zakresu.
