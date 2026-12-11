# AP — mapa migracyjna AA-22–24

AP-owner; migawka 838972ca221e53ab01f6ff6230d008953cf3068e, projekt v2 (22 rozdziały). 52 unikatowe etykiety, 24 bloki proof, 23 historycznie odebrane przykłady, 48 jawnych wystąpień odsyłaczy w trzech źródłach. Bez modyfikacji TeX, aliasów, formalnych rejestrów i aktywacji. Nie jest to ponowny audyt dowodów.

## Źródła i odbiory

| AA | Aktualny blob | Reviewed blob E/M | Historyczny CI/PDF blob | E/M | R3/S3 | CI/PDF |
|---|---|---|---|---|---:|---|
| AA-22 | c87712ec3e972fa36b1d9f7bfc748eefdb8eec7f | bdc116b28c4518d16167e295ef5fd15c055cdb9d | bdc116b28c4518d16167e295ef5fd15c055cdb9d | E3/verified | 5/5 | stale/stale |
| AA-23 | c9487f8c6e9945cf403329eded4de3bfe7cf4785 | 79c95c573b2abd7c75f2fc24011fa1b24451c5d8 | 89246f6082d4d103f9d43dcc6c9c5c628983b21e | E3/verified | 5/5 | stale/stale |
| AA-24 | dbdd0982e9f48fe6bb11ab5f34a2d2bb7baf9320 | 5966b50b98f2de8ae8c857f15af6707a38968f8a | 5966b50b98f2de8ae8c857f15af6707a38968f8a | E3/verified | 6/6 | stale/stale |

Źródła odbioru w audits/abstract_algebra: 2026-12-05-AA-22-25-skeptical-confirmation.md (AA-22), 2026-12-05-AA-24-restabilization-skeptical.md (AA-24), 2026-12-06-AA-global-consistency-final-07-23.md (AA-23, lokalne 2+1 dla odpowiedniości i ilorazu lokalizacji oraz wniosków). Odbiór techniczny 2026-12-06-AA-22-25-technical-acceptance.md: CI 47583514599, artefakt 15959617629, PDF 215 stron, strony 184–188/189–195/196–203. Dodatkowy odbiór AA-23: CI 47683080407, artefakt 16000998866, PDF 227 stron, strony 203–204; rejestr CI/PDF wciąż wskazuje starszy blob (nie modyfikować w tym etapie). Raport 2026-12-09-AA-21-24-R3-S3-local-revalidation.md potwierdza 16/16 zgłoszeń na aktualnych blobach, bez pełnego nowego DK-01. Rejestry example_detail_audit.json, global_detail_audit.json i audit_registry.json odczytane. Zachować historię, nie przyznawać statusów AP.

## Podział jednostek (proponowany)

| AP | Etykiety | Zakres |
|---|---:|---|
| AP-02 | 1 | AA-23 w.158–245: odpowiedniość pierwszych zachowująca i odzwierciedlająca inkluzje oraz pełny, nieetykietowany rachunek izomorfizmu ilorazu lokalizacji. |
| AP-07 | 18 | AA-24 w.7–471,493–613,714–723,800–813 i etykieta rozdziałowa: całkowitość, determinant trick, przechodniość, skończoność modułowa, lying-over/going-up, nieporównywalność, skończone włókna, przykłady Gaussa, domknięcie całkowite, nieprzykład. |
| AP-08 | 9 | AA-22 w całości: moniczność po zmianie trójkątnej, pełna normalizacja nad dowolnym ciałem dla niezerowej algebry (także z nilpotentami i dzielnikami zera), wniosek dla dziedziny o stopniu transcendencji i wszystkie przykłady, w tym bez etykiet. |
| AP-09 | 24 | AA-23 poza w.158–245; AA-24 w.472–492,614–713,724–799: niezmienniczość wymiaru, wymiar wielomianów i skończenie generowanych dziedzin, oba przykłady ostrza (drugi ma też pełną normalizację), rysunek krzyżujących się prostych. |

### Kolejność logiczna i niedublowanie

- aa:tw:krull-localization-primes i następujący po dowodzie rachunek ilorazu lokalizacji przechodzą do AP-02, razem z zachowaniem wcześniejszego odbioru. Dowód lying-over w AA-24 w.310 używa dokładnie odpowiedniości pierwszych. Przeniesienie jej do AP-09 stworzyłoby zależność wsteczną AP-07→AP-09. W AP-02 scalić z aa:tw:prime-local-correspondence z AA-12 dopiero po uzgodnieniu treści: zachować dodatkową równoważność inkluzji oraz pełny argument ilorazu (nie utożsamiać go automatycznie z ogólną lokalizacją ilorazu przez dowolny ideał). Dwie stabilne etykiety mogą identyfikować jeden wynik po udokumentowanym porównaniu. Wnioski o wymiarze i wysokości pozostają AP-09.
- AP-07 poprzedza AP-08. Wniosek aa:wn:noether-dimension daje r=trdeg Frac(A), nie jeszcze wymiar Krulla. Dowód zawiera samodzielny determinant trick z AA-24; po porównaniu można zastąpić ten fragment jawnym zastosowaniem AP-07, bez utraty argumentu, ale nie skracać przed rewalidacją. AA-22: nie ograniczać normalizacji do ciała nieskończonego lub dziedziny jak w geometrycznej wersji ALG-04.
- AP-09: najpierw definicja wymiaru, ilorazy i lokalizacje, wymiar PID i argument dla dwóch zmiennych; następnie niezmienniczość wymiaru w rozszerzeniu całkowitym (wymaga lying-over/going-up/incomparability), wymiar wielomianów i wymiar skończenie generowanych dziedzin przez AP-08. Sprawdzić kolejność przykładów, nie utożsamiać wymiaru dziedziny z dowolnej algebry. Wymiar Krulla oraz twierdzenie o wysokości to różne wyniki; ogólna wysokość Krulla pozostaje w AP-16 zgodnie z projektem v2.
- Definicję domknięcia całkowitego z AA-24 w.714–723 przenieść wcześniej do AP-07. Pełny przykład normalizacji ostrza w.726–799 zostaje w AP-09, bo kończy się zastosowaniem niezmienniczości wymiaru. Zachować obliczenie jądra, całkowitości, równości ciał ułamków, całkowitego domknięcia i niegłówności ideału; AP-07 może zapowiedzieć przykład jako odsyłacz lekturowy. ALG-03 zachowuje geometryczną interpretację; nie usuwać dowodu bez porównania zakresów i ciał. aa:prz:integral-cusp i aa:prz:integral-cusp-normalization mają części wspólne, ale różne zakresy — zachować obie etykiety.
- AA-09/10/11/19/21 i AA-18 pozostają właścicielami ogólnych podstaw: pierścienie i ilorazy, PID/UFD, Gauss, ciała ułamków, bazy transcendencji, tensor. Skończoność włókien AA-24 zawiera konstrukcję algebry tensorowej; nie usuwać jej przez utożsamienie z definicją włókna geometrycznego. Jawne odsyłacze AA-23 do AP-02 i AA-24 do AP-07–09 wykazane poniżej; sprawdzić też niejawne przesłanki i porównania z ALG-00/01/04.

## Pełna mapa 52 etykiet

| Stary rozdział | Wiersz | Etykieta | Docelowy rozdział |
|---|---:|---|---|
| AA-22 | 2 | `aa:ch:noether-normalization` | AP-08 |
| AA-22 | 45 | `aa:lem:noether-monic` | AP-08 |
| AA-22 | 128 | `aa:prz:noether-f2` | AP-08 |
| AA-22 | 158 | `aa:tw:noether-normalization` | AP-08 |
| AA-22 | 242 | `aa:wn:noether-dimension` | AP-08 |
| AA-22 | 288 | `aa:prz:noether-parabola` | AP-08 |
| AA-22 | 338 | `aa:prz:noether-nonfinite` | AP-08 |
| AA-22 | 380 | `aa:prz:noether-nilpotents` | AP-08 |
| AA-22 | 401 | `aa:prz:noether-zero-divisors` | AP-08 |
| AA-23 | 3 | `aa:ch:krull-dimension` | AP-09 |
| AA-23 | 17 | `aa:def:krull-dimension` | AP-09 |
| AA-23 | 54 | `aa:cor:krull-dim-zero` | AP-09 |
| AA-23 | 70 | `aa:prz:krull-field-integers` | AP-09 |
| AA-23 | 82 | `aa:tw:krull-quotient-primes` | AP-09 |
| AA-23 | 120 | `aa:cor:krull-quotient-bound` | AP-09 |
| AA-23 | 136 | `aa:cor:krull-nilradical` | AP-09 |
| AA-23 | 158 | `aa:tw:krull-localization-primes` | AP-02 |
| AA-23 | 247 | `aa:cor:krull-localization-bound` | AP-09 |
| AA-23 | 263 | `aa:cor:krull-height-local` | AP-09 |
| AA-23 | 282 | `aa:tw:krull-pid` | AP-09 |
| AA-23 | 310 | `aa:lem:krull-plane-dimension` | AP-09 |
| AA-23 | 394 | `aa:prz:krull-crossed-lines` | AP-09 |
| AA-23 | 445 | `aa:fig:crossed-lines` | AP-09 |
| AA-23 | 450 | `aa:tw:krull-product-dimension` | AP-09 |
| AA-23 | 498 | `aa:prz:krull-maximal-varying-heights` | AP-09 |
| AA-23 | 550 | `aa:prz:krull-dual-numbers` | AP-09 |
| AA-23 | 574 | `aa:prz:krull-infinite-dimension` | AP-09 |
| AA-23 | 601 | `aa:prz:krull-local-example` | AP-09 |
| AA-23 | 615 | `aa:uw:krull-transcendence-preview` | AP-09 |
| AA-24 | 3 | `aa:ch:integral-extensions` | AP-07 |
| AA-24 | 25 | `aa:def:integral-element` | AP-07 |
| AA-24 | 37 | `aa:prz:integral-sqrt` | AP-07 |
| AA-24 | 53 | `aa:lem:integrality-determinant` | AP-07 |
| AA-24 | 104 | `aa:tw:integrality-transitive` | AP-07 |
| AA-24 | 147 | `aa:tw:integral-finite-type-finite-module` | AP-07 |
| AA-24 | 179 | `aa:prz:integral-infinite-extension` | AP-07 |
| AA-24 | 213 | `aa:lem:integral-maximal` | AP-07 |
| AA-24 | 264 | `aa:tw:integral-lying-over` | AP-07 |
| AA-24 | 313 | `aa:tw:integral-going-up` | AP-07 |
| AA-24 | 341 | `aa:tw:integral-incomparability` | AP-07 |
| AA-24 | 368 | `aa:tw:integral-finite-fibers` | AP-07 |
| AA-24 | 464 | `aa:uw:integral-fibers-finite-module` | AP-07 |
| AA-24 | 472 | `aa:cor:integral-dimension` | AP-09 |
| AA-24 | 495 | `aa:prz:integral-gaussian-five` | AP-07 |
| AA-24 | 536 | `aa:prz:integral-gaussian-three` | AP-07 |
| AA-24 | 565 | `aa:prz:integral-gaussian-two` | AP-07 |
| AA-24 | 598 | `aa:prz:integral-localization-failure` | AP-07 |
| AA-24 | 615 | `aa:tw:polynomial-krull-dimension` | AP-09 |
| AA-24 | 673 | `aa:cor:finite-type-dimension` | AP-09 |
| AA-24 | 698 | `aa:prz:integral-cusp` | AP-09 |
| AA-24 | 727 | `aa:prz:integral-cusp-normalization` | AP-09 |
| AA-24 | 801 | `aa:prz:integral-nonexample` | AP-07 |

## Wszystkie 48 wychodzących wystąpień

Uwzględniono także poprzednią mapę AA-12–14. Cele spoza obu map zachowują aktualnych właścicieli; odsyłacze do ALG-03/04 mają charakter porównawczy lub lekturowy. W szczególności w.724 przyporządkowano jako wprowadzenie do przykładu w AP-09. Zmiana odsyłacza LaTeX wymaga rzeczywistej kontroli importów, nie tylko aliasu aplikacji.

| Źródło | Wiersz | Makro | Stary cel | Nowe źródło | Docelowy cel |
|---|---:|---|---|---|---|
| AA-22 | 155 | atlasref | `ALG-04::tw:noether-norm` | AP-08 | ALG-04::tw:noether-norm |
| AA-22 | 199 | ref | `aa:lem:noether-monic` | AP-08 | AP-08::aa:lem:noether-monic |
| AA-22 | 283 | ref | `aa:tw:transcendence-degree` | AP-08 | aa:tw:transcendence-degree |
| AA-22 | 347 | ref | `aa:wn:noether-dimension` | AP-08 | AP-08::aa:wn:noether-dimension |
| AA-22 | 357 | ref | `aa:tw:noether-normalization` | AP-08 | AP-08::aa:tw:noether-normalization |
| AA-23 | 15 | ref | `aa:ch:pierscienie` | AP-09 | aa:ch:pierscienie |
| AA-23 | 128 | ref | `aa:tw:krull-quotient-primes` | AP-09 | AP-09::aa:tw:krull-quotient-primes |
| AA-23 | 152 | ref | `aa:tw:krull-quotient-primes` | AP-09 | AP-09::aa:tw:krull-quotient-primes |
| AA-23 | 168 | ref | `aa:tw:prime-local-correspondence` | AP-02 | AP-02::aa:tw:prime-local-correspondence |
| AA-23 | 191 | ref | `aa:def:localization` | AP-02 | AP-02::aa:def:localization |
| AA-23 | 223 | ref | `aa:lem:local-ideal-membership` | AP-02 | AP-02::aa:lem:local-ideal-membership |
| AA-23 | 228 | ref | `aa:tw:ring-isomorphism` | AP-02 | aa:tw:ring-isomorphism |
| AA-23 | 257 | ref | `aa:tw:krull-localization-primes` | AP-09 | AP-02::aa:tw:krull-localization-primes |
| AA-23 | 271 | ref | `aa:tw:krull-localization-primes` | AP-09 | AP-02::aa:tw:krull-localization-primes |
| AA-23 | 335 | ref | `aa:tw:gauss-irreducibility` | AP-09 | aa:tw:gauss-irreducibility |
| AA-23 | 424 | ref | `aa:fig:crossed-lines` | AP-09 | AP-09::aa:fig:crossed-lines |
| AA-23 | 502 | ref | `aa:tw:krull-pid` | AP-09 | AP-09::aa:tw:krull-pid |
| AA-23 | 503 | ref | `aa:lem:krull-plane-dimension` | AP-09 | AP-09::aa:lem:krull-plane-dimension |
| AA-23 | 569 | ref | `aa:cor:krull-nilradical` | AP-09 | AP-09::aa:cor:krull-nilradical |
| AA-23 | 616 | atlasref | `ALG-04::tw:dim-trdeg` | AP-09 | ALG-04::tw:dim-trdeg |
| AA-23 | 623 | ref | `aa:tw:krull-pid` | AP-09 | AP-09::aa:tw:krull-pid |
| AA-23 | 624 | ref | `aa:lem:krull-plane-dimension` | AP-09 | AP-09::aa:lem:krull-plane-dimension |
| AA-24 | 66 | ref | `aa:def:integral-element` | AP-07 | AP-07::aa:def:integral-element |
| AA-24 | 115 | ref | `aa:lem:integrality-determinant` | AP-07 | AP-07::aa:lem:integrality-determinant |
| AA-24 | 173 | ref | `aa:lem:integrality-determinant` | AP-07 | AP-07::aa:lem:integrality-determinant |
| AA-24 | 300 | ref | `aa:lem:integral-maximal` | AP-07 | AP-07::aa:lem:integral-maximal |
| AA-24 | 310 | ref | `aa:tw:krull-localization-primes` | AP-07 | AP-02::aa:tw:krull-localization-primes |
| AA-24 | 333 | ref | `aa:tw:integral-lying-over` | AP-07 | AP-07::aa:tw:integral-lying-over |
| AA-24 | 377 | ref | `aa:tw:integral-finite-type-finite-module` | AP-07 | AP-07::aa:tw:integral-finite-type-finite-module |
| AA-24 | 380 | ref | `aa:tw:integral-lying-over` | AP-07 | AP-07::aa:tw:integral-lying-over |
| AA-24 | 479 | ref | `aa:tw:integral-lying-over` | AP-09 | AP-07::aa:tw:integral-lying-over |
| AA-24 | 480 | ref | `aa:tw:integral-going-up` | AP-09 | AP-07::aa:tw:integral-going-up |
| AA-24 | 488 | ref | `aa:tw:integral-incomparability` | AP-09 | AP-07::aa:tw:integral-incomparability |
| AA-24 | 538 | ref | `aa:prz:integral-gaussian-five` | AP-07 | AP-07::aa:prz:integral-gaussian-five |
| AA-24 | 586 | ref | `aa:prz:integral-gaussian-three` | AP-07 | AP-07::aa:prz:integral-gaussian-three |
| AA-24 | 587 | ref | `aa:prz:integral-gaussian-five` | AP-07 | AP-07::aa:prz:integral-gaussian-five |
| AA-24 | 604 | ref | `aa:prz:integral-sqrt` | AP-07 | AP-07::aa:prz:integral-sqrt |
| AA-24 | 623 | ref | `aa:tw:krull-pid` | AP-09 | AP-09::aa:tw:krull-pid |
| AA-24 | 643 | ref | `aa:lem:noether-monic` | AP-09 | AP-08::aa:lem:noether-monic |
| AA-24 | 663 | ref | `aa:lem:integrality-determinant` | AP-09 | AP-07::aa:lem:integrality-determinant |
| AA-24 | 664 | ref | `aa:cor:integral-dimension` | AP-09 | AP-09::aa:cor:integral-dimension |
| AA-24 | 686 | ref | `aa:tw:noether-normalization` | AP-09 | AP-08::aa:tw:noether-normalization |
| AA-24 | 690 | ref | `aa:lem:integrality-determinant` | AP-09 | AP-07::aa:lem:integrality-determinant |
| AA-24 | 692 | ref | `aa:cor:integral-dimension` | AP-09 | AP-09::aa:cor:integral-dimension |
| AA-24 | 694 | ref | `aa:wn:noether-dimension` | AP-09 | AP-08::aa:wn:noether-dimension |
| AA-24 | 709 | ref | `aa:ch:noether-normalization` | AP-09 | AP-08::aa:ch:noether-normalization |
| AA-24 | 717 | ref | `aa:tw:integrality-transitive` | AP-07 | AP-07::aa:tw:integrality-transitive |
| AA-24 | 724 | atlasref | `ALG-03::tw:normalize-cusp` | AP-09 | ALG-03::tw:normalize-cusp |

## Odsyłacze przychodzące

Historyczne grafy AA z 06.12 wykazują tylko odsyłacze wewnątrz trójki AA-22–24 do jej etykiet; nie są aktualnym globalnym resolverem. Graf ALG z 07.12 wskazał 11 trafień w 5 rozdziałach; te pliki odczytano ponownie na aktualnej migawce, uzyskując 11 wystąpień:

| Plik źródłowy | Wiersz | Makro | Stary cel | Nowy właściciel |
|---|---:|---|---|---|
| 03-punkty-osobliwe-i-geometria-lokalna-krzywych-algebraicznych.tex | 408 | atlasref | `AA-24::aa:prz:integral-cusp-normalization` | AP-09 |
| 04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | 816 | atlasref | `AA-24::aa:ch:integral-extensions` | AP-07 |
| 04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | 816 | atlasref | `AA-22::aa:tw:noether-normalization` | AP-08 |
| 04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | 816 | atlasref | `AA-23::aa:def:krull-dimension` | AP-09 |
| 05-rozdmuchania-i-rozwiazywanie-osobliwosci.tex | 1351 | atlasref | `AA-24::aa:prz:integral-cusp-normalization` | AP-09 |
| 12-morfizmy-schematow.tex | 800 | atlasref | `AA-24::aa:lem:integrality-determinant` | AP-07 |
| 12-morfizmy-schematow.tex | 831 | atlasref | `AA-24::aa:tw:integral-lying-over` | AP-07 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 13 | atlasref | `AA-23::aa:def:krull-dimension` | AP-09 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 176 | atlasref | `AA-23::aa:tw:krull-localization-primes` | AP-02 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 937 | atlasref | `AA-23::aa:cor:krull-height-local` | AP-09 |
| 17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex | 1479 | atlasref | `AA-23::aa:tw:krull-quotient-primes` | AP-09 |

Nie wykonano pełnego skanu przychodzących odsyłaczy w całym Atlasie, w tym dawnych identyfikatorów w testach, importerach i niejawnych zależności. Wymagany przed migracją. W szczególności stare AA-38/39/40 mogą być wykorzystywane przez innych odbiorców.

## Aliasy historyczne

Projekt 52 nowych bezpośrednich qualified_label_aliases dla AA-22–24 według tabeli. Dodatkowo sześć istniejących aliasów AA-38/39/40 już wskazuje na te źródła. Nie tworzyć łańcuchów, ponieważ resolver ich nie śledzi; przepiąć stare aliasy bezpośrednio:

| Stare kwalifikowane wystąpienie | Aktualny właściciel | Docelowy właściciel |
|---|---|---|
| `AA-38::aa:tw:noether-normalization` | AA-22 | AP-08::aa:tw:noether-normalization |
| `AA-39::aa:def:krull-dimension` | AA-23 | AP-09::aa:def:krull-dimension |
| `AA-40::aa:ch:integral-extensions` | AA-24 | AP-07::aa:ch:integral-extensions |
| `AA-40::aa:lem:integrality-determinant` | AA-24 | AP-07::aa:lem:integrality-determinant |
| `AA-40::aa:prz:integral-cusp-normalization` | AA-24 | AP-09::aa:prz:integral-cusp-normalization |
| `AA-40::aa:tw:integral-lying-over` | AA-24 | AP-07::aa:tw:integral-lying-over |

Nie znaleziono źródłowych label_aliases do tych etykiet w odczytanej konfiguracji. Rozdziałowe etykiety AA-22/23/24 przekierować jednoznacznie na AP-08/09/07; dodać w przyszłości informację nawigacyjną o podziale AA-23/24. Łącznie obie mapy: 134/134 etykiety, 65 proof, 46 historycznie odebranych przykładów, 78 jawnych odsyłaczy wychodzących, 32 lokalnie rewalidowane zgłoszenia R3/S3. 134 nowe aliasy projektowane, 6 historycznych kwalifikowanych + 5 źródłowych DA do przepięcia. Brak zmian konfiguracji. Nie uruchomiono CI/PDF ani testów resolvera; przed integracją pełny skan przychodzących, uzgodnienie właścicieli, testy importów LaTeX i aliasów bez łańcuchów, zachowanie historii odbiorów.

Następnie: jednostki ALG-00/01/04, porównanie czysto algebraicznych twierdzeń z 134 etykietami AA, hipotezy i dowody, decyzje o jednym właścicielu oraz zachowanie geometrycznych zastosowań.
