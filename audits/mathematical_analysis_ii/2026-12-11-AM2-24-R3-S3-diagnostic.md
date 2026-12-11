# AM2-24 — diagnostyka R3/S3 (11.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Druga i ostatnia część partii 6/10. Pełny odczyt 1–1269 (wiersz 1270 pusty) na f533d1f4ce13f430fb6fcf36697b1945426b4fe7; blob a915ce5658d1379824fac37be54c4e9ec577652c, zgodność przed zapisem na 467aba27080b4bcdd26c75002564aaaa8bc0cb3b. Jednostki zakresowe obejmują sformułowania, dowody, tekst ciągły i podpis; P=PASS dla osi, D=defekt, jedno zgłoszenie na wiersz z D. Nie jest to formalne DK-01 PASS ani ponowne DG-01/E3. Historyczny raport AM2-21-24-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md dokumentuje 17/17 dowodów i 8/8 przykładów odebranych merytorycznie; oba rejestry zgodne z tym blobem przy kontroli partii 21–24, E0, DG-01 in_progress bez zmian. Wykorzystano aktualną regułę DK-01 w AGENTS oraz standardy odczytane w ramach kampanii, bez deklarowania ponownego pełnego odczytu wszystkich dokumentów normatywnych i zależności.

Nie rozpoznano defektu R3. Szczególnie sprawdzono przesuwanie środka i oszacowania sumowalności, kontrakcję na domkniętej kuli szeregów o zerowym wyrazie stałym, dobór t przed s, majorantę l2^{-(l-1)}, osobną jednoznaczność rozwiązania punktowego oraz przypadek n=1 w twierdzeniu o zbiorze zer. Zgłoszenia S3 obejmują jawne typy i kwantyfikatory oraz doprecyzowanie miary zewnętrznej przed stwierdzeniem mierzalności. Nie wykonywano rysunku.

| Wiersze | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| 1–16 | P | P | Zakres i rozróżnienie gładkości oraz analityczności; odsyłacze do AM2-11,18. |
| 17–31 | P | D | c_j∈R, j∈N_0, h∈R, r∈(0,∞); jawnie zbieżność szeregu w R dla każdego \|h\|<r; C^ω(I) zbiór funkcji I→R. |
| 32–53 | P | D | f:I→R, I⊂R otwarty,a∈I, istnieje r>0 z (a−r,a+r)⊂I i wzór dla wszystkich h∈(−r,r); j∈N_0, f^(0)=f, pochodne na odpowiednim otoczeniu. |
| 54–75 | P | D | a∈R, f określona na otwartym otoczeniu a do R, r>0 i h∈R, N,j∈N_0, reszta skalarna; wybrać r w otoczeniu gładkości. |
| 76–87 | P | D | a∈R,r>0,f:(a−r,a+r)→R klasy C∞, C,A∈(0,∞), j∈N_0, x∈(a−r,a+r). |
| 87–102 | P | D | b∈(a−r,a+r), δ>0, h∈R, \|h\|<δ, N,j∈N_0; dla h=0 reszta zerowa, pozostałe h z odcinkiem zawartym w przedziale. |
| 103–134 | P | D | f:R→R, x,t∈R, j,m,N∈N_0 z 2N>m, P_j∈R[T], P_j' pochodna wielomianu; w indukcji iloraz dla x≠0, f^(j)(0)=0. |
| 135–187 | P | P | Podpis zgodny z przykładem: wykres f i jego zerowego szeregu Taylora. Dane i renderowanie rysunku nie są odbiorem technicznym. |
| 188–205 | P | D | n∈N_+, α∈N_0^n, h∈R^n, i=1,…,n w sumach i iloczynach; h_i^0=1 także przy h_i=0; ∂^α na funkcjach o odpowiedniej regularności według AM2-17; Q_r^{(n)}⊂R^n, r>0. |
| 206–224 | P | D | (c_α)∈R^{N_0^n}, sumy po N_0^n jako rodzina sumowalna, f:U→R, a∈U; dla wektorów m∈N_+, f_i:U→R, i=1,…,m. |
| 225–246 | P | D | n∈N_+, r,R>0 z r<R, h∈R^n, c_α∈R; w n=1 c_j∈R,j∈N_0, punkt h=r; rozróżnić sześcian otwarty Q_r i jego domknięcie. |
| 247–265 | P | D | r>0, n∈N_+, c_α∈R, α,β∈N_0^n, f:Q_r→R jako suma, 0<s<r, domknięty Q_s; ∂^βf:Q_r→R, α≥β współrzędnościowo. |
| 265–286 | P | D | β∈N_0^n, m=\|β\|∈N_0, h∈R^n z \|\|h\|\|∞≤s, l∈N_+ w kryterium ilorazowym; majoranta dla α≥β, przypadek m=0 osobno. |
| 287–309 | P | D | N∈N_0, S_N:Q_r→R, suma po \|α\|≤N, skończona rodzina; przekroje jednowymiarowe na odcinkach w domkniętym Q_s, zbieżność pochodnych w C(cl Q_s,R), wnętrze i granica. |
| 310–329 | P | D | f:U→R, a∈U, rozwinięcie dla h∈Q_r, α,γ∈N_0^n, współczynniki rzeczywiste, h↦f(a+h):Q_r→R, h=0_R^n. |
| 330–356 | P | D | f:R²→R, x,y,t,a,b∈R, (a,b)≠0; dla prostej nieprzechodzącej przez zero parametryzacja p+tv z p,v∈R²,v≠0, ograniczenie jako funkcja R→R. |
| 357–370 | P | D | Df(0,0)∈L(R²,R) zerowy, ∂_xf,∂_yf:R²→R, x,y∈R, normy euklidesowe, pochodne w początku zerowe. |
| 371–389 | P | D | Q:R²→R, A,B,C∈R, h,v∈R², v≠0, t∈R\{0}, granica t→0; jednorodność stopnia drugiego i wartości w czterech punktach. |
| 390–411 | P | D | n∈N_+, a,b,v,w∈R^n, f:a+Q_r→R (lub na większej dziedzinie), r,s>0, c_α,d_β∈R, α,β∈N_0^n, warunek α≥β; symbol dwumianowy i jego zakres. |
| 411–445 | P | D | w∈Q_s, α,β∈N_0^n, skończona suma po β≤α, sumowalność na zbiorze par, d_β rzeczywiste, r,s>0, normy maksimum i wartości współczynników. |
| 446–468 | P | D | f:U→R z U otwartym otoczeniem a, a∈R^n, n∈N_+, a+Q_s⊂U, C,A,s>0, x=a+v, v∈Q_s, współczynniki d_β rozwinięcia w x. |
| 469–479 | P | D | a∈R^n, r>0, n∈N_+, f:a+Q_r→R klasy C∞, C,A>0, β∈N_0^n. |
| 479–504 | P | D | b∈a+Q_r, s>0, h∈cl Q_s (aby objąć końcowe oszacowanie na domknięciu), I_h={t∈R:b+th∈a+Q_r}, g:I_h→R, t∈[0,1], j∈N_0, α∈N_0^n; przy h=0 wykładnik 0 i rząd zero według konwencji. |
| 504–527 | P | D | N,j∈N_0, h∈cl Q_s, c_α∈R, α∈N_0^n, skończona liczba wielowskaźników dla każdego j; jawny szereg geometryczny, granica w R. |
| 528–541 | P | D | n∈N_+, r>0, A_r^{(n)}⊂R^{N_0^n}, norma A_r^{(n)}→[0,∞), szereg formalny i funkcja sumy Q_r→R odróżnione; ewaluacja na Q_r. |
| 542–556 | P | D | c,d∈A_r^{(n)}, γ,α,β∈N_0^n, (cd)∈A_r^{(n)}, iloczyn jako mapa A_r×A_r→A_r, suma szeregów Q_r→R i norma. |
| 556–591 | P | D | Izometria A_r^{(n)}→ℓ¹(N_0^n,R), odwrotność i enumeracja N_+→N_0^n; h∈Q_r, pary wielowskaźników, jedynka jako współczynniki c_0=1,c_α=0 dla α≠0, algebra rzeczywista unitalna. |
| 592–601 | P | P | f,g:U→R, ξ∈R, otwarta dziedzina odwrotności punktowej jawna, wszystkie pochodne istnieją z wcześniejszego twierdzenia. |
| 601–613 | P | D | a∈U, r>0, a+Q_r⊂U, współczynniki obu szeregów w A_r^{(n)}, ∂^βf dla β∈N_0^n i mniejszy promień. |
| 614–638 | P | D | a∈U z f(a)≠0, u:Q_r→R i odpowiadający mu szereg w A_r^{(n)}, 0<s<r, j∈N_0, u^0=1, ewaluacja ev_h:A_s^{(n)}→R dla h∈Q_s; odróżnić normę szeregu od normy funkcji. |
| 639–646 | P | D | n,m,p∈N_+, g:U→V, f:V→R^p, złożenie U→R^p; analityczność składowych. |
| 646–676 | P | D | Wybrać składową f_l:V→R, l=1,…,p, a∈U,b=g(a)∈V, b+Q_r^{(m)}⊂V, z∈Q_r^{(m)}, α∈N_0^m, i=1,…,m, u_i∈A_s^{(n)}, h∈Q_s^{(n)}, ewaluacja A_s^{(n)}→R; g(a+h)∈b+Q_r^{(m)}. |
| 677–693 | P | D | f:R→R, x∈R, j∈N_0, szereg w zerze, promień R=1 i równość dla \|x\|<1; odsyłacz do przykładu AM2-11 do uzgodnienia z aktualnym źródłem. |
| 694–706 | P | D | n∈N_+, U spójny otwarty, W⊂U niepusty otwarty, f\|_W=g\|_W; w drugim wariancie ∀α∈N_0^n ∂^αf(a)=∂^αg(a), także α=0. |
| 706–727 | P | D | u:U→R, Z⊂U, ∂^αu:U→R, wszystkie zbiory zerowe i domkniętość względem U, x∈Z, otoczenie x zawarte w U. |
| 728–738 | P | D | I⊂R otwarty przedział, a∈I z f(a)=0, m∈N_+, J⊂I otwarte otoczenie a, g:J→R, wzór dla wszystkich x∈J; izolowanie zera w I. |
| 738–755 | P | D | m∈N_+, c_j∈R dla j∈N_0, r>0 z (a−r,a+r)⊂I, g na tym przedziale lub mniejszym, szereg po j≥m; x w otoczeniu a. |
| 756–774 | P | D | Pierwsze zdanie: I otwarty przedział, f:I→R analityczna, punkt skupienia a∈I. Następnie f:R²→R, oś {0}×R, oraz g:(−2,−1)∪(1,2)→R o podanych wartościach. |
| 775–786 | P | P | Rozróżnienie normy współczynników i supremum, cel konstrukcji. |
| 787–803 | P | D | n,m∈N_+, (a,b)∈W⊂R^n×R^m, F(a,b)=0_R^m, D_yF(a,b)∈L(R^m,R^m) reprezentowana przez macierz M_m(R); U⊂R^n,V⊂R^m, jednoznaczność g na U×V wynika z równości zbiorów. |
| 803–815 | P | D | Po przesunięciach oznaczyć nową dziedzinę W i funkcję F; B∈L(R^m,R^m), H:W→R^m, x∈R^n,y∈R^m, zera i operator D_yH(0,0)=0. |
| 816–830 | P | D | R>0, H_i:W→R, c_{i,α,β}∈R, i,j=1,…,m, e_j standardowy wielowskaźnik w N_0^m, (x,y)∈Q_R^{(n)}×Q_R^{(m)}, zera wielowskaźników odpowiednich wymiarów. |
| 831–844 | P | D | s>0, E_s=(A_s^{(n)})^m rzeczywista Banacha, u=(u_i)∈E_s, E_s^0=ker ewaluacji E_s→R^m w 0; jawna norma maksimum i typ ciągów. |
| 844–867 | P | D | 0<s,t≤R/2, T_s:B̄_{E_s}(0,t)→E_s początkowo bez warunku obrazu w kuli; u∈tej kuli, u_j∈A_s^{(n)}, x^α formalny monom, i,j=1,…,m, α,β we właściwych zbiorach; przy u∈E_s^0 obraz w E_s^0. |
| 868–899 | P | D | u,v∈B̄_{E_s}(0,t), β∈N_0^m, t>0, j=1,…,m, \|β\| liczba całkowita; puste iloczyny, L(s,t)∈[0,∞) z sumowalności majoranty poniżej; jawny zakres s,t. |
| 900–927 | P | D | 0<s,t≤R/2, l∈N_+, i=1,…,m, α∈N_0^n, β∈N_0^m z \|β\|≥1, ε>0; L(t,t)→0 w R, skończone zbiory par indeksów, wspólny próg t. |
| 927–941 | P | D | t∈(0,R/2), s∈(0,t], L(s,t)≤L(t,t), T_s(0)∈E_s^0, α≠0_N_0^n, norma maksimum po i=1,…,m; drugi próg s zależny od wybranego t. |
| 942–978 | P | D | Kula B̄_{E_s^0}(0,t), T_s samoodwzorowanie tej kuli, u^(k)∈E_s^0,k,p∈N_0,p>k, u∈kuli, normy E_s, punkt stały i oszacowanie błędu; 0 jako zerowy wektor szeregów. |
| 979–992 | P | D | g:Q_s^{(n)}→Q_t^{(m)}, x∈Q_s, u_i∈A_s^{(n)}, ewaluacja E_s→R^m, norma współczynników a norma maksimum wartości; F(x,g(x))=0_R^m. |
| 993–1011 | P | D | x∈Q_s^{(n)}, y,z∈cl Q_t^{(m)}, H(x,y)∈R^m, norma maksimum; y∈Q_t z równaniem F=0; po cofnięciu przesunięć U=a+Q_s^{(n)}, V=b+Q_t^{(m)}. |
| 1012–1042 | P | D | F:R²→R, F(x,y)=y−y²−x, g:I→R dla otwartego I∋0 odpowiednio małego, x,y∈R, a_j∈R,j∈N_+, i=1,…,j−1; jawna gałąź pierwiastka dla x∈I⊂(−∞,1/4), g(0)=0. |
| 1043–1055 | P | D | n∈N_+, Df(a)∈L(R^n,R^n) izomorfizm, V_0⊂R^n otwarte, bijekcja oznaczona f\|_{U_0}:U_0→V_0, analityczna odwrotność V_0→U_0. |
| 1055–1077 | P | D | b=f(a)∈R^n, F:R^n×U→R^n, y∈R^n,x∈U, D_xF(b,a)∈L(R^n,R^n), V_0,W_0,U_0 otwarte podzbiory odpowiednich przestrzeni, g:V_0→U_0 po ograniczeniu przeciwdziedziny; przeciwobraz f^{-1}(V_0)⊂U. |
| 1078–1107 | P | D | f,g:R→R, x,y∈R, f bijekcja, g=f^{-1}, a_j∈R,j∈N_0; O(y⁷) przy y→0, r>0, sumy po j≥7 i \|y\|≤r. |
| 1108–1121 | P | D | f,g:R→R, x,y∈R, y≠0 przy ilorazie, g(0)=0, granica przy y→0 w rozszerzonej prostej, brak skończonej pochodnej. |
| 1122–1147 | P | D | j∈N_+, f_j:R→R, pierwiastek (0,∞)→(0,∞), s↦s² na (0,∞), t,s>0, x∈R, granica f:R→R, f(x)=\|x\|; supremum błędu po R. |
| 1148–1157 | P | P | Jawnie wskazano użycie podstaw miary i niezależność dowodu od późniejszych rozdziałów o całce oraz miarach Hausdorffa. |
| 1158–1172 | P | D | n∈N_+, λ_n miara Lebesgue'a na R^n, Z(f)⊂U; podrozmaitości zanurzone w U (bez brzegu), wymiar n−1, unia przeliczalna nie musi być podzbiorem Z(f). |
| 1172–1190 | P | D | x∈Z(f), m∈N_+, α∈N_0^n, \|α\|=m, j∈{1,…,n}, e_j∈N_0^n, β∈N_0^n, pochodne skalarne; przypadek β=0 to sama f. |
| 1190–1215 | P | D | β∈N_0^n, M_β⊂U, ∂^βf:U→R, ∇(∂^βf):U→R^n; w n≥2 lokalne wykresy g:V→R, V⊂R^{n−1} otwarty po permutacji osi, M_β w odpowiednim otoczeniu; n=1 funkcja na otwartym przedziale. |
| 1215–1247 | P | D | λ_n i miara zewnętrzna w R^n; przeliczalny atlas M_β z topologią podprzestrzeni, wykres funkcji g:V→R, kostka domknięta K⊂V o boku a>0, L≥0, N∈N_+; prostopadłościany pokrycia i ich objętości, n≥2; najpierw miara zewnętrzna zero, następnie mierzalność z zupełności λ_n (Z(f) również borelowski). Dla n=1 przeliczalne zbiory zerowej miary. |
| 1248–1262 | P | D | n∈N_+, E⊂U mierzalny w sensie λ_n na R^n, λ_n(E)>0, ∀x∈E f(x)=g(x), h=f−g:U→R analityczna, Z(h)⊃E. |
| 1263–1269 | P | D | U spójny otwarty w R^n, f,g:U→R analityczne; dodatnia miara λ_n mierzalnego zbioru zgodności, nawet z pustym wnętrzem względem U; nie przenosić na dziedzinę niespójną. |

## Liczniki

AM2-24: 63 jednostek, 58 zgłoszeń (58 tylko S3, 0 R3+S3). Partia 21–24 łącznie: 142 jednostek, 129 zgłoszeń (129 tylko S3, 0 R3+S3). Kampania łącznie: 735 jednostek, 671 zgłoszeń (663 tylko S3, 8 R3+S3); diagnostyka 24/40, naprawy 0/671, lokalna rewalidacja 0/671. Partia 6/10 zakończona diagnostycznie. Następnie AM2-25–28. Bez zmian TeX, nowych przykładów, nowych statusów audytowych, CI/PDF/WebGL.
