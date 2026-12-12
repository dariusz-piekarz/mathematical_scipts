# LIE-02 — naprawy R3/S3 i jednokrotna rewalidacja

Źródło chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex. Poprzedni blob fcf00aa41c4eb011088e651b45d6ccfa54215125, formalny odbiór E3/DG-01 na tym blobie (audits/lie_algebras/2026-12-08-LIE-02-technical-acceptance.md, CI 48074982319, artefakt 16172833950). Wyjątek AGENTS §5.1. Diagnostyka c50c5ac4a2142df03fe17b781d4e3b838dd7fcb8.

87 kontrolowanych zamian w cd4cbed13a8de0a799fe4cd94692067910d08b17; pięć miejsc poprawionych w toku odczytu w bcd5afb941d2169cd8a3495dd60babc71bd1a797 (delta Kroneckera, ker rho, jawny warunek nilpotentności g, stopień n_3, zero na ilorazie). Ostatni odczyt tylko tych miejsc. Końcowy blob 185d0df723aa0fea74bfe9782bbe824f105e7e2c. Zakres: wyłącznie jednostki z defektem według diagnostyki, bez powtarzania odebranych rachunków i dowodów.

| Jednostka | R3 | S3 | Wynik lokalnego odczytu |
|---|---|---|---|
| aa:def:lie-algebra | PASS | PASS | Podalgebra jest podprzestrzenią nad K, rozpiętość nawiasów nad K; definicja bez zmiany. |
| 40–47, konsekwencje aksjomatów | PASS | PASS | x,y,z∈g; antysymetria wynika z alternowania także w char 2. |
| aa:prz:associative-lie | PASS | PASS | Wspólny typ x,y,z∈A; V nad K; wszystkie indeksy jednostek macierzowych z 1,…,n; rachunek komutatora bez zmian. |
| aa:prz:classical-lie | PASS | PASS | Macierze tego samego stopnia w rachunku śladu; bloki n×n i I_n; zamkniętość komutatorowa i wymiary pozostają poprawne. |
| aa:def:lie-ideal | PASS | PASS | g,h nad wspólnym K; x,y∈g; warunki ideału i homomorfizmu bez zmiany. |
| 146–148, sl_n | PASS | PASS | n dodatnie całkowite; ślad komutatora znika, zatem ideał. |
| aa:tw:lie-quotient | PASS | PASS | g/a ma nawias z reprezentantów w g; przy zmianie reprezentantów różnica w ideale; ker f⊂g, im f⊂h, izomorfizm zachowany. |
| aa:def:lie-representation | PASS | PASS | Działanie g×V→V; niezmienniczość U dla każdego x; ker rho={0} równoważne wierności. |
| 195–202, moduły | PASS | PASS | Działanie na klasach dobrze określone z niezmienniczości U; naturalna reprezentacja to inkluzja. |
| aa:def:adjoint-lie | PASS | PASS | ad_x:g→g jest liniowe z dwuliniowości, ad:x↦ad_x określone, centrum jawne. |
| aa:def:lie-derivation | PASS | PASS | K-liniowość i wspólne ciało automorfizmu jawne, tożsamość bez zmiany. |
| aa:prop:lie-derivations | PASS | PASS | D,E w Der(g), x,y w g; ad(g) obraz homomorfizmu, [D,ad_x]=ad_Dx daje ideał. |
| aa:prop:exp-derivation | PASS | PASS | I=id_g, t rzeczywiste, całkowite k, x,y∈g, oszacowanie wspólne dla u,v; majoranta i dowód zachowania nawiasu nadal stosowalne. |
| aa:def:lie-series | PASS | PASS | Indeksy centralnego ≥1 i pochodnego ≥0 całkowite; klasa dodatnia poza g=0; jawna konwencja skrótów. |
| aa:lem:lie-series | PASS | PASS | U,W ideały g, zakresy i,j,k określone; indukcja i inkluzje niezmienione. |
| aa:prop:lie-series-images | PASS | PASS | Hipoteza nilpotentności/rozwiązalności odnosi się do g, obrazy przy surjekcji, zakresy k rozróżnione; argument indukcyjny bez zmiany. |
| aa:prz:triangular-lie | PASS | PASS | F_r w M_n(K), iloczyn podprzestrzeni jako rozpiętość iloczynów, indeksy całkowite; F_rF_s⊂F_{r+s} wynika z jednostek macierzowych. |
| aa:prz:heisenberg-sl2 | PASS | PASS | K charakterystyki zero, a,b,c∈K, jednostki 3×3 oraz 2×2 rozróżnione; obliczenia centrum i szeregu pochodnego zachowane. |
| 506–509, operator nilpotentny | PASS | PASS | N∈End_K(V), wykładnik całkowity dodatni; definicja bez zmiany. |
| aa:lem:engel-ad | PASS | PASS | L_X,R_X działają na End_K(V), X^0=id_V; komutują przez łączność; dla k=2m−1 każdy składnik ma zerową potęgę czynnika. |
| aa:tw:engel-linear | PASS | PASS | T_Y w End_K(l/h), reprezentacja h, zero w ilorazie, k≥1; normalizator jawnie przez kwantyfikację Y∈h. U niezerowe, X∈l poza h zachowuje U, jądro niezerowe. Nie zmieniono indukcji. |
| aa:cor:engel-flag | PASS | PASS | d=dim_K V, zakres i, obraz reprezentacji ilorazowej w gl(V/V_1); przeciwobrazy i wybór bazy zgodne z flagą. |
| aa:tw:engel | PASS | PASS | ad_x na g, gamma_i(g) i flagę indeksuje się jawnie; inkluzje prowadzą do gamma_{d+1}=0, implikacja odwrotna bez zmiany. |
| aa:tw:lie-eigenvector | PASS | PASS | V nad K, T∈End_K(V), W_j rozpiętości nad K, r całkowite; ślad na W i char 0 gwarantują mu([x,y])=0. I_U=id_U, y∈h,a∈K; rozkład i funkcjonał dobrze określone. |
| aa:cor:lie-flag | PASS | PASS | Wspólne K, x∈g; niezerowe v daje niezmiennicze Kv, działanie na ilorazie dobrze określone. Indukcja daje flagę; komutatory mają zerową przekątną. |
| aa:prz:lie-hypotheses | PASS | PASS | Pierwszy przykład w gl_2(R). W drugim p pierwsza, char K=p; X,Y:V→V, klasy wielomianów jawne. Obie operacje zachowują ideał (t^p), bo (t^pq)'=t^pq'; [Y,X]=id_V na każdej klasie. Wspólny wektor własny prowadzi do sprzeczności. Nie zmieniono przykładu. |
| 874–883, zakończenie | PASS | PASS | KI⊂gl(V) dla V≠0, I=id_V; algebra abelowa nilpotentna, operator I nie. Rozróżnienie wersji Engela poprawne. |

27/27 zmienionych jednostek PASS, 4/4 pozostałych zachowane z diagnostyki; 31/31 R3 i S3 merytorycznie. Nie zmieniono hipotez merytorycznych, zakresu wyników ani konstrukcji używanych dalej. Zależności: 4/5 blobów identyczne (LA-24, LA-20, LA-19, DG-02); LIE-01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a → 00d7ba943406312085218c36b25ec1664bbd7e42, jedyne zastosowanie w LIE-02 to odsyłacz wprowadzający do układów korzeni, zachowana etykieta aa:ch:root-systems, brak wpływu matematycznego. Raport LIE-01: audits/lie_algebras/2026-12-09-LIE-01-r3-s3-revalidation.md. Historycznych dependency_blobs nie przepisywać.

Kontrola przyrostowa: 25 etykiet w identycznej kolejności, sekwencje begin/end identyczne, 15 różnych celów ref/eqref/atlasref zachowane. Nie uruchomiono resolvera. Manifest wpisu LIE-02 aktualny: 38279 bajtów, SHA-256 18b8ace1faf4950a0e357496021a3636fe8d343db280cfa88ba5ff6e1079d35b, commit b1aca5bcee151e821f05ed3cb3f43b5b386977c2; stary SHA-256 przeliczony i zgodny. Historyczne E3/DG-01 zachować, CI/PDF nie dotyczą nowego bloba. Rejestry do uzgodnienia z raportem. Bez dodatkowego CI/PDF, P2 i ponawiania 2+1/1+1. Następnie LIE-03, techniczny odbiór zbiorczy osobno.
