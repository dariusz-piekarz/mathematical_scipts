# AP-21 — uzupełniająca kontrola kontekstowa S3 i jednorazowy odbiór delty

15.12.2026. Przydział AP-owner, odrębna gałąź ap-13-22-contextual-notation-review-2026-12-15; rodzic 7df40cb30f52cd0c9302ee21849f0c5ccf44b4f5. Aktywne źródło i szkic przed zmianą: a2e859fd8491d0930bce16740064dd8f4d81270d; identyczny blob w PR #73 na 6502f4dd4b28dbdc4780584378701a89260dd1cb. Po zmianie oba źródła: d8cbfddfc203622d7213b0972480b77269922181. Poprzedni odbiór 23/23 R3/S3 i 23/23 rewalidacja, 15 dowodów, 4 przykłady: plan lokalny docs/pl/plan_algebry_przemiennej.md, AP-21 partia 11 i przekazanie 17. Kontrola celowana według decyzji S3 z 15.12.2026 (PR #80); nie jest nowym pełnym audytem R3/S3, E3 ani DG-01.

## Pokrycie
Przejrzano kontekst rozdziału, wszystkie pięć sekcji, 23 etykietowane jednostki, 15 bloków proof i tekst ciągły w zakresie oznaczeń. Nie przeliczano historycznych rachunków, nie ponawiano odbioru tez.

- Typ Cohena--Macaulaya i redukcja do wymiaru zero: 3 jednostek, `ga:def:local-cm-type`, `ga:lem:local-ext-change-regular`, `ga:cor:local-type-reduction`.
- Pierścienie artinowskie i warunek Gorensteina: 6 jednostek, `ga:def:local-socle`, `ga:def:local-gorenstein`, `ga:cor:local-gorenstein-socle`, `ga:thm:local-ci-gorenstein`, `ga:lem:local-artinian-k-dual`, `ga:ex:local-artinian-types`.
- Moduły kanoniczne ilorazów pierścieni regularnych: 5 jednostek, `ga:lem:local-finite-length-ext`, `ga:thm:local-canonical-existence`, `ga:lem:local-canonical-artin-type`, `ga:thm:local-canonical-gorenstein`, `ga:ex:local-canonical-ci`.
- Wymiar injektywny i charakterystyka homologiczna Gorensteina: 7 jednostek, `ga:def:local-injective-dimension`, `ga:lem:local-injective-test`, `ga:lem:local-minimal-free-resolution`, `ga:thm:local-regular-injective-dimension`, `ga:thm:local-canonical-injective-dimension`, `ga:lem:local-artin-finite-injective`, `ga:thm:local-gorenstein-injective`.
- Ostrość implikacji między klasami pierścieni: 2 jednostek, `ga:ex:local-gorenstein-not-ci`, `ga:ex:local-hilbert-samuel-examples`.

## Korekty i pojedynczy lokalny odczyt zmienionych miejsc
- Kontekst rozdziału: jawny skrót CM, przeniesienie wcześniej istniejącej konwencji długości z sekcji 3 do początku rozdziału (używana również w sekcjach 4–5). Ten sam cel AA-16, nie zmienia definicji ani zależności.
- `ga:lem:local-finite-length-ext`: jawne oznaczenie y jako wcześniej wybranego ciągu y_1,...,y_n; kompleks i przypadek n=0 bez zmian.
- `ga:ex:local-canonical-ci`: oznaczenie klas x,y w B przed użyciem bazy, zgodne z identyfikacją B z E; rachunku długości nie powtarzano.
- `ga:thm:local-regular-injective-dimension`: jawne oznaczenie nowego ciągu y; wyrazy i kohomologia kompleksu bez zmian.
- `ga:thm:local-canonical-injective-dimension`: konwencja J^j=0 poza stopniami 0,...,n i definicja C^j również dla j>n przed użyciem różniczki w skrajnym stopniu; kompleks skrócony, zerowanie i przesunięcie bez zmian.
- `ga:thm:local-gorenstein-injective`: przypomnienie modułu kanonicznego właściwej regularnej prezentacji; jawne oznaczenie C=B_{j+1} i parametru redukcji (klasa x_{j+1}). Zastosowanie lematu o zmianie pierścienia, jego założenia i nierówność dla wymiaru injektywnego pozostają identyczne.

Łącznie 7 lokalnych miejsc (8 dokładnych zamian tekstu), w tym wspólny kontekst i dwa miejsca w ostatnim dowodzie. Po pojedynczym odczycie zmienionych sformułowań: notacyjna delta czysta, brak nowych defektów w tym zakresie; wcześniejszych ocen R3/S3 nie awansowano ani nie resetowano. Jednostki bez zmiany zachowują ustalenia historyczne.

Kontrola statyczna: 29 etykiet, 50 lokalnych ref, 73 atlasref (liczba wystąpień); multizbiory etykiet i pełnych odsyłaczy oraz uporządkowana sekwencja środowisk identyczne. Zagnieżdżenie środowisk poprawne. Odwrócenie 8 zamian odtwarza poprzedni tekst dokładnie. SHA256 i rozmiar poprzedniego źródła zweryfikowane z manifestem; nowy rozmiar 76153 bajtów, SHA256 b122111ebcd52169a09ff25d31d2e91d1b18f1319b5d1301a2d04bc60e2a34c4. Zmieniono tylko wpis AP-21 manifestu. AP-22 pozostaje nietknięty na polecenie użytkownika.

## Dalszy etap
Rozliczyć jednorazowe odczyty wcześniejszych korekt AP-01–20 (wyłącznie delty, wykorzystać już wykonane odczyty), po czym przekazać pakiet do centralnego uzgodnienia z PR #73 i #80 na aktualnych wejściach. Bez kolejnych stabilizacji, pełnego E3/DG-01, kompilacji na tym etapie i bez zmiany formalnych rejestrów. Nie przypisuje się starego CI/PDF nowemu blobowi.
