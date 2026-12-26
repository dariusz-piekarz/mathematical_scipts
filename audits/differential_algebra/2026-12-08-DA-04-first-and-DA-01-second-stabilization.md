# DA-04 — pierwszy odczyt; DA-01 — drugi odczyt stabilizacyjny

Stan odczytu a904d1b3dd8d9d031c0742ec09eefa4de16a4a41; naprawy DA-01 w 54a415b6cd6040761f8dff3c694b955a998b743d oraz korekta językowa w tym zapisie. Gałąź da-r3-s3-01-04-repair-20261208. Bloby przed ostatnią korektą: 01: 4591c8e0945cf2df18b742694765609ca34d4fd5; 02: 2d158d76aa3a9805ba57cb8143b8fefa3232db3b; 03: 20275565c6532d9861c3b3e092364566506fe3b5; 04: b5079b888914b4526208b5773de6aba908306255. Odczytano AGENTS, DK-01, plan i rejestry. Na ITER6 w stanie 00a7cac1c48343361ede367a87761799e4080365 wszystkie cztery DA nadal miały bloby wyjściowe z diagnostyki; nie stwierdzono równoległej zmiany ich źródeł.

## DA-04 — rewalidacja sześciu jednostek

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| lokalna interpretacja | PASS lokalny | PASS lokalny | regularny punkt wzoru i wieża zarodków algebraicznych, logarytmicznych, wykładniczych; stałe C |
| aa:tw:laurent-hyperexp-criterion | PASS lokalny | PASS lokalny | s_0 ma postać Liouville'a także w K_0(t), dodanie skończonej części dokładnej, pusty S, dla k<0 zmiana generatora |
| aa:tw:sine-integral-nonelementary | PASS lokalny | PASS lokalny | punkt przedziału hipotetycznej funkcji pierwotnej, t=e^{ix}, kryterium przy k=1 i przeszkoda prostego bieguna |
| aa:tw:logarithmic-integral-nonelementary | PASS lokalny | PASS lokalny | wybór x_0≠0, h=1, log I nie zawiera 0, składanie z wykładniczą |
| aa:tw:elliptic-integral-nonelementary | PASS lokalny | PASS lokalny | nierozkładalny wielomian, zanurzenie ilorazu i zgodność D, punkt regularny; część algebraiczna zachowana |
| aa:prz:rational-primitive | PASS lokalny | PASS lokalny | dysk bez biegunów, gałęzie logarytmów, pusta suma |

6/6 bez zmian DA-04. Łącznie 15/15 jednostek ostatniej partii ma pierwszy lokalny czysty odczyt. Nie oznacza to formalnego DK-01: zależności wymagają ponownego uzgodnienia po zmianach DA-01.

## DA-01 — drugi odczyt teorii

Odczyt całego pliku 711 wierszy w stanie a904d1b. Zewnętrzne cele odsyłaczy sprawdzone semantycznie: aa:wn:charzero-separable w TG-01 (7f5a40d32455edb3dd1958b3f1561892d33b8218), aa:tw:primitive-element i aa:tw:trace-norm-embeddings w TG-04 (b9081a92bf3284c477020e610826e9ddbb53508b). Wszystkie trzy sformułowania zgodne z użyciem (char 0, skończone rozdzielcze rozszerzenie i domknięcie zawierające L). Oba bloby TG identyczne na gałęzi roboczej i sprawdzonym ITER6. Nie wykonano pełnego resolvera aliasów ani ponownego audytu TG.

| Jednostka (wiersze w stanie odczytu) | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp 8–17 | PASS lokalny | PASS lokalny | rola D,f,F |
| aa:def:differential-field 21–32 | PASS lokalny | PASS lokalny | charakterystyka 0, typ D, C_K |
| aa:st:differential-field-rules 34–64 | defekt szczegółowości | PASS lokalny | zamknięcie jądra na mnożenie wynika z Leibniza, nie addytywności; jawnie 1∈C_K |
| aa:def:differential-extension 114–127 | PASS lokalny | PASS lokalny | L/K, D i homomorfizm nad K |
| tekst 129–133 | PASS lokalny | PASS lokalny | f,F,G∈L, F-G stałe |
| aa:tw:algebraic-derivation-extension 137–200 | defekt szczegółowości | defekt | typ f^D i f'; jawnie zachowanie podrozszerzeń przez derywację kompozytu, konieczne dla zgodności ograniczeń |
| da:st:algebraic-extension-constants 202–220 | PASS lokalny | PASS lokalny | wielomian minimalny i rozdzielczość |
| aa:cor:algebraic-constants 222–236 | PASS lokalny | PASS lokalny | domkniętość C i obie inkluzje |
| tekst 268–271 | PASS lokalny | PASS lokalny | baza transcendencji |
| da:tw:transcendence-basis-derivation 273–339 | PASS lokalny | PASS lokalny | delta:K[B]→L i F→L, wzór ilorazu, wspólne skończone podrozszerzenie; TG-04 |
| aa:tw:differential-trace-norm 360–408 | PASS lokalny | PASS lokalny | zanurzenia K-liniowe, domknięcie, rozdzielczość, norma; TG-01/04 |
| konstrukcja 428–455 | PASS lokalny | PASS lokalny | K[t], K(t), niezależność reprezentacji, przypadki Dt=a i Dt=ht |
| aa:lem:primitive-extension-constants 457–503 | defekt szczegółowości | defekt | jawnie ciało formalnych szeregów, zanurzenie funkcji wymiernych, termwise D i zgodność z przedłużeniem |
| aa:lem:exponential-extension-constants 556–590 | defekt szczegółowości | defekt | analogicznie jawna derywacja formalna i jej ograniczenie, bez zmiany kryterium |
| aa:def:elementary-differential-extension 627–654 | PASS lokalny | PASS lokalny | wieża podciał, trzy typy generatorów, r=0, C_E=C_K |
| aa:uw:elementary-versus-liouvillian 656–674 | PASS lokalny | PASS lokalny | kwantyfikacja i warunek logarytmiczny |
| podsumowanie 705–710 | PASS lokalny | PASS lokalny | zapowiedź zastosowania |

13/17 teorii bez nowych zmian; 4/17 wymagają ponownej lokalnej stabilizacji po pięciu zamianach (oraz drobnej korekcie językowej). W tym odczycie przykłady (10: differential-rational-field, zero-derivation-and-positive-characteristic, derivative-algebraic-sqrt, algebraic-new-constants, transcendence-basis-derivation, differential-quadratic-trace-norm, logarithmic-extension, new-constant-obstruction, exponential-extension, elementary-automorphisms) przejrzano w kontekście zastosowań, nie zaliczano odrębnego odbioru 1+1 i nie powtarzano historycznych rachunków. Zmiany dowodów nie zmieniły sformułowań wyników, ale rewalidacja zależnych jednostek DA-02–04 i dalszych rozdziałów nadal konieczna przed formalnym odbiorem. Zachowano etykiety, środowiska i cele odsyłaczy (porównanie dokładnych sekwencji). Nie wykonano CI/PDF, nie zmieniono manifestu ani rejestrów i nie scalano. DA-13 pozostaje odroczony.
