# DK-01 — przekazanie napraw DA-09–13

Punkt kontrolny ITER6: 978f70dcb3a4e004b715cdbb2c610e2ae91692e1, drzewo fb2017881a6010ee04288c0e7e64eb06ffd395cf, identyczny z poprzednim punktem kontrolnym. Źródła przypięte zgodnie z raportami diagnostycznymi:

| Rozdział | Blob |
|---|---|
| DA-09 | cd7f029141563e040410b8cc56381a50992a7047 |
| DA-10 | 229900dd337ee902eab58ceb6a691c7e476d272a |
| DA-11 | 600e0f718351243dc29565b7248215cd5553e8e4 |
| DA-12 | e406b578c81391f2b2bf1f3bd7f7bb39e654c82f |
| DA-13 | b9382bdc38b623002dede3873b4e9584df576f3c |

Dyspozycje dla DA-owner, nie wykonane zmiany. Zachować kolejność właściciela (DA-13 najpierw). Pełny zakres miejsc według raportów statement-scan i full-text-scan. Nie powtarzać założeń jednoznacznie obowiązujących w danej sekcji.

## DA-09 — klasyfikacja, rekurencja i lokalne rozwiązania

1. aa:tw:kov3-classification: ustalić rozszerzenie Picarda–Vessiota E/K, K=C(x) z D=d/dx; reprezentację na dwuwymiarowej przestrzeni rozwiązań w E. Tezę o algebraiczności wszystkich rozwiązań ograniczyć do tej przestrzeni lub rozszerzeń bez nowych stałych. W E skończona grupa i odpowiedniość Galois dają algebraiczność E/K. W dowolnym rozszerzeniu z nowymi stałymi twierdzenie o wszystkich rozwiązaniach jest fałszywe: iloczyn niezerowego rozwiązania algebraicznego przez nową przestępną stałą może nie być algebraiczny nad K. Nie zastępować tej hipotezy samym słowem „lokalne”.
2. aa:tw:kov3-local-sets: po ustaleniu dopuszczalnych biegunów określić c∈Γ, k∈Z w podanym przedziale, b_c i b_∞ jak we wcześniejszych definicjach. Jeżeli nie są spełnione warunki biegunowe, gałąź jest odrzucana, nie stosujemy niedookreślonych list. Pusta suma =0, pusty iloczyn =1. W cytowanym wyniku istnienie P∈C[x], unormowanego stopnia d∈N_0, odnosi się do pewnego wyboru danych przy skończonej prymitywnej grupie; nie do wszystkich kombinacji.
3. aa:def:kov3-recurrence i aa:lem:kov3-transport: P_i∈C[x] dla danych algorytmu, −1≤i≤n+1; w ogólniejszym lemacie P_i∈K. Derywacja ∂_x na K[T] działa na współczynniki i zeruje formalną zmienną T, ∂_T jest formalnym różniczkowaniem względem T z zerem na K. P∈K^× w ogólnym lemacie, S∈K^×; nie mieszać hipotez ogólnego lematu z warunkami wielomianowości w algorytmie.
4. aa:lem:kov3-roots: w∈K^alg, z jedynym przedłużeniem D, f_j∈K[T] unormowane nierozkładalne, m_j∈N dodatnie, zakres j=1,...,r. Lokalizacja R=(K[T])_{(f_j)} względem K[T]∖(f_j); ewaluacja K[T]→K(w), T↦w. Nie wymagać, aby F był bezkwadratowy; zachować dowód dla powtórzonych czynników.
5. aa:tw:kov3-algorithm: efektywne ciało współczynników F⊂C (wybrać oznaczenie niekolidujące z wielomianem F(x,T)), część bezkwadratowa G∈F(x)[T] i wyróżnik względem T, w_0 w algebraicznym rozszerzeniu F. Warunki regularności x_0 i wybór wspólnego ciała zarodków. Wartość pierwiastka w_0 oraz równanie G(x,w(x))=0 opisują zarodek, nie arbitralną globalną gałąź. Rozwiązanie z=exp(R) określić w tym samym lokalnym kontekście.
6. aa:lem:kov3-exponents: α∈C, wyrazy u^α formalne z regułą D(u^α)=αu^{α−1}, albo funkcje na lokalnym obszarze z ustaloną gałęzią logarytmu; wyjaśnić sens wykładników przy nieskończoności w konwencji x^α (współrzędna 1/x zmienia znak wykładnika). W przykładzie aa:prz:kov3-octa-icosa ustalić m∈{4,5}, zakres −1≤i≤n+1 i j∈Z dla c_{i,j}; współczynniki poza zakresem oraz wszystkie współczynniki P_{n+1}=0 przyjąć równe zero. Konwencja deg 0=−∞ albo jawne wyłączenie z nierówności stopni.

## DA-10 — pierścienie współczynników i porządki

1. da:def:differential-ranking: zmienne formalne u,v w zbiorze {y_{i,j}:1≤i≤m,j∈N_0}; D działa na ten zbiór przez przesunięcie j↦j+1. Rangi niezerowych elementów K można oznaczyć jedną wspólną minimalną rangą, zeru nie przypisywać rangi. W da:def:leader-rank-initial określić pierścień współczynników w mniejszych zmiennych i formalną pochodną względem u_A.
2. da:lem:multivariate-separant: k∈N dodatnie, B_k∈R; w dowodzie v jest zmienną formalną. Zachować rozróżnienie zmiennej wiodącej i rzeczywistej wartości ewaluacji.
3. da:thm:pseudodivision: t formalna zmienna nad dziedziną B, N∈N_0, a=lc(g)∈B∖{0}. Zapis algorytmu zachowuje r=0 jako odrębny przypadek. Przykład B=Q[y] z t=y' jako zmienną niezależną algebraicznie od y, nie z liczbową pochodną y.
4. da:thm:differential-reduction: s,N,e∈N_0, g,Q,g_1,r,M,L∈R. Dla każdej wybranej zmiennej v jawnie R=B[v], gdzie B=K[wszystkie pozostałe zmienne formalne] jest dziedziną. Analogicznie względem u_{A_i} w drugiej fazie. Wybór N przy M=1 i pustym zbiorze rozpatrzyć przez N=0, bez maksimum pustego zbioru wykładników. H_A może być 1.
5. da:thm:characteristic-reduced-criterion: ustalić właściwy ideał a⊊R. W odwrotnym kierunku B jest zbiorem autoredukowanym zawartym w a; j=s w pierwszej implikacji i A=∅ w obu kierunkach nie wymagają dodatkowej hipotezy, lecz jawnej obsługi. W da:cor:prime-remainder-test f∈R, r dowolna reszta uzyskana zgodnie z twierdzeniem o redukcji. Nie deklarować jednoznaczności r.
6. W przykładach da:ex:differential-reduction, da:ex:two-phase-reduction, da:ex:prime-characteristic-set, da:ex:singular-saturation, da:ex:saturation-not-prime: przypisać lokalnie R, m i derywację bazową, gdy następuje zmiana względem wstępu. W pierwszości przykładu z dwiema zmiennymi jawnie y≺z przy równych rzędach pochodnych. W przykładach ewaluacji a∈L dla rozszerzenia różniczkowego L/K. W ilorazach Q[t] lub Q[t]/(t²−1) rozróżnić t od jego klasy. Zdefiniować skrót [f]=[{f}] przed użyciem, jeśli nie istnieje wcześniej.

## DA-11 — radykalne generowanie i przypadki zdegenerowane

1. da:def:radical-differential-generation: I ideał różniczkowy R, a∈R w {I,a}; wcześniej ustalić skróty [f] i radykalnego generowania jednego elementu. Zapis klamrowy nie może być mylony z singletonem; można zastosować lokalne wyjaśnienie zamiast globalnej zmiany notacji.
2. da:lem:zero-product-derivatives: B przemienny pierścień różniczkowy z D, a,b∈B, i,j∈N_0. Zredukowanie oznacza brak niezerowych nilpotentów. Nie dodawać bez potrzeby założenia charakterystyki zero do tego lematu, jeśli dowód jej nie wymaga.
3. da:lem:radical-intersection-products: S,T⊂R, a,b∈R oraz I radykalny ideał różniczkowy w drugiej tezie. W dowodzie p,q∈N dodatnie, f∈R. Dla J=R równość wynika z inkluzji bez używania ilorazu zerowego; dla J właściwego jawnie wskazać indukowaną derywację na R/J. Pusty S lub T zachowuje dotychczasową konwencję.
4. da:lem:radical-saturation-splitting: J radykalny ideał różniczkowy, h,f∈R, n∈N_0, w n=0 przyjąć h^0=1 także dla h=0. Jeżeli h=0, nasycenie jest R, a radykalne generowanie J z zerem daje J. Jeżeli J=R, teza bezpośrednia. Pozostały dowód w B=R/J z indukowaną derywacją i k∈N dodatnim.
5. da:thm:ritt-raudenbusch: F,G skończone bazy odpowiednich ideałów, mogą być puste; a,b∈R, H∈R, F_g skończony podzbiór I. Zachować dowód Zorna oraz przypadek pustego łańcucha. W rozkładzie minimalnym podkreślić, że minimalność dotyczy zwykłych ideałów pierwszych w R.
6. W przykładach lokalnie określić R i m oraz zerową derywację Q; y_j=D^j y, j∈N_0. W ostatnim przykładzie wrócić jawnie do ogólnego R=K{y_1,...,y_m}. Nie przenosić lokalnych założeń poprzedniego przykładu na dowolny pierścień.

## DA-12 — typy ewaluacji i geometria nad rozszerzeniem

1. da:thm:kolchin-galois-connection: jawnie S⊂R, X⊂L^m; wprowadzić ev_a:R→L, P↦P(a) przed pierwszym zapisem jądra. Zachować I_K(∅)=R. W topologii dowolna rodzina S_α⊂R indeksowana zbiorem, S,T⊂R. Dla zbioru domkniętego X odróżniać domkniętość w L^m od podprzestrzennej w X.
2. da:def:kolchin-irreducible i da:thm:kolchin-components: X niepusty domknięty w topologii Kolchina nad K na L^m; podzbiory domknięte w X, składowe maksymalne względem inkluzji. Zachować identyfikację minimalnych zwykłych ideałów pierwszych nad I_K(X), bez twierdzenia, że dowolny pierwszy ideał R ma punkt w ustalonym L.
3. da:thm:kolchin-generic-point: E=Frac(R/p) z indukowaną derywacją, K utożsamione z obrazem zanurzenia K→E, a∈E^m; ev_a:R→E. W da:thm:kolchin-universal-zeros wskazać, że V_E jest definiowane z tym samym K, m i R, a zmienia się ciało punktów.
4. da:def:kolchin-coordinate-algebra i da:thm:kolchin-morphism-pullback: wprowadzić n∈N dodatnie, R_m=K{y_1,...,y_m}=R i R_n=K{z_1,...,z_n}; X⊂L^m i Y⊂L^n domknięte nad K. I_K(X)⊂R_m, I_K(Y)⊂R_n, K{X}=R_m/I_K(X), K{Y}=R_n/I_K(Y). Współrzędne φ są ograniczeniami P_i∈R_m, 1≤i≤n, a g∈R_n. Podstawienie jest homomorfizmem różniczkowym R_n→R_m, z_i↦P_i. Nie wprowadzać tezy o pełnej odpowiedniości bez dodatkowych warunków; zachować ograniczenie homomorfizmu algebr do niepustych X,Y. W przykładzie translacji m=n=1, b∈K, a∈X, c∈Y; wskazać dziedzinę i przeciwdziedzinę odwrotnego odwzorowania.
5. Przykłady z Q(t) ustalają t przestępny nad Q, m=1, R=K{y}, D|_Q=0, Dt=1; zmiany między K,L wskazać jawnie. Dla nieskracalnego p/q określić p,q∈Q[t], q≠0; p=0 to stała. Nie mylić domknięcia pojedynczego punktu nad K z domknięciem nad L.

## DA-13 — puste układy i filtracje

1. We wstępie po definicji D^j zmienić niejednoznaczne „Jest to zwykłe podciało...” na „Ciało K⟨a⟩ jest zwykłym podciałem...”. Zachować już wprowadzony kontekst L/K, D_L oraz dowolny zbiór indeksów I.
2. da:thm:diff-algebraic-finite-trdeg: P∈K{y}, r∈N_0, Q∈K[Y_0,...,Y_r] z formalnymi zmiennymi Y_j; dla r=0 osobna konwencja poprzedniego ciała K. W dowodzie wskazać F=K(b,...,D^r b), jego zamknięcie na D i zgodność z K⟨b⟩.
3. da:thm:kolchin-filtration-comparison: ostatnie zdanie mówi o skończonym b, dopuszczając b pusty, podczas gdy da:def:kolchin-dimension-function wymaga m≥1. Zalecana spójna konwencja E_r(())=K i h_()(r)=0 dla każdego r∈N_0, z E=K; w dowodzie b pusty obsłużyć s=0 bez maksimum pustej rodziny. Alternatywnie jawnie ograniczyć ostatnie zdanie do niepustego b; wtedy oddzielnie sprawdzić wszystkie późniejsze użycia. Nie rozszerzać automatycznie pozostałych twierdzeń na m=0.
4. da:thm:kolchin-differential-trdeg: c_ν∈E, 1≤ν≤N, N∈N_0; j,s,r∈N_0, puste rodziny generują ciało bazowe. W przypadku k=0 F_j=K; przy N=0 wszystkie warunki dotyczące c_ν są puste, można wciąż wybrać s dla a_i. W da:ex:diff-algebraic-rational oznaczyć formalne y∈K{y} i ewaluację w t.
5. da:thm:kolchin-prime-realization-invariance: R=K{y_1,...,y_m} w tym twierdzeniu, r,j∈N_0, 1≤i≤m. Izomorfizmy f_a:E→K⟨a⟩ i f_b:E→K⟨b⟩ dają f_b∘f_a^{-1}:K⟨a⟩→K⟨b⟩; ograniczenie do E_r(a) jest izomorfizmem na E_r(b). Nie odwoływać się do niezdefiniowanego R z odległej sekcji.

## Przekazanie i odbiór

Trzy dyspozycje pokrywają DA-01–04, DA-05–08 oraz DA-09–13. Wykonanie pozostaje otwarte. Najważniejsze kwestie matematyczne w tej partii: algebraiczność rozwiązań DA-09 przy nowych stałych, dokładny zakres twierdzenia o listach lokalnych, typy dwóch pierścieni w DA-12, konwencja pustych filtracji DA-13. DA-10 wpływa na DA-11–14, DA-11 na DA-12 i dalszą teorię eliminacji, DA-12 na DA-13 i teorię różniczkowego domknięcia, DA-13 na DA-14. To wskazania do oceny rzeczywistych użyć, nie automatyczne unieważnienie historycznych audytów.

Przy naprawie zachować etykiety, historyczne dowody, rejestry i rachunki. Istotna korekta wymaga 2+1 teorii lub 1+1 przykładów w dotkniętych jednostkach; korekta bez zmiany znaczenia wymaga udokumentowanej równoważności. Odbiór DK-01 na aktualnych blobach, manifesty i CI/PDF według procedury właściciela. Nie zmieniano TeX, planu właściciela ani rejestrów, nie zlecano CI, nie scalano gałęzi. DA-14–15 są osobną partią szkiców w globalnej kampanii DK-01, nie były objęte tym odczytem.
