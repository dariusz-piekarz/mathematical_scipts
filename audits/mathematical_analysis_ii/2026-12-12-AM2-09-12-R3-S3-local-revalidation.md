# AM2-09–12 — pojedyncza lokalna rewalidacja DK-01 (12.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Podstawa: [diagnostyka](2026-12-11-AM2-09-12-R3-S3-diagnostic.md), [partia naprawcza](2026-12-12-AM2-09-12-R3-S3-repair.md) i wcześniejsze odbiory merytoryczne w AM2-09-12-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md. Odczyt zmienionych sformułowań i odpowiadających im argumentów w aktualnych źródłach według §5.1 AGENTS.md; dodatkowe korekty tylko dotkniętych zakresów, bez ponawiania 2+1, E3 ani DG-01.

| Rozdział | Blob diagnostyczny | Blob po lokalnych doprecyzowaniach | Commit źródła | Liczba zgłoszeń |
|---|---|---|---|---:|
| 09 | 5c09e6586f1e1605ae13db8211df7a9ab4629a08 | c2099871bd8f0ac72d3424f16ecbdee5c241a360 | e995d53e2ccbc6a909b72e1e59d6a6c19bedd87d | 20 |
| 10 | 5fe65acaa24675ccb1dbbb11ccf5dd762b0bbe34 | 4cf7afad74fe86e2e1f73027804d0535611920ad | 58e9b1edb8c6f96eaf2781f101383419f8d0efe9 | 4 |
| 11 | e44d2457e289f3ddaf34a90d937859e61bdc5c70 | f56c1a4531d06da2d374a634544f40f5dc2fb273 | 38be99bb576627e068a969900935b58cc2416de3 | 17 |
| 12 | c846bf7f73a59bfed77b980705875842e55d5fc4 | c746453f1467f912ecf51e552d5b549bb82caa31 | 5763ffa0f580bfbcae48b114582542e5f6beabbd | 60 |

Ocena odnosi się do zakresów zgłoszonych w diagnostyce, nie stanowi formalnego E3/DG-01 ani odbioru technicznego nowych źródeł. W AM2-12 zachowano historyczne dowody na e2c393eca3541c8ffcfe522b6210ec6bcfa23289 i udokumentowane uzgodnienie migracji 1D do AM1-18 (34 zamiast 37 dowodów, 12 zamiast 14 przykładów). Nie przypisujemy historycznego E3 nowemu blobowi bez bramek technicznych.

## AM2-09

| Zakres diagnostyczny | R3 | S3 | Podstawa lokalnej oceny |
|---|---|---|---|
| 1–12 | PASS | PASS | Ciało bazowe, X niepusty poza definicją; założenie o zupełności lokalne. |
| 13–35 | PASS | PASS | S_N:X→E, N≥0; zero E, także pusta dziedzina. |
| 36–65 | PASS | PASS | Indeksy dodatnie i wspólny próg; różnica S_q−S_{p−1}. |
| 66–81 | PASS | PASS | Wyrazy X→E, kontrprzykład skalarny i harmoniczny AM1-09. |
| 82–90 | PASS | PASS | Ciągłość na X topologicznej; zwartościowe kryterium przy metrycznej X. |
| 91–107 | PASS | PASS | Ograniczone wyrazy, skończone M_n, ograniczenia i pusty zwarty K. |
| 108–139 | PASS | PASS | Majoranty nieujemne, B(X,E), sumy i funkcje norm, zupełność. |
| 140–162 | PASS | PASS | Ogony od n_0, niezupełny E z istniejącą sumą. |
| 163–181 | PASS | PASS | Szereg skalarny zespolony; r=0, N=0; oszacowanie ogona. |
| 182–205 | PASS | PASS | Rozróżnione szeregi norm i wektorów oraz rola zupełności. |
| 206–216 | PASS | PASS | Stałe funkcje rzeczywiste; Leibniz AM1-10. |
| 217–275 | PASS | PASS | I_n,c_n,h_n, S_N i S; dokładna norma ogona; kod bez zmian. |
| 276–360 | PASS | PASS | Dziedziny S_N,S, współrzędne krzywych dla N≥1. |
| 361–400 | PASS | PASS | v_k i w_n na [0,1], bloki pokrywają dodatnie indeksy, próg sum częściowych. |
| 401–426 | PASS | PASS | Skalary w K, wektory w E, A_{p−1}=0; pusty ogon. |
| 427–468 | PASS | PASS | Hipotezy Dirichleta, próg, P_0 i przypadek M=0. |
| 469–512 | PASS | PASS | Przedział rzeczywisty i pomocniczy rachunek zespolony; AM1-19, p∈N_+. |
| 513–571 | PASS | PASS | Abel: monotoniczność punktowa, C_p rozszerzone i skończone od progu, B=0. |
| 572–589 | PASS | PASS | a_n,b_n rzeczywiste na [0,1]; Leibniz i monotoniczność. |
| 590–616 | PASS | PASS | Ograniczenia sum na K, spójność na singletonach; RTPC-19. |

## AM2-10

| Zakres diagnostyczny | R3 | S3 | Podstawa lokalnej oceny |
|---|---|---|---|
| 13–52 | PASS | PASS | Przestrzeń metryczna, punkt skupienia, f_n,f oraz granice w E; wspólny próg i zupełność. |
| 53–62 | PASS | PASS | Przebite otoczenie jawnie; istniejąca granica a_n pozwala osłabić zupełność; kontrprzykład rzeczywisty. |
| 63–80 | PASS | PASS | Przedział rzeczywisty, f_n,f, całka Riemanna i AM1-30. |
| 81–98 | PASS | PASS | Trójkątny impuls f_n:[0,1]→R, n≥2; granica zerowa, całka stała. |

## AM2-11

| Zakres diagnostyczny | R3 | S3 | Podstawa lokalnej oceny |
|---|---|---|---|
| 10–28 | PASS | PASS | Ciąg współczynników w E, zmienna w K, limsup dla n≥1; konwencje 0 i ∞. |
| 29–82 | PASS | PASS | B_K,D_K, f i r,ρ; skrajne promienie i środek. |
| 83–101 | PASS | PASS | Supremum skończonych promieni; brzeg koła/przedziału i zbieżność warunkowa. |
| 102–120 | PASS | PASS | f:B_K→E, r,s rzeczywiste, skończone C_s i N≥0. |
| 121–143 | PASS | PASS | Niezerowe współczynniki od n_0, ilorazy i skrajne L. |
| 144–167 | PASS | PASS | Przykłady skalarne o środku 0, AM1-19. |
| 168–247 | PASS | PASS | Rysunki w C, suma częściowa na domkniętym kole, zachowany kod. |
| 248–337 | PASS | PASS | Skalarne szeregi na kole, D_δ także pusty, przypadek rzeczywisty. |
| 338–364 | PASS | PASS | E=ℓ²(N_+,K), a_0=0, e_n i q,p; przedział/koło. |
| 365–401 | PASS | PASS | ζ∈K, S,b_n∈E, t rzeczywiste; radialny odcinek. |
| 402–437 | PASS | PASS | Formalny szereg pochodnych, współczynniki, R' i porównania. |
| 438–504 | PASS | PASS | Dziedzina pochodnych, h,w∈K, iloraz wektorowy przez skalar i indukcja. |
| 505–522 | PASS | PASS | k≥0; wspólne ciało, przestrzeń i środek. |
| 523–553 | PASS | PASS | F i f na kuli, K=R dla całki wektorowej, RTPC-19, AM1-30. |
| 554–618 | PASS | PASS | E,F,G Banacha nad tym samym K; c_n w G, M i promienie; środek niezależnie od R. |
| 619–637 | PASS | PASS | Skalarne przykłady i T:A×A→A w algebrze Banacha. |
| 638–690 | PASS | PASS | Rzeczywiste argumenty, orientacja całki, AM1-21/30, brzeg przez Abela. |

## AM2-12

| Zakres diagnostyczny | R3 | S3 | Podstawa lokalnej oceny |
|---|---|---|---|
| 17–35 | PASS | PASS | C(K,R), E(f,A), niepusty A, P_n z zerem i konwencja przedłużeń. |
| 36–57 | PASS | PASS | K z definicji, f,h∈C(K), domknięcie normowe i ustalony przedział. |
| 58–67 | PASS | PASS | Moduł ciągłości [0,∞)→[0,∞), zbiór par niepusty i ograniczony. |
| 68–94 | PASS | PASS | Moduł dla K,f z definicji; wypukłość, δ>0, N≥1. |
| 95–110 | PASS | PASS | Wagi rzeczywiste i nieujemne, zakresy n,k,t, 0^0=1. |
| 111–141 | PASS | PASS | Operator B_n^{(d)} dla każdego f, wagi i siatka; obraz w ograniczeniach wielomianów. |
| 142–203 | PASS | PASS | Normy na sześcianie, indeksy i skończone wagi; d=1 z pustym iloczynem. |
| 204–227 | PASS | PASS | Φ i Φ^{-1}, rzeczywiste końce przedziałów oraz ograniczenia p_n. |
| 228–252 | PASS | PASS | f na kwadracie, n≥1; maksymalizacja t(1−t) i stopień całkowity. |
| 253–274 | PASS | PASS | Algebra rzeczywista C(K,R), rozdzielanie i wszystkie stałe. |
| 275–321 | PASS | PASS | B domknięcie normowe, ciągi w A, operacje punktowe, p_j:R→R. |
| 322–394 | PASS | PASS | h_{x,y},g_x,h; skończone podpokrycia, B zamiast A dla kratowych operacji. |
| 403–417 | PASS | PASS | Wielomiany w d zmiennych i współrzędne na K. |
| 418–442 | PASS | PASS | Ograniczenia wielomianów jednej współrzędnej na okręgu; norma na K. |
| 443–457 | PASS | PASS | P jako suma przestrzeni na [0,1], A rzeczywista podalgebra. |
| 458–505 | PASS | PASS | C(K,C) i rzeczywista podalgebra, sprzężenie punktowe i części Re/Im. |
| 506–555 | PASS | PASS | Wielomiany zespolone, N oraz pierwiastki jedności; norma na K. |
| 556–565 | PASS | PASS | Rosnący ciąg podprzestrzeni, gęsta suma mnogościowa i f∈X. |
| 566–603 | PASS | PASS | Odległość E, ciąg w M, podciąg i norma; P_n na [a,b]. |
| 616–644 | PASS | PASS | K zwarta niepusta, f rzeczywista, stałe c i ekstrema; norma na K. |
| 645–656 | PASS | PASS | T_n jako wielomiany rzeczywiste, rekurencja i n≥0. |
| 657–685 | PASS | PASS | Stopień i współczynnik wiodący dla n≥1, norma dla n≥0. |
| 686–717 | PASS | PASS | Wszystkie zera, indeksy i kolejność punktów alternacji. |
| 718–752 | PASS | PASS | Wzory na R, wykres na [−1,1], n≥1 dla punktów alternacji. |
| 753–808 | PASS | PASS | R[X], norma na [−1,1], indeksy iloczynów, znak mianownika i L=r. |
| 809–826 | PASS | PASS | P_{n−1} i f na [−1,1], jednoznaczne przedłużenia wielomianów. |
| 827–849 | PASS | PASS | Rzeczywiste a,b,c, dodatnie ℓ; bijekcja wielomianów monicznych i normy. |
| 850–866 | PASS | PASS | f,p_* na [−1,1], E_2 i punkty alternacji. |
| 867–892 | PASS | PASS | a,b,n,e,E,m, uporządkowane węzły i znak. |
| 893–964 | PASS | PASS | S_±, t_j,u_j,c_j, m≤n; w przypadku obu znaków m≥1; q∈P_n. |
| 965–1000 | PASS | PASS | S⊂[a,b], μ,Q,η>0, wspólny próg τ; pusty zbiór dopełnienia. |
| 1001–1082 | PASS | PASS | f,p,v,r na [a,b], D_j, znak i przypadek f∈P_n. |
| 1083–1120 | PASS | PASS | f,p,e na [−1,1], trzy punkty i norma. |
| 1121–1144 | PASS | PASS | p∈P_2⊂P_3 na [−1,1], E_2=E_3. |
| 1145–1162 | PASS | PASS | Dane rzeczywiste, węzły, I_n dla ustalonego układu po istnieniu i jednoznaczności. |
| 1163–1191 | PASS | PASS | Lagrange: p,L_j, zakres węzłów i jednoznaczne przedłużenia. |
| 1192–1203 | PASS | PASS | R3: f na skończonym zbiorze różnych rzeczywistych węzłów z wartościami w R; rekurencja maleje i mianownik niezerowy. S3: całkowite i,j,n. |
| 1204–1243 | PASS | PASS | Wzór jawny, zakres iloczynu, pusty iloczyn i symetria z danymi; przedział zawierający węzły. |
| 1244–1272 | PASS | PASS | Newton: f, p_j na wspólnym przedziale, c_j i pusty iloczyn. |
| 1273–1299 | PASS | PASS | f:R→R, węzły j=0,1,2 oraz operator po dołączeniu 3. |
| 1300–1344 | PASS | PASS | U otwarte, f klasy C^{n+1}, W i g; wszystkie normy na [a,b]; AM1-22. |
| 1345–1368 | PASS | PASS | m≥1, przedział od min do max, m pierwszych węzłów i skracanie niezerowego iloczynu. |
| 1369–1408 | PASS | PASS | a,b,c,ℓ,n, węzły i f:U→R; minimum normy czynnika. |
| 1409–1420 | PASS | PASS | W zależy od węzłów; f i P_n na ustalonym przedziale. |
| 1421–1434 | PASS | PASS | Dwa różne operatory I_1 i ich błędy. |
| 1435–1452 | PASS | PASS | L_j, funkcja Lebesgue'a na [a,b], skończone Λ_n i odróżnienie od miary. |
| 1453–1495 | PASS | PASS | I_n:C→C, obraz P_n, x_* i y_j, konstrukcja g. |
| 1496–1514 | PASS | PASS | Dane rzeczywiste, ustalony układ i znak przy zerze; ostrość. |
| 1515–1524 | PASS | PASS | I_n,Λ_n dla kolejnych układów, granica n→∞. |
| 1525–1636 | PASS | PASS | N=n+1, kąty i indeksy, log naturalny; AM1-22/26. |
| 1637–1673 | PASS | PASS | Kontekst poprzedniego wzoru, M≥1, dodatnie kąty, harmoniczne oszacowanie. |
| 1674–1735 | PASS | PASS | Moduł, dziedzina g, δ_n, miara λ_1, mierzalność i funkcja charakterystyczna. |
| 1736–1779 | PASS | PASS | H≥0, α∈(0,1], wszystkie x,y, węzły i g; granica log/n^α. |
| 1780–1818 | PASS | PASS | W,w_j, zakresy, pusty iloczyn i wspólny niezerowy skalar rzeczywisty. |
| 1819–1870 | PASS | PASS | h,ℓ dodatnie, kąty, wspólne przeskalowanie wag. |
| 1871–1918 | PASS | PASS | p,W,R i C rzeczywiste; zespolone przedłużenia, symetria, x∈[−1,1]. |
| 1919–2015 | PASS | PASS | W_n,s_n, dodatnie argumenty logarytmów, całki na jawnych przedziałach; AM1-30/31. |
| 2016–2060 | PASS | PASS | Węzły Czebyszewa, ρ>1, w∈C\{0}, m≥0, x∈[−1,1]. |
| 2061–2162 | PASS | PASS | F:R→R i ograniczenie; podpis z 11 węzłami i 161 punktami; kod bez zmian. |
| 2163–2186 | PASS | PASS | n z tabeli, układy węzłów wskazane; 4001 punktów i maksimum dyskretne. |


## Kontrola statyczna i zależności

Porównanie z wersjami diagnostycznymi: identyczne listy etykiet, sekwencje begin/end i bloki TikZ/listingów/verbatim 4/4. Łącznie 100 etykiet w czterech plikach, 129 wystąpień ref/eqref, 35 atlasref (nie jest to produkcyjny resolver). Sprawdzono rzeczywistych właścicieli aktualizowanych odsyłaczy AM1-16/18/19/21/22/26/30/31 oraz Leibniza w AM1-10. Zależności globalne, resolver, nowa kompilacja, kontrola PDF, aplikacyjna i WebGL dla 09–12 pozostają otwarte. Nie wykonywano listingów ani rysunków w odczycie matematycznym.

## Odbiór CI/PDF AM2-05–08

Run 48946098348, commit b9ba31bffa9270aa44db16628eed42379d53f0f2, job 150542165671 success, wszystkie kroki success. Artefakt 16605830528, SHA-256 82baf1a8264a42c6486022254d4632ef40c6d6fcbadc1f5033c7a25edb174c81 zgodny z pobranym ZIP. JSON: 40 rozdziałów, 82/82 rysunki, failures=[]. PDF 430 stron. Strony PDF 44–75 (drukowane 37–68, wraz z kartą części II) obejrzano w postaci renderowanych plansz; brak zauważonych obcięć, nałożeń i zaburzeń układu. Log bez trafień overfull, undefined, multiply-defined oraz LaTeX Warning; dodatkowy skan ramek tekstu nie wykazał wyjścia poza krawędzie. Cztery bloby 05–08 identyczne z commitami CI (a1569fa962b101008294c753851b3e89e5e78db9, 3baea9cc8ffda56bc136d1d184a0302a7e7c85b3, 13e140daaaa524211beae9b4283cf534bfff0951, 0b4d1ddf68c094055c4987c853854ff48d0d95a8). PASS dotyczy CI i PDF na wejściach tego przebiegu, nie nowych 09–12 ani pełnej aktualnej gałęzi. Globalna bramka terminologiczna 48946098356 FAIL; poprzedni odczyt logu bez trafień AM2; bramki nie pomijano. Produkcyjny resolver i aplikacja nadal otwarte.

## Stan

Diagnostyka 40/40; naprawy oraz lokalne rewalidacje 236/1377 (w tej partii 101/101, w tym 1 R3+S3). Historycznie udokumentowane CI/PDF 8/40; pełny formalny odbiór 0/40. Następnie uzgodnienie wpisów rejestrów i odrębne żądanie CI dla 09–12, a potem naprawy AM2-13–16. Scalenie DG dopiero przy 38–40.
