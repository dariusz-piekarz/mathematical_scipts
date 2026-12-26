# RTPC-21 — odzyskana delta całki Riemanna
Data 2026-12-16. Właściciel: bieżący wątek RTPC, zakres wyłącznie RTPC-21, zgodnie z etapem globalnego S 07. Przygotowanie i jeden audyt naprawczy, jeden wspólny E3/DG-01 oraz jeden wspólny S3/R3 zmienionych jednostek. Nie powtarzano 19 dawnych odbiorów teorii, 16 dowodów ani 4 przykładów poza dotkniętymi jednostkami.

- Źródło: `0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3` → `cf64a482ceadb4563db927eb0dbaedfe10a66cd9`, commity bezpośrednio ITER6 `dbb6c8b92f8a0101581dfeee23aa4636359e52e8` oraz `ec528a0550d135f6252eed55b9fd52d368f99272`.
- Pochodzenie: `docs/pl/am2_materials/26-calki-funkcji-wektorowych.tex`, blob `f0446ae4b0901025ebc91249bacfc8370f704ae2`; sześć fizycznie przywróconych etykiet. Zachowano wszystkie 22 dotychczasowe etykiety, razem 28. Nie przenoszono zbędnej ilustracji współrzędnych ani pozostałych przykładów już reprezentowanych w RTPC.
- Dawny formalny odbiór: `2026-12-16-RTPC-19-25-formal-acceptance.md`, blob RTPC-21 `0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3`. Nie przypisujemy jego PDF nowemu blobowi.

## Audyt naprawczy

Rozdzielono oszacowanie przez supremum (bez wymagania ciągłości) od dokładniejszej nierówności całkowej (wymagana całkowalność seminormy), udowodniono ograniczoność każdej seminormy przez zmianę jednego punktu pośredniego w ustalonym podziale, odwołano się do już dowiedzionej lokalności zamiast twierdzenia dla funkcji ciągłych. Uogólniono przemienność z ciągłą mapą liniową, bez zmiany jej dowodu. Przy odzyskiwaniu archiwum przepisano notację sum i całek do konwencji RTPC, zweryfikowano możliwość użycia rzeczywistych współrzędnych dla przestrzeni zespolonej, dodano przypadek zerowego wymiaru, jawne dziedziny funkcji i zbiorów oraz właściwe hipotezy zupełności. W końcowej korekcie lokalnej doprecyzowano typ rodziny operatorów i przedział podziału, nie zmieniając rachunków.

## Wspólny E3/DG-01 i odrębny wspólny S3/R3 (odczyt autorski, nie niezależna recenzja)

| Etykieta i wiersz | DG-01: istotny krok i kontrola | E3 | R3 | S3 |
|---|---|---|---|---|
| `prop:riemann-seminorm15a`, 187 | Riemannowskie sumy, dodatnia długość każdego podprzedziału, zmiana pojedynczego punktu, skończone maksimum; lokalność przy zupełności ciągowej; oszacowanie całkowe tylko przy skalarnej całkowalności | n/d | PASS | PASS |
| `thm:riemann-functorial15a`, 274 | Liniowość i ciągłość T przenosi granicę sum, nie wymaga zupełności F | n/d | PASS | PASS |
| `ma2:thm:vector-integral-coordinates`, 373 | Dodatnie minimum normy na zwartej sferze współczynników, ciągłość współrzędnych, oszacowanie błędu epsilon/d, d=0 i część rzeczywista/urojona | n/d | PASS | PASS |
| `ma2:cor:vector-integral-lebesgue-finite`, 425 | Rzeczywista baza, skończona suma zbiorów nieciągłości, jawna ograniczoność i skalarne kryterium dla odcinka dodatniej długości | n/d | PASS | PASS |
| `ma2:prop:vector-integral-norm`, 462 | Zastosowanie oszacowania seminormowego do normy; w skończonym wymiarze ograniczoność i ciągłość p.w., w Banachu istnienie całki ciągłej | n/d | PASS | PASS |
| `ma2:ex:vector-integral-norm-failure`, 490 | Każdy wymierny punkt może wystąpić najwyżej dwa razy; suma kwadratów wkładów <=2 średnica, obie niezależne rodziny znaczników dają sumy normy 1 i 0 | PASS, sprawdzony rachunek | PASS | PASS |
| `ma2:thm:vector-riemann-sufficient`, 552 | Oscylacja punktowa i domknięty zerowy D_eta, względne pokrycie z liczbą Lebesgue'a, wspólne rozdrobnienie, oba błędy <epsilon/2; Cauchy w Banachu | n/d | PASS | PASS |
| `ma2:ex:vector-operator-strong-not-norm`, 1132 | Diagonały modułu 1, kontrola ogona kwadratów i skończonej sumy, całki współrzędnych zerowe, N-ta współrzędna dla dwóch podziałów daje 2pi i -2pi, różnica >=4pi | PASS, sprawdzony rachunek | PASS | PASS |

DG-01: lokalny odczyt 8/8 jednostek i odpowiadających dowodów/argumentacji; E3: dwa odzyskane kontrprzykłady 2/2 w delcie (direct_e3_review, bez fikcyjnej nowej sekwencji 1+1); R3 8/8 i S3 8/8 osobno, w tym wprowadzenie lokalnej miary, normy i rodzin punktów pośrednich. Stare dowody na niezmienionych jednostkach zachowane. Zastosowania wcześniejszych dwóch twierdzeń w istniejącym RTPC-21 zachowują moc, gdyż wyłącznie osłabiono hipotezę ciągłości w twierdzeniu funktorialnym i w liniowości, zachowując poprzednią nierówność dla funkcji ciągłych. W pełnym rozdziale Riemann nie musi implikować całkowalności normy; nowy kontrprzykład świadczy o tej różnicy. Formalne rejestry czekają na zakresowy odbiór techniczny i wspólne rozliczenie rzeczywistych zależności.

## Nowe zależności i technika

- AM2-28 `ma2:thm:riemann-box-lebesgue-criterion`, blob `3a0c89487cef8963a2ab2fb60c91025ce3761465`: odczytano sformułowanie dla rzeczywistej funkcji ograniczonej na prostokącie dodatnich długości; zastosowania dla n=1 oraz liczby Lebesgue'a z dowodu.
- ME-04 `thm:lebesgue-outer-regular`, blob `5909ede35bd1d0a5aede12c5c994003fd69d88a2`: fizyczny cel potwierdzony.
- Zależności lokalne: definicja sum, kryterium Cauchy'ego i lokalność, istnienie całki ciągłej, przemienność z mapami liniowymi, silna całka rodziny operatorów; bez nowych niezaplanowanych zależności do innych skryptów.
- Kontrola struktury aktualnego tekstu: 28/28 unikatowych etykiet, wszystkie 22 wcześniejsze obecne, brak błędów zagnieżdżenia środowisk. Zewnętrzne odsyłacze nie były sprawdzane przez pełny resolver. Istniejące trzy odsyłacze lokalne między rozdziałami pozostają niezmienione.
- `tools/check_math_standards.py --self-test`: PASS, na wyizolowanym drzewie zawierającym RTPC-21 przed i po zmianie 0 kandydatów/0 nierozstrzygniętych; powtórzenie tylko na finalnym blobie po doprecyzowaniu typów 0/0. Nie jest to globalny przebieg standardów.
- Automatycznie uruchomione przebiegi push na commicie `ec528a0550d135f6252eed55b9fd52d368f99272` obserwowano jako queued/in_progress/pending, m.in. router i resolver; nie uruchamiano dodatkowego CI ani nie przypisywano PASS.
- Status techniczny i formalny: OTWARTY. Przekazanie do odbioru zakresowego razem z planowaną deltą RTPC-22/24/25 i krótkim odsyłaczem RTPC-18, aby nie kompilować wielokrotnie. Kanoniczne statusy obecnie dotyczą historycznego blobu; nie wpisywać nowego PASS, dopóki technika nie zostanie rozliczona.

**Następnie: RTPC-22/24/25 — Riemann + silna mierzalność → Bochner; Riemann → Dunford/Pettis, z lokalnością, ograniczonością i przybliżaniem zbiorów mierzalnych. RTPC-18 — odsyłacz do AM2-15.**
