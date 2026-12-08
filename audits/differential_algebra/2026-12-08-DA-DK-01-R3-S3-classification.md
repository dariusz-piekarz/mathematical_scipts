# DK-01 — klasyfikacja wcześniejszych ustaleń DA-01–13 według R3/S3

Punkt kontrolny ITER6 bf6559ac854ee0f6ef4c19b19202c8d0a46035cd, drzewo a601c659aebb89de649f1d32468bfb6bafee7ed7. Wszystkie 13 aktywnych blobów oraz dwa bloby szkiców pozostają identyczne z przypiętymi w raportach. Standard kampanii DK-01: 329d00592860053eb14f36216587bfab39434ab5. Właściciel DA bez zmian.

To reklasyfikacja udokumentowanych wcześniej ustaleń, nie nowy odczyt semantyczny, niezależny audyt matematyczny ani formalny PASS. W tabeli „defekt / do wyjaśnienia” oznacza, że poprzedni raport wskazuje konkretny brak lub konieczność rozstrzygnięcia kontekstu. „Otwarte” oznacza brak nowego udokumentowanego odbioru danego kryterium, nie stwierdzenie błędu i nie PASS. Przy R3 uwzględniono także warunkowe braki dobrego określenia i przypadków brzegowych; ostateczną klasyfikację potwierdza właściciel na źródle. Niektóre pozycje dotyczą kilku jednostek i powtarzają się między raportami. Liczby odnoszą się do pozycji, a nie liczby różnych defektów ani jednostek.

## Zestawienie

| Rozdział | R3 i S3 — kandydaci | S3 — kandydaci, R3 otwarte | Razem |
|---|---:|---:|---:|
| DA-01 | 4 | 2 | 6 |
| DA-02 | 0 | 5 | 5 |
| DA-03 | 3 | 2 | 5 |
| DA-04 | 3 | 4 | 7 |
| DA-05 | 3 | 6 | 9 |
| DA-06 | 4 | 1 | 5 |
| DA-07 | 2 | 5 | 7 |
| DA-08 | 5 | 1 | 6 |
| DA-09 | 3 | 4 | 7 |
| DA-10 | 2 | 7 | 9 |
| DA-11 | 3 | 5 | 8 |
| DA-12 | 0 | 9 | 9 |
| DA-13 | 2 | 5 | 7 |
| Razem | 34 | 56 | 90 |

Priorytet matematyczny: DA-04 (hipotezy twierdzenia Gaussa), DA-08 (stopień rozszerzenia i zakres lematu o śladzie), DA-09 (algebraiczność rozwiązań przy nowych stałych), DA-13 (puste układy). Pozostałe wskazania R3 obejmują m.in. rozszerzenia derywacji, dobre określenie konstrukcji, zakres twierdzeń i przypadki brzegowe. Nie oznacza to, że każda z tych pozycji jest kontrprzykładem do twierdzenia.

## A — [2026-12-08-DA-DK-01-statement-scan.md](2026-12-08-DA-DK-01-statement-scan.md)

Blob raportu: `f852d4a2f0cf9747121310548f88c5e75be56f18`. Liczba pozycji: 39.

| ID | Rozdział | Jednostka / miejsce | R3 | S3 | Ustalenie historyczne |
|---|---|---|---|---|---|
| A01 | DA-01 | aa:lem:primitive-extension-constants, aa:lem:exponential-extension-constants oraz wprowadzenie sekcji 5 | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Jawnie wybrać przestępny t w rozszerzeniu ciał K i określić derywację K(t), zamiast wymagać od czytelnika domyślnego rozszerzenia. |
| A02 | DA-01 | aa:def:elementary-differential-extension | otwarte | defekt / do wyjaśnienia | Wieża podciał różniczkowych E, r nieujemna liczba całkowita, 1≤j≤r i θ_j∈K_j; obecne K_j=K_{j-1}(θ_j) pozwala odtworzyć typ, ale należy uściślić zakres. |
| A03 | DA-01 | aa:prz:derivative-algebraic-sqrt; aa:prz:logarithmic-extension; aa:prz:elementary-automorphisms | otwarte | defekt / do wyjaśnienia | Ustalić rozszerzenie i element α, punkt zarodka logarytmu oraz automorfizm σ:M→M w drugim przypadku (nie ten sam σ z L). |
| A04 | DA-02 | da:st:differential-localization | otwarte | defekt / do wyjaśnienia | Dodać r∈R, s∈S i identyfikację R w lokalizacji; wskazać dziedzinę i przeciwdziedzinę D. |
| A05 | DA-02 | da:ex:differential-ideal | otwarte | defekt / do wyjaśnienia | W tym przykładzie występuje R bez przypisania R=Q[x]. |
| A06 | DA-03 | aa:def:liouville-polynomial-part, aa:lem:liouville-polynomial-parts | otwarte | defekt / do wyjaśnienia | Określić t w rozszerzeniu F, mapę pp_t:F(t)→F[t], a w lemacie przedłużenie derywacji na F(t). |
| A07 | DA-03 | aa:prz:liouville-norm-sqrt, aa:prz:liouville-log-step | otwarte | defekt / do wyjaśnienia | Jawnie D=d/dx w pierwszym przykładzie i przestępność t nad K w drugim. |
| A08 | DA-04 | aa:tw:gaussian-nonelementary | defekt / do wyjaśnienia | defekt / do wyjaśnienia | **Istotne:** algebraiczne zdanie „element t z Dt=-2xt” nie zakłada t≠0, przestępności t, K=C(x) z Dx=1 ani braku nowych stałych. Dopuszcza t=0, którego funkcja pierwotna jest elementarna. Wprowadzić t=e^{-x²} jako zarodek lub jawne hipotezy kryterium hiperwykładniczego. |
| A09 | DA-04 | aa:tw:hyperexponential-criterion; aa:uw:hyperexponential-obstructions | otwarte | defekt / do wyjaśnienia | Wskazać derywację na C(x) i rozszerzeniu C(x,t), nie pozostawiać jej domyślnej przy przejściu od D do apostrofu. |
| A10 | DA-04 | aa:prz:gaussian-erf-value, aa:prz:sine-integral-dirichlet, aa:prz:li-ei-definitions | otwarte | defekt / do wyjaśnienia | Typy funkcji erf, Si, Li, Ei; dla Ei podać punkt odniesienia albo jawnie klasę funkcji pierwotnych. |
| A11 | DA-04 | aa:lem:elliptic-charts; aa:tw:elliptic-integral-nonelementary | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Wprowadzić x przestępny nad C, y w rozszerzeniu algebraicznym C(x); w opisie krzywej określić punkty (a,b) i sposób dołączenia punktów nad nieskończonością, a∈C. |
| A12 | DA-05 | aa:def:pv-fundamental, aa:def:pv-extension | otwarte | defekt / do wyjaśnienia | Ujednolicić niewiadomą Y/y; jawnie n∈N dodatnie, działanie D na wpisach U, K-algebra różniczkowa z derywacją przedłużającą D. |
| A13 | DA-05 | aa:st:pv-abel-determinant; aa:prz:pv-companion | otwarte | defekt / do wyjaśnienia | Jawnie L/K różniczkowe, n i typ niewiadomej skalarnej. |
| A14 | DA-05 | aa:tw:pv-liouvillian-criterion | defekt / do wyjaśnienia | defekt / do wyjaśnienia | W drugim zdaniu wskazać r∈K^alg (z jedynym przedłużeniem D) oraz że rozwiązanie y należy do pewnego rozszerzenia liouvillowskiego K. |
| A15 | DA-05 | aa:tw:pv-correspondence | otwarte | defekt / do wyjaśnienia | Jawnie E^H={a∈E:σ(a)=a dla σ∈H} oraz topologia na G; obecnie notacja przychodzi bez lokalnego wprowadzenia. |
| A16 | DA-06 | aa:def:hermite-rational | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Doprecyzować f∈C(x) lub uzgodnioną klasę ciał, wyjście R oraz część właściwą z biegunami prostymi; opisać R do stałej. |
| A17 | DA-06 | aa:lem:kovacic-riccati | defekt / do wyjaśnienia | defekt / do wyjaśnienia | W odwrotnym kierunku r∈L, L/C(x) różniczkowe, z∈M^× dla M/L różniczkowego; w kierunku lokalnym określić ciało zarodków i znaczenie niezerowości. |
| A18 | DA-07 | aa:def:kov-rational-laurent, aa:lem:kov-rational-local-orders | otwarte | defekt / do wyjaśnienia | Typ j∈Z, a∈C oraz definicja [(x-a)^j]_a f przed użyciem; nie tylko współczynnika przy nieskończoności. |
| A19 | DA-07 | aa:lem:kov-rational-local-candidates | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Jawnie ograniczyć przypadki do k=1,2 lub parzystego k≥4, a dla nieparzystego k≥3 lista pusta (wynika z poprzedniego lematu); efektywność pod założeniem modelu obliczeń. |
| A20 | DA-07 | aa:st:kov-rational-P-equation; wstęp sekcji kontroli w nieskończoności | otwarte | defekt / do wyjaśnienia | b∈C, P∈C[x], n∈N_0, R∈C(x); notacja pp_infty przed zastosowaniem. |
| A21 | DA-08 | aa:lem:kov2-trace-discriminant | defekt / do wyjaśnienia | defekt / do wyjaśnienia | **Istotne:** dwa różne elementy sprzężone nad K nie muszą mieć stopnia 2; z samego sprzężenia nie wynika, że suma i kwadrat różnicy są w K ani że wielomian minimalny jest kwadratowy. Jawnie założyć [K(r):K]=2, r w kwadratowym rozszerzeniu z przedłużoną derywacją, bar r jako drugie sprzężenie. |
| A22 | DA-08 | aa:lem:kov2-trace-equation, aa:lem:kov2-symmetric-square | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Sprecyzować „ślad” jako sumę dwóch rozwiązań w jednym rozszerzeniu; w drugim lemacie nazwać ciało F i jego rozszerzenie L, z_1,z_2∈L. |
| A23 | DA-09 | aa:tw:kov3-classification | defekt / do wyjaśnienia | defekt / do wyjaśnienia | **Istotne:** „wszystkie rozwiązania” ograniczyć do przestrzeni rozwiązań w ciele PV (albo rozszerzeń bez nowych stałych). Przy dowolnych nowych stałych można pomnożyć rozwiązanie przez stałą przestępną nad K. |
| A24 | DA-09 | aa:tw:kov3-local-sets, aa:def:kov3-recurrence | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Jawnie c∈Γ, k całkowite, puste sumy/iloczyny, P∈C[x], d∈N_0; rekurencja przy założeniu rzędów biegunów. |
| A25 | DA-09 | aa:lem:kov3-roots; aa:lem:kov3-exponents | otwarte | defekt / do wyjaśnienia | Umieścić w w algebraicznym domknięciu K; typ α∈C i formalny lub lokalny sens potęgi (x-c)^α. |
| A26 | DA-10 | da:def:differential-ranking, da:lem:multivariate-separant | otwarte | defekt / do wyjaśnienia | Kwantyfikować u,v po zmiennych formalnych, B_k∈R i k całkowite dodatnie. |
| A27 | DA-10 | da:def:leader-rank-initial, da:thm:pseudodivision, da:thm:differential-reduction | otwarte | defekt / do wyjaśnienia | Współczynniki I_A,a_j∈podpierścieniu generowanym przez mniejsze zmienne; N∈N_0; r,M,L∈R i s∈N_0. |
| A28 | DA-10 | da:thm:characteristic-reduced-criterion, da:cor:prime-remainder-test | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Właściwy ideał a⊊R w samym twierdzeniu; f∈R i reszta z redukcji względem A w wniosku. |
| A29 | DA-10 | da:ex:pseudodivision, da:ex:differential-reduction | otwarte | defekt / do wyjaśnienia | W pierwszym przykładzie t formalna zmienna nad Q[y], w drugim jawnie R=Q{y} (m=1), nie pozostawiać przejścia od dowolnego m. |
| A30 | DA-11 | da:def:radical-differential-generation; da:lem:zero-product-derivatives; da:lem:radical-intersection-products | otwarte | defekt / do wyjaśnienia | I ideał w R, a∈R dla {I,a}; a,b∈B i i,j∈N_0 w lemacie, a,b∈R w drugim. |
| A31 | DA-11 | da:lem:radical-saturation-splitting | defekt / do wyjaśnienia | defekt / do wyjaśnienia | f∈R i n∈N_0; dla h=0 jawna konwencja h^0=1 oraz osobny przypadek. |
| A32 | DA-11 | da:ex:radical-vs-differential-generation, da:ex:nonnoetherian-differential-ring | otwarte | defekt / do wyjaśnienia | W przykładach lokalnie ustalić m=1, derywację Q oraz y_j=D^j y, zamiast polegać na domyślnych oznaczeniach z innego przykładu. |
| A33 | DA-12 | da:thm:kolchin-galois-connection | otwarte | defekt / do wyjaśnienia | Jawnie S⊂R, X⊂L^m w sformułowaniu; zakres można obecnie odtworzyć z definicji. |
| A34 | DA-12 | da:ex:kolchin-extension-points, da:ex:kolchin-single-point, da:ex:kolchin-two-points, da:ex:kolchin-no-base-zero | otwarte | defekt / do wyjaśnienia | W przykładach m=1, R=K{y}, t przestępny nad Q, derywacja zerowa na Q; zmiana m względem ustalonego na początku rozdziału nie może być domyślna. |
| A35 | DA-12 | da:def:kolchin-irreducible; da:thm:kolchin-components | otwarte | defekt / do wyjaśnienia | Jawnie X⊂L^m domknięty w topologii Kolchina nad K, podzbiory domknięte względnie; obecny kontekst wyjaśnia sens, ale doprecyzować. |
| A36 | DA-12 | da:thm:kolchin-generic-point | otwarte | defekt / do wyjaśnienia | Wprowadzić ev_a:R→E, dotychczas definiowano wartość f(a), nie nazwę ev_a. |
| A37 | DA-12 | da:def:kolchin-coordinate-algebra; da:thm:kolchin-morphism-pullback | otwarte | defekt / do wyjaśnienia | n dodatnia liczba całkowita; topologia na L^n, odrębny pierścień K{z_1,...,z_n}, dziedzina reprezentantów g i typy współrzędnych φ. |
| A38 | DA-13 | da:thm:kolchin-filtration-comparison | defekt / do wyjaśnienia | defekt / do wyjaśnienia | W ostatnim zdaniu nadal dopuszczono pusty układ b, podczas gdy E_r(b),h_b(r) z definicji są tylko dla niepustych; albo ograniczyć b do niepustego, albo rozszerzyć konwencję. |
| A39 | DA-13 | da:thm:kolchin-prime-realization-invariance | otwarte | defekt / do wyjaśnienia | Jawnie r∈N_0; w przykładzie da:ex:diff-algebraic-rational wskazać y jako zmienną formalną K{y}. |

## B — [2026-12-08-DA-DK-01-full-text-scan.md](2026-12-08-DA-DK-01-full-text-scan.md)

Blob raportu: `b27fb35090eccc0903e362ffb13fac8e89348dfc`. Liczba pozycji: 51.

| ID | Rozdział | Jednostka / miejsce | R3 | S3 | Ustalenie historyczne |
|---|---|---|---|---|---|
| B01 | DA-01 | aa:def:differential-field; da:tw:transcendence-basis-derivation, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Wprowadzić derywacje F→L względem zanurzenia F⊂L, ponieważ wcześniejsza definicja dotyczy endomapy ciała. Jawnie określić analogiczny sens δ_E:E→L. |
| B02 | DA-01 | aa:lem:primitive-extension-constants; aa:lem:exponential-extension-constants, dowody | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Wskazać ciało K((t^{-1})), przedłużenie D do szeregów i zgodność z zanurzeniem K(t). W drugim dowodzie podać typy m,j,r_j. |
| B03 | DA-01 | aa:prz:zero-derivation-and-positive-characteristic | defekt / do wyjaśnienia | defekt / do wyjaśnienia | p pierwsza, α pierwiastek w ustalonym rozszerzeniu algebraicznym; hipotetyczna przedłużona derywacja. |
| B04 | DA-02 | da:ex:polynomial-derivation | otwarte | defekt / do wyjaśnienia | Jawnie przypisać R=Q[x], następnie R=Z[x]. |
| B05 | DA-02 | da:thm:differential-polynomial-universal, dowód | otwarte | defekt / do wyjaśnienia | Wprowadzić D_A jako derywację A; formalna pochodna: wykładnik e nieujemny całkowity, c∈K, M jednomian w pozostałych zmiennych. |
| B06 | DA-02 | da:ex:separant | otwarte | defekt / do wyjaśnienia | Wskazać L/K, w którym rozpatrujemy a=0 (może być L=K). |
| B07 | DA-03 | aa:def:liouville-polynomial-part, tekst po definicji | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Jawna konwencja dla szeregu zerowego i nieobecnych współczynników. |
| B08 | DA-03 | aa:lem:liouville-polynomial-parts, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Konwencja deg 0=−∞ albo oddzielna obsługa zerowych DA, DB i Dp; zakres j w D(t^j). |
| B09 | DA-03 | aa:lem:liouville-log-descent; aa:lem:liouville-exp-descent; aa:tw:liouville-elementary-integration, dowody | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Typy p_j,q_j oraz skończony zakres sum; reprezentacja P=0 z p_0=0; jawna konstrukcja przestępnego dołączenia w dowodzie dostateczności. |
| B10 | DA-04 | sekcja lokalnej interpretacji; aa:lem:exp-polynomial-constant-field | otwarte | defekt / do wyjaśnienia | Wybrać wspólny punkt bazowy i ciało zarodków; określić zanurzenie C(x) i zmienną x. |
| B11 | DA-04 | aa:tw:elliptic-integral-nonelementary, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Jawnie zdefiniować różniczkę meromorficzną i uzasadnić dv=(Dv)dx w lokalnych współrzędnych, także przy punktach rozgałęzienia (tożsamość meromorficzna). Ustalić punkt P, lokalną współrzędną i współczynnik a_{−q}. |
| B12 | DA-04 | aa:prz:rational-primitive | otwarte | defekt / do wyjaśnienia | Skończony zbiór biegunów, dodatnie całkowite m_a, c_{a,k}∈C. |
| B13 | DA-05 | aa:uw:pv-existence-cited | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Algebraicznie niezależne zmienne X_ij, 1≤i,j≤n, konstrukcja D na wielomianach i przejście na lokalizację. |
| B14 | DA-05 | aa:tw:pv-automorphism-matrices, dowód | otwarte | defekt / do wyjaśnienia | Jawna konwencja działania σ na macierzy przez działanie na jej wpisach. |
| B15 | DA-05 | aa:prz:pv-cyclic; aa:prz:pv-harmonic; aa:uw:pv-new-constants | otwarte | defekt / do wyjaśnienia | D=d/dx na K; w przykładzie cyklicznym m całkowite i wskazanie rozszerzenia zawierającego t, w harmonicznym wspólny kontekst zarodków. |
| B16 | DA-05 | aa:def:pv-liouvillian | otwarte | defekt / do wyjaśnienia | Wieża podciał różniczkowych L, r∈N_0, 1≤j≤r, θ_j∈K_j. |
| B17 | DA-05 | aa:lem:pv-airy-riccati, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Określić ciało szeregów Puiseux i derywację, e dodatnia całkowita; wskazać, że wszystkie sprzężone gałęzie spełniają Riccatiego. |
| B18 | DA-06 | aa:tw:rothstein-trager, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | z jako formalna zmienna nad C, wypadkowa względem x w C[z][x], stopień zerowego wielomianu. |
| B19 | DA-06 | aa:tw:risch-polynomial-h-algorithm, dowód | otwarte | defekt / do wyjaśnienia | Wprowadzić lokalną współrzędną z=x−a; określić typy b_j i skończoną sumę R po biegunach s. |
| B20 | DA-06 | aa:tw:kovacic-polynomial-rational-decision, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Zdefiniować [x^j]P, zapisać ω=Σ a_jx^j, a_j∈C; konwencja stopnia zera i puste sumy dla n=0. |
| B21 | DA-07 | aa:lem:kov-rational-local-candidates, dowód | otwarte | defekt / do wyjaśnienia | Niewprowadzone lokalnie z=x−a; zakres j w c_{−m+j}. |
| B22 | DA-07 | aa:lem:kov-rational-normal-form | defekt / do wyjaśnienia | defekt / do wyjaśnienia | S jako zbiór wszystkich skończonych biegunów q, nie biegunów na sferze Riemanna. |
| B23 | DA-07 | aa:tw:kov-rational-complete-algorithm, dowód | otwarte | defekt / do wyjaśnienia | Jawnie R=Σ_{a∈S}R_a, L_a:C^k→C, H∈F[t_1,...,t_k], t=(t_1,...,t_k); typy parametrów i współczynników. |
| B24 | DA-07 | aa:prz:kov-rational-high-pole | otwarte | defekt / do wyjaśnienia | m jako połowa rzędu bieguna q; u jako kandydat na część główną r. |
| B25 | DA-08 | aa:lem:kov2-trace-equation, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Określić δ w algebraicznym domknięciu K, wraz z jedynym przedłużeniem D. Pierwszą implikację wyprowadzić dla dwóch różnych rozwiązań o sumie w K niezależnie od założenia ścisłego stopnia 2 z poprzedniego lematu; jawnie określić wspólne rozszerzenie. |
| B26 | DA-08 | aa:tw:kov2-algorithm, dowód | otwarte | defekt / do wyjaśnienia | V jako podzbiór unormowanych wielomianów stopnia n, utożsamiony z afiniczną przestrzenią współczynników w C^n. Parametry t_j∈C, P_j∈F[x] dla efektywnego ciała F; rozróżnić formalny wielomian w parametrach od jego wartości H_P. |
| B27 | DA-08 | aa:prz:kov2-zero-degree; aa:prz:kov2-positive-degree; aa:prz:kov2-infinity-one | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Pierwiastki w K(√x), a lokalne potęgi ułamkowe ze zgodnej gałęzi logarytmu w punkcie regularności. |
| B28 | DA-08 | sekcja związku z grupą Galois | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Jawnie wybrać K-zanurzenie K(r_+)→E^alg, korzystając z algebraicznej domkniętości E^alg, przed rozpatrzeniem E(r_+). |
| B29 | DA-09 | aa:lem:kov3-transport | otwarte | defekt / do wyjaśnienia | ∂_x działa na współczynniki K[T] i zeruje T; ∂_T formalna; P_i dla −1≤i≤n+1; określić P∈K^×. |
| B30 | DA-09 | aa:lem:kov3-roots, dowód | otwarte | defekt / do wyjaśnienia | Lokalizacja K[T] względem K[T]∖(f_j), w∈K^alg; zakresy j,ℓ oraz całkowite m_j. |
| B31 | DA-09 | aa:tw:kov3-algorithm, dowód | otwarte | defekt / do wyjaśnienia | Wprowadzić efektywne ciało współczynników F⊂C, G∈F(x)[T], wyróżnik względem T oraz w_0 w algebraicznym rozszerzeniu F. |
| B32 | DA-09 | aa:prz:kov3-octa-icosa | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Indeksy c_{i,j}, j∈Z, −1≤i≤n+1, konwencja zera poza zakresem także dla P_{n+1}=0; m∈{4,5}. |
| B33 | DA-10 | da:def:leader-rank-initial | otwarte | defekt / do wyjaśnienia | Rangi niezerowych elementów K: ustalić wspólną rangę minimalną (albo nie porównywać ich dalej). |
| B34 | DA-10 | da:thm:differential-reduction, dowód | otwarte | defekt / do wyjaśnienia | Jawnie nazwać pierścień współczynników B=K[wszystkie zmienne formalne poza v], dziedzinę całkowitości, R=B[v]; e∈N_0 i Q,g_1∈R. Analogicznie w drugiej fazie dla u_{A_i}. |
| B35 | DA-10 | da:thm:characteristic-reduced-criterion, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | W odwrotnej implikacji B należy do rodziny zbiorów autoredukowanych zawartych w ideale a, nie dowolnych zbiorów autoredukowanych; wskazać przypadek pustego A. |
| B36 | DA-10 | da:ex:prime-characteristic-set; da:ex:singular-saturation | otwarte | defekt / do wyjaśnienia | Lokalnie przypisać R, m i uporządkowanie zmiennych; t jako formalna zmienna. W przykładzie osobliwym określić bazę K=Q i rozszerzenie L/K. |
| B37 | DA-10 | da:ex:saturation-not-prime | otwarte | defekt / do wyjaśnienia | Przypisać R=Q{y} zamiast używać R z ogólnego wstępu. |
| B38 | DA-11 | da:ex:radical-vs-differential-generation; da:ex:radical-product-splitting; da:ex:two-constant-branches | otwarte | defekt / do wyjaśnienia | Wprowadzić konwencje [f]=[{f}], {f}={ {f} } (radykalne generowanie pojedynczego elementu, odróżnione od zwykłego singletonu); ustalić lokalnie R, m i derywację K. |
| B39 | DA-11 | da:lem:radical-intersection-products, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Jawnie f∈R, p,q dodatnie całkowite; dla J=R iloraz zerowy, obsłużyć wprost, jeśli konwencja pierścienia wyklucza 0=1. |
| B40 | DA-11 | da:lem:radical-saturation-splitting, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Derywacja indukowana na B, k dodatnie całkowite, obrazy wszystkich generatorów D^j h; przypadek J=R bezpośrednio. |
| B41 | DA-11 | da:thm:ritt-raudenbusch, dowód | otwarte | defekt / do wyjaśnienia | F,G jako skończone podzbiory odpowiednich ideałów, H∈R; skończona baza może być pusta. |
| B42 | DA-11 | da:ex:nonnoetherian-differential-ring; da:ex:two-constant-branches; da:ex:zero-ideal-decomposition | otwarte | defekt / do wyjaśnienia | Jawne przypisanie pierścienia i powrót do ogólnego R w ostatnim przykładzie. |
| B43 | DA-12 | da:thm:kolchin-galois-connection, dowód | otwarte | defekt / do wyjaśnienia | ev_a:R→L, P↦P(a) wprowadzić przed pierwszym użyciem w zapisie jądra (nie dopiero przy punkcie generycznym). |
| B44 | DA-12 | da:thm:kolchin-noetherian, dowód | otwarte | defekt / do wyjaśnienia | Rodzina indeksowana przez zbiór, S,T⊂R; V_L z określonym m. |
| B45 | DA-12 | da:thm:kolchin-morphism-pullback, dowód | otwarte | defekt / do wyjaśnienia | Odrębny pierścień R_n=K{z_1,...,z_n}; P_i∈R dla 1≤i≤n; doprecyzować typ V_L i I_K(Y) względem R_n. |
| B46 | DA-12 | da:ex:kolchin-translation-morphism | otwarte | defekt / do wyjaśnienia | Jawnie m=n=1, osobne pierścienie K{y}, K{z}, b∈K, a∈X, c∈Y; obie topologie nad K. |
| B47 | DA-13 | wstęp | otwarte | defekt / do wyjaśnienia | Zdanie „Jest to zwykłe podciało...” następuje bezpośrednio po definicji D^j; jawnie powtórzyć K⟨a⟩ jako podmiot, aby nie sugerować, że dotyczy D^j. |
| B48 | DA-13 | da:thm:diff-algebraic-finite-trdeg, dowód | otwarte | defekt / do wyjaśnienia | P∈K{y}, r∈N_0, Q∈K[Y_0,...,Y_r] ze wskazaniem formalnych zmiennych; jawnie określić ciało F=K(b,...,D^r b). |
| B49 | DA-13 | da:thm:kolchin-filtration-comparison, dowód | defekt / do wyjaśnienia | defekt / do wyjaśnienia | Niepusty b w ostatnim zdaniu lub konwencja E_r(())=K, h_()(r)=0, s=0; i przebiega skończony zbiór indeksów b, s_i∈N_0. |
| B50 | DA-13 | da:thm:kolchin-differential-trdeg, dowód | otwarte | defekt / do wyjaśnienia | Jawne c_ν∈E, 1≤ν≤N, N∈N_0 oraz s,j,r∈N_0; konwencja dla pustych C i c_ν. |
| B51 | DA-13 | da:thm:kolchin-prime-realization-invariance, dowód | otwarte | defekt / do wyjaśnienia | R=K{y_1,...,y_m} w tym twierdzeniu, j∈N_0, 1≤i≤m, kierunek złożenia izomorfizmów. |

## Dalszy odbiór

Uzupełnić mapowanie na wszystkie jednostki, również bez zgłoszonych usterek, wykorzystując istniejące dowody audytu; brak udokumentowanej oceny R3 lub S3 pozostaje otwarty. Nie przypisywać PASS na podstawie braku pozycji w tabeli. Zachować dyspozycje naprawcze 01–04, 05–08, 09–13 oraz osobny raport szkiców 14–15. Nie zmieniano źródeł, manifestów ani formalnych rejestrów i nie zlecano CI. Raport na osobnej gałęzi audytowej; bez scalenia.
