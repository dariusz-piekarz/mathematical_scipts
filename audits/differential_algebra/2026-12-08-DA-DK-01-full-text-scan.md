# DA-01–13 — DK-01: uzupełniający odczyt całego tekstu

Zakres zatwierdzony przez użytkownika: wyłącznie identyfikacja niekompletności, bez napraw źródeł, ponownego audytu matematycznego i zlecania CI. Kontynuacja raportu [statement scan](2026-12-08-DA-DK-01-statement-scan.md). Odczyt przeprowadzono w dwóch kolejnych turach na tych samych 13 blobach wskazanych w raporcie podstawowym; DA-01–06 w pierwszej, DA-07–13 w drugiej. Odczytano pełne źródła, nie tylko środowiska formalne. Liczby z wcześniejszej inwentaryzacji: 37 definicji, 101 wyników, 78 przykładów, 9040 wierszy. Nie przeprowadzano niezależnego audytu poprawności wszystkich rachunków. Nie deklaruje się wyczerpania wszystkich usterek ani DK-01 PASS. DA-14 i następne nie należą do przypiętego zakresu.

## Uzupełnienia do listy miejsc

Nie traktować każdego skrótu jako błędu: poprawka konieczna, gdy typ, zakres, konstrukcja lub hipoteza nie wynika jednoznacznie z obowiązującego kontekstu. Poniższe pozycje są uzupełnieniem poprzedniego raportu; częściowo rozwijają wskazane już kwestie.

| Rozdział | Miejsce (etykieta lub sekcja) | Usterka / doprecyzowanie |
|---|---|---|
| DA-01 | aa:def:differential-field; da:tw:transcendence-basis-derivation, dowód | Wprowadzić derywacje F→L względem zanurzenia F⊂L, ponieważ wcześniejsza definicja dotyczy endomapy ciała. Jawnie określić analogiczny sens δ_E:E→L. |
| DA-01 | aa:lem:primitive-extension-constants; aa:lem:exponential-extension-constants, dowody | Wskazać ciało K((t^{-1})), przedłużenie D do szeregów i zgodność z zanurzeniem K(t). W drugim dowodzie podać typy m,j,r_j. |
| DA-01 | aa:prz:zero-derivation-and-positive-characteristic | p pierwsza, α pierwiastek w ustalonym rozszerzeniu algebraicznym; hipotetyczna przedłużona derywacja. |
| DA-02 | da:ex:polynomial-derivation | Jawnie przypisać R=Q[x], następnie R=Z[x]. |
| DA-02 | da:thm:differential-polynomial-universal, dowód | Wprowadzić D_A jako derywację A; formalna pochodna: wykładnik e nieujemny całkowity, c∈K, M jednomian w pozostałych zmiennych. |
| DA-02 | da:ex:separant | Wskazać L/K, w którym rozpatrujemy a=0 (może być L=K). |
| DA-03 | aa:def:liouville-polynomial-part, tekst po definicji | Jawna konwencja dla szeregu zerowego i nieobecnych współczynników. |
| DA-03 | aa:lem:liouville-polynomial-parts, dowód | Konwencja deg 0=−∞ albo oddzielna obsługa zerowych DA, DB i Dp; zakres j w D(t^j). |
| DA-03 | aa:lem:liouville-log-descent; aa:lem:liouville-exp-descent; aa:tw:liouville-elementary-integration, dowody | Typy p_j,q_j oraz skończony zakres sum; reprezentacja P=0 z p_0=0; jawna konstrukcja przestępnego dołączenia w dowodzie dostateczności. |
| DA-04 | sekcja lokalnej interpretacji; aa:lem:exp-polynomial-constant-field | Wybrać wspólny punkt bazowy i ciało zarodków; określić zanurzenie C(x) i zmienną x. |
| DA-04 | aa:tw:elliptic-integral-nonelementary, dowód | Jawnie zdefiniować różniczkę meromorficzną i uzasadnić dv=(Dv)dx w lokalnych współrzędnych, także przy punktach rozgałęzienia (tożsamość meromorficzna). Ustalić punkt P, lokalną współrzędną i współczynnik a_{−q}. |
| DA-04 | aa:prz:rational-primitive | Skończony zbiór biegunów, dodatnie całkowite m_a, c_{a,k}∈C. |
| DA-05 | aa:uw:pv-existence-cited | Algebraicznie niezależne zmienne X_ij, 1≤i,j≤n, konstrukcja D na wielomianach i przejście na lokalizację. |
| DA-05 | aa:tw:pv-automorphism-matrices, dowód | Jawna konwencja działania σ na macierzy przez działanie na jej wpisach. |
| DA-05 | aa:prz:pv-cyclic; aa:prz:pv-harmonic; aa:uw:pv-new-constants | D=d/dx na K; w przykładzie cyklicznym m całkowite i wskazanie rozszerzenia zawierającego t, w harmonicznym wspólny kontekst zarodków. |
| DA-05 | aa:def:pv-liouvillian | Wieża podciał różniczkowych L, r∈N_0, 1≤j≤r, θ_j∈K_j. |
| DA-05 | aa:lem:pv-airy-riccati, dowód | Określić ciało szeregów Puiseux i derywację, e dodatnia całkowita; wskazać, że wszystkie sprzężone gałęzie spełniają Riccatiego. |
| DA-06 | aa:tw:rothstein-trager, dowód | z jako formalna zmienna nad C, wypadkowa względem x w C[z][x], stopień zerowego wielomianu. |
| DA-06 | aa:tw:risch-polynomial-h-algorithm, dowód | Wprowadzić lokalną współrzędną z=x−a; określić typy b_j i skończoną sumę R po biegunach s. |
| DA-06 | aa:tw:kovacic-polynomial-rational-decision, dowód | Zdefiniować [x^j]P, zapisać ω=Σ a_jx^j, a_j∈C; konwencja stopnia zera i puste sumy dla n=0. |
| DA-07 | aa:lem:kov-rational-local-candidates, dowód | Niewprowadzone lokalnie z=x−a; zakres j w c_{−m+j}. |
| DA-07 | aa:lem:kov-rational-normal-form | S jako zbiór wszystkich skończonych biegunów q, nie biegunów na sferze Riemanna. |
| DA-07 | aa:tw:kov-rational-complete-algorithm, dowód | Jawnie R=Σ_{a∈S}R_a, L_a:C^k→C, H∈F[t_1,...,t_k], t=(t_1,...,t_k); typy parametrów i współczynników. |
| DA-07 | aa:prz:kov-rational-high-pole | m jako połowa rzędu bieguna q; u jako kandydat na część główną r. |
| DA-08 | aa:lem:kov2-trace-equation, dowód | Określić δ w algebraicznym domknięciu K, wraz z jedynym przedłużeniem D. Pierwszą implikację wyprowadzić dla dwóch różnych rozwiązań o sumie w K niezależnie od założenia ścisłego stopnia 2 z poprzedniego lematu; jawnie określić wspólne rozszerzenie. |
| DA-08 | aa:tw:kov2-algorithm, dowód | V jako podzbiór unormowanych wielomianów stopnia n, utożsamiony z afiniczną przestrzenią współczynników w C^n. Parametry t_j∈C, P_j∈F[x] dla efektywnego ciała F; rozróżnić formalny wielomian w parametrach od jego wartości H_P. |
| DA-08 | aa:prz:kov2-zero-degree; aa:prz:kov2-positive-degree; aa:prz:kov2-infinity-one | Pierwiastki w K(√x), a lokalne potęgi ułamkowe ze zgodnej gałęzi logarytmu w punkcie regularności. |
| DA-08 | sekcja związku z grupą Galois | Jawnie wybrać K-zanurzenie K(r_+)→E^alg, korzystając z algebraicznej domkniętości E^alg, przed rozpatrzeniem E(r_+). |
| DA-09 | aa:lem:kov3-transport | ∂_x działa na współczynniki K[T] i zeruje T; ∂_T formalna; P_i dla −1≤i≤n+1; określić P∈K^×. |
| DA-09 | aa:lem:kov3-roots, dowód | Lokalizacja K[T] względem K[T]∖(f_j), w∈K^alg; zakresy j,ℓ oraz całkowite m_j. |
| DA-09 | aa:tw:kov3-algorithm, dowód | Wprowadzić efektywne ciało współczynników F⊂C, G∈F(x)[T], wyróżnik względem T oraz w_0 w algebraicznym rozszerzeniu F. |
| DA-09 | aa:prz:kov3-octa-icosa | Indeksy c_{i,j}, j∈Z, −1≤i≤n+1, konwencja zera poza zakresem także dla P_{n+1}=0; m∈{4,5}. |
| DA-10 | da:def:leader-rank-initial | Rangi niezerowych elementów K: ustalić wspólną rangę minimalną (albo nie porównywać ich dalej). |
| DA-10 | da:thm:differential-reduction, dowód | Jawnie nazwać pierścień współczynników B=K[wszystkie zmienne formalne poza v], dziedzinę całkowitości, R=B[v]; e∈N_0 i Q,g_1∈R. Analogicznie w drugiej fazie dla u_{A_i}. |
| DA-10 | da:thm:characteristic-reduced-criterion, dowód | W odwrotnej implikacji B należy do rodziny zbiorów autoredukowanych zawartych w ideale a, nie dowolnych zbiorów autoredukowanych; wskazać przypadek pustego A. |
| DA-10 | da:ex:prime-characteristic-set; da:ex:singular-saturation | Lokalnie przypisać R, m i uporządkowanie zmiennych; t jako formalna zmienna. W przykładzie osobliwym określić bazę K=Q i rozszerzenie L/K. |
| DA-10 | da:ex:saturation-not-prime | Przypisać R=Q{y} zamiast używać R z ogólnego wstępu. |
| DA-11 | da:ex:radical-vs-differential-generation; da:ex:radical-product-splitting; da:ex:two-constant-branches | Wprowadzić konwencje [f]=[{f}], {f}={ {f} } (radykalne generowanie pojedynczego elementu, odróżnione od zwykłego singletonu); ustalić lokalnie R, m i derywację K. |
| DA-11 | da:lem:radical-intersection-products, dowód | Jawnie f∈R, p,q dodatnie całkowite; dla J=R iloraz zerowy, obsłużyć wprost, jeśli konwencja pierścienia wyklucza 0=1. |
| DA-11 | da:lem:radical-saturation-splitting, dowód | Derywacja indukowana na B, k dodatnie całkowite, obrazy wszystkich generatorów D^j h; przypadek J=R bezpośrednio. |
| DA-11 | da:thm:ritt-raudenbusch, dowód | F,G jako skończone podzbiory odpowiednich ideałów, H∈R; skończona baza może być pusta. |
| DA-11 | da:ex:nonnoetherian-differential-ring; da:ex:two-constant-branches; da:ex:zero-ideal-decomposition | Jawne przypisanie pierścienia i powrót do ogólnego R w ostatnim przykładzie. |
| DA-12 | da:thm:kolchin-galois-connection, dowód | ev_a:R→L, P↦P(a) wprowadzić przed pierwszym użyciem w zapisie jądra (nie dopiero przy punkcie generycznym). |
| DA-12 | da:thm:kolchin-noetherian, dowód | Rodzina indeksowana przez zbiór, S,T⊂R; V_L z określonym m. |
| DA-12 | da:thm:kolchin-morphism-pullback, dowód | Odrębny pierścień R_n=K{z_1,...,z_n}; P_i∈R dla 1≤i≤n; doprecyzować typ V_L i I_K(Y) względem R_n. |
| DA-12 | da:ex:kolchin-translation-morphism | Jawnie m=n=1, osobne pierścienie K{y}, K{z}, b∈K, a∈X, c∈Y; obie topologie nad K. |
| DA-13 | wstęp | Zdanie „Jest to zwykłe podciało...” następuje bezpośrednio po definicji D^j; jawnie powtórzyć K⟨a⟩ jako podmiot, aby nie sugerować, że dotyczy D^j. |
| DA-13 | da:thm:diff-algebraic-finite-trdeg, dowód | P∈K{y}, r∈N_0, Q∈K[Y_0,...,Y_r] ze wskazaniem formalnych zmiennych; jawnie określić ciało F=K(b,...,D^r b). |
| DA-13 | da:thm:kolchin-filtration-comparison, dowód | Niepusty b w ostatnim zdaniu lub konwencja E_r(())=K, h_()(r)=0, s=0; i przebiega skończony zbiór indeksów b, s_i∈N_0. |
| DA-13 | da:thm:kolchin-differential-trdeg, dowód | Jawne c_ν∈E, 1≤ν≤N, N∈N_0 oraz s,j,r∈N_0; konwencja dla pustych C i c_ν. |
| DA-13 | da:thm:kolchin-prime-realization-invariance, dowód | R=K{y_1,...,y_m} w tym twierdzeniu, j∈N_0, 1≤i≤m, kierunek złożenia izomorfizmów. |

## Ocena

Najważniejsze wcześniejsze usterki wpływające na dosłowną prawdziwość wyniku (DA-04, DA-08, DA-09) pozostają otwarte. Dodatkowo DA-01 używa szerszej klasy derywacji niż definiowana, DA-08 wymaga doprecyzowania zakresu pierwszej implikacji lematu o śladzie, a DA-13 wymaga spójnej konwencji pustych układów. Pozostałe punkty są głównie brakami typu, zakresu lub lokalnego kontekstu; niektóre są czytelne z kontekstu i wymagają rozstrzygnięcia podczas napraw. Nie wolno automatycznie wymagać powtarzania wszystkich założeń w każdym środowisku.

Raport sporządzony bez zmian TeX, manifestów i formalnych rejestrów. Nie zlecano CI. Nie scalano gałęzi. Nie nadawano formalnego PASS; późniejsze zmiany źródeł wymagają porównania blobów przed użyciem listy napraw.
