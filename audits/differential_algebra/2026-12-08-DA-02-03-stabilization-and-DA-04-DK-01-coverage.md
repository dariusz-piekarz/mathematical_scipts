# DA-02–03 — stabilizacja; DA-04 — uzupełnienie pokrycia DK-01

Stan odczytu 13f380fd10f527c496432ba6a49ef67788794726; naprawy eea08ffc23b053eeaf0d8d5f5ab4c59448616f53, uzupełnione w tym zapisie o korektę składni wstępu DA-04. Gałąź da-r3-s3-01-04-repair-20261208. Bloby przed korektą składni: 01: d6c67347c7ab493655822caf1e7cd093828d1b2e; 02: 2d158d76aa3a9805ba57cb8143b8fefa3232db3b; 03: 20275565c6532d9861c3b3e092364566506fe3b5; 04: 7db92829efd6830dd48e773380ad355a661f7a0b. Odczytano AGENTS, DK-01, plan i rejestry. Nie przyznano formalnego PASS.

## DA-02 — cztery jednostki
| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| da:ex:polynomial-derivation | PASS lokalny | PASS lokalny | n=0 i n≥1, współczynniki, R i formalne różniczkowanie |
| da:thm:differential-polynomial-universal | PASS lokalny | PASS lokalny | e,f∈N_0, pominięcie zerowych składników, skończone pierścienie i zgodność ograniczeń |
| da:ex:differential-polynomial-eval | PASS lokalny | PASS lokalny | P∈K{y_1}, lokalny alias, L=K |
| da:ex:linear-differential-equation | PASS lokalny | PASS lokalny | alias przed użyciem, indeksy, iloraz i rozwiązania |

4/4 bez zmian. Wcześniejsze 9/13 czystych odczytów i te 4/4 pokrywają 13 jednostek poprzedniej partii lokalnie, z zastrzeżeniem rewalidacji zależności.

## DA-03 — 12 jednostek
| Jednostka | R3 | S3 | Ustalenie |
|---|---|---|---|
| aa:def:liouville-form | PASS lokalny | PASS lokalny | n nieujemne całkowite, niezerowe u_j, stałe, pusta suma |
| tekst o logarytmach | defekt | defekt | sam obszar bez zer nie zapewnia gałęzi globalnej; doprecyzowano wspólny mały dysk, holomorficzność v, reprezentantów zarodków |
| aa:prz:liouville-rational | PASS lokalny | PASS lokalny | dysk poza ±i, współczynniki zespolone |
| aa:uw:liouville-negative-powers | PASS lokalny | PASS lokalny | przypadek E, geometryczne rozwinięcie |
| wstęp schodzenia | defekt | defekt | poprzednie zdanie sugerowało dowolne rozszerzenie; ograniczono do trzech kroków |
| aa:lem:liouville-algebraic-descent | PASS lokalny | PASS lokalny | ślad i normy, n=0, char 0, c_j∈C_F |
| aa:lem:liouville-log-descent | PASS lokalny | PASS lokalny | typy, C_L=C, wykluczenie m≥2, m=1 i stałe |
| aa:lem:liouville-exp-descent | PASS lokalny | PASS lokalny | p_k, przypadek P=0, niezerowy t, porównanie współczynników |
| aa:tw:liouville-elementary-integration | PASS lokalny | defekt | jawnie wybrano w_j w istniejącym ciele i wskazano E_j=E_{j-1}(w_j) także przy kroku trywialnym |
| aa:prz:liouville-exp-step | PASS lokalny | PASS lokalny | t, D, stopień w t |
| aa:prz:liouville-new-constants | defekt argumentacji | defekt | przypadek t-x nie uzasadnia wniosku o jednomianach z kroku wykładniczego; użyto bezpośrednio P=t-x |
| końcowy tekst | PASS lokalny | PASS lokalny | K,D,f i typy elementów |

8/12 bez nowych zmian; 4/12 naprawione, wymagają ponownego odczytu. Rachunki historyczne zachowano.

## DA-04 — odczyt brakującego pokrycia
Źródło przed zmianami a05895f544ecd04220ee6bd3e0de4f0fd9c250dd, 992 wiersze. Wcześniejsze odczyty zachowano tam, gdzie jednostki i zależności zgodne.
| Jednostka / wiersze przed zmianami | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp 8–16 | PASS lokalny | defekt | f∈K, (K,D), char 0 |
| lokalna interpretacja 20–39 | PASS lokalny | defekt | ciało zarodków i podciała zawierające C, punkt i D |
| aa:def:hyperexponential 43–54 | PASS lokalny | defekt | L/F różniczkowe, t∈L× |
| aa:lem:exp-polynomial-constant-field 56–108 | PASS lokalny | defekt | dowolny punkt, zanurzenie K_0 w zarodkach, N oraz pusty iloczyn |
| aa:uw:hyperexponential-obstructions 110–122 | zachowany | zachowany | wcześniejszy odczyt |
| aa:tw:hyperexponential-criterion 126–185 | zachowany | zachowany | wcześniejszy odczyt |
| aa:tw:laurent-hyperexp-criterion 187–247 | PASS lokalny | defekt | ciało bazowe, k∈S, część dokładna v, pusty zbiór |
| aa:prz:hyperexp-positive-controls 249–267 | PASS lokalny | defekt | D, K_0, zarodki, stałe całkowania i domena bez zera |
| aa:lem:simple-pole-obstruction 271–296 | PASS lokalny | defekt | formalna pochodna, typ r,c |
| aa:lem:polynomial-degree-obstruction 298–327 | PASS lokalny | defekt | formalna pochodna i dodatkowy warunek s≠0 |
| aa:uw:pole-obstruction-edge 329–339 | PASS lokalny | defekt | jawne ciało i D |
| aa:tw:gaussian-nonelementary 343–373 | zachowany | zachowany | wcześniejszy odczyt |
| aa:prz:gaussian-erf-value 375–403 | zachowany | zachowany | wcześniejszy odczyt |
| aa:tw:sine-integral-nonelementary 407–441 | PASS lokalny | defekt | ciało zarodków, D i przejście od lokalnej funkcji elementarnej do rozszerzenia |
| aa:prz:sine-integral-dirichlet 443–503 | zachowany | zachowany | wcześniejszy odczyt |
| aa:tw:logarithmic-integral-nonelementary 507–551 | PASS lokalny | defekt | punkt x_0≠0, ciało i D, log I |
| aa:prz:li-ei-definitions 553–578 | zachowany | zachowany | wcześniejszy odczyt |
| wstęp eliptyczny 582–599 | zachowany | zachowany | wcześniejszy odczyt |
| aa:lem:elliptic-charts 601–679 | zachowany | zachowany | wcześniejszy odczyt |
| aa:lem:elliptic-no-poles 681–733 | PASS lokalny | defekt | rozdzielono inwolucję punktów i ciała; A,B i ord_P |
| aa:lem:elliptic-regular-form 735–763 | PASS lokalny | PASS lokalny | współrzędne w trzech przypadkach; niezerowe współczynniki |
| aa:tw:elliptic-integral-nonelementary 765–923 | PASS lokalny | defekt | E/K, C_K, N, omega, tożsamość dg=(Dg)dx, współczynnik Laurenta, wspólny mianownik, punkt i D w interpretacji analitycznej |
| aa:uw:elliptic-residue-warning 925–944 | defekt | defekt | niezależna nad Q jest baza przestrzeni rozpiętej przez c_j, niekoniecznie same c_j |
| aa:prz:rational-primitive 948–970 | PASS lokalny | defekt | dziedzina lokalna, skończony zbiór biegunów, m_a,c_{a,k}, pusta suma |
| podsumowanie 972–992 | PASS lokalny | PASS lokalny | porównanie dwóch przeszkód |

15 jednostek z defektami w DA-04 (w tym wstęp i tekst ciągły), 40 celowanych zamian oraz korekta składni. Zachowano etykiety, środowiska i wcześniejsze cele odsyłaczy; dodano celowane odsyłacze. Nie dodano twierdzeń ani przykładów. Pełny odczyt diagnostyczno-naprawczy DA-01–04 wykonany; formalny DK-01 wymaga czystych odczytów, uzgodnienia zależności i sceptycznego odbioru. Bez CI/PDF, manifestu, rejestrów i scalenia. DA-13 pozostaje odroczony.
