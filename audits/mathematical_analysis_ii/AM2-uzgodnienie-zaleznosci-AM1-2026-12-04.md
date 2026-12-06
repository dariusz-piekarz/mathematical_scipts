# AM2 — celowana kontrola zależności od AM1 (04.12.2026)

Drzewo źródłowe f7793acafb2d37fb1b33f290721b3da39bafe8de; rejestr wejściowy 1074738b2b900a35202e0c0d6016987d16acff09. Sprawdzono 18 unikatowych relacji w 12 rozdziałach, wszystkie źródła i zależności zgodne z identyfikatorami rejestru. Porównano stare i bieżące bloby pięciu plików AM1, listę sekcji, etykiety, bloki twierdzeń oraz miejsca użycia w AM2 (także opisowe, bez formalnej etykiety). Nie powtarzano pełnych audytów.

| AM2 | AM1 | Konkretna kontrola | Wynik |
|---|---|---|---|
| 01 | 07 | Ciągi Cauchy'ego, zupełność R i C, kryterium ciągowe: stare bloki bez zmian; dodano końcowe sekcje potęg i e. | PASS |
| 02 | 09 | Kryterium Cauchy'ego, porównanie, szereg geometryczny, kryteria ilorazowe/pierwiastkowe: bez zmian. | PASS |
| 03 | 09 | Rozbieżność harmonicznego, sumy częściowe szeregów nieujemnych, porównanie: bez zmian. | PASS |
| 04 | 09 | Geometryczne, harmoniczny, zbieżność nieujemnych i porównanie: bez zmian; q^0=1 zgodne. | PASS |
| 05 | 09 | Szereg harmoniczny, porównanie i zbieżność szeregu kwadratów: bez zmian. | PASS |
| 05 | 18 | Prawo dodawania exp, ciągłość i niezerowanie, log rzeczywisty, arctan i wzór Eulera, polarność i jądro exp=2pi i Z zachowane; sekcje 18.1, 18.4, 18.5 nadal odpowiadają przywołaniom. | PASS |
| 06 | 09 | Sumowalność nieujemnych liczb i rachunek szeregów: bez zmian. | PASS |
| 07 | 18 | Skalarny szereg wykładniczy i oszacowanie normy exp a; exp(1)=e teraz jawnie wyprowadzono z konstrukcji e; zgodność. | PASS |
| 09 | 09 | Harmoniczny, porównanie i ma1:thm:geometric-series bez zmian. | PASS |
| 09 | 18 | Wzór Eulera, |e^{it}|=1, monotoniczność sin na [0,pi/2], symetria sin(pi-t) i dodatniość na (0,pi) zachowane; sekcja 18.4 bez zmiany numeru. | PASS |
| 11 | 09 | ma1:thm:root-test, ma1:thm:series-comparison i harmoniczny zachowane. | PASS |
| 11 | 18 | ma1:def:exponential-series zachowana, log(1)=0 oraz funkcje exp/log i arctan zachowane; zmiana konstrukcji potęg nie zmienia szeregu potęgowego. | PASS |
| 12 | 16 | ma1:thm:heine-cantor zachowane; zmienione dowody lematu potęg i przykładu bez Höldera nie są używane. | PASS |
| 12 | 18 | Pierwiastki jedności, wzory dodawania cos, monotoniczność cos i wartości w wielokrotnościach pi, dodatniość sin, logarytm: zachowane. | PASS |
| 12 | 25 | ma1:thm:convex-second-derivative bez zmian; wklęsłość sin na [0,pi/2] nadal daje sin u >= 2u/pi. | PASS |
| 13 | 16 | ma1:thm:heine-cantor, ma1:thm:holder-uniform, ma1:thm:uniform-extension, ma1:def:metric-closure zachowane; nowy dowód właściwości dodatnich potęg zapewnia te same własności dla alpha>0. | PASS |
| 13 | 18 | ma1:thm:trig-addition, ograniczenie |sin t|<=1, ciągłość i wartości w pi/2 oraz 3pi/2 i okresowość zachowane. | PASS |
| 20 | 25 | ma1:thm:convex-first-derivative oraz kryteria różniczkowe wypukłości bez zmian. | PASS |

W AM1-07 zachowano poprzednie bloki, dodano dwie sekcje. W AM1-09 zmieniono przykład szeregu silniowego i dodano wyniki dotyczące e. W AM1-16 zmienił się dowód lematu potęg i przykładu braku Höldera; twierdzenia użyte przez AM2 są zachowane. W AM1-18 uzgodniono definicję potęg i dowody dotyczące funkcji elementarnych, zachowując wskazane własności oraz numery sekcji; konwencja 0^0=1 dla ustalonego wykładnika zerowego nie koliduje z kontrolowanymi użyciami. W AM1-25 poprawiono odsyłacz i opis końca przedziału w nierówności Bernoulliego; kryteria wypukłości użyte w AM2 bez zmian.

| Zależność AM1 | Historyczny blob | Zweryfikowany aktualny blob |
|---|---|---|
| 07-podciagi-ciagi-cauchyego-i-zupelnosc.tex | 1c4cfcafd7ea4e8b5dd42debc0f7f6d2a1a8bf09 | f9e23f4fff1c6f56e3aab607902115f3438ddfa3 |
| 09-szeregi-liczbowe.tex | 07e35f796d660d38b6c9ef649e59db936cbc53cb | 0de7598057b0960d890adb992c9e89a0ff059858 |
| 18-funkcje-elementarne.tex | 678f9a6b8c8852ee2497eec69d1f8271056fe2f9 | 5e0cb0432fa4c2795595e2f9e4e700efa6ac7fab |
| 16-jednostajna-ciaglosc.tex | 71148250c7818c973c3aa7e3339f84df9fe31a61 | d85c6c0846d30ac4a4598b42c73fd6001907d643 |
| 25-wypuklosc-i-wkleslosc.tex | 5520fec511f6801011e06754d870c7452ae5be12 | 12456fb435b02abc4f3b8422dc9f6979477b6b95 |

Odbiór dotyczy zgodności konkretnych użyć w AM2, nie pełnego audytu nowych dowodów AM1. Bez zmian TeX. Historyczne dowody audytowe pozostają niezmienione. Nowy CI/PDF oraz pełny odbiór interaktywny pozostają otwarte. W chwili pierwszego odczytu CI 47358911318 był pending.
