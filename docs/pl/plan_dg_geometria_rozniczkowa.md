# Geometria różniczkowa — lokalny plan podstawowego DG

28.12.2026. Przydział użytkownika: uporządkowanie DG, równolegle z odrębnym strumieniem 4D/chirurgii. Plan nadrzędny: [podział DG/TD/DG4/TD4/TG3](plan_geometrii_i_topologii_rozniczkowej.md). Ten dokument rozlicza wyłącznie podstawowy DG. Nie przejmuje aktywnego zakresu DG4/TD4, TD ani TG3.

## Przydział

- Właściciel: kontynuacja podstawowego DG.
- Aktualny wyłączny zakres zapisu: `sources/pl/dg_td_split_2026_12_16/dg06_09/` i ten plan. DG-06 w `dg06_09/` przekazany centralnie i zamrożony; dalszy zakres DG07–09. Pakiet `dg04_05/` przekazany centralnie i zamrożony. Pakiet `dg01_03/` przekazany centralnie i zamrożony do odbioru. Aktywne źródła DG/AT/LA/AM2 i rejestry współdzielone tylko do odczytu; brak przejęcia DG4/TD4/TD/TG3. Fragment TD-04 pozostaje depozytem właściciela TD.
- Ścieżki kolejnych kandydatów otwieramy po odczycie aktualnych źródeł, map i przydziałów. Produkcyjny katalog, aliasy, manifesty, wspólne rejestry, aktywacja i globalny resolver wyłącznie w uzgodnionym centralnym odbiorze.
- Pinned snapshot: `21fc0b0f0eefada1360eb46ef2f5ef2decc21504`. Szczegóły blobów: [mapa DG-01–03](../../sources/pl/dg_td_split_2026_12_16/dg01_03/routing.json).

## Kolejka DG

| Partia | Zakres | Stan |
| --- | --- | --- |
| DG-01–03 | Rozmaitości, wiązki, pola i przepływy | Audyty lokalne i izolowany skład zakończone; centralny routing, CI/PDF i aktywacja otwarte |
| DG-04–05 | Formy, rachunek Cartana, orientacja, Stokes, pomost de Rhama | DG-04–05 przekazane centralnie i zamrożone; izolowane odbiory techniczne zakończone; aktywacja otwarta |
| DG-06–09 | Metryki, koneksje, geodezyjne, krzywizna | DG-06 przekazany centralnie i zamrożony; DG-07 złożony, następnie audyt naprawczy; DG08–09 oczekują |
| DG-10–12 | Wariacja, porównania, holonomia, geometria podrozmaitości | Oczekuje; rozdzielić stare DG14/DG16 i rozliczyć granicę TD |
| DG-13–16 | Wiązki główne, Chern–Weil, Hodge, Spin/Dirac | Oczekuje; ogólnowymiarowy materiał R27–28, nie przejmować części 4D |
| DG-17–20 | Geometria zespolona/Kählera, potok Ricciego, pseudo-riemannowska, pomosty | Oczekuje; osobne granice z AZ/GAZ, TG3, GSK i ORB |

## Punkt wznowienia

[Pakiet DG-01–03](../../sources/pl/dg_td_split_2026_12_16/dg01_03/README.md): 120/120 etykiet historycznych, 52/52 zachowane dowody, 29/29 oryginalne rysunki, wszystkie 41 przykładów. Fragment przenoszony do TD-04 pozostaje odłożony. 0 zgłoszeń PASS formalnego. Audyty, CI/PDF i aktywacja otwarte. 

Następnie: DG-01 — odczyty E3/DG-01 i S3/R3 z DK-01 domknięte merytorycznie na blobie `8903ab26a5e4b474c284344ea41f1a7b850bcde7`; uzgodniony odbiór techniczny i formalny bez powtarzania audytów. DG-02 — ustalić kanoniczne definicje ograniczeń, podwiązek, ilorazów i wiązki normalnej z DG16 i rozliczyć zastosowania Grassmannianów z DG04. Bez ponawiania udokumentowanych odbiorów zgodnego zakresu; dla obecnych wejść DG01/DG02 rejestry wskazują E0 i oczekujący DG-01. Procedura: jeden audyt naprawczy, jeden E3/DG-01, jeden R3/S3, techniczny i przekazanie centralne. Brak formalnego awansu przed dowodami.

## Odczyt naprawczy DG-01, partia 1 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-audyt-naprawczy-01.md): sekcje 1–3, 24 jednostki, 5 dowodów, 3 przykłady, 41 grup napraw. Blob `7c1376ef94e20c1c72e40a61c6f0f7dac1c074a0`; 59/59 etykiet i 13/13 TikZ zachowanych, sekcje 4–10 identyczne. Sześć nowych kwalifikowanych celów sprawdzono źródłowo; resolver, E3/DG-01, DK-01, CI/PDF i aktywacja pozostają otwarte. Następny krok po partii 1: audyt naprawczy sekcji 4–6. Bez zmian w DG4/TD4.

## Odczyt naprawczy DG-01, partia 2 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-audyt-naprawczy-02.md): sekcje 4–6, 17 jednostek, 4 dowody, 6 przykładów, 45 grup napraw. Blob `01260ea1bf8c13cefa13d6077b56bf3c865a6491`; 59/59 etykiet, 13/13 TikZ, 37/37 środowisk dowodów zachowane; sekcje 1–3 i 7–10 identyczne. Łącznie 6/10 sekcji odczytu naprawczego. 84 pomocnicze kontrole numeryczne bez rozbieżności powyżej tolerancji. Formalne bramki niezaliczone. Następnie sekcja 7 (przestrzeń styczna), potem 8–10. Bez zmian w DG4/TD4.

## Odczyt naprawczy DG-01, partia 3 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-audyt-naprawczy-03.md): sekcja 7, 12 jednostek w środowiskach i 3 modele definicyjne, 10 dowodów, 1 przykład, 55 grup napraw. Blob `7ebff6c4712582aa1f5d1f35ac6af297cd32fe1e`; 59/59 etykiet, 13/13 TikZ, 37/37 środowisk dowodów zachowane; sekcje 1–6 i 8–10 identyczne. Łącznie 7/10 sekcji odczytu naprawczego. 54 pomocnicze kontrole numeryczne bez rozbieżności ponad tolerancję. Formalne bramki otwarte. Następnie sekcja 8 (przestrzeń kostyczna), potem 9–10. Bez zmian w DG4/TD4.

## Odczyt naprawczy DG-01, partia 4 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-audyt-naprawczy-04.md): sekcja 8 i pierwsza część sekcji 9, 12 jednostek, 7 dowodów, 1 przykład w środowisku i 3 w tekście, 38 grup napraw. Blob `e20e1cb70c4e0eb3e1022276fc1020ceea4ed538`; 59/59 etykiet, 13/13 TikZ, 37/37 środowisk dowodów zachowane; sekcje 1–7, końcówka 9 i sekcja 10 identyczne. Łącznie 8/10 sekcji odczytu naprawczego oraz część sekcji 9. 81 pomocniczych kontroli numerycznych bez rozbieżności ponad tolerancję. Formalne bramki otwarte. Następnie twierdzenie o rzędzie stałym, potem 10. Bez zmian w DG4/TD4.

## Odczyt naprawczy DG-01, partia 5 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-audyt-naprawczy-05.md): pozostała część sekcji 9 i cała sekcja 10, 18 jednostek, 11 dowodów, 4 przykłady, 64 grup napraw. Blob `678badbe19388833de4aaee47f05a91931795a27`; 59/59 etykiet, 13/13 TikZ, 37/37 środowisk dowodów zachowane; sekcje 1–8 i pierwsza część 9 identyczne. Łącznie 10/10 sekcji odczytu naprawczego i 243 grupy napraw. 185 pomocniczych kontroli numerycznych bez rozbieżności ponad tolerancję. Formalne bramki otwarte. Następnie jeden wspólny E3/DG-01 aktualnego kandydata, potem S3/R3 z DK-01. Bez zmian w DG4/TD4.

## Wspólny E3/DG-01 DG-01, część 1 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-E3-DG01-01.md): sekcje 1–3, 24 jednostki, 5 dowodów, 3 jawne przykłady, 2 rysunki, tekst ciągły. 7 lokalnych doprecyzowań; blob `7e6e9a99399c4281f4f5944b712ea252d300b00b`. 59/59 etykiet, 13/13 TikZ, 37 proof i 15 przykładów zachowane; sekcje 4–10 identyczne. Sześć istniejących kwalifikowanych wystąpień zgodnych źródłowo; wcześniejsze rachunki zachowują ważność. Odczyt 3/10, E3/DG-01 nienadane, S3/R3 i DK-01, CI/PDF oraz aktywacja otwarte. Następnie sekcje 4–6 w ramach tego samego odczytu, potem 7–10. Bez zmian w DG4/TD4.

## Wspólny E3/DG-01 DG-01, część 2 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-E3-DG01-02.md): sekcje 4–6, 17 jednostek, 4 dowody, 6 przykładów, 4 rysunki, tekst ciągły; 16 lokalnych doprecyzowań. Blob `6b4bfef36efee8678e77c8651b8c6cc49f28ac7e`. 59/59 etykiet, 13/13 TikZ, 37 proof i 15 przykładów zachowane; sekcje 1–3 i 7–10 identyczne. Dowód orientowalności zespolonej i kontrprzykład RP² powiązane ze źródłowym DG10 (docelowo DG-05); rozliczenie aliasu centralne. Łącznie 6/10 sekcji wspólnego odczytu, E3/DG-01 nienadane, S3/R3 i DK-01, CI/PDF oraz aktywacja otwarte. Następnie sekcja 7 (w. 2084–3678), potem 8–10, bez ponawiania poprzednich. Bez zmian w DG4/TD4.

## Wspólny E3/DG-01 DG-01, część 3 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-E3-DG01-03.md): sekcja 7, 12 jednostek i 3 modele, 10 dowodów, 1 przykład, 4 rysunki, tekst ciągły; 15 lokalnych doprecyzowań. Blob `bf6fd9b5b9168e16e4f2d0e3987de89665fda3a3`. 59/59 etykiet, 13/13 TikZ, 37 proof i 15 przykładów zachowane; sekcje 1–6 i 8–10 identyczne. Domknięto argumenty równoważności modeli, niezależności współczynników derywacji od f, derywacji globalnych/kiełków oraz przestrzeni stycznej brzegu; wcześniejsze kontrole rachunkowe ważne. Łącznie 7/10 sekcji wspólnego odczytu, formalne E3/DG-01 nienadane, S3/R3 i DK-01, CI/PDF oraz aktywacja otwarte. Następnie sekcja 8 (w. 3718–3887) i sekcja 9 od w. 3888, potem 10. Bez zmian w DG4/TD4.

## Wspólny E3/DG-01 DG-01, część 4 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-E3-DG01-04.md): sekcje 8–9, 17 jednostek, 12 dowodów, 1 przykład w środowisku, 1 TikZ i tekst ciągły; 16 lokalnych doprecyzowań. Blob `73ee4b6dc21cdf793ae1b2233dec0e597d5227e2`. 59/59 etykiet, 13/13 TikZ, 37 proof i 15 przykładów zachowane; sekcje 1–7 i 10 identyczne. Uzupełniono argument gęstości nawinięcia niewymiernego, przypadek rzędu zerowego i wnętrza rozmaitości z brzegiem oraz rachunek różniczek identyczności i odwrotności. Łącznie 9/10 sekcji wspólnego odczytu; bramki formalne otwarte. Następnie sekcja 10 (od w. 4902), S3/R3 z DK-01 i odbiór techniczny. Bez zmian w DG4/TD4.

## Wspólny E3/DG-01 DG-01, część 5 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-E3-DG01-05.md): sekcja 10, 13 jednostek, 6 dowodów, 4 przykłady, 2 TikZ i tekst ciągły; 23 lokalne doprecyzowania. Blob `9ce3abd0a75d0c46da5a89eb35e2a87beab2906d`. 59/59 etykiet, 13/13 TikZ, 37 proof i 15 przykładów zachowane; sekcje 1–9 i bibliografia identyczne. Odczyt merytoryczny E3/DG-01 10/10, 83 jednostki i 3 modele, 37/37 dowodów, 15/15 przykładów i 13/13 rysunków, 77 doprecyzowań. Formalne bramki nienadane. Następnie jeden S3/R3 z DK-01, odbiór techniczny i DG-02. Bez zmian w DG4/TD4.

## Wspólny S3/R3 z DK-01 DG-01, część 1/3 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-DK01-01.md): wstęp i sekcje 1–4, R3 27/27, S3 27/27 lokalnie, 5 kontekstów dowodów, 4 przykłady, 3 TikZ i tekst ciągły; 48 doprecyzowań typów, hipotez, indeksów i dziedzin. Blob `6bf198a75ccdb37526140299cd380c9f73ee44bc`; 59 etykiet, 13 TikZ, 37 proof, 15 przykładów i 88 wystąpień odsyłaczy zachowane, sekcje 5–10 identyczne, 9 zależności zgodnych. Bez ponawiania E3/DG-01; rewalidacja zmienionego zakresu lokalna. DK-01 4/10 sekcji, formalne statusy otwarte. Zgodnie z dyspozycją użytkownika jeden rozdział na iterację, wyjątkowo długie maksymalnie 2–3 części. Następnie część 2/3, sekcje 5–7 od w. 1284, później 8–10 i uzgodniony techniczny odbiór. Bez zmian w DG4/TD4.

## Wspólny S3/R3 z DK-01 DG-01, część 2/3 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-DK01-02.md): sekcje 5–7, R3 26/26, S3 26/26 lokalnie oraz trzy modele przestrzeni stycznej na obu osiach; 14 kontekstów dowodów, 6 przykładów, 7 TikZ i tekst ciągły; 93 lokalne zamiany dotyczące typów, hipotez, dziedzin i notacji. Blob `fcf46219df4a1ad6a63a18a4974f58cdc89b0405`; 59 etykiet, 13 TikZ, 37 proof, 15 przykładów i 88 wystąpień odsyłaczy zachowane, sekcje 1–4 oraz 8–10 identyczne, 9 zależności zgodnych. Bez ponawiania E3/DG-01; rewalidacja delty lokalna. Łącznie 7/10 sekcji DK-01, 53 jednostki i 3 modele. Następnie ostatnia część 3/3, sekcje 8–10 od w. 3782, potem uzgodniony techniczny odbiór. Formalne statusy, CI/PDF i aktywacja otwarte. Bez zmian w DG4/TD4.

## Wspólny S3/R3 z DK-01 DG-01, część 3/3 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-DK01-03.md): sekcje 8–10, R3 30/30, S3 30/30 lokalnie, 18 kontekstów dowodów, 5 przykładów, 3 TikZ i tekst ciągły; 102 lokalne doprecyzowania. Blob `8903ab26a5e4b474c284344ea41f1a7b850bcde7`; 59 etykiet, 13 TikZ, 37 proof, 15 przykładów i 88 wystąpień odsyłaczy zachowane, sekcje 1–7 identyczne, 9 zależności zgodnych. Pełny odczyt DK-01: 10/10 sekcji, 83/83 jednostki i 3/3 modele na obu osiach, 37 dowodów, 15 przykładów, 13 TikZ. Merytorycznie zakończony S3/R3, bez powtarzania E3/DG-01; formalny i techniczny odbiór oraz aktywacja otwarte. Następnie uzgodniony techniczny odbiór DG-01 i DG-02 — rozliczenie właścicieli i zależności, potem odczyt naprawczy. Bez zmian w DG4/TD4.

## Odczyt naprawczy DG-02 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-audyt-naprawczy.md): pełny rozdział, 4/4 sekcje, 20 jednostek pierwotnych, 31 po naprawach i migracji, 5 dowodów, 11 przykładów. Blob `81059bfeaa1588510bfc5521f9a12db1fe092bfa`. Zachowano wszystkie 15 pierwotnych etykiet i 6/6 TikZ, dodano 4 etykiety definicji, przeniesiono 7 etykiet z DG16 i DG04. Rozliczono normalną i zastosowania Grassmannianów względem LA25; aktywne źródła i DG4/TD4 bez zmian. Formalne bramki otwarte, bez CI/PDF i aktywacji. Następnie E3/DG-01 całego DG-02, potem S3/R3 z DK-01. Centralne usunięcie powtórzeń i routing po uzgodnieniu.

## Wspólny E3/DG-01 DG-02 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-E3-DG01.md): Wspólny E3/DG-01 DG-02: 4/4 sekcje, E3 11/11 przykładów i obliczenia w tekście ciągłym, DG-01 31/31 jednostek i 5/5 jawnych dowodów wraz z dowodami w tekście ciągłym. 50 lokalnych doprecyzowań. Blob `b1bd1563af89ff0b8e61ea1a18f7bdb2bc0ba1ce`. 26/26 etykiet, 6/6 TikZ, 18/18 wcześniejszych zwykłych i 4/4 kwalifikowanych wystąpień zachowane, 22/22 zwykłe cele i 4/4 kwalifikowane zgodne źródłowo. Wcześniejsze 53 kontrole rachunkowe nadal ważne. Formalne bramki otwarte, bez CI/PDF i aktywacji; następnie wspólny S3/R3 z DK-01 całego DG-02. Bez zmian DG4/TD4.

## Wspólny S3/R3 z DK-01 DG-02 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-DK01.md). Wspólny S3/R3 z DK-01 DG-02: pełne 4/4 sekcje, R3 31/31, S3 31/31 lokalnie, 5 dowodów, 11 przykładów, 6 TikZ i tekst ciągły. 110 lokalnych doprecyzowań. Blob `c7120705c353adf4db0b6cf28383debae6574cdc`. Zachowano 26/26 etykiet, 6/6 TikZ, 22 wcześniejsze zwykłe i 4 kwalifikowane odsyłacze; 23/23 zwykłe i 4/4 kwalifikowane cele zgodne źródłowo. Nie ponawiano E3/DG-01 ani 53 kontroli rachunkowych; rewalidacja delty lokalna. Formalne bramki, odbiór techniczny i aktywacja otwarte. Następnie DG-03 odczyt naprawczy, równolegle centralne rozliczenie DG-01/02. Bez zmian DG4/TD4.

## Audyt naprawczy DG-03, część 1/2 (30.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-audyt-naprawczy-01.md). DG-03, audyt naprawczy część 1/2: sekcje 1–3, 21 jednostek, 3 dowody, 8 przykłady, 3 TikZ i tekst ciągły. 91 lokalnych zmian, w tym uzupełnienie związku ramki z bazą modułu oraz dowodu gładkiej zależności ODE. Blob `562b4486fa4bcad5fd7deb0d1de77274778f4f05`. Wszystkie 46 etykiet, 10 TikZ, 11 proof, 17 przykładów i 65 wcześniejszych wystąpień odsyłaczy zachowane; sekcje 4–7 identyczne. AT-11 potwierdzony jako właściciel Poincarégo–Hopfa, AA-57 jako historyczny odsyłacz do Algebr Liego (rozdział 02), holonomia docelowo DG-11 — centralny resolver otwarty. Dalej część 2/2 od w. 1479; potem wspólny E3/DG-01 i S3/R3 z DK-01. Bez CI/PDF, aktywacji i zmian DG4/TD4.

## Audyt naprawczy DG-03, część 2/2 (30.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-audyt-naprawczy-02.md). DG-03, audyt naprawczy część 2/2: sekcje 4–7, 26 jednostek, 8 dowodów, 9 przykładów, 7 TikZ i tekst ciągły. 55 lokalnych zmian, w tym dziedziny i sklejanie maksymalnego przepływu, rozkład Frobeniusa, lokalność komutowania, cofnięcie pola i ewolucja do końców przedziału. Blob `7b4d7f40037927576cd75f2185f2f12b40af5870`. Pełny odczyt naprawczy: 7/7 sekcji, 47 jednostek, 11 dowodów, 17 przykładów, 10 ilustracji, 146 zmian; sekcje 1–3 identyczne, wszystkie 46 etykiet, 10 TikZ i wcześniejsze odsyłacze zachowane. Trzy centralne cele routingu nadal otwarte. Dalej wspólny E3/DG-01, następnie S3/R3 z DK-01. Formalne bramki, odbiór techniczny i aktywacja otwarte. Bez PDF/CI i zmian DG4/TD4.

## Wspólny E3/DG-01 DG-03, część 1/2 (30.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-E3-DG01-01.md). Wspólny E3/DG-01 DG-03, część 1/2: sekcje 1–3, DG-01 21/47 jednostek i 3/11 proof, E3 8/17 przykładów (direct_e3_review), 3/10 TikZ i tekst ciągły. 19 miejscowych doprecyzowań istniejącego materiału; bez nowych przykładów czy twierdzeń. Blob `3a2298d456bf00a83bd27b3697f91b613d3a74a1`. Zachowano wszystkie 46 etykiet, 10 TikZ, 11 proof, 17 przykładów i wcześniejsze odsyłacze; sekcje 4–7 identyczne. Wykorzystano wcześniejsze zgodne rachunki analityczne. Dalej część 2/2 od w. 1539, potem S3/R3 z DK-01. Formalne bramki i odbiór techniczny otwarte. Bez PDF/CI i zmian DG4/TD4.

## Wspólny E3/DG-01 DG-03, część 2/2 (30.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-E3-DG01-02.md). Wspólny E3/DG-01 DG-03, część 2/2 zakończona: sekcje 4–7, 26 jednostek, 8 dowodów, 9 przykładów, 7 TikZ i tekst ciągły. 25 lokalnych doprecyzowań; całkowite pokrycie 7/7 sekcji, DG-01 47/47 jednostek, 11/11 dowodów, E3 17/17 przykładów (direct_e3_review), 10/10 ilustracji. Blob `576d672bf584ab93515404d21e8a281cc0db49c7`. Zachowano 46 etykiet, 10 TikZ, wszystkie dowody i przykłady, 79 wcześniejszych zwykłych i 1 kwalifikowany odsyłacz. Sekcje 1–3 identyczne. Bez nowych twierdzeń, przykładów i ilustracji, bez ponawiania zgodnych obliczeń analitycznych. Dalej S3/R3 z DK-01, następnie centralny odbiór techniczny. Formalne bramki i aktywacja otwarte. Bez PDF/CI i zmian DG4/TD4.

## Wspólny S3/R3 z DK-01 DG-03, część 1/2 (30.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-DK01-01.md). Wspólny S3/R3 z DK-01 DG-03, część 1/2: sekcje 1–3, R3 21/47 i S3 21/47 lokalnie PASS, 3 dowody, 8 przykładów oraz 3 TikZ i tekst ciągły. 44 miejscowe doprecyzowania istniejącego materiału; blob `060959b03f192576a73c5e214eb5dce28b90f1f6`. Zachowano wszystkie 46 etykiet, 80 zwykłych i 1 kwalifikowany odsyłacz, 10 TikZ, 11 dowodów i 17 przykładów; sekcje 4–7 identyczne. Osiem zależności zgodnych z E3/DG-01. Bez ponawiania rachunków E3 ani audytu niezmienionych dowodów. Następnie część 2/2 od w. 1540; formalny DK-01, technika, routing i aktywacja otwarte. Bez PDF/CI i zmian DG4/TD4.

## Wspólny S3/R3 z DK-01 DG-03, część 2/2 (30.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-DK01-02.md). Wspólny S3/R3 z DK-01 DG-03, część 2/2 zakończona: sekcje 4–7, 26/26 jednostek w obu osiach lokalnie PASS, 8 dowodów, 9 przykładów i 7 TikZ. 90 miejscowych doprecyzowań, 134 w obu częściach. Pełny zakres DK-01: 7/7 sekcji, R3 47/47, S3 47/47, 11/11 dowodów, 17/17 przykładów, 10/10 ilustracji. Blob `280f6ab487f27bb85f1f7ae24cf49424cccdb8dc`. Sekcje 1–3 identyczne; wszystkie 46 etykiet, 80 zwykłych i 1 kwalifikowany odsyłacz, dowody, przykłady i bloki TikZ zachowane. Osiem zależności zgodnych. DG-01–03 merytorycznie domknięte, bez powtarzania audytów; dalej dostępny izolowany odbiór techniczny i przekazanie do centralnego routingu, rejestrów i aktywacji. Brak formalnego PASS i CI/PDF na docelowych wejściach. Nie zmieniano DG4/TD4.

## DG-01–03 — izolowany odbiór techniczny (30.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-03-odbior-techniczny-lokalny.md). Lokalne audyty DG-01–03 zakończone; 21/21 zależności zgodnych na wejściu, 131 unikatowych etykiet, 53 dowody, 43 przykłady, 29 TikZ. Izolowany skład 115 stron, kod 0, zero overfull; 4 znane zewnętrzne odsyłacze oczekują na centralny routing. DG-02 korekta jednego zdania bez zmiany matematyki (blob `c7120705c353adf4db0b6cf28383debae6574cdc` → `d8907d0d22b035d655d53da89b276927eb9a89e0`, lokalna rewalidacja równoważności). Merytoryczny zakres DG-01–03 przekazany do centralnego odbioru produkcyjnego; nie zmieniać wejść ani nie powtarzać audytów. Otwarte: uzgodnienie kanonicznych właścicieli, rzeczywisty resolver, bramka regresji, docelowy CI/PDF, rejestry i aktywacja. Następny lokalny zakres: DG-04–05 (po odczycie źródeł i przydziału). Bez ingerencji w DG4/TD4, TD, TG3 i aktywne źródła.

## DG-04 — złożenie istniejącego materiału (30.12.2026)

[Pakiet DG-04–05](../../sources/pl/dg_td_split_2026_12_16/dg04_05/README.md), blob kandydata `dd6efa99b734ffe849be4fce62fc561854699beb`. Pięć sekcji z geometrycznej końcówki DG03 (14/14 jednostek) i dokładniejszej wersji AT09 (11 odpowiedników dawnego DG10, dodatkowe jednostki AT09); 28 jednostek łącznie, 37/37 historycznych etykiet wybranego zakresu, 43 unikatowe etykiety kandydata, 10 dowodów, 11 przykładów, 3/3 identyczne TikZ. Przywrócono dwa szczegółowe rachunki przykładów z DG10, poprawiono routing do LA10/11, DG03 i AT04. 16 różnych kwalifikowanych celów i 8 różnych zwykłych zewnętrznych znalezionych źródłowo; resolver i formalne odbiory otwarte. AT09 ma zgodny odebrany blob; LA10/11 świadectwa historyczne wymagają sprawdzenia delty. DG05 pozostaje orientacja, podział jedności, całkowanie i Stokes, z pomostem de Rhama; kohomologia i jej niezmienniczość pozostają w AT09. Następnie odczyt naprawczy DG-04, bez ponownego audytu niezmienionych dowodów AT09 bez uzasadnienia. Bez zmian aktywnych źródeł i bez CI/PDF. DG01–03 zamrożone do centralnego odbioru.

## DG-04 — odczyt naprawczy (31.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-04-audyt-naprawczy.md). Cały DG-04 (5 sekcji, 28 jednostek, 10 dowodów, 11 przykładów) po lokalnym odczycie naprawczym. Blob `b3ddd8267b89ccdd4ac15ab3df10164e2277badc`, wszystkie 43 etykiety i 3/3 oryginalne TikZ zachowane. Uściślono warunki algebraiczne, wiązki, pochodną Liego przy brzegu, normalizację form i stopnie ujemne. Porównano 11 odpowiedników DG10 i 12 celów LA10/11 z bloba historycznego i aktualnego. 32/32 wejścia zgodne przed równoległym dopiskiem TD4; na bazie zapisu 31/32 identyczne, jedyna delta w nadrzędnym planie niezależna od DG04; 18 kwalifikowanych i 9 zwykłych różnych zewnętrznych celów istnieje; lokalne skanery 0 naruszeń. Dalej wspólny E3/DG-01 dla niepokrytego zakresu i rzeczywistych delt, następnie S3/R3 z DK-01; bez powtórnego pełnego audytu AT09. Brak formalnego PASS, centralnego resolvera i CI/PDF. DG01–03 zamrożone, DG05 oczekuje; bez zmian DG4/TD4 i aktywnych skryptów.

## DG-04 — wspólny E3/DG-01 (31.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-04-E3-DG01.md). Wspólny lokalny E3/DG-01 zakończony: 14/14 jednostek geometrycznych bezpośrednio oraz 14/14 jednostek form na podstawie porównania delty i zgodnego AT09; DG-01 28/28, 10/10 dowodów, E3 11/11 (6 direct_e3_review, 2 delty, 3 zgodne świadectwa), 3/3 TikZ. 13 lokalnych grup doprecyzowań; blob `c5a51daf67f013a759e3f16ef30837e8907d9fdc`. Zachowano 43 etykiety, 71 odsyłaczy, wszystkie jednostki i ilustracje; oba self-testy PASS, 0 naruszeń. Bez nowych przykładów i bez powtórnego pełnego audytu AT09. Następnie S3/R3 z DK-01, izolowana technika, przekazanie centralne; DG05 później. Formalne bramki, CI/PDF i aktywacja otwarte.

## DG-04 — wspólny S3/R3 z DK-01 (31.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-04-DK01.md). Wspólny S3/R3 z DK-01 lokalnie zakończony: S3 28/28, R3 28/28, 5/5 sekcji wraz z tekstem ciągłym, 10/10 dowodów, 11/11 przykładów. 66 lokalnych zastąpień tekstu, blob `0f909e7429893843cd07cf2b622add80a1709f3f`. 43/43 etykiety, 3/3 TikZ, 71 wcześniejszych odsyłaczy i jeden nowy lokalny; 50/50 zwykłych i 22/22 kwalifikowanych źródłowo rozliczone. Oba self-testy PASS, 0 naruszeń. Zachowano wcześniejszy E3/DG-01, bez powtarzania odebranych rachunków. Dalej izolowany odbiór techniczny i przekazanie centralne; DG05 później. Docelowy CI/PDF, resolver i aktywacja otwarte.

## DG-04 — izolowany odbiór techniczny i przekazanie (31.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-04-odbior-techniczny-lokalny.md). Izolowany odbiór techniczny DG-04 zakończony: 11/11 przypiętych zależności zgodnych, 174 unikatowe etykiety DG01–04, 43/43 etykiety DG04 w aux, 50/50 zwykłych i 22/22 kwalifikowanych wystąpień rozliczone źródłowo (18 różnych celów). Dwa przebiegi składu, kod 0, 134 strony z kontekstem, DG04 str. 116–134 (19 stron), zero overfull, jeden niekrytyczny underfull w DG04 i cztery wcześniej znane nierozwiązane odsyłacze DG01–03. Kontrola automatyczna 134 stron oraz wzrokowa 19/19 stron DG04 i trzech rysunków w powiększeniu; bez zmian kandydatów. Blob DG04 `0f909e7429893843cd07cf2b622add80a1709f3f`. Zakres DG04 zamrożony i przekazany centralnie; formalne statusy, kanoniczny routing, rzeczywisty resolver, bramka regresji, docelowy CI/PDF, rejestry i aktywacja pozostają otwarte. Następnie DG-05 — podział istniejącego materiału: orientacja, podział jedności, całkowanie form i Stokes, pomost de Rhama; bez ponawiania DG01–04.

## DG-05 — złożenie istniejącego materiału (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-zlozenie.md). DG-05 złożony na istniejącym materiale DG10/AT09, blob `ff8b0ab0277d923f52375e8e4ed883c47173564d`: 4 sekcje, 16 jednostek, 8 dowodów, 5 przykładów, 3/3 zachowane TikZ, 3/3 indeksy historyczne. 19/19 starych jednostek DG10-u13–u31 rozliczonych: 15 fizycznie w DG05, 4 klasyczne twierdzenia/wzory kanonicznie AM2-40. 25/25 historycznych etykiet (21 fizycznych, 4 wymagają aliasów do AM2-40), 24 etykiety kandydata, 0 kolizji DG01–04; 36/36 zwykłych, 11/11 kwalifikowanych wystąpień źródłowo rozliczone, oba self-testy PASS, 0 naruszeń. AT09 ma zgodny odebrany blob; zachowano dowody i delta do odczytu. DG01–04 zamrożone; bez zmian aktywnych skryptów i centralnych rejestrów. Następnie odczyt naprawczy DG05; formalne E3/DG-01, DK-01, resolver, CI/PDF i aktywacja otwarte.

## Zasada migracji DG (zatwierdzona 01.01.2027)

Przy podziale DG zastępować słabsze istniejące opracowanie pełniejszą zgodną wersją z AT, AM2 lub innego skryptu, zamiast pisać materiał drugi raz. Porównać hipotezy, zakres, konwencje, dowody, przykłady i etykiety; zachować niepokryte treści DG oraz ustalić jednego kanonicznego właściciela, a w pozostałych miejscach stosować odsyłacze i rozliczone aliasy. Świadectwa audytowe przenosić wyłącznie w zakresie zgodnych blobów/jednostek; badać delty i nowy kontekst. Nie zmieniać odebranych kandydatów ani aktywnych skryptów przed centralnym routingiem.

## DG-05 — odczyt naprawczy (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-audyt-naprawczy.md). 31 lokalnych zastąpień tekstu; blob `49e1a7c01315a7440b07bd9809eab1c63fa864fa`. Zachowano 4 sekcje, 16 jednostek, 8 dowodów, 5 przykładów, 3/3 TikZ, 3/3 indeksy, 24/24 etykiety. 19/19 jednostek historycznych rozliczonych (15 fizycznie, 4 w AM2-40); 41/41 zwykłych i 11/11 kwalifikowanych wystąpień, 13/13 zależności zgodnych, oba self-testy PASS, 0 naruszeń. Użytkownik zatwierdził zasadę zastępowania słabszego materiału DG pełniejszą zgodną wersją istniejącą w innych skryptach, z zachowaniem niepokrytych treści, etykiet i kanonicznego routingu. DG05 abstrakcyjnie na pełniejszym AT09; AM2-38–40 kanonicznie klasyczne/euklidesowe. Następnie wspólny E3/DG-01 dla rzeczywistych delt i niepokrytego zakresu, później S3/R3 z DK-01 i odbiór techniczny. Formalne bramki, resolver, CI/PDF oraz aktywacja otwarte. DG01–04 zamrożone.

## DG-05 — wspólny lokalny E3/DG-01 (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-E3-DG01.md). DG-01 16/16 jednostek, 8/8 dowodów, 4/4 sekcje; E3 5/5 przykładów jawnych i 8/8 dodatkowych jednostek przykładowych/mostów. Zachowano zgodne świadectwo AT09, rozliczono delty, bez ponawiania rachunków. 18 lokalnych zastąpień, blob `68911cb8d3cd59e13373a1f33e3b99c9b66ae70b`, 24/24 etykiety, 3/3 indeksy i TikZ. 41/41 zwykłych, 12/12 kwalifikowanych odsyłaczy, 14 przypiętych źródeł (13 zgodnych, 1 nowy cel AM2-21), skanery 0 naruszeń. Mapa leksykalna 71 segmentów, bez diagnostyk. S3/R3 z DK-01 następny, później techniczny odbiór i przekazanie. Formalne bramki, rzeczywisty resolver, docelowy CI/PDF i aktywacja otwarte. DG01–04 zamrożone.

## DG-05 — izolowany odbiór techniczny i przekazanie centralne (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-odbior-techniczny-lokalny.md). Po lokalnym S3/R3 (16/16, 8/8 dowodów, [DK-01](../../sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-DK01.md)) izolowany odbiór techniczny zakończony. 14/14 zależności, 24/24 etykiety DG05 w aux, 198 unikatowych w kontekście, 42/42 zwykłych i 12/12 kwalifikowanych wystąpień. Dwa przebiegi, kod 0, 150 stron (DG05 135–150), 0 overfull, 0 underfull DG05, cztery znane odsyłacze kontekstu. Wzrokowo 16/16 stron i 3/3 rysunki. Delta układu bez zmian merytorycznych; blob `4feeca669a6b94d654b70f02288a8ba2fed3502b`. DG01–05 zamrożone i przekazane centralnie; cztery aliasy do AM2-40, przychodzące odsyłacze DG01 i AT09, formalne bramki, resolver, docelowy CI/PDF, rejestry i aktywacja pozostają do uzgodnienia centralnego. Następnie DG-06 — złożenie istniejącego DG11: metryki, długość i miara; pełniejsze zgodne wersje z innych skryptów mają pierwszeństwo, z zachowaniem niepokrytej treści, etykiet i routingu.

## DG-06 — złożenie (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-zlozenie.md), [kandydat](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-metryki-dlugosc-i-objetosc.tex) blob `b87d3268f8d140de64ec1346ae22d58b361d61cd`. 70/90 etykiet fizycznie, 12 do DG-19 i 8 do DG-16 archiwalnie, 7/7 TikZ bez zmian w DG06, 14 proof, 13 przykładów. Pełniejsze dowody konstrukcji Hausdorffa i kalibracji GMT04 zastąpiły powtórzenia; zachowano szerszą wersję DG11 dla brzegu i metryki ograniczonej. 11/11 kwalifikowanych wystąpień sprawdzonych źródłowo; 9 zwykłych celów poza kandydatem. Nieaktywny; bez formalnych PASS, bez zmian DG01–05, DG4/TD4 i rejestrów. Następnie audyt naprawczy DG-06 (maksymalnie dwie części), E3/DG-01, S3/R3 i odbiór techniczny.

## DG-06 — audyt naprawczy 1/2 (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-audyt-naprawczy-01.md). Wstęp i sekcje 1–3: 17 jednostek, 5 proof, 7 przykładów, 5 TikZ, 59 grup napraw; blob `796f2b968d7ebc595edd2aa95defb874454b5e64`. 70/70 etykiet, 14 proof, 13 przykładów i 7/7 TikZ w pełnym kandydacie zachowane. Pozostałe sekcje identyczne; 325 pomocniczych kontroli numerycznych, max różnica 5.33e-15. Nowy odsyłacz do Greena w AM2-40 zweryfikowany; 13/13 zależności zgodnych. Następnie część 2/2 od w. 1318 (objętość, metryka indukowana, Hausdorff, Gauss), następnie wspólne E3/DG-01 i S3/R3. Brak formalnego PASS, odbioru technicznego i aktywacji; DG01–05 i DG4/TD4/TG3 bez zmian.

## DG-06 — audyt naprawczy 2/2 (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-audyt-naprawczy-02.md). Sekcje 4–7: 20 jednostek, 9 proof, 6 przykładów, 2 TikZ, 60 grup napraw; blob `c324837bc57d25a32a80757413ee459c6b2d9aff`. Pełny odczyt 7/7 sekcji, 37 jednostek, 14 proof, 13 przykładów, 7 TikZ, 119 grup napraw. 70/70 etykiet i 7/7 TikZ zachowane, część 1 identyczna; 175 dodatkowych kontroli rachunkowych, 17/17 zależności zgodnych. Pełniejszy dowód wiązki normalnej w DG02 zastąpił powtórzenie; GMT10 — wzór z krotnościami, zachowano szerszą wersję DG dla brzegu i odległości ograniczonej. Dalej jeden wspólny E3/DG-01, S3/R3 i techniczny odbiór. Formalne bramki, CI/PDF, resolver i aktywacja otwarte; DG01–05 i DG4/TD4/TG3 bez zmian.

## DG-06 — wspólny E3/DG-01 1/2 (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-E3-DG01-01.md). Wstęp i sekcje 1–3: DG-01 17/37 jednostek, 5/14 proof; E3 7/13 przykładów (direct_e3_review), 5/7 TikZ i tekst ciągły. 25 grup doprecyzowań; blob `11232ef00fd8cf7704bcbc8ecb479fbfa313725b`. Zachowano 70/70 etykiet, wszystkie proof, przykłady i 7/7 TikZ, pozostałe sekcje identyczne bajtowo; 13/13 przypiętych zależności zgodnych. Wykorzystano wcześniejsze 325 kontroli rachunkowych. Następnie część 2/2 od w. 1389, S3/R3 z DK-01 i odbiór techniczny. Formalne bramki, CI/PDF, resolver i aktywacja pozostają otwarte. Bez zmian zamrożonych DG01–05, DG4/TD4/TG3.

## DG-06 — wspólny E3/DG-01 2/2 (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-E3-DG01-02.md). Sekcje 4–7: DG-01 20 jednostek, 9 proof, E3 6 przykładów (direct_e3_review), 2 TikZ i tekst ciągły, 33 grup doprecyzowań. Razem E3/DG-01: 7/7 sekcji, 37/37 jednostek, 14/14 proof, 13/13 przykładów, 7/7 ilustracji, 58 grup doprecyzowań. Blob `36114f313732393ece725cfd179ca8556807ad3b`. Zachowano wszystkie 70 etykiet, proof, przykłady, 7/7 TikZ bajtowo, dotychczasowe odsyłacze i pierwszą część źródła; 17/17 zależności zgodnych. Pełniejsze AM2-37/39 wykorzystano zamiast powtarzać zakresy; uzupełniono granicę hipotez DG02 przy brzegu. Wykorzystano wcześniejsze 175+325 kontroli numerycznych bez powtórzeń. Następnie jedno S3/R3 z DK-01 i techniczny odbiór, formalne E3/DG-01, CI/PDF, resolver i aktywacja pozostają otwarte. Bez zmian zamrożonych DG01–05, DG4/TD4/TG3.

## DG-06 — wspólny S3/R3 z DK-01 1/2 (01.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-DK01-01.md). Wstęp i sekcje 1–3, S3 17/37 i R3 17/37 (lokalnie 17/17 obu osi), 5 proof, 7 przykładów, 5 TikZ i wszystkie wiersze tekstu ciągłego. 40 operacji lokalnych, blob `2892f5a3b89bbb2d5693d772eb216cb4560a65a1`; 70/70 etykiet, wszystkie proof, przykłady i 7/7 TikZ zachowane, sekcje 4–7 i bibliografia identyczne bajtowo. Typy odwzorowań i wektorów, zakres izometrii, orientacja i pełny brzeg Greena, immersja powierzchni całkowej, regularność parametru i topologia metryki rozszerzonej. 17/17 zależności zgodnych, 90 wcześniejszych odsyłaczy zachowanych i jeden nowy lokalny. Bez ponawiania 325 kontroli rachunkowych. Następnie część 2/2 od w. 1443, potem izolowany odbiór techniczny i przekazanie centralne. DK-01 całego rozdziału, formalne E3/DG-01, CI/PDF, resolver i aktywacja pozostają otwarte. Bez zmian DG01–05, DG4/TD4/TG3.

## DG-06 — wspólny S3/R3 z DK-01 2/2 (02.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-DK01-02.md). Sekcje 4–7: 20/20 S3 i 20/20 R3, 9 proof, 6 przykładów, 2 TikZ, tekst ciągły i bibliografia. Łącznie 37/37 obu osi, 14/14 dowodów, 13/13 przykładów, 7/7 ilustracji; 73 operacje lokalne w części 2, 113 łącznie. Blob `26c8372baf032102f943bc718c4265622156304f`. Wszystkie 70 etykiet, proof, przykłady, 7/7 TikZ i w. 1–1442 zachowane; 91/91 wcześniejszych odsyłaczy i jeden nowy lokalny. 17/17 zależności zgodnych. Ujednolicono miary, hipotezę ścisłości dla wykresu, typy strumienia, normalnych, metryk w twierdzeniu Hausdorffa i dywergencji. E3/DG-01 i wcześniejsze 500 kontroli rachunkowych zachowane bez powtórzeń. DK-01 merytorycznie lokalnie domknięta. Następnie izolowany odbiór techniczny i przekazanie centralne. Formalne E3/DG-01, CI/PDF, resolver, rejestry i aktywacja otwarte. Bez zmian DG01–05, DG4/TD4/TG3.

## DG-06 — izolowany odbiór techniczny i przekazanie (02.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-odbior-techniczny-lokalny.md). Blob `26c8372baf032102f943bc718c4265622156304f` bez zmian. 17/17 przypiętych zależności zgodnych, 268 unikatowych etykiet DG01–06, 70/70 DG06 w aux, 69/74 zwykłych wystąpień rozwiązanych lokalnie, 5/5 pozostałych i 18/18 kwalifikowanych rozliczone źródłowo. Dwa przebiegi składu, kod 0, 178 stron (DG06 151–178), 0 overfull, 4 niekrytyczne underfull DG06. Wzrokowo 28/28 stron i 7/7 rysunków. Otwarte centralnie: 20 historycznych etykiet do DG16/19, przyszłe odsyłacze DG07/09, rzeczywisty resolver, formalne E3/DG01/DK01, bramka regresji, produkcyjny CI/PDF, rejestry i aktywacja. DG01–06 zamrożone; następnie DG-07 (koneksje i transport równoległy), złożenie istniejącego DG12 po porównaniu pełniejszych zgodnych źródeł. Bez ponawiania audytów.

## DG-07 — złożenie (02.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-zlozenie.md), [kandydat](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-koneksje-i-transport-rownolegly.tex), [routing](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-routing.json). Blob `b53d3f84107e9c6ebf8fb08238d4c906677c0328`. DG12 aktywny i archiwalny identyczne; porównano wcześniejszy wariant, AT13/27/31, DG01–06, GMK61, RRZ13, RTPC17 i R27/28. 51/66 dawnych etykiet fizycznie, 15/66 rozliczonych archiwalnie do DG08/16/19; 6 nowych (ogólna koneksja na wiązce, prawo przejścia, istnienie, transport), 57 etykiet, 325 w kontekście DG01–07 bez kolizji. 5/5 TikZ identycznych; 10 dowodów, 7 przykładów. Pełniejsze DG06 i RRZ13 zastępują powtórzenia naturalności i teorii układów liniowych. 50/55 zwykłych wystąpień lokalnie w DG01–07, 5/5 przyszłych źródłowo; 3/3 kwalifikowanych, 6/6 celów przychodzących GMK61, skanery 0 naruszeń. Dalej audyt naprawczy DG07, E3/DG-01, S3/R3 i technika. Formalne bramki, resolver, docelowy CI/PDF i aktywacja otwarte. DG01–06, DG4/TD4/TG3 i aktywne źródła bez zmian.

## DG-07 — audyt naprawczy 1/2 (02.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-audyt-naprawczy-01.md). Wstęp i sekcje 1–3: 19 oznaczonych jednostek, 9 proof, 6 przykładów, 3 TikZ, 41 operacji lokalnych; blob `91558075de8814ddc5ee580b2a51915f1e88050e`. Typy koneksji nad R/C, przejścia, torsja, Koszul, rzut, symbole modelowe i dywergencja. 306 symbolicznych kontroli dokładnych, 27/27 zależności zgodnych, 57/57 etykiet i 5/5 TikZ zachowanych, 63 odsyłacze zwykłe (58 lokalnych), 3 kwalifikowane bez zmian, skanery 0 wskazań. Sekcja transportu i bibliografia identyczne bajtowo. Następnie audyt naprawczy 2/2 od w. 1016; potem jeden E3/DG-01, S3/R3 z DK-01 i odbiór techniczny. Formalne bramki, resolver, CI/PDF i aktywacja otwarte. DG01–06, DG4/TD4/TG3 i aktywny katalog bez zmian.

## DG-07 — audyt naprawczy 2/2 (02.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-audyt-naprawczy-02.md). Sekcja 4 i bibliografia: 3 oznaczone jednostki, 1 proof, 1 przykład, 2 TikZ, 32 grupy napraw; blob `39bb79b55d8963396b74081f080f0ce03b3fbb07`. Typ pochodnej wzdłuż krzywej, gładkie sklejenie ODE, transport na ogólnych wiązkach, sfera, Leibniz i wszystkie kontrakcje. 57 nowych dokładnych kontroli symbolicznych, 27/27 zależności zgodnych. Łącznie 4/4 sekcje, 22 jednostki, 10/10 proof, 7/7 przykładów, 5/5 TikZ, 73 grupy lokalnych napraw i 363 kontroli rachunkowych; 57/57 etykiet (325 w kontekście), 76 zwykłych odsyłaczy (71 lokalnych), 3 kwalifikowane, skanery 0 wskazań. Wstęp i sekcje 1–3 identyczne bajtowo. Następnie jeden wspólny E3/DG-01, S3/R3 z DK-01 i odbiór techniczny; formalne bramki, resolver, CI/PDF i aktywacja otwarte. DG01–06, DG4/TD4/TG3 i aktywny katalog bez zmian. Zgodne z zatwierdzonym planem DG13: osobna teoria wiązek głównych po DG10–12, bez zmian zamrożonego DG4-07.

## DG-07 — wspólny E3/DG-01 1/2 (02.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-E3-DG01-01.md). Wstęp i sekcje 1–3: DG-01 19/22 jednostek i 9/10 proof, E3 6/7 oznaczonych przykładów oraz 2 nieoznaczone (prosta, okrąg), 3/5 TikZ i tekst ciągły. 57 grup doprecyzowań; blob `be9ac80817c7b35d86ca94f87e69f06683d30b29`. Wykorzystano 306 zgodnych wcześniejszych kontroli, 9 nowych kontroli delty PASS. 27/27 zależności, 57/57 etykiet, 5/5 TikZ, 92 zwykłe odsyłacze (87 lokalnych), 3 kwalifikowane; skanery 0 wskazań. Sekcja transportu i bibliografia identyczne bajtowo. Następnie część 2/2 od w. 1225, potem wspólny S3/R3 z DK-01 i odbiór techniczny; formalne bramki, resolver, CI/PDF i aktywacja nadal otwarte. DG01–06, DG4/TD4/TG3 i aktywny katalog bez zmian.

## DG-07 — wspólny E3/DG-01 2/2 (02.01.2027)

[Raport](../../sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-E3-DG01-02.md). Sekcja 4 i bibliografia: DG-01 3/3 jednostki i 1 proof, E3 ostatni przykład, nieoznaczony kontrprzykład dla krzywej stałej, 2 TikZ i tekst ciągły. 38 grup doprecyzowań; blob `2468c0375496f7c6ec9ae7e69b2a860ed664837f`. Wykorzystano 57 wcześniejszych kontroli, 7 nowych kontroli delty PASS. Łącznie wspólny odczyt merytoryczny E3/DG-01 zakończony w 2 częściach: 22/22 jednostki, 10/10 proof, 7/7 oznaczonych przykładów, nieoznaczone przykłady i kontrprzykłady, 5/5 TikZ, 95 grup doprecyzowań, 363 wcześniejsze kontrole i 16 nowych kontroli delty. 27/27 zależności, 57/57 etykiet, 325 unikatowych w DG01–07, 105 zwykłych odsyłaczy (100 lokalnych w DG01–07, 5 przyszłych), 3 kwalifikowane; skanery 0 wskazań. Wstęp i sekcje 1–3 identyczne bajtowo. Następnie wspólny S3/R3 z DK-01 i odbiór techniczny; formalne E3/DG01, resolver, CI/PDF i aktywacja otwarte. DG01–06, DG4/TD4/TG3 i aktywny katalog bez zmian.
