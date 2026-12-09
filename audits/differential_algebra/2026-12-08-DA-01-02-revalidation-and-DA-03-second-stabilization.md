# DA-01–02 — rewalidacja; DA-03 — drugi odczyt stabilizacyjny

Stan odczytu 627668dc2d8e9dedef141bb05f7446e76d1c7448; naprawy 4f7772753426b5f4ae059dc82e19831c52eac40c, uzupełnione korektą składni i oznaczeń w tym zapisie. Gałąź da-r3-s3-01-04-repair-20261208. Bloby odczytu DA-01 514cb2133ee72baa5a64d9fa89b1173a8512949a, DA-02 d6e54d234be6b40d971b64cdc09662ce69fe6ed6, DA-03 20275565c6532d9861c3b3e092364566506fe3b5. Odczytano AGENTS, DK-01, plan i rejestry. Na ITER6 w stanie bb5ad4ec1ffff84e95878f78df94618df14bdfd5 wszystkie cztery rozdziały DA zachowały bloby wyjściowe, a bloby AA-09/11/12 i TG-01/04 zgodne z poprzednimi dowodami audytu.

## DA-01 — drugi czysty odczyt czterech dowodów po ostatnich naprawach

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| aa:st:differential-field-rules | PASS lokalny | PASS lokalny | Leibniz i podciało, odwrotności, char 0, potęgi ujemne |
| aa:tw:algebraic-derivation-extension | PASS lokalny | PASS lokalny | rozdzielczy wielomian, dobry wzór na K[alpha], zgodność na kompozycie, jednoznaczność |
| aa:lem:primitive-extension-constants | PASS lokalny | PASS lokalny | formalne szeregi z ograniczeniem wykładników z góry; iloczyny współczynnikowe skończone; porównanie dwóch najwyższych współczynników po usunięciu stałej |
| aa:lem:exponential-extension-constants | PASS lokalny | PASS lokalny | zachowanie wykładników przez D, rozdzielenie (j+k)h, m≠0 i równoważność |

4/4 bez zmian na tym samym blobie co poprzedni czysty odczyt. W połączeniu z poprzednimi 13/17 czystymi jednostkami drugi odczyt teorii DA-01 lokalnie zakończony (17/17), sceptyczny odbiór i odrębny odbiór przykładów pozostają otwarte.

## DA-02 — pierwszy czysty odczyt sześciu jednostek

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| da:thm:differential-ideal-quotient | PASS lokalny | PASS lokalny | rzutowanie różniczkowe, jądro, przypadek I=R |
| da:def:differential-polynomial | PASS lokalny | PASS lokalny | unia przy kanonicznych zanurzeniach, skończony nośnik |
| da:thm:differential-polynomial-universal | PASS lokalny | PASS lokalny | phi_N, zgodność ograniczeń, D_A^j, możliwość A=0 |
| rząd, stopień, współczynnik wiodący i separant | PASS lokalny | PASS lokalny | dziedzina niestałych P, r=0, pierścień wartości S_P; zgodność z następnym twierdzeniem |
| da:st:differential-evaluation-kernel | PASS lokalny | PASS lokalny | P,Q, właściwe jądro do ciała, inkluzje zbiorów rozwiązań |
| da:ex:linear-differential-equation | PASS lokalny | PASS lokalny | izomorfizm ilorazu z niezerową dziedziną, właściwość ideału, stopnie w K |

6/6 bez zmian; 5 jednostek teorii ma pierwszy czysty odczyt po naprawach, jeden przykład odczyt lokalny bez awansu E3. Drugi czysty odczyt tych pięciu jednostek i odrębny odbiór przykładów otwarte.

## DA-03 — drugi odczyt teorii

Odczyt całego pliku. Zgodność hipotez DA-01: twierdzenie o przedłużaniu algebraicznym i twierdzenie o śladzie i normie (skończoność, char 0), kryterium braku nowych stałych w kroku pierwotnym (brak rozwiązania w E_{j-1}), kryterium i konstrukcja kroku wykładniczego oraz definicja rozszerzenia elementarnego. Zmiany w dowodach DA-01 nie zmieniają tych hipotez ani konkluzji. Wymaga to jeszcze sceptycznej kontroli całej partii.

| Jednostka | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | motywacja i odsyłacz DA-01 |
| aa:def:liouville-form | PASS lokalny | defekt językowy | poprawiono składnię kwantyfikacji |
| tekst o lokalnych logarytmach | PASS lokalny | PASS lokalny | wspólny dysk bez biegunów i zer |
| aa:def:liouville-polynomial-part i uzasadnienie | defekt szczegółowości | PASS lokalny | przestrzeń funkcji właściwych wraz z zerem, jednoznaczność rozkładu oraz F-liniowość projekcji |
| aa:lem:liouville-polynomial-parts | defekt szczegółowości | defekt | jawnie Q=0, D(1)=0, zakres j, właściwa lub zerowa pochodna; sprecyzowana konkluzja o części wielomianowej |
| aa:uw:liouville-negative-powers | PASS lokalny | PASS lokalny | formalny szereg i ograniczony zakres konkluzji |
| wstęp schodzenia | PASS lokalny | PASS lokalny | trzy typy rozszerzeń |
| aa:lem:liouville-algebraic-descent | PASS lokalny | PASS lokalny | d odwracalny w C, normy niezerowe, brak konieczności normalności |
| aa:lem:liouville-log-descent | PASS lokalny | defekt | jawnie P∈F, w tym 0; c=p_1≠0 w przypadku stopnia 1 |
| aa:lem:liouville-exp-descent | PASS lokalny | PASS lokalny | porównanie potęg, stałe, A Da=D(Aa) |
| aa:tw:liouville-elementary-integration | PASS lokalny | defekt | zakres indeksu j indukcji malejącej |
| aa:uw:liouville-scope | PASS lokalny | PASS lokalny | warunek braku nowych stałych |
| tekst końcowy | PASS lokalny | PASS lokalny | granice i następne zastosowanie |

8/13 jednostek teorii bez zmian, 5/13 poprawiono (8 celowanych zamian oraz korekty składni i oznaczeń). Odczytano też sześć przykładów: liouville-rational, liouville-norm-sqrt, liouville-log-step, liouville-exp-step, liouville-new-constants, liouville-nonclosed-constants. Bez zmian w tym odczycie, bez odrębnego awansu 1+1 i powtarzania historycznych rachunków. Sekwencje etykiet, środowisk i dotychczasowych odsyłaczy zachowane.

Pozostaje drugi czysty odczyt pięciu jednostek DA-02, rewalidacja pięciu jednostek DA-03, druga stabilizacja DA-04, sceptyczny odbiór i zależności dalszych rozdziałów. Bez formalnego DK-01/E3/DG-01, CI/PDF, aktualizacji manifestu/rejestrów i scalenia. DA-13 pozostaje odroczony.
