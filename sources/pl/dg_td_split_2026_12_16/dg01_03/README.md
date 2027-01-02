# DG — pierwszy nieaktywny pakiet podstaw (28.12.2026)

Właściciel: kontynuacja podstawowego DG (odrębnie od kontynuacji DG4/TD4). Stan: złożenie kandydatów, nie odbiór matematyczny. Baza ITER6 `21fc0b0f0eefada1360eb46ef2f5ef2decc21504`. [Plan lokalny DG](../../../../docs/pl/plan_dg_geometria_rozniczkowa.md), [mapa zakresów i dowody zachowania](routing.json).

| Kandydat | Wiersze | Etykiety | Dowody | TikZ |
| --- | ---: | ---: | ---: | ---: |
| [DG-01-rozmaitosci-gladkie.tex](DG-01-rozmaitosci-gladkie.tex) | 4489 | 59 | 37 | 13 |
| [DG-02-wiazki-wektorowe.tex](DG-02-wiazki-wektorowe.tex) | 1953 | 15 | 3 | 6 |
| [DG-03-pola-wektorowe-i-przeplywy.tex](DG-03-pola-wektorowe-i-przeplywy.tex) | 2809 | 46 | 11 | 10 |
| [fragment-TD-04-rozszerzanie-izotopii-i-kolnierz.tex](fragment-TD-04-rozszerzanie-izotopii-i-kolnierz.tex) | 135 | 1 | 1 | 0 |

**Wynik strukturalny:** wszystkie 120/120 historycznych etykiet zachowane w trzech rozdziałach i odłożonym fragmencie; jedna nowa kotwica rozdziałowa, 0 duplikatów. 52/52 bloki dowodów i 29/29 bloków TikZ identyczne tekstowo. 41/41 przykładów zachowanych, w jednym wyłącznie korekta językowa „tożsamość” → „identyczność”. Środowiska zbilansowane. 133/137 zwykłych odsyłaczy ma cel w pakiecie; cztery pozostałe odpowiadają istniejącym etykietom starego DG16/17/18/14, lecz wymagają docelowego routingu. Dwa wcześniejsze kwalifikowane odsyłacze (KAT, AA) pozostają do sprawdzenia. Jest to kontrola strukturalna, nie produkcyjny resolver.

Rozdział DG-01 obejmuje przestrzenie styczne i kostyczne oraz różniczkowanie odwzorowań, lokalne immersje, submersje i zanurzenia. Przeniesiono kompletny przykład rzutowań po konstrukcji wiązki stycznej w DG-02, a przykład wiązki normalnej po teorii sklejania. DG-03 zachowuje rachunek pól, pochodną Liego dla funkcji i pól oraz ewolucje. Twierdzenie o rozszerzaniu izotopii wraz z dowodem, przykładem i uwagą o kołnierzu zostało wydzielone do osobnego, nieaktywnego fragmentu oczekującego na TD-04. Nie przeniesiono ani nie zmieniono aktywnych źródeł.

Otwarte: DG-02 musi jeszcze uzgodnić materiał DG16 o wiązce normalnej (bez powielenia dowodu) i DG04 o Grassmannianach (właściciel liniowej teorii LA; zastosowania geometryczne w DG). Podstawy rozmaitości zespolonych pozostają tymczasowo przy DG-01, bez kopiowania do DG-17; granica zakresu do rozliczenia przed aktywacją. Rozliczenie wcześniejszych właścicieli, odsyłaczy i wszystkich audytów pozostaje otwarte: obecny rejestr wejściowy dla starych DG01/DG02 ma DG-01 pending, E0.

Następny krok: naprawczy odczyt DG-01 sekcje 1–3 wraz z tekstem ciągłym, następnie pozostałe sekcje; DG-02 po scaleniu wymienionych materiałów. Brak CI/PDF, formalnych statusów i zmian aktywnego katalogu.

## Aktualizacja DG-02 — 29.12.2026

Odczyt naprawczy pełnego DG-02 zakończony: [raport](DG-02-audyt-naprawczy.md), blob `81059bfeaa1588510bfc5521f9a12db1fe092bfa`. Historyczna tabela powyżej dotyczy pierwotnego złożenia. 15/15 pierwotnych etykiet, wszystkie 6 TikZ zachowane. Dodano definicje operacji i zmigrowano rozszczepienie normalnej oraz dwa przykłady DG16, Gaussa, parabolę i zanurzenie wiązki z DG04/LA25. 26 etykiet, 5 dowodów, 11 przykładów. Następnie wspólny E3/DG-01, potem S3/R3 z DK-01. Migracja w aktywnym katalogu i usunięcie powtórzeń pozostają centralne.

## Aktualizacja DG-02 — wspólny E3/DG-01

[Raport](DG-02-E3-DG01.md): Wspólny E3/DG-01 DG-02: 4/4 sekcje, E3 11/11 przykładów i obliczenia w tekście ciągłym, DG-01 31/31 jednostek i 5/5 jawnych dowodów wraz z dowodami w tekście ciągłym. 50 lokalnych doprecyzowań. Blob `b1bd1563af89ff0b8e61ea1a18f7bdb2bc0ba1ce`. 26/26 etykiet, 6/6 TikZ, 18/18 wcześniejszych zwykłych i 4/4 kwalifikowanych wystąpień zachowane, 22/22 zwykłe cele i 4/4 kwalifikowane zgodne źródłowo. Wcześniejsze 53 kontrole rachunkowe nadal ważne. Formalne bramki otwarte, bez CI/PDF i aktywacji; następnie wspólny S3/R3 z DK-01 całego DG-02. Bez zmian DG4/TD4.

## Aktualizacja DG-02 — wspólny S3/R3 z DK-01

[Raport](DG-02-DK01.md). Wspólny S3/R3 z DK-01 DG-02: pełne 4/4 sekcje, R3 31/31, S3 31/31 lokalnie, 5 dowodów, 11 przykładów, 6 TikZ i tekst ciągły. 110 lokalnych doprecyzowań. Blob `c7120705c353adf4db0b6cf28383debae6574cdc`. Zachowano 26/26 etykiet, 6/6 TikZ, 22 wcześniejsze zwykłe i 4 kwalifikowane odsyłacze; 23/23 zwykłe i 4/4 kwalifikowane cele zgodne źródłowo. Nie ponawiano E3/DG-01 ani 53 kontroli rachunkowych; rewalidacja delty lokalna. Formalne bramki, odbiór techniczny i aktywacja otwarte. Następnie DG-03 odczyt naprawczy, równolegle centralne rozliczenie DG-01/02. Bez zmian DG4/TD4.

## DG-03 — audyt naprawczy, część 1/2 (30.12.2026)

[Raport](DG-03-audyt-naprawczy-01.md). DG-03, audyt naprawczy część 1/2: sekcje 1–3, 21 jednostek, 3 dowody, 8 przykłady, 3 TikZ i tekst ciągły. 91 lokalnych zmian, w tym uzupełnienie związku ramki z bazą modułu oraz dowodu gładkiej zależności ODE. Blob `562b4486fa4bcad5fd7deb0d1de77274778f4f05`. Wszystkie 46 etykiet, 10 TikZ, 11 proof, 17 przykładów i 65 wcześniejszych wystąpień odsyłaczy zachowane; sekcje 4–7 identyczne. AT-11 potwierdzony jako właściciel Poincarégo–Hopfa, AA-57 jako historyczny odsyłacz do Algebr Liego (rozdział 02), holonomia docelowo DG-11 — centralny resolver otwarty. Dalej część 2/2 od w. 1479; potem wspólny E3/DG-01 i S3/R3 z DK-01. Bez CI/PDF, aktywacji i zmian DG4/TD4.

## DG-03 — audyt naprawczy, część 2/2 (30.12.2026)

[Raport](DG-03-audyt-naprawczy-02.md). DG-03, audyt naprawczy część 2/2: sekcje 4–7, 26 jednostek, 8 dowodów, 9 przykładów, 7 TikZ i tekst ciągły. 55 lokalnych zmian, w tym dziedziny i sklejanie maksymalnego przepływu, rozkład Frobeniusa, lokalność komutowania, cofnięcie pola i ewolucja do końców przedziału. Blob `7b4d7f40037927576cd75f2185f2f12b40af5870`. Pełny odczyt naprawczy: 7/7 sekcji, 47 jednostek, 11 dowodów, 17 przykładów, 10 ilustracji, 146 zmian; sekcje 1–3 identyczne, wszystkie 46 etykiet, 10 TikZ i wcześniejsze odsyłacze zachowane. Trzy centralne cele routingu nadal otwarte. Dalej wspólny E3/DG-01, następnie S3/R3 z DK-01. Formalne bramki, odbiór techniczny i aktywacja otwarte. Bez PDF/CI i zmian DG4/TD4.

## DG-03 — wspólny E3/DG-01, część 1/2 (30.12.2026)

[Raport](DG-03-E3-DG01-01.md). Wspólny E3/DG-01 DG-03, część 1/2: sekcje 1–3, DG-01 21/47 jednostek i 3/11 proof, E3 8/17 przykładów (direct_e3_review), 3/10 TikZ i tekst ciągły. 19 miejscowych doprecyzowań istniejącego materiału; bez nowych przykładów czy twierdzeń. Blob `3a2298d456bf00a83bd27b3697f91b613d3a74a1`. Zachowano wszystkie 46 etykiet, 10 TikZ, 11 proof, 17 przykładów i wcześniejsze odsyłacze; sekcje 4–7 identyczne. Wykorzystano wcześniejsze zgodne rachunki analityczne. Dalej część 2/2 od w. 1539, potem S3/R3 z DK-01. Formalne bramki i odbiór techniczny otwarte. Bez PDF/CI i zmian DG4/TD4.

## DG-03 — wspólny E3/DG-01, część 2/2 (30.12.2026)

[Raport](DG-03-E3-DG01-02.md). Wspólny E3/DG-01 DG-03, część 2/2 zakończona: sekcje 4–7, 26 jednostek, 8 dowodów, 9 przykładów, 7 TikZ i tekst ciągły. 25 lokalnych doprecyzowań; całkowite pokrycie 7/7 sekcji, DG-01 47/47 jednostek, 11/11 dowodów, E3 17/17 przykładów (direct_e3_review), 10/10 ilustracji. Blob `576d672bf584ab93515404d21e8a281cc0db49c7`. Zachowano 46 etykiet, 10 TikZ, wszystkie dowody i przykłady, 79 wcześniejszych zwykłych i 1 kwalifikowany odsyłacz. Sekcje 1–3 identyczne. Bez nowych twierdzeń, przykładów i ilustracji, bez ponawiania zgodnych obliczeń analitycznych. Dalej S3/R3 z DK-01, następnie centralny odbiór techniczny. Formalne bramki i aktywacja otwarte. Bez PDF/CI i zmian DG4/TD4.

## DG-03 — wspólny S3/R3 z DK-01, część 1/2 (30.12.2026)

[Raport](DG-03-DK01-01.md). Wspólny S3/R3 z DK-01 DG-03, część 1/2: sekcje 1–3, R3 21/47 i S3 21/47 lokalnie PASS, 3 dowody, 8 przykładów oraz 3 TikZ i tekst ciągły. 44 miejscowe doprecyzowania istniejącego materiału; blob `060959b03f192576a73c5e214eb5dce28b90f1f6`. Zachowano wszystkie 46 etykiet, 80 zwykłych i 1 kwalifikowany odsyłacz, 10 TikZ, 11 dowodów i 17 przykładów; sekcje 4–7 identyczne. Osiem zależności zgodnych z E3/DG-01. Bez ponawiania rachunków E3 ani audytu niezmienionych dowodów. Następnie część 2/2 od w. 1540; formalny DK-01, technika, routing i aktywacja otwarte. Bez PDF/CI i zmian DG4/TD4.

## DG-03 — wspólny S3/R3 z DK-01, część 2/2 (30.12.2026)

[Raport](DG-03-DK01-02.md). Wspólny S3/R3 z DK-01 DG-03, część 2/2 zakończona: sekcje 4–7, 26/26 jednostek w obu osiach lokalnie PASS, 8 dowodów, 9 przykładów i 7 TikZ. 90 miejscowych doprecyzowań, 134 w obu częściach. Pełny zakres DK-01: 7/7 sekcji, R3 47/47, S3 47/47, 11/11 dowodów, 17/17 przykładów, 10/10 ilustracji. Blob `280f6ab487f27bb85f1f7ae24cf49424cccdb8dc`. Sekcje 1–3 identyczne; wszystkie 46 etykiet, 80 zwykłych i 1 kwalifikowany odsyłacz, dowody, przykłady i bloki TikZ zachowane. Osiem zależności zgodnych. DG-01–03 merytorycznie domknięte, bez powtarzania audytów; dalej dostępny izolowany odbiór techniczny i przekazanie do centralnego routingu, rejestrów i aktywacji. Brak formalnego PASS i CI/PDF na docelowych wejściach. Nie zmieniano DG4/TD4.

## DG-01–03 — izolowany odbiór techniczny (30.12.2026)

[Raport](DG-01-03-odbior-techniczny-lokalny.md). Lokalne audyty DG-01–03 zakończone; 21/21 zależności zgodnych na wejściu, 131 unikatowych etykiet, 53 dowody, 43 przykłady, 29 TikZ. Izolowany skład 115 stron, kod 0, zero overfull; 4 znane zewnętrzne odsyłacze oczekują na centralny routing. DG-02 korekta jednego zdania bez zmiany matematyki (blob `c7120705c353adf4db0b6cf28383debae6574cdc` → `d8907d0d22b035d655d53da89b276927eb9a89e0`, lokalna rewalidacja równoważności). Merytoryczny zakres DG-01–03 przekazany do centralnego odbioru produkcyjnego; nie zmieniać wejść ani nie powtarzać audytów. Otwarte: uzgodnienie kanonicznych właścicieli, rzeczywisty resolver, bramka regresji, docelowy CI/PDF, rejestry i aktywacja. Następny lokalny zakres: DG-04–05 (po odczycie źródeł i przydziału). Bez ingerencji w DG4/TD4, TD, TG3 i aktywne źródła.
