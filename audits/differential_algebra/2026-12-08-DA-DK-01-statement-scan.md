# DA-01–13 — celowany przegląd kompletności definicji i sformułowań

Decyzja użytkownika: na razie sprawdzić cały aktywny skrypt tylko pod kątem niekompletności. Rewizja odczytu df64c6b4022a82971dc6fa53aa1906d2cc2d487e. Zakres: 13/13 aktywnych źródeł, 37 środowisk definicji i 101 środowisk wyników (twierdzenia, stwierdzenia, lematy, wnioski). Odczytano sformułowania i kontekst sekcji; przykłady i dowody tylko wybiórczo, bez ponawiania dowodów i rachunków. Inwentaryzacja plików: 9040 wierszy, 78 środowisk przykładów. Liczby wierszy i przykładów są inwentaryzacją, nie dowodem pełnego ich odczytu. Nie nadawano DK-01 PASS. DA-14 i DA-15 są poza aktywnym skryptem, nie objęto ich tym przebiegiem. Bez zmian TeX, CI, statusów formalnych i stabilizacji.

## Usterki według rozdziałów (lista konkretnych miejsc, nie deklaracja wyczerpania wszystkich usterek)

| Rozdział i blob | Jednostka / miejsce | Usterka lub wymagane doprecyzowanie |
|---|---|---|
| DA-01 88b323410312d10d60d9fd39bf99ce2b6f4002b7 | aa:lem:primitive-extension-constants, aa:lem:exponential-extension-constants oraz wprowadzenie sekcji 5 | Jawnie wybrać przestępny t w rozszerzeniu ciał K i określić derywację K(t), zamiast wymagać od czytelnika domyślnego rozszerzenia. |
| DA-01 | aa:def:elementary-differential-extension | Wieża podciał różniczkowych E, r nieujemna liczba całkowita, 1≤j≤r i θ_j∈K_j; obecne K_j=K_{j-1}(θ_j) pozwala odtworzyć typ, ale należy uściślić zakres. |
| DA-01 | aa:prz:derivative-algebraic-sqrt; aa:prz:logarithmic-extension; aa:prz:elementary-automorphisms | Ustalić rozszerzenie i element α, punkt zarodka logarytmu oraz automorfizm σ:M→M w drugim przypadku (nie ten sam σ z L). |
| DA-02 70b4f9096006590df3196ad5151792cabf5f5bb6 | da:st:differential-localization | Dodać r∈R, s∈S i identyfikację R w lokalizacji; wskazać dziedzinę i przeciwdziedzinę D. |
| DA-02 | da:ex:differential-ideal | W tym przykładzie występuje R bez przypisania R=Q[x]. |
| DA-03 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f | aa:def:liouville-polynomial-part, aa:lem:liouville-polynomial-parts | Określić t w rozszerzeniu F, mapę pp_t:F(t)→F[t], a w lemacie przedłużenie derywacji na F(t). |
| DA-03 | aa:prz:liouville-norm-sqrt, aa:prz:liouville-log-step | Jawnie D=d/dx w pierwszym przykładzie i przestępność t nad K w drugim. |
| DA-04 bf0dd0d54eb63cb980365a2e8722c443555b3d1b | aa:tw:gaussian-nonelementary | **Istotne:** algebraiczne zdanie „element t z Dt=-2xt” nie zakłada t≠0, przestępności t, K=C(x) z Dx=1 ani braku nowych stałych. Dopuszcza t=0, którego funkcja pierwotna jest elementarna. Wprowadzić t=e^{-x²} jako zarodek lub jawne hipotezy kryterium hiperwykładniczego. |
| DA-04 | aa:tw:hyperexponential-criterion; aa:uw:hyperexponential-obstructions | Wskazać derywację na C(x) i rozszerzeniu C(x,t), nie pozostawiać jej domyślnej przy przejściu od D do apostrofu. |
| DA-04 | aa:prz:gaussian-erf-value, aa:prz:sine-integral-dirichlet, aa:prz:li-ei-definitions | Typy funkcji erf, Si, Li, Ei; dla Ei podać punkt odniesienia albo jawnie klasę funkcji pierwotnych. |
| DA-04 | aa:lem:elliptic-charts; aa:tw:elliptic-integral-nonelementary | Wprowadzić x przestępny nad C, y w rozszerzeniu algebraicznym C(x); w opisie krzywej określić punkty (a,b) i sposób dołączenia punktów nad nieskończonością, a∈C. |
| DA-05 2260abeb4b78e216e70a178743204965bd02cc3a | aa:def:pv-fundamental, aa:def:pv-extension | Ujednolicić niewiadomą Y/y; jawnie n∈N dodatnie, działanie D na wpisach U, K-algebra różniczkowa z derywacją przedłużającą D. |
| DA-05 | aa:st:pv-abel-determinant; aa:prz:pv-companion | Jawnie L/K różniczkowe, n i typ niewiadomej skalarnej. |
| DA-05 | aa:tw:pv-liouvillian-criterion | W drugim zdaniu wskazać r∈K^alg (z jedynym przedłużeniem D) oraz że rozwiązanie y należy do pewnego rozszerzenia liouvillowskiego K. |
| DA-05 | aa:tw:pv-correspondence | Jawnie E^H={a∈E:σ(a)=a dla σ∈H} oraz topologia na G; obecnie notacja przychodzi bez lokalnego wprowadzenia. |
| DA-06 dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a | aa:def:hermite-rational | Doprecyzować f∈C(x) lub uzgodnioną klasę ciał, wyjście R oraz część właściwą z biegunami prostymi; opisać R do stałej. |
| DA-06 | aa:lem:kovacic-riccati | W odwrotnym kierunku r∈L, L/C(x) różniczkowe, z∈M^× dla M/L różniczkowego; w kierunku lokalnym określić ciało zarodków i znaczenie niezerowości. |
| DA-07 6f566dc4cdb5943e4199c7575a29ed6a5ef679ed | aa:def:kov-rational-laurent, aa:lem:kov-rational-local-orders | Typ j∈Z, a∈C oraz definicja [(x-a)^j]_a f przed użyciem; nie tylko współczynnika przy nieskończoności. |
| DA-07 | aa:lem:kov-rational-local-candidates | Jawnie ograniczyć przypadki do k=1,2 lub parzystego k≥4, a dla nieparzystego k≥3 lista pusta (wynika z poprzedniego lematu); efektywność pod założeniem modelu obliczeń. |
| DA-07 | aa:st:kov-rational-P-equation; wstęp sekcji kontroli w nieskończoności | b∈C, P∈C[x], n∈N_0, R∈C(x); notacja pp_infty przed zastosowaniem. |
| DA-08 177f830939264ee79f6dbcace3767b20d3b170c9 | aa:lem:kov2-trace-discriminant | **Istotne:** dwa różne elementy sprzężone nad K nie muszą mieć stopnia 2; z samego sprzężenia nie wynika, że suma i kwadrat różnicy są w K ani że wielomian minimalny jest kwadratowy. Jawnie założyć [K(r):K]=2, r w kwadratowym rozszerzeniu z przedłużoną derywacją, bar r jako drugie sprzężenie. |
| DA-08 | aa:lem:kov2-trace-equation, aa:lem:kov2-symmetric-square | Sprecyzować „ślad” jako sumę dwóch rozwiązań w jednym rozszerzeniu; w drugim lemacie nazwać ciało F i jego rozszerzenie L, z_1,z_2∈L. |
| DA-09 cd7f029141563e040410b8cc56381a50992a7047 | aa:tw:kov3-classification | **Istotne:** „wszystkie rozwiązania” ograniczyć do przestrzeni rozwiązań w ciele PV (albo rozszerzeń bez nowych stałych). Przy dowolnych nowych stałych można pomnożyć rozwiązanie przez stałą przestępną nad K. |
| DA-09 | aa:tw:kov3-local-sets, aa:def:kov3-recurrence | Jawnie c∈Γ, k całkowite, puste sumy/iloczyny, P∈C[x], d∈N_0; rekurencja przy założeniu rzędów biegunów. |
| DA-09 | aa:lem:kov3-roots; aa:lem:kov3-exponents | Umieścić w w algebraicznym domknięciu K; typ α∈C i formalny lub lokalny sens potęgi (x-c)^α. |
| DA-10 229900dd337ee902eab58ceb6a691c7e476d272a | da:def:differential-ranking, da:lem:multivariate-separant | Kwantyfikować u,v po zmiennych formalnych, B_k∈R i k całkowite dodatnie. |
| DA-10 | da:def:leader-rank-initial, da:thm:pseudodivision, da:thm:differential-reduction | Współczynniki I_A,a_j∈podpierścieniu generowanym przez mniejsze zmienne; N∈N_0; r,M,L∈R i s∈N_0. |
| DA-10 | da:thm:characteristic-reduced-criterion, da:cor:prime-remainder-test | Właściwy ideał a⊊R w samym twierdzeniu; f∈R i reszta z redukcji względem A w wniosku. |
| DA-10 | da:ex:pseudodivision, da:ex:differential-reduction | W pierwszym przykładzie t formalna zmienna nad Q[y], w drugim jawnie R=Q{y} (m=1), nie pozostawiać przejścia od dowolnego m. |
| DA-11 600e0f718351243dc29565b7248215cd5553e8e4 | da:def:radical-differential-generation; da:lem:zero-product-derivatives; da:lem:radical-intersection-products | I ideał w R, a∈R dla {I,a}; a,b∈B i i,j∈N_0 w lemacie, a,b∈R w drugim. |
| DA-11 | da:lem:radical-saturation-splitting | f∈R i n∈N_0; dla h=0 jawna konwencja h^0=1 oraz osobny przypadek. |
| DA-11 | da:ex:radical-vs-differential-generation, da:ex:nonnoetherian-differential-ring | W przykładach lokalnie ustalić m=1, derywację Q oraz y_j=D^j y, zamiast polegać na domyślnych oznaczeniach z innego przykładu. |
| DA-12 e406b578c81391f2b2bf1f3bd7f7bb39e654c82f | da:thm:kolchin-galois-connection | Jawnie S⊂R, X⊂L^m w sformułowaniu; zakres można obecnie odtworzyć z definicji. |
| DA-12 | da:ex:kolchin-extension-points, da:ex:kolchin-single-point, da:ex:kolchin-two-points, da:ex:kolchin-no-base-zero | W przykładach m=1, R=K{y}, t przestępny nad Q, derywacja zerowa na Q; zmiana m względem ustalonego na początku rozdziału nie może być domyślna. |
| DA-12 | da:def:kolchin-irreducible; da:thm:kolchin-components | Jawnie X⊂L^m domknięty w topologii Kolchina nad K, podzbiory domknięte względnie; obecny kontekst wyjaśnia sens, ale doprecyzować. |
| DA-12 | da:thm:kolchin-generic-point | Wprowadzić ev_a:R→E, dotychczas definiowano wartość f(a), nie nazwę ev_a. |
| DA-12 | da:def:kolchin-coordinate-algebra; da:thm:kolchin-morphism-pullback | n dodatnia liczba całkowita; topologia na L^n, odrębny pierścień K{z_1,...,z_n}, dziedzina reprezentantów g i typy współrzędnych φ. |
| DA-13 b9382bdc38b623002dede3873b4e9584df576f3c | da:thm:kolchin-filtration-comparison | W ostatnim zdaniu nadal dopuszczono pusty układ b, podczas gdy E_r(b),h_b(r) z definicji są tylko dla niepustych; albo ograniczyć b do niepustego, albo rozszerzyć konwencję. |
| DA-13 | da:thm:kolchin-prime-realization-invariance | Jawnie r∈N_0; w przykładzie da:ex:diff-algebraic-rational wskazać y jako zmienną formalną K{y}. |

Najpilniejsze defekty: DA-04 aa:tw:gaussian-nonelementary, DA-08 aa:lem:kov2-trace-discriminant, DA-09 aa:tw:kov3-classification. Nie są jedynie stylistyczne: dosłowny zakres wypowiedzi jest zbyt szeroki. Pozostałe punkty obejmują braki typów, kwantyfikatorów, lokalnego kontekstu lub doprecyzowania notacji. Nie każde pominięcie jest równoważne błędowi matematycznemu; jawne jednoznaczne założenia lokalne są dopuszczalne. Nie zmieniano źródeł na tym etapie.

Kolejne etapy (nie wykonywane w tym przebiegu): pełny odczyt pozostałego tekstu przykładów, dowodów i nieformalnych konstrukcji pod kątem DK-01, naprawy wyłącznie zaakceptowanego zakresu, rewalidacja. W szczególności nie traktować tego raportu jako pełnego formalnego DK-01.
