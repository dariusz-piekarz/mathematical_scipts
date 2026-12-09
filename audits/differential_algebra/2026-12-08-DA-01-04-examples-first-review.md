# DA-01–04 — pierwszy odczyt przykładów (1+1)

Stan odczytu b48ed2b05cf4634c282f102363ce4743ebf25846; naprawy b34931e0a1c6dc90945dd534bb0ac4c580309a93; gałąź da-r3-s3-01-04-repair-20261208. Bloby po naprawach: 01: e7463674ed42da212b3e20a2ab8ca54725dddfb1; 02: d6e54d234be6b40d971b64cdc09662ce69fe6ed6; 03: 7ae679557e4b38f993ba443919fd6323139b2aef; 04: 4159c952c5c3e11969e6ac1cd67a26ebc74a2f56. Odczytano AGENTS, DK-01, standardy, plan i rejestry. Porównano wszystkie 27 środowisk przykładów ze źródłami na ITER6 92ae35cefc8bf0387ce5dffbc1832884736db506, którego cztery bloby są identyczne z historycznie odebranymi w E3. AA-09/11/12/21 oraz TG-01/04 zgodne na obu gałęziach; AA-21 zachowuje także blob 6ca214b4608359ce02ebbe42c5fb2e8368852f8c z historycznego rejestru. Zmiany TG-04 względem historycznego rejestru były już rewalidowane w bieżącym odbiorze teorii.

## Dowody rachunkowe

Odczytano następujące historyczne świadectwa, nie uruchamiano ponownie ich obliczeń:
- DA-01: 2026-12-07-DA-01-stabilization-02-examples.md (10/10 rachunków) i 2026-12-07-DA-01-skeptical-acceptance.md.
- DA-02: 2026-12-07-DA-02-stabilization-01-examples.md i 2026-12-07-DA-02-stabilization-02-skeptical-examples.md (6/6).
- DA-03: 2026-12-07-DA-03-stabilization-01-examples.md i 2026-12-07-DA-03-skeptical-acceptance.md, z historycznym audits/abstract_algebra/ch44_iteration_03.md (4 zmienione i 2 zachowane).
- DA-04: 2026-12-07-DA-04-stabilization-01-examples.md i 2026-12-07-DA-04-stabilization-02-skeptical-examples.md, z historycznym audits/abstract_algebra/ch45_iteration_03.md (5/5).

Porównano dane, metodę i konkluzje każdego przykładu z historycznymi źródłami. Korekty definicji, dziedzin, typów i dowodów w DA-01–04 nie zmieniły podstaw rachunków; w DA-04 Ei została jawnie znormalizowana w 1, co wybiera stałą całkowania bez zmiany pochodnej. W DA-03 przykład t-x dotyczy tej samej nowej stałej, ale teraz nie przypisuje argumentowi nieuzasadnionej konkluzji o jednomianach. Nie powtarzano rachunków od podstaw. Nie przyznano formalnego E3.

## Jednostki i wyniki odczytu

| Rozdział i etykieta | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| DA-01 aa:prz:differential-rational-field | PASS lokalny | PASS lokalny | ciało, x przestępne, formalna pochodna, wzór ilorazu i niezerowość |
| aa:prz:zero-derivation-and-positive-characteristic | PASS lokalny | PASS lokalny | p pierwsze, alpha w domknięciu, jawne odróżnienie od definicji char 0 |
| aa:prz:derivative-algebraic-sqrt | PASS lokalny | PASS lokalny | L/K, jedyna derywacja, alpha≠0, nierozkładalność |
| aa:prz:algebraic-new-constants | defekt szczegółowości | PASS lokalny | dokładne ciało stałych, nie tylko inkluzja; przywołano przykład funkcji wymiernych nad Q(i) |
| da:prz:transcendence-basis-derivation | PASS lokalny | PASS lokalny | dwa różne przedłużenia D, dokładne stałe, zmiana t na t-x |
| aa:prz:differential-quadratic-trace-norm | PASS lokalny | defekt | wcześniejszy przykład dopuszcza dowolne algebraiczne L/K; jawnie ograniczono do K(alpha) stopnia 2 |
| aa:prz:logarithmic-extension | PASS lokalny | PASS lokalny | formalny generator i zarodek rozdzielone, ślad i reszty |
| aa:prz:new-constant-obstruction | defekt szczegółowości | PASS lokalny | dopisano D(t-x)=0 i t-x∉K przez przestępność |
| aa:prz:exponential-extension | PASS lokalny | defekt | pochodna logarytmiczna stałej może być zerowa; doprecyzowano |
| aa:prz:elementary-automorphisms | defekt szczegółowości | PASS lokalny | jawnie odwrotne podstawienia i komutacja z D na generatorach oraz całych ciałach |
| DA-02 da:ex:polynomial-derivation | PASS lokalny | PASS lokalny | R=Q[x] i Z[x], n=0 i n≥1 |
| da:ex:differential-ideal | PASS lokalny | PASS lokalny | obie derywacje, q∈R, właściwość różniczkowa i nieradykalność |
| da:ex:radical-positive-characteristic | PASS lokalny | PASS lokalny | p pierwsze, różniczkowość (x^p), pierwiastek (x) i brak stabilności |
| da:ex:differential-polynomial-eval | PASS lokalny | PASS lokalny | alias zmiennych i a∈K, L=K, rachunek zachowany |
| da:ex:separant | PASS lokalny | PASS lokalny | kontekst m=1, char 0, formalny separant a jego wartość |
| da:ex:linear-differential-equation | PASS lokalny | PASS lokalny | właściwy ideał, iloraz, niezerowe rozwiązanie wyłącznie w rozszerzeniu |
| DA-03 aa:prz:liouville-rational | PASS lokalny | PASS lokalny | dysk poza ±i, gałęzie i stałe zespolone |
| aa:prz:liouville-norm-sqrt | PASS lokalny | PASS lokalny | L=K(alpha), stopień 2, norma i D |
| aa:prz:liouville-log-step | PASS lokalny | PASS lokalny | Dt=1/x, brak nowych stałych, część wielomianowa |
| aa:prz:liouville-exp-step | PASS lokalny | defekt | punkt i D przy interpretacji zarodka, niezerowość u przed Du/u |
| aa:prz:liouville-new-constants | PASS lokalny | PASS lokalny | P=t-x, DP=0, P∉K, poprawiona konkluzja |
| aa:prz:liouville-nonclosed-constants | PASS lokalny | PASS lokalny | reszty całkowite, wymierne c_j, reszta w i niewymierna |
| DA-04 aa:prz:hyperexp-positive-controls | PASS lokalny | defekt | jawnie ustalony punkt zarodka, x_0≠0 dla ilorazu na obszarze bez zera |
| aa:prz:gaussian-erf-value | PASS lokalny | PASS lokalny | erf:R→R, zbieżność, Tonelli dla dodatnich całek, współrzędne biegunowe |
| aa:prz:sine-integral-dirichlet | PASS lokalny | PASS lokalny | delta,M i epsilon, dominacja, oszacowanie ogonów również dla epsilon=0 |
| aa:prz:li-ei-definitions | PASS lokalny | defekt | C rzeczywista dowolna oddzielnie na obu przedziałach; normalizacje Li/Ei jawne |
| aa:prz:rational-primitive | PASS lokalny | PASS lokalny | f, x_0 nie biegun, m_a i k, pusta suma, lokalna gałąź |

19/27 przykładów bez nowych zmian; 8/27 poprawiono w 11 lokalnych zamianach. Rozkład: DA-01 5/10 czysty i 5 naprawionych; DA-02 6/6 czysty; DA-03 5/6 czysty i 1 naprawiony; DA-04 3/5 czysty i 2 naprawione. Kontrola programowa porównania potwierdziła, że wszystkie zmiany źródła mieszczą się wewnątrz istniejących środowisk przykładów, dokładne sekwencje etykiet i środowisk zachowane. Dodano jeden odsyłacz do istniejącego przykładu. Nie dodano przykładów ani nie zmieniono teorii; 63/63 lokalnych odbiorów teorii zachowano na niezmienionych jednostkach. Zależne użycia przykładów wymagają kontroli w odbiorze końcowym.

Przykłady w tekście ciągłym/uwagach: DA-03 aa:uw:liouville-negative-powers oraz DA-04 aa:uw:hyperexponential-obstructions i aa:uw:pole-obstruction-edge mają już udokumentowane odczyty R3/S3 i sceptyczne w raportach teorii; historyczny AA-45 oraz raport DA-04-stabilization-01-examples potwierdzają rachunki w obu uwagach DA-04. Nie są dodatkowymi środowiskami przyklad w mianowniku 27. Nie powtarzano tych rachunków.

Pozostaje pierwszy czysty odczyt ośmiu zmienionych przykładów, sceptyczny odbiór przykładów po zgodności źródeł i zależności oraz pełny odbiór DK-01. Manifest, rejestry (historyczne wpisy pozostają przypięte do starych blobów), CI/PDF, integracja i DA-13 pozostają otwarte. Nie nadano formalnego DK-01/E3/DG-01.
