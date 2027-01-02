# LIE-02 — diagnostyka R3/S3 wcześniej odebranego materiału

Odczyt ręczny całego źródła chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex, commit d19ddbb13b3a6210e4637d691def9a7f8bb88ca9, blob fcf00aa41c4eb011088e651b45d6ccfa54215125, wiersze 1–884. Aktywny przydział LIE-owner zgodny z planem. Formalne E3/DG-01 na tym blobie: audits/lie_algebras/2026-12-08-LIE-02-technical-acceptance.md, CI 48074982319 PASS, PDF 95 stron, fizyczne 15–23. Zachować odbiór historyczny wg AGENTS §5.1, bez powtarzania audytów dowodów i rachunków. Oceniono kompletność sformułowań, nie wykonywano nowego pełnego DG-01.

| Jednostka (wiersze odczytu) | R3 | S3 | Ustalenie |
|---|---|---|---|
| 1–21, wstęp i odsyłacze | PASS | PASS | Zakres rozdziału i powiązania wskazane; nie zmieniać aliasów. |
| aa:def:lie-algebra, 22–38 | PASS | defekt | Podalgebra jawnie podprzestrzenią g nad K; rozpiętość w definicji [U,W] nad K. |
| 40–47, konsekwencje aksjomatów | PASS | defekt | Ustalić dowolne x,y,z∈g w ustalonej algebrze Liego nad K. |
| aa:prz:associative-lie, 49–78 | PASS | defekt | x,y,z∈A; V przestrzeń nad K, n dodatnia liczba całkowita; k,l też od 1 do n, delta z tego zakresu; e_r standardowa baza K^n. |
| aa:prz:classical-lie, 80–132 | PASS | defekt | n,m dodatnie całkowite, I_n i J mają jawne rozmiary; X,Y∈M_n(K) w rachunku śladu; określić podalgebry w gl_n i gl_2n; bloki P,Q,R,S∈M_n(K). |
| aa:def:lie-ideal, 136–144 | PASS | defekt | Ustalić ciało K i algebry g,h nad nim; x,y∈g w warunku homomorfizmu. |
| 146–148, zastosowanie do sl_n | PASS | defekt | Jawnie zakres n≥1 całkowitego przez odwołanie do przykładu. |
| aa:tw:lie-quotient, 150–174 | PASS | defekt | Ciało K, x,y∈g, przestrzeń g/a i projekcja; g,h nad tym samym K, obraz i jądro w odpowiednich algebrach; x∈g przy kontroli ideału. |
| aa:def:lie-representation, 176–193 | PASS | defekt | Działanie g×V→V; U zachowane przez rho(x) dla każdego x∈g; zero w jądrze jako podprzestrzeń. |
| 195–202, iloraz modułu i reprezentacja naturalna | PASS | defekt | Jawne g-moduł V, podmoduł U, x∈g i v∈V; reprezentacja naturalna podalgebry l⊂gl(V) jako l→gl(V). |
| aa:def:adjoint-lie, 204–210 | PASS | defekt | Ciało K, ad_x:g→g; nazwać Z(g) centrum, a przyporządkowanie x↦ad_x wprowadzić przed stwierdzeniem. |
| aa:prop:adjoint-lie, 212–230 | PASS | PASS | Dziedzina, przeciwdziedzina i jądro jawne przy kontekście poprzedniej definicji. |
| aa:def:lie-derivation, 234–243 | PASS | defekt | g nad K, liniowość nad K; automorfizm homomorfizm nad K. |
| aa:prop:lie-derivations, 245–269 | PASS | defekt | D,E∈Der(g), x,y∈g w rachunkach; ad(g) jako obraz ad; nawias operatorowy w gl(g). |
| aa:prop:exp-derivation, 271–319 | PASS | defekt | I=id_g, k,j,i całkowite w odpowiednich zakresach, t∈R w ustaleniu dowodu, x,y,u,v∈g; c≥0 wspólna dla wszystkich u,v. Operatorowa zbieżność i odwrotność exp(-tD) zachowane. |
| aa:def:lie-series, 323–337 | PASS | defekt | Ustalić g nad K, zakresy k całkowite, jawne skróty gamma_k i g^(k), istnienie indeksu przy nilpotentności/rozwiązalności, klasa c dodatnia całkowita. |
| aa:lem:lie-series, 339–389 | PASS | defekt | i,j dodatnie całkowite, k≥0 całkowite w inkluzji; U,W ideałami g, nie dowolnej algebry. |
| aa:prop:lie-series-images, 391–412 | PASS | defekt | g,h nad K, podalgebra b⊂g, k≥1 dla centralnego i k≥0 dla pochodnego; U,W⊂g. Jawnie dziedziczenie przez obrazy ilorazowe. |
| aa:prz:triangular-lie, 414–452 | PASS | defekt | n,r,s,k całkowite, F_r⊂M_n(K), jednostki z 1≤i,j≤n; F_rF_s jako rozpiętość iloczynów (lub sformułować bez tej notacji), gamma_k dla k≥1. |
| aa:prz:heisenberg-sl2, 454–470 | PASS | defekt | Nazwać ciało K, a,b,c∈K, odróżnić jednostki 3×3 od 2×2 przy zmianie przykładu; jawnie sl_2(K). |
| 472–499, schemat szeregów | PASS | PASS | Notacja i przestrzenie z dwóch poprzednich przykładów, strzałki ilustrują podane szeregi. |
| 506–509, definicja operatora nilpotentnego | PASS | defekt | N∈End_K(V) dla przestrzeni V nad ciałem K, potęga przez składanie. |
| aa:lem:engel-ad, 511–531 | PASS | defekt | m dodatnie całkowite, L_X,R_X:End_K(V)→End_K(V), Y∈End_K(V), k≥0 całkowite, X^0=I_V. |
| aa:tw:engel-linear, 533–619 | PASS | defekt | T_Y należy do End_K(l/h), mapa Y↦T_Y; k dodatni całkowity, zerowa potęga ilorazu oznacza operator zerowy, a nie klasę liczby; w normalizatorze [Z,h] objaśnić jako [KZ,h] lub jawne dla każdego Y; X∈l poza h w ostatnim kroku, v∈U. |
| aa:cor:engel-flag, 621–648 | PASS | defekt | Indeksy flagi 0≤i≤d; przeciwobrazy przy rzucie V→V/V_1, obraz l to podalgebra gl(V/V_1), v_i dla 1≤i≤d. |
| aa:tw:engel, 650–677 | PASS | defekt | ad_x na g, x∈g w kroku prostym, jawne gamma_i=gamma_i(g), d=dim_K g i zakresy indeksów; [g,V_i] z poprzedniej definicji. |
| aa:tw:lie-eigenvector, 684–782 | PASS | defekt | V nad K, v∈V\{0}; indukcyjny v∈V, T∈End_K(V), W_j rozpiętość nad K, j≥0 całkowite; r dodatnie całkowite, y∈h przy śladzie, I_U=id_U; y∈h, a∈K w jednoznacznym rozkładzie. |
| aa:cor:lie-flag, 784–812 | PASS | defekt | Nazwać K, rho(x) dla x∈g, v∈V niezerowe w dowodzie, rzut na V/Kv i działanie ilorazowe. |
| aa:cor:lie-derived-nilpotent, 815–841 | PASS | PASS | Ideał, ciało i skończony wymiar jawne, operator dołączony ograniczony do a, zastosowanie Engela poprawnie osadzone. |
| aa:prz:lie-hypotheses, 843–872 | PASS | defekt | Pierwszy przykład podalgebra gl_2(R) i działanie na R²; p pierwsza i char K=p; X,Y:V→V, I=id_V, rozpiętość nad K, rozróżnić wielomian f od klasy [f], jawna reguła X([f])=[tf], Y([f])=[f']; dobrze określona na ilorazie przez ideał. |
| 874–883, zakończenie | PASS | defekt | Algebra KI⊂gl(V) dla niezerowej przestrzeni V nad ciałem K, I=id_V; twierdzenie Engela dla operatorów odróżnić od abstrakcyjnego. |

Pokrycie diagnostyczne 31/31, R3 bez wykrytych defektów 31/31, S3 bez wykrytych defektów 4/31, do doprecyzowania 27/31. Nie stwierdzono potrzeby zmiany istotnych hipotez matematycznych; wskazane doprecyzowania zachowują zakres wyników. Odbiór DK-01 pozostaje otwarty do napraw i jednego lokalnego odczytu zmienionych jednostek. Nie otwierać pozostałych jednostek, nie ponawiać E3/DG-01, 2+1, 1+1 ani historycznych rachunków. TeX, manifest i rejestry bez zmian. Brak nowego CI/PDF i wykonawczego P2. Następnie naprawy 27 jednostek, lokalna rewalidacja, aktualizacja manifestu i metadanych z zachowaniem odbiorów historycznych; LIE-03 później.
