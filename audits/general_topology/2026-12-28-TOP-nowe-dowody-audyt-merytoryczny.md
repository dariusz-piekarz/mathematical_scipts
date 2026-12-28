# TOP — wspólny E3/DG-01 nowych i zmienionych dowodów (odczyt merytoryczny)

Zakres: nowe dowody oraz przykłady z partii 06/07, 05/08/14/15/17–20, 23/24; porównano historyczne argumenty na zamrożonym ed0cdbf1da1094c7c540d82c8000fb520743e6f0. Wiersz oznacza sprawdzenie merytoryczne konkretnego argumentu, nie techniczny odbiór rozdziału. Dla każdej nowej tezy badano obie implikacje, przypadki puste i jawnie potrzebne przesłanki. Nie powtarzano historycznych niezmienionych obliczeń.

| Etykieta | DG-01 / matematyczny odczyt — argument |
|---|---|
| thm:topog-t5-hereditary | PASS: rozdzielenie podzbiorów w X z domknięciami względnymi; dla warunku otwartych podprzestrzeni usunięcie przecięcia domknięć daje otwarte Y obejmujące oba zbiory; domknięcia w Y rozłączne. Nie potrzebuje T1. |
| thm:topog-t6-zero-sets | PASS: normalność i Gδ dają funkcje Urysohna na rozłącznych domkniętych, nieujemna suma jednostajna 2^-n ma dokładnie zadane zera. Odwrotnie zera są Gδ, dla zbiorów oddzielonych nierówności f<g i g<f rozdzielają nawet gdy ich domknięcia się przecinają. Dziedziczenie przez ograniczenie ciągłej funkcji na domknięcie w X. |
| cor:topog-metryczne-t6 | PASS: odległość od niepustego domkniętego jest 1-Lipschitz i zeruje się dokładnie na tym zbiorze; pusty F obsłużony funkcją 1. |
| prop:topog-oddzielanie-hierarchia | PASS: poprzedni łańcuch historycznie oceniony, dodatkowe T6⇒T5⇒T4 zgodnie z nowymi twierdzeniami; ścisłość wszystkich siedmiu przez konkretne przykłady. |
| thm:topog-sequential-criteria | PASS: FU wymusza domknięcie, Sierpiński z otwartym singletonem 1 wykrywa nieciągłość identycznie dla każdego nie-Hausdorffowego X. Granica do 1 wymaga ostatecznego 1, do 0 dowolnego ciągu. |
| prop:topog-sequentialization | PASS: dowolne sumy, skończone przecięcia, dwa kierunki zbieżności, komplement ciągowo domknięty przez podciąg; topologia silniejsza zachowuje wszystkie, nie tylko unikatowe granice. |
| thm:topog-countable-tightness | PASS: suma domknięć co najwyżej przeliczalnych B⊂A ciągowo domknięta dzięki przeliczalnej sumie świadków, zawiera A, więc równa domknięciu. Uściślono B_n co najwyżej przeliczalny. |
| thm:topog-weaker-compactness | PASS: FIP dla przeliczalnej rodziny, domknięcia ogonów; odwrotnie zagnieżdżone F_m i punkt skupienia; T1 niezbędne do usuwania skończonych innych wartości (bez T1 nie deklarowano odwrócenia). Pierwszy aksjomat daje rosnący podciąg w malejącej bazie. |
| thm:topog-pseudocompactness | PASS: rosnące przeciwobrazy (-n,n), funkcje odcinające dzięki całkowitej regularności, lokalna skończoność zapewnia ciągłość sumy nawet bez wspólnego globalnego oszacowania. Nieograniczona wartość bezwzględna wybiera rozłączne przedziały t_n oddalone >3. |
| cor:topog-countable-compact-lindelof | PASS: dwa następujące po sobie wybory podpokrycia, bez aksjomatu oddzielania. |
| thm:topog-k-space-criteria | PASS: zbiór ciągu z granicą zwarty także bez Hausdorffa; w lokalnie zwartym Hausdorffa zwarte otoczenie dostarcza domknięcia względnego w K; przeciwobrazy domkniętych na każdym K, oba kierunki ciągłości. |
| prop:topog-quasi-skladowe-relation | PASS: relacja identycznego członkostwa w zbiorach otwarto-domkniętych jest równoważnością, składowa spójna nie przecina dwóch części takiego podziału. |
| thm:topog-quasi-component-compact | PASS: skończone przykrycie zwartego X\U przez dopełnienia clopen; jeśli quasi-składowa rozdzielona, normalność X oddziela obie domknięte części, clopen W⊂U∪V daje sprzeczność. Przypadek pustego dopełnienia W=X. |
| cor:topog-compact-zero-dimensional | PASS: T1 pozwala wykluczyć y, a przy lokalnej zwartości Hausdorffa wybieramy K z x∈int K, W clopen w K i w int K oznacza otwarte X; zwarty W domknięty w X. |
| lem:topog-perfect-tube | PASS: V=Y\f(X\G) otwarty przez domkniętość f, y∈V także przy pustym włóknie, wszystkie przeciwobrazy zawarte w G. |
| thm:topog-perfect-proper | PASS: skończone pokrycia włókien i skończone podpokrycie K; dla odwrotnej implikacji lokalna zwartość Y i Hausdorff pozwalają zamknąć obraz A∩f^-1 K i znaleźć otwarte otoczenie y. Pusty K i puste włókna nie stwarzają wyjątku. |
| prop:topog-perfect-composition | PASS: kompozycja ciągłych domkniętych i włókna jako przeciwobrazy zwartych; dla projekcji tuby U_k×V_k i skończony wybór K; pusty czynnik również. |
| thm:topog-perfect-local-compact | PASS: właściwość daje zwarte przeciwobrazy otoczeń; druga strona wymaga surjekcji, skończona suma zwartych otoczeń włókna i V⊂f(K). |
| thm:topog-paracompact-normal | PASS: dwie aplikacje lokalnie skończonego rozdrobnienia, rodzinę elementów przecinających F/A zamykamy i wykluczamy drugi obiekt; Hausdorff przed regularnością, dopiero potem regularność użyta w normalności. |
| lem:topog-paracompact-shrinking | PASS: regularność daje O_x o domknięciu w U_i, następne uszczegółowienie zachowuje zawieranie; pusty zbiór ma pustą rodzinę. |
| thm:topog-paracompact-partition | PASS: lokalnie skończona rodzina W_k z domknięciami w V_j, grupowanie daje zamknięte F_j pokrywające X; odcięcia mają nośniki w V_j, suma lokalnie skończona dodatnia ≥1, dzielenie daje ciągły podział. Implikacja odwrotna przez dodatnie zbiory. |
| cor:topog-paracompact-uncountable | PASS: singletony tworzą lokalnie skończone rozdrobnienie, charakterystyczne funkcje dają podział; pokrycie singletonami nie ma przeliczalnego podpokrycia przy nieprzeliczalności. |
| thm:topog-perfect-pullback-paracompact | PASS: skończone I_y pokrywają włókno, uszczegółowienie W_j w Y daje rodzinę przecięć przeciwobrazów z pokryciem X; lokalna skończoność przez skończenie wiele j i każde I_y skończone. |
| thm:topog-perfect-image-paracompact | PASS: obraz LF przez domkniętą surjekcję o zwartych włóknach LF z pokrycia włókna skończenie wieloma otoczeniami. Dwa lokalnie skończone domknięte rozdrobnienia F_j,H_k: H_k przecinające F_j leżą w U_{a(j)}, komplement sumy H_k rozłącznych z F_j daje otwarte G_j; każdy G_j zawiera F_j i jest w U_{a(j)}. LF przez otoczenie przecinające skończenie wiele H_k, każde z nich przecina skończenie wiele F_j. Bez nieuzasadnionego rozszerzania LF. |
| thm:topog-cech-compactification-independence | PASS: wspólne domknięcie grafu zanurzeń, projekcje surjektywne przez zwartość i gęstość, jednopunktowe włókna nad X dowiedzione przez rozłączne otoczenia w drugim uzwarceniu. Obraz Fσ pod projekcją zwartą jest Fσ i równy dopełnieniu X, więc Gδ niezależne. |
| thm:topog-cech-completeness-cases | PASS: lokalna zwartość daje otwarty obraz X we wszystkich uzwarceniach przez gęstość i zwarte otoczenie; zupełny d daje G_n małych średnic, Cauchy x_n, dodatkowe z_n w rozłącznym otoczeniu dowodzą, że y rzeczywiście należy do X. Odwrotnie Gδ w uzwarceniu uzupełnienia metrycznego, przecięcie z uzupełnieniem i ogólne twierdzenie Gδ. |
| thm:topog-cech-baire | PASS: niepuste zagnieżdżone domknięcia W_n w zwartym K, wybór dzięki gęstości X i D_n, przecięcie jest w każdym G_n i T_n oraz w U. Puste X spełnia definicję. |
| thm:topog-kification-universal | PASS: silniejsza topologia Hausdorffa, kompaktowe podzbiory mają niezmienioną topologię przez obie ciągłe identyczności; z tej równości idempotentność i kryterium ciągłego liftu dla k-przestrzeni; nie twierdzimy, że każda identyczność X→kX jest ciągła. |
| lem:topog-kspace-compact-product | PASS: zamknięta sekcja A_x, zwarte N unikające A_x, projekcja B ma domknięte przecięcia z każdym zwartym L (obraz zwarty w Hausdorffa), więc B domknięty; int N×(X\B) unika A. |
| thm:topog-k-exponential | PASS: ograniczenie ewaluacji do zwartych P używa zwartości obu projekcji H,K, restrykcji C_k(X,Y)→C_k(K,Y) i ewaluacji na zwartym K; odwrotny parametr L×X jest zwykłą k-przestrzenią; wprost prawo wykładnicze nie wymaga lokalnej zwartości parametru X, tylko zwarte K użyte w tubie. Własność uniwersalna k daje odpowiedni lift składania. |
| thm:topog-gdelta-completely-metrizable | PASS: zachowano historyczny dowód metryki d+szereg odległości do dopełnień, zupełność bez ośrodkowości. W drugą stronę promienie w d i średnica w σ, a_n→x w d i Cauchy w σ; wspólna topologia wymusza x∈A. |
| thm:topog-polskie-gdelta | PASS: wniosek z uogólnienia i dziedziczenia drugiego aksjomatu przeliczalności przez podprzestrzenie, ośrodkowość z wyboru jednego punktu na bazę. |
| prop:topog19-transfinite-monotonicity | PASS: Π_α⊂Σ_β przez stałą sumę, Σ_α⊂Π_β przez dualność, Σ inkluzja z definicji, α=1 wymaga metrizable Fσ; ciągły przeciwobraz przez indukcję. |
| thm:topog19-universal-borel | PASS: uniwersalne otwarte przez kody cylindrów, dla α>1 wyliczenie każdej wcześniejszej niezerowej rangi nieskończenie wiele razy i osobne kody przez podwójne współrzędne; niewykorzystane pozycje mają pusty przekrój. Każdy przekrój w klasie przez ciągłe zanurzenie. |
| thm:topog19-hierarchy-strict | PASS: diagonalny zbiór D_α ma Π-rangę, założenie o Σ-randze daje c∈D iff c∉D. Dualny E_α i wykluczenie niższych poziomów z monotoniczności. |
| thm:topog20-analytic-separation | PASS: nierozdzielalność symetryczna i zachowanie w co najmniej jednej części przeliczalnej sumy; wybór gałęzi α,β w N^N i ich obrazy a(α)≠b(β) z rozłączności A,B, ciągłość daje rozłączne otwarte sąsiedztwa od pewnego prefiksu, sprzeczność. Nie używa fałszywego twierdzenia o obrazie dowolnego domkniętego. |
| cor:topog20-suslin-borel | PASS: zastosowanie rozdzielenia A i X\A daje H=A. |
| lem:topog20-borel-graph | PASS: przeliczalna baza oddziela punkty, równoważność członkostwa we wszystkich bazowych elementach, śladowa Borel i iloczyny przez projekcje. Projekcja wykresu ograniczonego do D jest analityczna. |
| thm:topog20-lusin-souslin | PASS: Borel rozkłady małej d-średnicy, oddzielanie obrazu części od obrazu dopełnienia wykorzystuje iniektywność; usunięcie wcześniejszych H nie pozbawia obrazów własnych części. Borel funkcje g_n przybliżają preimage; Cauchy zbiór C borelowski, limit g na C borelowski przez test odległości od domkniętych. Warunek g(y)∈E i f(g(y))=y borelowski; nie zakłada się ciągłości f. |
| thm:topog20-perfect-set | PASS: punkty B mające przeliczalne przecięcie z jedną bazą tworzą przeliczalną sumę przeliczalnych; dwa punkty kondensacji i rozłączne otoczenia dają cylindry właściwych przedłużeń o nieprzeliczalnych obrazach. Gałąź binarna wyznacza ciąg N^N, ciągła iniekcja z kompaktowego Cantora, obraz doskonały. |
| thm:topog20-standard-borel-isomorphism | PASS: charakterystyki bazowych zbiorów dają iniekcję Borel do Cantora, doskonały podzbiór daje odwrotną iniekcję. Cantor–Bernstein z D_n i Borel obrazami, dwie gałęzie rozłączne i pokrywają cel. Borel odwrotność z Łuzina–Suslina. |
| thm:topog20-universal-measurability | PASS: dla skończonej μ Borel otoczka osiąga infimum, ciągłość c od dołu przez przecięcia ogonów otoczek; skończone rozgałęzienia zachowują c(A)−ε. Zstępujące domknięcia E_n mają miarę co najmniej c(A)−ε, ich przecięcie równe obrazowi zwartego drzewa gałęzi (König, ciągłość f), więc rzeczywiście podzbiór A, nie jedynie cl A. Przeliczalna suma kompaktów i otoczka dają mierzalność po uzupełnieniu. |
| cor:topog20-analytic-lebesgue | PASS: lokalne ograniczenia λ_d do [−n,n]^d są skończonymi miarami Borel, zbiory pomiędzy Borel o zerowej różnicy, pełność λ_d, suma po n. |
| thm:topog23-extension-sphere | PASS: przy skończonym pokryciu małymi kulami w f(X) wybieramy wektory w ogólnym położeniu (żadne ≤n+1 zależne), kombinacja z podziału nie ma zer; Tietze + lokalne blend chroni dane brzegowe S^n, normalizacja. Odwrotnie radialne przedłużenie daje dodatnią dolną granicę. Sfera wyższego wymiaru poprzez pierwsze n+1 współrzędnych, następnie stopniowe wypychanie z wnętrz ścian sympleksu przy zachowaniu dodatnich współrzędnych i ciągłości sklejania. |
| thm:topog23-closed-sum | PASS: C_b zupełna w sup, dla F_j otwarte gęste zbiory funkcji odległych od zera; gęstość z mocnej aproksymacji i Tietzego każdej współrzędnej z kontrolą normy √(n+1). Baire daje aproksymacje unikające zera na całym X. |
| cor:topog23-metric-closed-monotonicity | PASS: przedłużanie na domkniętej dziedziczy się przez ograniczenie, sumy z poprzedniego twierdzenia, jawne granice −1/∞. |
| lem:topog23-compact-low-boundary | PASS: C(X,R^n) separable dzięki skończonym podziałom o małej średnicy i wymiernym wektorom. Otwarte gęste U_{j,r} funkcji g z przybliżeniem h_j bez wspólnych zer, otwartość wymaga zwartości dla dodatniego minimum. Na Z(g) Tietze i gęsta lista h_j daje warunek unikania zera w R^n, brzeg jest domkniętym podzbiorem Z. |
| thm:topog23-three-dimensions-compact-metric | PASS: indukcja dla wszystkich zwartych metrycznych, powyższy lemat daje dim⇒Ind, singletony Ind⇒ind, odwrotnie skończone pokrycie V_i o brzegach dim≤n−1 i zamknięta suma B. Domknięte rozdrobnienie B rzędu ≤n wydłużone do X przez dodatnia min max odległości od kompaktów; resztę X\B rozkładamy na rozłączne otwarte P_j, rząd ≤n+1. |
| thm:topog23-separable-zero | PASS: ind zero iff baza clopen, dim zero daje z pokrycia U i X\{x} clopen; ośrodkowość daje Lindelöfa, przeliczalne clopen disjointification i grupowanie do skończonego refin, dla F⊂U analogiczny wybór separacji. |
| lem:topog23-finite-complex-dim | PASS: barycentryczna podział dowiedziona rozkładem współrzędnych posortowanych (teleskopowe wagi), wspólne ściany, średnica maleje d/(d+1). Gwiazdy mają średnicę ≤2mesh, liczba aktywnych współrzędnych ≤d+1, pokrycie przez liczbę Lebesgue'a. |
| lem:topog23-product-triangulation | PASS: skumulowane współrzędne każdego czynnika formują uporządkowaną kostkę simplex; wszystkie shuffles t_i,s_j dają p+q-sympleksy, przecięcie narzuca równości sąsiednich, redukcje ścian przez zerowe współrzędne zgodne z wspólnym porządkiem. |
| thm:topog23-compact-product-dim | PASS: fine cover V_i,W_j o rządach m+1,n+1, nerwy K,L i barycentryczne ciągłe f,g, produkt gwiazd odwzorowuje się do V_i×W_j. Triangulacja i górna granica dla skończonego kompleksu dają otwarte rozdrobnienie rzędu m+n+1, przeciwobrazy zachowują rząd i pokrycie. |
| lem:topog23-ind-hereditary | PASS: indukcja, przecięcie V z A i brzeg w A zawarty w A∩∂_X V, nie zakładamy domkniętości A. |
| thm:topog23-dimension-compactification | PASS: e_0 przez odległości do gęstych punktów jest zanurzeniem; w każdym etapie wszystkie skończone pokrycia przeliczalnej bazy K_l obsługujemy przez skurcz V_i i skończony podział rzędu ≤n+1 na X. Do e_{l+1} dodajemy współrzędne tych funkcji; ostateczny K zwarty metryzowalny. Każde skończone pokrycie K otrzymuje dopasowane cylindry z jednego K_l (projekcja surjektywna). Warunek sumy i zera produktów zachodzi na gęstym X, więc na K; dodatnie części leżą w odwrotnym obrazie cl V_i⊂U_i. Nie wnioskujemy o wymiarze dowolnego uzwarcenia. |
| lem:topog23-zero-sum | PASS: rozłączne clopen części P w zerowymiarowym A_i, otwarte rozszerzenia przez d(x,P)<d(x,A_i\P), w X pokrywają A_i i są parami rozłączne dla ustalonego i. Obsługa pustych części, grupowanie n+1 rodzin daje rząd ≤n+1. |
| thm:topog23-three-dimensions-separable | PASS: dim⇒ind z poprzedniego uzwarcenia i dziedziczności, iv⇒dim z lematem sumy. II⇒IV: przeliczalna baza o brzegach ind≤n−1 dzięki Lindelöfowi, ich suma B ma dim≤n−1 przez countable closed sum w B, redukcja indukcyjna do n zerowymiarowych, X\B ma bazę clopen. IV⇒III: dla rozłącznych domkniętych F,G otoczenia M,N z kontrolą domknięć, podział zerowymiarowego A0 na C⊂M,D⊂N; P=F∪C,Q=G∪D oddzielone; V przez nierówność odległości zawiera F, cl V unika G, ∂V unika A0. Ind brzegu ≤n−1 z indukcji i rozkładu n części. III⇒II przez singletony. Wszystkie puste przypadki, n=0 i ∞ rozliczone. |
| cor:topog23-separable-product-dim | PASS: równość wymiarów i dziedziczność ind dają dowolne podprzestrzenie; następnie wymiar zwartego produktu uzwarceń i monotoniczność. |
| TOP24: 15 kanonicznych pełnych dowodów | PASS: definicje i tezy sprawdzone w GRTOP-02/03/04 na aktualnych źródłach; zachowano dawne etykiety, odsyłacze wskazują dokładne rezultaty, dowody są niezależne od TOP24. Mapa w raporcie TOP-23-24-wymiar-grtop-i-naprawa-CI.md. GRTOP05 BK stosuje dokładnie tę konstrukcję metryki łańcuchowej; lokalne dopowiedzenie o normie ≤1 i metryce prawostronnej prawidłowe. |
| thm:topog24-normal-quotient | PASS: wewnętrzny GRTOP03 wynik daje ciągłość działań i Hausdorff↔N domknięta; T1⇒N domknięta poprzez przeciwobraz singletonu, zachowany brak wymogu Hausdorffa dla ciągłości działań. |
| thm:topog24-identity-component | PASS: GRTOP04 składowa jedynki i całkowicie niespójny iloraz, równoważne symbole G^0 i G°; aktualne dowody nie zakładają lokalnej zwartości. |
| thm:topog24-birkhoff-kakutani | PASS: równoważność z GRTOP05, jednorodność łączy warunek przy e z całym G, ograniczenie przez 1 przez E0 lub min(1,d), bez zmiany lewoniezmienniczości. |
| thm:topog24-perfect-coset | PASS: kompaktowe H ⇔ zwarte włókna i domknięta projekcja, dowód domkniętości w GRTOP04 przez FH; Hausdorff z domkniętością H, pozostałe równoważności przez TOP14 i TOP15, wszystkie właściwe przesłanki. |

## Nowe i zmienione przykłady — odczyt E3
| Etykieta | Konkretne sprawdzenie E3 |
|---|---|
| ex:topog-t5-not-t6 | PASS: zbiór nieprzeliczalny i punkt ∞, topologia koskończonych otoczeń, podprzestrzenie z/bez ∞; domknięty zbiór nie zawierający ∞ jest również otwarty, więc rozdzielenie. Przeliczalna suma skończonych dopełnień nie wyczerpuje D. |
| ex:topog-t4-not-t5 | PASS: kompaktowość porządkowa dowiedziona indukcją pozaskończoną, produkt normalny. Dwa domknięte zbiory w brakującym narożniku, supremum α_n<ω1 daje β poza wszystkimi progami, każdy V otwarty przy (β,ω) przecina U. |
| ex:topog-sequential-fan | PASS: przecięcia U_f i f diagonalne; domknięcie p iff jakiś wiersz nieskończony, ciąg z niego, a g(n)=f_n(n)+1 eliminuje bazę przeliczalną. |
| ex:topog-arens-sequential | PASS: rozłączność wierszy i progów daje T2; ciąg par zbiegający do p musi opuścić każdy wiersz, diagonalnie wykluczyć wszystkie wyrazy. Dla C ciągowo domkniętego nieskończone wiersze wymuszają p_n, nieskończone p_n wymuszają p; otoczenia w dopełnieniu. |
| ex:topog-arens-fort-tightness | PASS: rodzina otoczeń p ma skończone wyjątki wierszy, przecięcia zachowują warunek; p w domknięciu par, ciągi musiałyby opuszczać każdy wiersz i można je wszystkie wykluczyć po skończenie wielu na wiersz. Przeliczalność X daje ciasność bez ciągowości. |
| ex:topog-compact-not-sequentially-compact | PASS: iloczyn dwupunktowych zwarty, ciąg charakterystyczny, dla każdego podciągu konkretna współrzędna A={n_{2j}} naprzemienna, więc brak granicy. |
| ex:topog-omega1-countable-compactness | PASS: supremum przeliczalnego ciągu <ω1, pokrycie [0,α] skończone przez indukcję. Każdy punkt graniczny przeliczalny ma ciąg współkońcowy, otoczenia (β_n,γ+1); pokrycie początkowych odcinków nie ma skończonego podpokrycia. |
| ex:topog-mad-pseudocompact | PASS: Zorn na rodzinie prawie rozłącznej zawierającej nieskończony podział, clopen baza; poprawiono kierunek 1−χ_W w całkowitej regularności. Nieograniczone wartości na N, nieskończone przecięcie z A zbiega do A, sprzeczność ciągłości; domknięta nieskończona dyskretna rodzina A bez punktów skupienia. |
| ex:topog-quasi-component-noncompact | PASS: rzut wysokości ma całkowicie niespójny obraz, na wysokości0 składowe singletony. Clopen otoczenie a zawiera całe dostatecznie późne odcinki, więc b przez domkniętość. Odcinki clopen, quasi-składowa={a,b}; niezwartość przez brak (0,0). |
| ex:topog-totally-disconnected-not-zero | PASS: K-topologia na Q, zwykła Q całkowicie niespójna, wzmocnienie ją zachowuje. K domknięty i każde otoczenie 0 domyka się do któregoś 1/n, więc nie ma clopen w Q\K. |
| ex:topog-perfect-missing-hypotheses | PASS: stała R→{0} domknięta, włókno niezwarty R; zanurzenie (0,1)→R ma zwarte włókna i nie jest domknięte/właściwe (przeciwobraz [0,1]). |
| ex:topog-pointwise-not-compact-open | PASS: f_n(0)=0, dla x>0 w końcu n²|x−1/n|>1, a f_n(1/n)=1. Zbieżność punktowa bez jednostajnej na zwartym [0,1]. |

Nowe przykłady mają wykazane obie strony deklarowanych rozróżnień, żadna część nie zależy od samych testów skończonych. E3 całych rozdziałów wymaga rozliczenia również wszystkich starszych przykładów, uwag i rysunków.

## Osobny odczyt S3/R3 nowych i dotkniętych jednostek
Pełne zakresy starych rozdziałów nadal w kolejce. Doprecyzowano typy X,Y w T5 i kategoriach właściwych, q i pustą przestrzeń; te miejscowe poprawki nie zmieniają matematyki.


### TOP-05, blob `fd028a6d8393e3dbfa18edec85a5dd0184788ef5`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `def:topog-t5-t6` | 938–951 | PASS | PASS | Zbiory oddzielone; aksjomaty $T_5$ i $T_6$ — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-t5-hereditary` | 953–962 | PASS | PASS | Całkowita normalność a dziedziczenie normalności — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-t6-zero-sets` | 984–992 | PASS | PASS | Charakteryzacja doskonałej normalności — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog-metryczne-t6` | 1031–1034 | PASS | PASS | Przestrzenie metryzowalne — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-t5-not-t6` | 1044–1067 | PASS | PASS | Aksjomat $T_5$ bez $T_6$ — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-t4-not-t5` | 1069–1113 | PASS | PASS | Aksjomat $T_4$ nie musi być dziedziczny — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog-oddzielanie-hierarchia` | 1118–1126 | PASS | PASS | Hierarchia aksjomatów — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `rem:topog-hierarchia-ostra` | 1136–1160 | PASS | PASS | Ścisłość hierarchii i konwencje — miejscowa rewalidacja kontekstu, starszy zakres niezamknięty |

### TOP-06, blob `a5d22956d7ea7477b65a2915be2358884a2f43f9`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `def:topog-frechet-sequential` | 290–301 | PASS | PASS | Przestrzeń Frécheta--Urysohna i przestrzeń ciągowa — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-sequential-criteria` | 303–311 | PASS | PASS | Implikacje i kryterium ciągłości — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-sequential-fan` | 340–376 | PASS | PASS | Wachlarz ciągów — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-arens-sequential` | 378–428 | PASS | PASS | Przestrzeń Arensa — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog-sequentialization` | 430–438 | PASS | PASS | Topologia wyznaczona przez ciągi — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-countable-tightness` | 459–466 | PASS | PASS | Przeliczalna ciasność domknięcia — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-arens-fort-tightness` | 483–507 | PASS | PASS | Przeliczalna ciasność bez ciągowości — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-07, blob `6ca7a11e53cee79dd5c9fa124a545d0a006839c9`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `def:topog-weaker-compactness` | 901–913 | PASS | PASS | Zwartość przeliczalna, ciągowa i punktów skupienia — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-weaker-compactness` | 915–926 | PASS | PASS | Porównanie słabszych postaci zwartości — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-compact-not-sequentially-compact` | 972–987 | PASS | PASS | Zwartość bez zwartości ciągowej — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-omega1-countable-compactness` | 989–1023 | PASS | PASS | Przestrzeń porządkowa $[0,\omega_1)$ — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog-pseudocompactness` | 1025–1030 | PASS | PASS | Pseudozwartość — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-pseudocompactness` | 1032–1041 | PASS | PASS | Pseudozwartość a zwartość przeliczalna — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-mad-pseudocompact` | 1070–1123 | PASS | PASS | Pseudozwartość bez zwartości przeliczalnej — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog-countable-compact-lindelof` | 1125–1130 | PASS | PASS | Przeliczalna zwartość i pokrycia Lindelöfa — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog-k-space` | 1143–1149 | PASS | PASS | $k$-przestrzeń — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-k-space-criteria` | 1151–1160 | PASS | PASS | Warunki wystarczające dla $k$-przestrzeni — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `rem:topog-zwartosc-ciagowe` | 1215–1224 | PASS | PASS | Granice kryteriów ciągowych — miejscowa rewalidacja kontekstu, starszy zakres niezamknięty |

### TOP-08, blob `3e78010745e1573355b674a8e6d64a4662ec55b2`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `def:topog-quasi-skladowa` | 457–471 | PASS | PASS | Quasi-składowa; baza zbiorów otwarto-domkniętych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog-quasi-skladowe-relation` | 473–478 | PASS | PASS | Quasi-składowe jako klasy równoważności — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-quasi-component-compact` | 495–502 | PASS | PASS | Składowa i quasi-składowa w przestrzeni zwartej Hausdorffa — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog-compact-zero-dimensional` | 532–538 | PASS | PASS | Całkowita niespójność i zerowymiarowość — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-quasi-component-noncompact` | 567–595 | PASS | PASS | Quasi-składowa może być większa od składowej — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-totally-disconnected-not-zero` | 597–624 | PASS | PASS | Całkowita niespójność bez bazy zbiorów otwarto-domkniętych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `rem:topog-spojnosc-hierarchia` | 985–1003 | PASS | PASS | Implikacje i ich ścisłość — miejscowa rewalidacja kontekstu, starszy zakres niezamknięty |

### TOP-14, blob `db929c1856aa1abc7fe245d301f9f762433967a7`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `ex:topog-lokalna-q-sigma-nieskonczonosc` | 364–413 | PASS | PASS | Dlaczego potrzebne jest założenie zwartości lokalnej — miejscowa rewalidacja kontekstu, starszy zakres niezamknięty |
| `def:topog-perfect-proper` | 443–456 | PASS | PASS | Odwzorowanie doskonałe i właściwe — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog-perfect-tube` | 458–464 | PASS | PASS | Otoczenie włókna odwzorowania domkniętego — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-perfect-proper` | 474–480 | PASS | PASS | Doskonałość i właściwość — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog-perfect-composition` | 512–518 | PASS | PASS | Złożenia i projekcje — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-perfect-local-compact` | 540–546 | PASS | PASS | Lokalna zwartość i odwzorowania doskonałe — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `ex:topog-perfect-missing-hypotheses` | 568–579 | PASS | PASS | Potrzeba zwartości włókien i domkniętości — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-15, blob `1498caee59bdc49712e117baaf26f3f65f82865f`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `thm:topog-paracompact-normal` | 175–178 | PASS | PASS | Parazwarta przestrzeń Hausdorffa jest normalna — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog-paracompact-shrinking` | 213–219 | PASS | PASS | Lokalnie skończone uszczegółowienie z kontrolą domknięć — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-paracompact-partition` | 232–242 | PASS | PASS | Podziały jedności charakteryzują parazwartość Hausdorffa — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog-paracompact-uncountable` | 286–292 | PASS | PASS | Nieprzeliczalna przestrzeń dyskretna — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-perfect-pullback-paracompact` | 303–308 | PASS | PASS | Parazwartość przeciwobrazu przy odwzorowaniu doskonałym — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-perfect-image-paracompact` | 334–339 | PASS | PASS | Parazwartość obrazu przy odwzorowaniu doskonałym — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-17, blob `92844a14e81e4043d06a27c52b63983a0d5716bb`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `def:topog-uzwarcenia-aleksandrow` | 22–38 | PASS | PASS | Konstrukcja Aleksandrowa — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog-uzwarcenia-wlasciwe` | 155–162 | PASS | PASS | Właściwość — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog-cech-complete` | 597–603 | PASS | PASS | Zupełność Čecha — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-cech-compactification-independence` | 605–611 | PASS | PASS | Niezależność od uzwarcenia — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-cech-completeness-cases` | 644–649 | PASS | PASS | Lokalna zwartość i zupełna metryzowalność — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-cech-baire` | 703–707 | PASS | PASS | Zupełność Čecha implikuje własność Baire'a — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-18, blob `f5f157bdaf28912b532b85ec4c90f9a777b4009f`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `ex:topog-pointwise-not-compact-open` | 308–322 | PASS | PASS | Zbieżność punktowa nie musi być jednostajna na zwartych zbiorach — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog-kification` | 495–505 | PASS | PASS | Topologia generowana przez zbiory zwarte — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-kification-universal` | 507–521 | PASS | PASS | Własność uniwersalna topologii generowanej przez zbiory zwarte — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog-kspace-compact-product` | 552–557 | PASS | PASS | Iloczyn z czynnikiem zwartym — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog-k-product-mapping` | 585–595 | PASS | PASS | Iloczyn i przestrzeń odwzorowań w klasie $k$-przestrzeni — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-k-exponential` | 597–612 | PASS | PASS | Ewaluacja i prawo wykładnicze w klasie $k$-przestrzeni — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-19, blob `14e7cc8b677ac5712cf6ae21fabf8afefae7978b`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `thm:topog-gdelta-completely-metrizable` | 266–273 | PASS | PASS | Zupełna metryzowalność podprzestrzeni — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog-polskie-gdelta` | 439–444 | PASS | PASS | Charakterystyka polskich podprzestrzeni — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog19-transfinite-monotonicity` | 899–911 | PASS | PASS | Własności poziomów pozaskończonych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog19-universal-borel` | 935–947 | PASS | PASS | Uniwersalne zbiory borelowskie — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog19-hierarchy-strict` | 1001–1013 | PASS | PASS | Ścisłość hierarchii borelowskiej — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-20, blob `78059415a7b1a8332f248cc933d5f1eca6495038`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `thm:topog20-analytic-separation` | 823–828 | PASS | PASS | Twierdzenie Łuzina o rozdzielaniu zbiorów analitycznych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog20-suslin-borel` | 867–872 | PASS | PASS | Twierdzenie Suslina — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog20-borel-graph` | 884–893 | PASS | PASS | Wykres odwzorowania borelowskiego — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog20-lusin-souslin` | 920–927 | PASS | PASS | Twierdzenie Łuzina--Suslina — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog20-perfect-set` | 1005–1012 | PASS | PASS | Własność zbioru doskonałego dla zbiorów analitycznych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog20-standard-borel-isomorphism` | 1061–1070 | PASS | PASS | Izomorfizm borelowski nieprzeliczalnych przestrzeni — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `rem:topog20-standard-borel` | 1121–1139 | PASS | PASS | Standardowe przestrzenie borelowskie — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog20-universal-measurability` | 1144–1153 | PASS | PASS | Uniwersalna mierzalność — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog20-analytic-lebesgue` | 1246–1250 | PASS | PASS | Mierzalność w sensie Lebesgue'a — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-23, blob `550d6999f9efd18928a69b9d09b1b64368da2827`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `def:topog23-dim` | 46–58 | PASS | PASS | Wymiar pokryciowy Lebesgue'a — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `rem:topog23-normality` | 60–70 | PASS | PASS | Zakres definicji — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog23-ind` | 338–359 | PASS | PASS | Mały wymiar indukcyjny — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `def:topog23-Ind` | 361–378 | PASS | PASS | Duży wymiar indukcyjny — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `rem:topog23-euclidean-lower` | 803–815 | PASS | PASS | Górne oszacowanie nie oznacza równości — miejscowa rewalidacja kontekstu, starszy zakres niezamknięty |
| `thm:topog23-extension-sphere` | 1109–1127 | PASS | PASS | Charakteryzacja przez unikanie zera i przedłużanie do sfery — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog23-closed-sum` | 1273–1279 | PASS | PASS | Twierdzenie o przeliczalnej sumie zbiorów domkniętych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog23-metric-closed-monotonicity` | 1322–1328 | PASS | PASS | Dziedziczenie wymiaru pokryciowego w metryzowalnych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog23-compact-low-boundary` | 1345–1353 | PASS | PASS | Brzegi o mniejszym wymiarze pokryciowym — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog23-three-dimensions-compact-metric` | 1420–1427 | PASS | PASS | Zgodność wymiaru pokryciowego i indukcyjnych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog23-separable-zero` | 1507–1513 | PASS | PASS | Wymiar zero w przestrzeni metryzowalnej ośrodkowej — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog23-finite-complex-dim` | 1550–1555 | PASS | PASS | Wymiar geometrycznej realizacji skończonego kompleksu — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog23-product-triangulation` | 1620–1625 | PASS | PASS | Triangulacja iloczynu skończonych kompleksów — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog23-compact-product-dim` | 1669–1677 | PASS | PASS | Oszacowanie wymiaru iloczynu zwartego metryzowalnego — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog23-ind-hereditary` | 1724–1729 | PASS | PASS | Dziedziczenie małego wymiaru indukcyjnego — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog23-dimension-compactification` | 1758–1764 | PASS | PASS | Metryzowalne uzwarcenie zachowujące górne ograniczenie wymiaru — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog23-zero-sum` | 1879–1885 | PASS | PASS | Skończona suma podprzestrzeni o bazach otwarto-domkniętych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog23-three-dimensions-separable` | 1924–1938 | PASS | PASS | Zgodność wymiarów i rozkład na podprzestrzenie wymiaru zero — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog23-separable-product-dim` | 2059–2066 | PASS | PASS | Dziedziczność i wymiar iloczynów w klasie ośrodkowej — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

### TOP-24, blob `3ca3f963a5a45d5114948f64ddc20fcc1c990624`

| Nowa lub dotknięta jednostka | Wiersze | R3 | S3 | Zakres |
|---|---:|---|---|---|
| `thm:topog24-difference` | 68–79 | PASS | PASS | Jedno kryterium ciągłości działań — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog24-translations` | 82–90 | PASS | PASS | Translacje i sprzężenia są homeomorfizmami — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog24-homogeneous` | 93–103 | PASS | PASS | Jednorodność — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog24-small-neighborhoods` | 109–119 | PASS | PASS | Symetryczne otoczenie o małym iloczynie — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `lem:topog24-closure` | 122–130 | PASS | PASS | Zamykanie małych otoczeń — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-regular` | 133–143 | PASS | PASS | Regularność grup topologicznych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog24-hom-continuity` | 146–152 | PASS | PASS | Ciągłość homomorfizmu wystarczy sprawdzać w jedynce — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-subgroup-closure` | 171–181 | PASS | PASS | Podgrupy i ich domknięcia — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog24-open-closed` | 184–191 | PASS | PASS | Podgrupa otwarta jest domknięta — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `prop:topog24-centralizers` | 194–207 | PASS | PASS | Centrum i centralizatory — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-open-quotient` | 249–255 | PASS | PASS | Otwartość odwzorowania na przestrzeń warstw — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-coset-action` | 258–273 | PASS | PASS | Ciągłe i przechodnie działanie na przestrzeni warstw — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-coset-hausdorff` | 276–283 | PASS | PASS | Hausdorffowość przestrzeni warstw — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-normal-quotient` | 286–303 | PASS | PASS | Grupa ilorazowa przez podgrupę normalną — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-isomorphism` | 339–354 | PASS | PASS | Pierwsze twierdzenie o izomorfizmie topologicznym — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-coset-compact` | 375–386 | PASS | PASS | Zwartość i zwartość lokalna przestrzeni warstw — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-perfect-coset` | 389–402 | PASS | PASS | Przestrzeń warstw przez zwartą podgrupę — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-identity-component` | 497–507 | PASS | PASS | Składowa neutralna jest normalna — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-uniformities` | 557–577 | PASS | PASS | Poprawność i zgodność struktur jednostajnych — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog24-abelian-uniform` | 637–642 | PASS | PASS | Grupy przemienne — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `thm:topog24-birkhoff-kakutani` | 656–670 | PASS | PASS | Twierdzenie Birkhoffa--Kakutaniego — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |
| `cor:topog24-right-metric` | 689–695 | PASS | PASS | Metryka prawostronnie niezmiennicza — nowy odczyt założeń / zmiana wskazana w tabeli dowodowej |

Zależności kanonicznych dowodów GRTOP: `chapters/pl/topological_groups/02-topologia-grup-przy-jedynce.tex`: `2016fdcdd2927194420eacbaf9c33362fb2da5fb`, `chapters/pl/topological_groups/03-przestrzenie-warstw-i-ilorazy.tex`: `060685e12865f1456ce97d3d7a55c10b4b358967`, `chapters/pl/topological_groups/04-zwartosc-i-spojnosc.tex`: `04bc246d876df89062a765526f045e398cf22d72`, `chapters/pl/topological_groups/05-struktury-jednostajne-i-zupelnosc.tex`: `6e132cd7a4576d308e9f4b8b59322aad264602d6`.
