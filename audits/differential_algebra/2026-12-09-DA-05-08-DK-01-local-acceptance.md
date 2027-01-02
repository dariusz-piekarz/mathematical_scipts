# DA-05–08 — lokalny odbiór R3/S3 i uzgodnienie DK-01

Data 2026-12-09. Baza odczytu 477b85f797896c804514029b7828d09c4bda933e. Kontynuacja raportu 2026-12-09-DA-05-08-R3-S3-coverage-reconciliation.md i trzech raportów targeted-repair-01/02/03. Odczyt 23 zamian z czwartej partii: 17 jednostek formalnych i 3 fragmenty tekstu ciągłego. Dwie usterki czysto językowe w DA-06 poprawiono od razu: przypadki gramatyczne w definicji efektywności oraz podmiot zdania po wzorze wypadkowej. Odczyt poprawionych sformułowań: PASS, treść matematyczna i dowód wypadkowej bez zmian. Przyjęty blob DA-06 198ea91818a471c83147d88461ff723a7eed6ed7 zastępuje 598ef24584ddc13b2ef994f2c8528fddfe468abe.

## Jednorazowy odczyt czwartej partii

DA-05: 4/4. Macierz towarzysząca ma określone wszystkie wpisy, również dla n=1; cytowane istnienie dotyczy ustalonego układu i dowolnego pierścienia PV; ograniczenie automorfizmu przy normalnej H daje naturalną identyfikację grupy ilorazowej; całkowite m>=2 pozwala stosować Eisensteina i rozszerzenie stopnia m.

DA-06: 6/6. Efektywność obejmuje działania, test równości, faktoryzację i dodatkowy test stopnia; Hermite f=R'+S z prostymi biegunami S; wypadkowa jest wielomianem w z, dla B monicznego iloczyn A(a)-zB'(a) także przy A=0, B=1 to iloczyn pusty; rekonstrukcja przez NWD pozostaje poprawna. Uwaga o Rischu ma zakres sekcji; klasyfikacja egzystencjalna odnosi się do stopnia K(r)/K; notacja [x^j] jest zgodna z wyznaczeniem n i przykładem n=0. Zestawienie ma jawny warunek efektywności.

DA-07: 4/4. Dla bieguna rzędu cztery u ma zadane współczynniki, 2c_{-2}c_{-1}−2c_{-2} daje oba przypadki; rho i P są określone, rozwinięcie P'/P=n/x+O(x^-2) również dla P=1; eliminacja nad F opisuje zespoloną rodzinę, P₀ moniczny i kierunki stopnia <n, argument siatki i przypadki k=0,S puste zachowane. Uwaga zakresowa ma jawne hipotezy obliczeniowe.

DA-08: 3/3. Różnica stopni w zredukowanym ułamku nie zależy od wspólnego czynnika stałego; b_a jest współczynnikiem Laurenta; zakres wyborów E_a jest jawny. V jest afiniczną przestrzenią monicznych P, parametry w C^k i kierunki stopnia <n; dowód H'_P=−2theta H_P i siatki działa również dla k=0. W końcowym zastosowaniu r± w jednym domknięciu, E(r) algebraiczne nad E, sigma permutuje indeksy ±, a wronskian niezerowy i stały daje wyznacznik 1.

## Pokrycie jednostek

Wykorzystano odczyty sformułowań w czterech partiach i uzgodnienie z historycznymi raportami skeptical-acceptance, stabilization-02-skeptical-examples i technical-acceptance DA-05–08 (05–07 datowane 2026-12-07, 08 2026-12-08). Historyczne odbiory dowodów i przykładów zachowane; nie powtarzano ich. PASS poniżej dotyczy R3/S3, a nie nowego E3/DG-01. Przytoczone twierdzenia klasyczne pozostają przytoczone.

| Etykieta | Rodzaj | R3 | S3 | Podstawa odczytu / kontekst |
|---|---|---|---|---|
| aa:def:pv-fundamental | definicja | PASS | PASS | K,D,L/K,n,A i U określone; niezależność kolumn z odwracalności. |
| aa:lem:pv-solutions-constants | lemat | PASS | PASS | U^{-1}y jest wektorem stałych; wymiar n oraz jedyność M. |
| aa:st:pv-abel-determinant | stwierdzenie | PASS | PASS | K,L,n,A,U określone; wzór Jacobi i niezerowy wyznacznik. |
| aa:prz:pv-companion | przyklad | PASS | PASS | Ostatni wiersz i nadprzekątna określają wszystkie wpisy także dla n=1; współrzędne wiążą kolejne pochodne. |
| aa:def:pv-differential-ideal | definicja | PASS | PASS | Niezerowy pierścień z jedynką, odsyłacz do ideału różniczkowego; brak utożsamienia z ciałem. |
| aa:def:pv-extension | definicja | PASS | PASS | Warunki na K,C,A,U i generatory R; ciało ułamków wyłącznie dla dziedziny. |
| aa:tw:pv-existence-uniqueness | twierdzenie | PASS | PASS | Dla ustalonego układu istnienie i dziedzinowość każdego PV; C_E=C; jednoznaczność z dokładnością do izomorfizmu nad K. |
| aa:uw:pv-existence-cited | uwaga | PASS | PASS | Lokalizacja macierzy zmiennych i właściwy maksymalny ideał; dziedzinowość i stałe jawnie cytowane. |
| aa:uw:pv-new-constants | uwaga | PASS | PASS | K(t), t przestępny, Dt=0; nowa stała wyklucza PV. |
| aa:def:pv-group | definicja | PASS | PASS | K,D,E/K,A oraz automorfizmy E ustalające K i komutujące z D. |
| aa:tw:pv-automorphism-matrices | twierdzenie | PASS | PASS | U generuje E; M w GL_n(C), jednoznaczność oraz sprzężenie po zmianie bazy. |
| aa:tw:pv-algebraic-group | twierdzenie | PASS | PASS | Hipotezy odziedziczone przez jawny odsyłacz; wymiar obrazu algebraicznego. |
| aa:uw:pv-algebraicity-cited | uwaga | PASS | PASS | Rozróżniono sam homomorfizm od cytowanej algebraiczności. |
| aa:tw:pv-correspondence | twierdzenie | PASS | PASS | E^H jawne, topologia Zariskiego, ciała pośrednie; normalność daje restrykcję G→Aut_D(F/K) z jądrem H i izomorfizm ilorazu. |
| aa:uw:pv-correspondence-cited | uwaga | PASS | PASS | Domkniętość dotyczy podgrup w topologii Zariskiego, nie stałych D. |
| aa:prz:pv-multiplicative | przyklad | PASS | PASS | Zarodek e^x, C(x), minimalny nośnik i współczynniki w K; wszystkie c∈C^×. |
| aa:prz:pv-additive | przyklad | PASS | PASS | Zarodek log w 1, t(1)=0, zakres sumy i współczynniki; translacje c∈C. |
| aa:prz:pv-cyclic | przyklad | PASS | PASS | Całkowite m≥2, t w domknięciu K, Eisenstein i unikalne przedłużenie D; działanie na t i dokładnie m pierwiastków. |
| aa:prz:pv-harmonic | przyklad | PASS | PASS | Zarodek e^{ix}; U odwracalna, wspólny iloczyn t·t^{-1}=1; skala odwrotna. |
| aa:def:pv-liouvillian | definicja | PASS | PASS | Skończona wieża, podciała i generatory, warunek niezerowości tylko przy ilorazie, brak nowych stałych. |
| aa:tw:pv-liouvillian-criterion | twierdzenie | PASS | PASS | Char 0, C algebraicznie domknięte, A,n, składowa Zariskiego; algebraiczne L/K dla r. |
| aa:uw:pv-lie-kolchin | uwaga | PASS | PASS | Riccati→K(r)→PV skalarne; stałe zachowane, D²y/y=q; odwrotność cytowana. |
| aa:prz:pv-erf-liouvillian | przyklad | PASS | PASS | F całkowita z określoną całką, D F=t; wykładniczy i pierwotny krok bez nowych stałych. |
| aa:lem:pv-airy-riccati | lemat | PASS | PASS | Wykluczenie w każdym algebraicznym rozszerzeniu; Puiseux i porównanie rzędów, jawne głębokie przesłanki. |
| aa:tw:pv-airy-group | twierdzenie | PASS | PASS | K,D, E/K i U, grupa w SL₂(C); niespełnienie kryterium liouvillowskiego oraz klasyczne własności grup. |
| aa:uw:pv-airy-deep-inputs | uwaga | PASS | PASS | Wyliczenie cytowanych przesłanek, bez przypisywania wyniku samym rachunkom. |
| aa:def:effective-constants | definicja | PASS | PASS | Efektywna reprezentacja, działania, test równości, faktoryzacja oraz test nieujemnej całkowitości w potrzebnych rozszerzeniach. |
| aa:tw:rational-integration-algorithm | twierdzenie | PASS | PASS | m≥0, R,a_j,c_j typowane; residua i warunek efektywności, lokalna pierwotna. |
| aa:def:hermite-rational | definicja | PASS | PASS | f=R'+S, proste skończone bieguny S; usuwanie przez pochodne wymiernych pierwotnych. |
| aa:prz:hermite-example | przyklad | PASS | PASS | R i S jawne, residuum 5; gałąź logarytmu i brak wymiernej pierwotnej. |
| aa:tw:rothstein-trager | twierdzenie | PASS | PASS | A=0 i B=1 objęte; B bez pierwiastków wielokrotnych, T w C[z], NWD unormowany; iloczyn i rekonstrukcja także dla residuum 0. |
| aa:prz:rt-example | przyklad | PASS | PASS | A,B, zmienna z i NWD określone; dwie wartości residuów oraz przypadek wspólnej wartości. |
| aa:lem:risch-poles | lemat | PASS | PASS | h wielomian, r,s wymierne; rząd j≥1 i brak kasowania wiodącego składnika. |
| aa:tw:risch-polynomial-h-algorithm | twierdzenie | PASS | PASS | h≠0, efektywność i s; rekurencja z=x−a; h=0 odrębne. |
| aa:prz:risch-e-success | przyklad | PASS | PASS | R,S,P oraz stała C określone, U bez zera; sprawdzenie pochodnej i negatywny prosty biegun. |
| aa:prz:risch-gauss-decision | przyklad | PASS | PASS | t=e^{-x²}, h=−2x, s=1; brak wymiernego r przez rząd i stopień. |
| aa:uw:full-risch-scope | uwaga | PASS | PASS | C(x,e^p) z sekcji; cytowany model wież i zakres samodzielnego algorytmu. |
| aa:lem:kovacic-normal-form | lemat | PASS | PASS | a,b wymierne, punkt regularności, A₀ i wykładnicza w zarodkach; odwracalna zmiana i q. |
| aa:lem:kovacic-riccati | lemat | PASS | PASS | Niezerowy zarodek oraz odwrotnie L/K,M/L; z'/z i reguła ilorazu/iloczynu. |
| aa:tw:kovacic-classification | twierdzenie | PASS | PASS | q wymierne efektywnie zadane, algebraiczne rozszerzenie różniczkowe i stopień [K(r):K]; kolejność przypadków. |
| aa:uw:kovacic-citation | uwaga | PASS | PASS | Pełna klasyfikacja cytowana i zakres rozdziałów jawny. |
| aa:lem:kovacic-rational-poles | lemat | PASS | PASS | q wielomian, r wymierne; P bez pierwiastków wielokrotnych i P=1 gdy brak biegunów. |
| aa:tw:kovacic-polynomial-rational-decision | twierdzenie | PASS | PASS | q stałe/zero osobno, parzystość, [x^j]f jawne, dwa wybory i wymuszone n, n=0 objęte; równanie liniowe. |
| aa:prz:kovacic-polynomial-success | przyklad | PASS | PASS | Dwa q i wybory omega,n,P; bezpośrednia weryfikacja całkowitych rozwiązań. |
| aa:prz:kovacic-quadratic-example | przyklad | PASS | PASS | Rozszerzenie C(x)(sqrt x), wybrana gałąź potęg i punkt; nieparzysty stopień q wyklucza wymierność. |
| aa:prz:kovacic-airy | przyklad | PASS | PASS | q=x, jawne rozróżnienie negatywnej gałęzi od pełnego kryterium. |
| aa:def:kov-rational-laurent | definicja | PASS | PASS | f∈C(x), j∈Z, a∈C, pp_a regularna=0, pp_inf wielomianowa. |
| aa:uw:kov-rational-effective | uwaga | PASS | PASS | Jawny model DA-06, test stopnia i efektywne rozszerzenia. |
| aa:lem:kov-rational-local-orders | lemat | PASS | PASS | q,r,a i współczynniki Laurentowskie; rząd m≥2 oraz residuum 1 w punkcie regularnym. |
| aa:lem:kov-rational-local-candidates | lemat | PASS | PASS | k≥1, beta, c_{-j}, z=x−a i efektywność; lista pusta dla nieparzystego k≥3. |
| aa:prz:kov-rational-high-pole | przyklad | PASS | PASS | q, u, współczynniki c_{−2},c_{−1} określone; obie wartości znaku i rachunek części głównej. |
| aa:lem:kov-rational-normal-form | lemat | PASS | PASS | S to wszystkie skończone bieguny q, R suma, omega oraz P; S puste objęte. |
| aa:st:kov-rational-P-equation | stwierdzenie | PASS | PASS | q,u i P≠0, b∈C; równoważność i proste zera w punkcie regularnym. |
| aa:lem:kov-rational-infinity | lemat | PASS | PASS | R∈C(x), rho jawne, P unormowany, n≥0; trzy rozłączne zakresy q, dzielniki niezerowe w odpowiednich przypadkach. |
| aa:tw:kov-rational-complete-algorithm | twierdzenie | PASS | PASS | Efektywność, S, R, omega,n,P i parametry t∈C^k; P₀ moniczny, Q_j kierunki stopnia <n. Eliminacja i siatka także k=0, S puste. |
| aa:uw:kov-rational-not-all | uwaga | PASS | PASS | Zakres rozstrzygalności jawnie ograniczony do efektywnych danych i wymiernych pochodnych logarytmicznych. |
| aa:prz:kov-rational-simple | przyklad | PASS | PASS | q, R i część wielomianowa q; omega,n,P, lokalne rozwiązanie i odrzucony znak. |
| aa:prz:kov-rational-double | przyklad | PASS | PASS | Dwa residua, n, P; parametr c₀≠0 i odrębna gałąź c₀=0. |
| aa:prz:kov-rational-movable | przyklad | PASS | PASS | q, R, omega, n=1, P=x−2; P(1)≠0, biegun ruchomy. |
| aa:prz:kov-rational-negative | przyklad | PASS | PASS | q i t²=x w rozszerzeniu różniczkowym; brak wymiernego r nie wyklucza liouvillowskości. |
| aa:prz:kov-rational-fourth | przyklad | PASS | PASS | q, R,rho,beta,n; n=0 i 1 oraz drugi znak rozstrzygnięte. |
| aa:def:kov2-quadratic | definicja | PASS | PASS | K,D,q oraz L/K i stopień 2; jedyny D i sprzężenie. |
| aa:lem:kov2-trace-discriminant | lemat | PASS | PASS | L/K, r i sprzężony w K(r); phi,Delta, wielomian minimalny; Delta niezerowa i niekwadratowa. |
| aa:lem:kov2-trace-equation | lemat | PASS | PASS | Wspólne L/K, r₁,r₂; dodanie/odjęcie Riccatiego i wybór delta w domknięciu K; Delta=0 bez dzielenia. |
| aa:uw:kov2-quadratic-versus-rational | uwaga | PASS | PASS | Wyróżnik kwadratowy lub zero daje wymierne rozwiązanie, nie świadek stopnia 2. |
| aa:lem:kov2-symmetric-square | lemat | PASS | PASS | F,D,L/F,z₁,z₂, j=1,2; v≠0 dla logarytmicznej pochodnej. |
| aa:lem:kov2-polynomial-equation | lemat | PASS | PASS | q,theta wymierne, P≠0; zwykły punkt i v w zarodkach, równoważność liniowa. |
| aa:def:kov2-infinity-order | definicja | PASS | PASS | p,s niezerowe względnie pierwsze; wspólny stały czynnik nie zmienia różnicy stopni; q=0 osobno. |
| aa:tw:kov2-classical-candidates | twierdzenie | PASS | PASS | q≠0, Gamma, b_a,b_inf, E_a/E_inf; oba znaki i kwantyfikacja wyborów, n≥0; konieczność cytowana. |
| aa:uw:kov2-local-cited | uwaga | PASS | PASS | Status list lokalnych jako cytowanego twierdzenia, jawne granice samodzielnego dowodu. |
| aa:tw:kov2-algorithm | twierdzenie | PASS | PASS | V to moniczne P stopnia n, k=dim_C V, t∈C^k i kierunki stopnia <n. H_P'=−2theta H_P; niezerowe świadki mają tę samą klasę kwadratową; siatka 3^k także k=0. |
| aa:uw:kov2-computation | uwaga | PASS | PASS | Rozmiar siatki 3^k, k wymiar afiniczny; skończoność nie oznacza wydajności. |
| aa:prz:kov2-zero-degree | przyklad | PASS | PASS | q,b₀,E,n=0,P=1; Delta=4x; zgodne potęgi na jednospójnym U bez zera. |
| aa:prz:kov2-positive-degree | przyklad | PASS | PASS | q, E,n=1, P=x−1, Delta=x/(x−1)^2; nieparzysty rząd i sprawdzenie Riccatiego. |
| aa:prz:kov2-infinity-one | przyklad | PASS | PASS | q, E,n, P i Delta=4/x; zgodne gałęzie na U, pochodne. |
| aa:prz:kov2-square-discriminant | przyklad | PASS | PASS | q, E, P=1; Delta=(3/x)^2 i oba pierwiastki wymierne. |
| aa:prz:kov2-airy | przyklad | PASS | PASS | q=x, brak skończonych biegunów, n=−1/2; zakres drugiej gałęzi. |

## Tekst ciągły

- DA-05: wstęp i zakres teorii PV; objaśnienie po definicji PV; rozgraniczenie algorytmów — R3/S3 PASS.
- DA-06: wstęp i konwencja prim; reprezentacja współczynników; krok wykładniczy h=0/h≠0; zestawienie z warunkami efektywności — R3/S3 PASS.
- DA-07: wstęp i ograniczenie do pierwszej gałęzi; rozwinięcie R i P'/P w nieskończoności; połączenie z PV i niezmiennicza prosta — R3/S3 PASS.
- DA-08: wstęp, konwencja K,D i zakres cytowanej teorii; zastosowanie do grupy Galois w ustalonym domknięciu — R3/S3 PASS.

## Wynik

53/53 jednostek teorii, 24/24 przykłady, 77/77 formalnych jednostek; wymienione zakresy tekstu ciągłego pokryte. DK-01 merytorycznie domknięte na wskazanych kandydatach: DA-05 0ef9cc1170e2b18b4582edd1788fda6fb99cc9d1, DA-06 198ea91818a471c83147d88461ff723a7eed6ed7, DA-07 fe72acde3379541b5b5b4e0b632f837cfd11c1cc, DA-08 d2e1eceadeed9992b19aa781904562a02bf4188e. Łącznie 95 zamian z czterech partii i 2 korekty językowe. Zachowane historyczne E3/DG-01; bez nowych formalnych awansów rejestrowych i bez CI. Manifesty, rejestry, kontrola zastosowań dotkniętych zmianą, integracja i odbiór techniczny pozostają otwarte.
