# AM2-19 — diagnostyka R3/S3 (11.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Druga część partii 5/10. Pełny odczyt 1–2220 (ostatni wiersz pusty) na dc05c462c7839e3c22c6ec2fbf3ef593e3205796; blob bce44feeb5fff3640a7fc6fd72257a80d284d540, zgodność przed zapisem na d63420db8c2627886881fd32447c0beb0930a504. Jednostki zakresowe obejmują sformułowania, dowody, tekst ciągły i tabele; P=PASS dla osi, D=defekt, jedno zgłoszenie na wiersz z D. Nie jest to formalne DK-01 PASS ani ponowne DG-01/E3. Historyczny raport AM2-17-20-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md dokumentuje 22/22 dowody odebrane merytorycznie i 0 formalnych przykładów (rachunki i kontrprzykłady w tekście również objęto odczytem). Oba rejestry zgodne z tym blobem przy kontroli partii 17–20; E0, DG-01 in_progress bez zmian. Wykorzystano aktualny fragment DK-01 w AGENTS oraz standardy odczytane w ramach kampanii, bez deklarowania ponownego pełnego odczytu wszystkich dokumentów normatywnych i zależności.

| Wiersze | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| 1–17 | P | D | Ustalić I jako przedział zwarty z konwencją pochodnych brzegowych z AM1-22; przypomnieć typy D_p, D, D_b^1 oraz C^k przed użyciem lub wskazać dokładne definicje. |
| 18–35 | P | D | n∈N_+, p∈int K, C(K,F) z normą supremum, D_p(K,F) podprzestrzeń, Df(p)∈L(R^n,F), x∈K. |
| 36–63 | P | D | N_i:D_p(K,F)→[0,∞), i=0,1,2; norma operatorowa, q:K→F ciągła, q(p)=0; iloczyny z normami sumy; uzupełnienia wraz z kanonicznymi zanurzeniami. |
| 64–96 | P | D | a∈F,A∈L(R^n,F), q_f:K→F, x∈K; mapa f↦(a,A,q_f) do wskazanego iloczynu i odwrotność; ewaluacja C(K,F)→F. |
| 97–123 | P | D | Obie izometrie z D_p(K,F), δ∈(0,dist(p,∂K)), θ_δ:K→[0,1], u_δ:K→F, supremum po x∈K z warunkiem odległości. |
| 124–132 | P | D | F≠{0}, v∈F jednostkowy, m∈N_+, f_m:K→F, granica K→F, e_1∈R^n i parametr t∈R. |
| 133–165 | P | D | S⊂F przeliczalny gęsty, siatki ze skończonym podziałem indeksowanym przez N_+, interpolowane funkcje K→F, ε>0; izomorfizm L(R^n,F)→F^n, e_i, h∈R^n, i=1,…,n. |
| 166–194 | P | D | N_*:D_p(K,F)→[0,∞), h∈R^n jednostkowy, t>0 małe, a,b,c,S∈[0,∞), x∈K\{p}; supremum po sferze. |
| 195–206 | P | D | Operator różniczki D_p(K,F)→L(R^n,F), ewaluacja E_x:D_p(K,F)→F dla x∈K, m∈N_+, f_m:K→F, v∈F. |
| 207–225 | P | D | k∈N_+, f:U→F, D^jf:U→L^j(E;F), L^0=F, j=0,…,k, \|\|·\|\|_{k,b}:D_b^k(U,F)→[0,∞); C_b^0 z normą supremum. |
| 226–250 | P | D | Zachować kontekst definicji, f_m∈D_b^k(U,F), m∈N_+, A_j:U→L^j(E;F) ograniczone (j=0 F), norma i zbieżność jednostajna. |
| 251–298 | P | D | j∈{0,…,k−1}, p∈U, h∈E, r,ε>0, m,l∈N_+; A_{j+1}(p) jako operator E→L^j(E;F), D^jf_l−D^jf_m:U→L^j(E;F); supremum po U, C_b^k(U,F). |
| 300–313 | P | D | U otwarty wypukły, f:U→F, L≥0, x∈U,h∈E z \|\|h\|\|=1, dla E={0} nierówność trywialna; odróżnić ograniczoność f od ograniczoności Df. |
| 314–327 | P | D | n∈N_+, k∈N_0, F rzeczywista Banacha, f:K→F, D^jf:int K→L^j(R^n;F) i ciągłe przedłużenia do K, j=0,…,k; norma na C^k(K,F). |
| 328–357 | P | D | Izometria do ∏_{j=0}^k C(K,L^j(R^n;F)), A_j:K→L^j(R^n;F), L^0=F, na wnętrzu D^j(A_0\|_{int K}), dla j≥1 izomorfizm z F^{n^j}. |
| 358–367 | P | D | Przestrzenie porównywać przez ograniczenie do int K, f:(−1,1)→R, k=1,n=1, m∈N_+, ciągi argumentów dążących do 1 z lewej. |
| 368–402 | P | D | F rzeczywista Banacha niezerowa, n,k∈N_+, a∈{0,1}^{N_+}, f_a:[−1,1]→R z AM1-22, P_a jako kolejne całki Riemanna po odcinku od 0 do t, G_a:(−1,1)^n→F, x_m∈(0,1), h_i∈R^n, j=1,…,k. |
| 405–432 | P | D | n∈N_+, E,G,H rzeczywiste Banacha dla rachunku pochodnych, K kostka gdy r≥1, r∈N_0 (r=∞ tylko lokalnie); typ każdej mapy J_* oraz normy źródłowe i docelowe. |
| 433–451 | P | D | p w odpowiedniej dziedzinie, j=1,…,r, h_i w przestrzeni argumentów, A∈L^j(E;G) lub L^j(R^n;G), J∘A w odpowiedniej przestrzeni H; jawny typ odwrotności. |
| 452–470 | P | D | r∈N_0, m≥2 całkowite, q∈N_+, E,F rzeczywiste Banacha, U⊂E otwarty; rzuty R^q→R i ich wpływ na normy, i=1,…,q. |
| 471–481 | P | P | Kontekst U⊂R^n niepusty otwarty, F rzeczywista Banacha i odsyłacze DT-01. |
| 482–498 | P | D | p_{K,j}:C^k(U,F)→[0,∞), j∈N_0 z j≤k, ℓ=0,…,j, L^0=F, K zwarty w U (pusty osobno), ε>0; dokładnie baza otoczeń zera, przesunięcia o f∈C^k. |
| 499–519 | P | D | f,g∈C^k(U,F), s,t∈R, p_{K,j}, topologia na iloczynie R×C^k; różnica i skończona rodzina półnorm. |
| 520–558 | P | D | k∈N_0∪{∞}, m∈N_+, K_m⊂U, dist(x,R^n\U) dla niepustego dopełnienia, j_m∈N_0, q_m:C^k→[0,∞); przypadek pustych K_m. |
| 559–589 | P | D | d:C^k(U,F)×C^k(U,F)→[0,1], f,g i zero w tej przestrzeni, m,M∈N_+, s,t≥0 rzeczywiste, ε>0, jawne warunki zbieżności ciągów. |
| 590–624 | P | D | f_i∈C^k(U,F), i,m,ℓ∈N_+, j∈N_0 dopuszczalny, A_j:U→L^j(R^n;F), p∈U, r>0, B(p,r)⊂U; rozróżnić indeks półnormy od rzędu pochodnej. |
| 625–641 | P | D | k∈N_0∪{∞}, Q_i domknięte kostki w R^n, i∈N_+, wymierny środek i dodatnia wymierna długość boku, x∈U. |
| 642–665 | P | D | Mapa C^k(U,F)→∏_{i,j}C(Q_i,L^j(R^n;F)), i∈N_+, j∈N_0,j≤k; topologia iloczynu, K zwarty, r∈N_+, a=1,…,r, pusty K osobno. |
| 666–687 | P | D | Czynniki z normami supremum, j∈N_0, L^0=F, przeliczalne bazy i iloczyn; zanurzenie F→C^k(U,F), a∈F, ustalony p∈U. |
| 688–716 | P | D | k∈N_0∪{∞}, M∈N_+, ε>0, q_m z poprzedniego twierdzenia, ψ∈C_c^∞(U,R) niezerowa z nośnikiem w wybranej kuli, f=ψv∈C^k(U,F), t∈R. |
| 717–727 | P | D | D:C^k(U,F)→C^{k−1}(U,L(R^n,F)), k∈N_+∪{∞}, j≤k−1; ewaluacja f↦D^jf(p) do L^j, p∈U, topologia indukowana na C_b^k. |
| 728–755 | P | D | f,g,h,w∈C^k(U,R), r_{K,j}:C^k(U,R)→[0,∞), γ∈N_0^n, \|γ\|≤j, j∈N_0, ℓ=0,…,j; dla pustego K półnorma 0; ciągłość mnożenia jako mapy z iloczynu. |
| 756–774 | P | D | f_m:(−1,1)→R, m∈N_+, r∈(0,1), j∈N_0, m≥j, x∈[−r,r]; norma supremum na (−1,1), lokalna i globalna topologia. |
| 775–787 | P | D | n∈N_+, k∈N_0, C^∞(K,F) funkcje K→F, rodzina norm q_k, topologia i przypadek F={0}. |
| 788–834 | P | D | m,M∈N_0 z metryką indeksowaną m≥1, ε,c>0, l∈N_+, f_l:K→F, v∈F, j=0,…,M+1, h_i∈R^n, e_1; zanurzenie do iloczynu i normy C^m. |
| 835–847 | P | P | Rozróżnienie skończonego wymiaru dziedziny w topologii lokalnej od normy globalnej. |
| 848–865 | P | D | n∈N_+, α∈(0,1], G unormowana nad R lub C, u:K→G, [·]_α:C(K,G) (lub wszystkie funkcje K→G)→[0,∞], pary różnych x,y∈K. |
| 866–879 | P | D | k∈N_0, α∈(0,1], C^{k,α}(K,F) podprzestrzeń C^k(K,F), D^kf:K→L^k(R^n;F), \|\|·\|\|_{k,α} norma na tej podprzestrzeni, Lip(K,F). |
| 880–902 | P | D | W części skalarnej F=R, ℓ∈{1,…,k}, γ∈N_0^n z \|γ\|=ℓ, x,y∈K, pochodne cząstkowe jako przedłużenia do K; k=0 osobno. |
| 903–950 | P | D | K,F,k z definicji, β,α rzeczywiste, f_m,f_l∈C^{k,α}, m,l∈N_+, f∈C^k, ε>0, u:K→G, diam K=sup odległości, ciągłe zanurzenie jako identyczność na funkcjach. |
| 951–968 | P | D | f∈C^1(K,F), x,y∈K,b∈(0,1), h∈R^n jednostkowy; w kontrprzykładzie v∈F\{0}, f:K→F. |
| 969–987 | P | D | G,H rzeczywiste Banacha, J∈L(G,H) odwracalny, f∈C^{k,α}(K,G), typ mapy J_*, dla małych przestrzeni zapowiedź z odsyłaczem do definicji i jej zakres α. |
| 988–1009 | P | D | K,F, α,β z kontekstu, x,y∈K różne, r∈R_{>0}, A∈[0,∞), u:K→F, norma supremum na K. |
| 1010–1026 | P | D | F≠0, k∈N_0, n∈N_+, α∈(0,1], u∈C^{k,α}([−1,1],R), f:K→F, v∈F jednostkowy, e_1∈R^n. |
| 1027–1067 | P | D | φ:R→R klasy C^{k+1}, s,t,z∈R, m∈N_+, x_m,r_m∈R, J_m⊂(0,1), a∈{0,1}^{N_+}, u_a:R→R, j=0,…,k; w zerze definicja i zbieżność lokalnie skończonej sumy. |
| 1068–1100 | P | D | φ^{(k)}:R→R, M globalna półnorma na R (rozszerzyć definicję poza K), m∈N_+, z,w∈R, s,t∈R; ograniczenia na [−1,1], normy pochodnych i przypadki położenia pary. |
| 1101–1116 | P | D | a,b∈{0,1}^{N_+}, m∈N_+, c>0, punkty x_m+r_ms i x_m+r_mt w J_m, kule w normie C^{k,α}. |
| 1117–1129 | P | D | δ>0, ω_α(u,·):(0,∞)→[0,∞], G unormowana, K=[−1,1]^n; pary x,y∈K i konwencja pustego supremum. |
| 1130–1141 | P | D | k∈N_0, α∈(0,1], K,F z poprzedniego ustalenia, h^{k,α} podprzestrzeń C^{k,α}, norma odziedziczona; zakres α=1 doprecyzowany później. |
| 1142–1171 | P | D | k∈N_0, α∈(0,1), domknięcie w C^{k,α}; funkcje gładkie w otoczeniu K rozumieć jako ich ograniczenia do K, f,g w odpowiednich przestrzeniach, δ>0. |
| 1172–1207 | P | D | v∈F jednostkowy, f:K→F, t_+=max(t,0), t,s∈R,a,b≥0, c∈R_{>0}, j=1,…,k, h_i∈R^n, r∈(0,1], e_1∈R^n; przypadek k=0. |
| 1208–1236 | P | D | τ∈(0,1/2), b=1−τ, η:R^n→[0,∞) gładka ze zwartym nośnikiem w kuli jednostkowej, normalizacja przez iterowaną całkę Riemanna, ε∈(0,τ/4), η_ε:R^n→R, f_{τ,ε}:(−1−τ/4,1+τ/4)^n→F, y∈[−ε,ε]^n. |
| 1237–1256 | P | D | Iterowane całki Riemanna: jawnie kostka i kolejność współrzędnych, funkcja podcałkowa do właściwej przestrzeni Banacha, zmiany zmiennych współrzędnych i orientacja przedziałów. |
| 1256–1287 | P | D | j∈{0,…,k}, D^jf_{τ,ε} na otoczeniu K, G=D^jf:int K→L^j(R^n;F), DG w iterowanej przestrzeni operatorów, ν:[0,∞)→[0,∞) na ustalonej kostce, x,h,w∈R^n, b h kierunek, całka operatorowa. |
| 1287–1300 | P | D | z=x−y∈R^n, ustalona kostka zawarta w (−1/b,1/b)^n i zawierająca wszystkie istotne nośniki, η_ε(x−z)f(bz) do F; pochodne względem x, iterowana całka Riemanna z obszarem. |
| 1301–1339 | P | D | x,z∈K, y∈supp η_ε⊂B̄(0,ε), τ→0 z 0<ε<τ/4, j≤k, δ,γ>0, normy C^k i C^{k,α}; kwantyfikacja wyboru δ przed τ. |
| 1340–1358 | P | D | C^{k+1}(K,F)→C^{k,α}(K,F) ciągłe zanurzenie, domknięcie obrazu i zbioru gęstego w normie docelowej, funkcje stałe K→F. |
| 1359–1376 | P | D | u:K→G z G unormowaną, ω_1 i δ>0, x,y∈K, podział odcinka na N∈N_+ części; f:K→F, v∈F\{0}, k∈N_0, h^{k,1} osobno. |
| 1377–1409 | P | D | k∈N_0, K,F jak poprzednio, domknięcie C^∞ w C^{k,1}; u=D^kf:K→L^k(R^n;F), norma Du i utożsamienie; gładkie przedłużenia ograniczane do K. |
| 1410–1446 | P | D | n∈N_+, F rzeczywista Banacha niezerowa, k∈N_0, φ:R→R, x_m,r_m,m∈N_+, a∈{0,1}^{N_+}, f_a:(−1,1)^n→F, s∈(−1,1), j=0,…,k. |
| 1447–1457 | P | D | Zanurzenie i:X→Y między przestrzeniami unormowanymi, liniowe ciągłe różnowartościowe, zwartość domknięcia w Y; ciąg ograniczony w X. |
| 1458–1477 | P | D | (K,d) niepusta zwarta metryczna, F Banacha nad ustalonym K_bazowym, A⊂C(K,F) z normą supremum; ε,δ>0, jawnie dla wszystkich x,y∈K i f∈A, domknięcia w odpowiednich przestrzeniach. |
| 1478–1498 | P | D | Ewaluacja ev_x:C(K,F)→F, x,y∈K, środki kul z C(K,F), ε,δ>0, f∈A; domknięcie zbioru wartości. |
| 1499–1536 | P | D | (f_m)∈A^{N_+}, l,i,j∈N_+, skończone sieci w K, x_i∈K, podciąg g_j∈A, x,z∈K, ε,δ>0; podciąg zbieżny w C(K,F). |
| 1537–1554 | P | D | h_m∈cl A, f_m∈A, m,m_j∈N_+, granica w cl A; przypadek A=∅, punktowa ograniczoność dla każdego x∈K w skończonym wymiarze. |
| 1555–1574 | P | D | n∈N_+, k∈N_0, L^0=F, A⊂C^k, j=0,…,k; rodziny D^jf:K→L^j; przy dodatkowej hipotezie A⊂C^{k,α} ograniczona w tej normie i 0<β<α≤1. |
| 1575–1595 | P | D | D^j:C^k(K,F)→C(K,L^j(R^n;F)), j=0,…,k, podciągi indeksowane, granice w C^k, klamra domknięcia w normie C^k. |
| 1596–1617 | P | D | M≥0, f_m∈A, f∈C^k(K,F), δ>0, u=D^k(f_m−f):K→L^k(R^n;F), α,β i normy, wzdłuż wybranego podciągu; domknięcie w h^{k,β}. |
| 1618–1633 | P | D | n∈N_+, k∈N_0, J∈L(G,H) zwarty, α,β rzeczywiste, obie mapy J_* z podanymi przestrzeniami i normami. |
| 1634–1658 | P | D | f w odpowiedniej przestrzeni źródłowej, D^j(J∘f):K→L^j(R^n;H), j≤k, δ>0, wspólne ograniczenia rodziny pochodnych. |
| 1659–1679 | P | D | x∈K, j∈{1,…,k}, i_l∈{1,…,n}, e_i∈R^n, tablice w G^{n^j} i H^{n^j}, liniowa rekonstrukcja do L^j(R^n;H); j=0 osobno. |
| 1680–1696 | P | D | n∈N_+, k∈N_0, F skończenie wymiarowa rzeczywista unormowana (zupełna), α,β rzeczywiste, naturalne zanurzenia jako identyczności na funkcjach. |
| 1697–1725 | P | D | f_m w jednej z dwu przestrzeni źródłowych, m∈N_+, j=0,…,k, D^jf_m:K→L^j(R^n;F), L^0=F; wybrany podciąg i granica. |
| 1726–1748 | P | D | M≥0, f_m∈C^{k,α}, f∈C^k, g∈C^{k,α}(K,F), δ>0, zastosowanie interpolacji do D^k różnicy o wartościach operatorowych; indeks podciągu. |
| 1749–1776 | P | D | F nieskończenie wymiarowa Banacha, (v_m) ograniczony w F, f_m:K→F; dla braku straty regularności F≠0, identyczność na C^{k,α}, a∈{0,1}^{N_+} z jedną jedynką. |
| 1777–1785 | P | D | n∈N_+, U otwarty niepusty, F Banacha nad R lub C, C_c(U,F) podprzestrzeń C(U,F), supp_U f=cl_U{x∈U:f(x)≠0_F}. |
| 1786–1810 | P | D | C_0(U,F) podprzestrzeń C(U,F), ε>0, zbiory poziomicowe L_ε⊂U, norma supremum po U; przedział otwarty (a,b)⊂R i granice do końców. |
| 1811–1840 | P | D | Domknięcie C_c w C_b^0(U,F), f,g∈C_0, skalar λ w ciele F, f_m∈C_0, m∈N_+, f∈C_b^0, ε>0, zbiory progowe w U. |
| 1841–1865 | P | D | f∈C_0(U,F), L⊂U, r>0, domknięte r-otoczenie w R^n, θ:U→[0,1], dist(x,L) i x∈U; θf∈C_c(U,F), ε>0. |
| 1866–1908 | P | D | K_m⊂U,m∈N_+, podprzestrzeń {f∈C_c:supp_U f⊂K_m}, ograniczenie do C(K_m,F); S⊂F, l,N∈N_+, z_i∈K_m, w_i,p_i:K_m→[0,∞), a_i∈S, f:K_m→F, i=1,…,N; ε>0. |
| 1908–1923 | P | D | Przeliczalna unia podprzestrzeni i zbiorów gęstych, ψ∈C_c(U,R) o normie 1, izometria F→C_0(U,F), v∈F. |
| 1924–1946 | P | D | C_c^∞(U,F) funkcje gładkie U→F ze zwartym nośnikiem (różniczkowanie rzeczywiste również dla F zespolonej), f∈C_c, przedłużenie f̃:R^n→F, R>0, x,y∈R^n. |
| 1946–1977 | P | D | ε>0, η_ε:R^n→[0,∞), g_ε:R^n→F, y∈[−ε,ε]^n; nośnik w sumie Minkowskiego supp f̃+B̄(0,ε), definicja sumy, małe ε z uwzględnieniem pustego nośnika; ograniczenie do U, iterowana całka Riemanna po kostce. |
| 1978–1994 | P | D | n∈N_+, F Banacha, przedłużenie C_0(U,F)→C_0(R^n,F) z określonym obrazem, w przypadku ograniczonego U do C(cl U,F), ∂U w R^n, normy supremum. |
| 1995–2020 | P | D | f∈C_0(U,F), ε>0, L_ε⊂U, g w odpowiedniej podprzestrzeni, ograniczenie do U; ev_x:C_0(R^n,F)→F lub C(cl U,F)→F; x w dopełnieniu lub na brzegu. |
| 2021–2029 | P | D | n∈N_+, v∈F\{0}, funkcja stała U→F, próg ε∈(0,\|\|v\|\|], g:R→F, g(x)=e^(−x²)v, nośnik i zbiory progowe. |
| 2030–2058 | P | D | n∈N_+, F niezerowa ośrodkowa rzeczywista Banacha, k∈N_0, α∈(0,1), U=int K; tabela z odpowiednimi normami i metryką Frécheta, dla D_b^k k≥1. |
| 2059–2098 | P | D | p∈int K, N_i,N_* na D_p(K,F); I=[−1,1], D(I),D_b^1(I) funkcje I→R z jednostronnymi pochodnymi na końcach, normy supremum i \|\|·\|\|_{1,b}, izometrie do uzupełnień. |
| 2099–2112 | P | D | a,b∈R,a<b, f:[a,b]→R; BV, AC z RTPC-03, Var_{[a,b]}f, izometria AC→R×L^1([a,b],λ_1) z normą sumy, klasa pochodnej p.w. |
| 2113–2123 | D | D | Przy przypomnieniu norm i zupełności ℓ^p jawnie ograniczyć zakres do 1≤p<∞ (oraz p=∞ osobno); samo p<∞ obejmuje także p<1, gdzie podany niżej wzór nie jest normą. J=[a,b] z a,b∈R, a<b, λ_1 miara Lebesgue'a. |
| 2124–2137 | P | D | Tabela: ℓ^p(N_+,K_bazowe), c_0(N_+,K_bazowe), ℓ^∞, K_bazowe∈{R,C}, p∈[1,∞) lub ∞, i∈N_+, x ciąg skalarny; L^p(J,λ_1;K_bazowe) klasy p.w., f reprezentant. |
| 2138–2166 | P | D | p∈[1,∞), f mierzalny reprezentant J→K_bazowe, M>0, f_M:J→K_bazowe, χ_A:J→{0,1}, λ_1, δ>0; całka Lebesgue'a po {x∈J:\|f(x)\|>M}; rodziny przeliczalne. |
| 2166–2193 | P | D | A,B,O⊂J mierzalne, O względnie otwarty, różnica symetryczna A△B, λ_1; m∈N_+, A_i,B_i⊂J, c_i skalary, u,w:J→K_bazowe, normy L^p. |
| 2193–2209 | P | D | t,s∈(a,b), χ_[a,t] jako klasa L^∞(J,λ_1), odległość w normie istotnego supremum; ogólna przestrzeń z miarą i atomy, zakres p≥1. |
| 2210–2220 | P | P | Odesłania do RTPC-03, PDE-09 i DT-01; rozróżnienie pochodnych klasycznych, słabych i funkcji testowych. |

## Liczniki

AM2-19: 95 jednostek, 92 zgłoszeń (91 tylko S3, 1 R3+S3). Łącznie: 543 jednostek, 496 zgłoszeń (488 tylko S3, 8 R3+S3); diagnostyka 19/40, naprawy 0/496, lokalna rewalidacja 0/496. Partia 5/10 nadal otwarta w zakresie AM2-20. Bez zmian TeX, nowych przykładów, nowych statusów audytowych, CI/PDF/WebGL.
