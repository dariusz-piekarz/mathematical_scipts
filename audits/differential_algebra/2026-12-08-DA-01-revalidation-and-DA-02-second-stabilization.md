# DA-01 — rewalidacja; DA-02 — drugi odczyt stabilizacyjny

Stan odczytu 811b910ee9a20becc8a4032f78c1bef8956f75ab, naprawy db34e2a86600ede6df4ff9d42e15579b00a050d2, gałąź da-r3-s3-01-04-repair-20261208. Bloby: 01: 514cb2133ee72baa5a64d9fa89b1173a8512949a; 02: d6e54d234be6b40d971b64cdc09662ce69fe6ed6; 03: 20275565c6532d9861c3b3e092364566506fe3b5; 04: b5079b888914b4526208b5773de6aba908306255. Odczytano AGENTS, DK-01, plan i rejestry. Na ITER6 w stanie d5573b73b147c2967289924273035b711f28656b DA-01–04 nadal mają wyjściowe bloby; nie wykryto równoległych zmian ich źródeł.

## DA-01 — ponowny odczyt czterech zmienionych dowodów

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| aa:st:differential-field-rules | PASS lokalny | PASS lokalny | zamknięcie na mnożenie przez Leibniza, 1∈C_K, odwrotności niezerowych, charakterystyka 0 |
| aa:tw:algebraic-derivation-extension | PASS lokalny | PASS lokalny | f^D i f', niezależność reprezentacji, kompozyt skończony, wzór minimalny zapewnia zachowanie podrozszerzeń |
| aa:lem:primitive-extension-constants | PASS lokalny | PASS lokalny | odwrotność mianownika przez szereg geometryczny, skończoność współczynników, derywacja formalna zachowuje K(t), m=0 oraz m≠0, kontrapozycja |
| aa:lem:exponential-extension-constants | PASS lokalny | PASS lokalny | derywacja formalna zachowuje wykładniki, reguła Leibniza, m≠0, u niezerowe |

4/4 bez zmian DA-01. Lokalnie wszystkie 17 jednostek teorii z poprzedniego odczytu przeszło rewalidację na poziomie jednostek. Cztery zmienione dowody mają dopiero pierwszy czysty odczyt po ostatnich naprawach; nie zaliczamy dla nich dwóch czystych odczytów ani sceptycznego odbioru.

## DA-02 — drugi odczyt teorii

Odczyt całego pliku na blobie 2d158d76aa3a9805ba57cb8143b8fefa3232db3b. Zewnętrzne zależności: AA-09 ee2571b14268c5b02146afc91da7cea83eb03fa7 (5 celów: pierscien, ideal, generated-ideal, prime-max-ideal, prime-max-quotient); AA-11 2f2acd42686a863c26294c0dcdf44ccad76a0954 (2 cele: multi-polynomial, poly-universal); AA-12 3b434de8c555b8ed7c86141e4f25947a94a77f74 (4 cele: ideal-radical, radical-ideal, radical-examples, localization). Wszystkie trzy bloby identyczne na ITER6; 11/11 celów odczytano semantycznie (bez pełnego resolvera aliasów). Kryterium pierwszości wymaga jawnie właściwego ideału. Pierścień zerowy dopuszczony. Definicje ciała i rozszerzenia różniczkowego z DA-01 pozostają zgodne.

| Jednostka | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | import AA i motywacja |
| da:def:differential-ring i tekst o stałych | PASS lokalny | PASS lokalny | przemienny pierścień z jedynką, homomorfizm, D(1)=0 |
| da:def:differential-ideal | PASS lokalny | PASS lokalny | przecięcie rodziny, A także puste |
| da:thm:differential-ideal-quotient | defekt szczegółowości | defekt | jawnie rzutowanie różniczkowe, jądro jako ideał i kwantyfikacja r |
| da:thm:differential-radical | PASS lokalny | PASS lokalny | wielomianowy wzór Leibniza, odwracalność n!, radykalność |
| da:st:differential-localization | PASS lokalny | PASS lokalny | dziedzina i S, iloczyny krzyżowe, reguły sumy i iloczynu, jedyność |
| da:def:differential-polynomial | PASS lokalny | defekt | unia rosnącej rodziny, nie nieokreślona suma pierścieni |
| da:thm:differential-polynomial-universal | PASS lokalny | defekt | określono dziedzinę i przeciwdziedzinę phi_N, N,i,j |
| tekst o podstawianiu | PASS lokalny | PASS lokalny | L, D_L, a∈L^m, P i zgodność D |
| definicje rzędu, stopnia, współczynnika wiodącego i separantu | PASS lokalny | defekt | jawna dziedzina obu ostatnich konstrukcji i pierścień wartości separantu |
| da:thm:separant-highest-derivative | PASS lokalny | PASS lokalny | niestały P, r=0, char 0, krok indukcji |
| tekst o rozwiązaniach | PASS lokalny | PASS lokalny | typy zbiorów i warunek dla pustego A |
| da:st:differential-evaluation-kernel | PASS lokalny | defekt | jawne P,Q w pierścieniu różniczkowym |

8/13 teorii bez zmian, 5/13 jednostek teorii poprawiono. Dodatkowo odczytano sześć przykładów: polynomial-derivation, differential-ideal, radical-positive-characteristic, differential-polynomial-eval, separant, linear-differential-equation. W ostatnim poprawiono zastosowanie AA-aa:tw:prime-max-quotient, wskazując właściwość ideału z niezerowości ilorazu. Pięć pozostałych bez zmian w tym odczycie; nie przyznano odrębnego odbioru 1+1 i nie powtórzono historycznych rachunków. 7 zamian w źródle DA-02, dokładne sekwencje etykiet, środowisk i odsyłaczy zachowane.

Pozostaje rewalidacja pięciu jednostek teorii i jednego przykładu DA-02, drugi czysty odczyt czterech zmienionych dowodów DA-01, druga stabilizacja DA-03–04 i sceptyczny odbiór. Bez formalnego DK-01/E3/DG-01, CI/PDF, aktualizacji manifestu/rejestrów i scalenia. DA-13 pozostaje odroczony.
