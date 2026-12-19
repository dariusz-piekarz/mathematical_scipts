# AM2-05–08 — lokalna rewalidacja DK-01 (12.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Zgodnie z AGENTS.md §5.1 wykonano jeden odczyt zmienionych jednostek i odpowiadających im dowodów, a po dodatkowych korektach tylko odczyt dotkniętych fragmentów. Podstawa: diagnostyka (ae60a9a46b2ea880992900a2563e577c6d363c02), raport napraw 8304394b2339955eb80d6aec0cbac848a391a0db, historyczne uzgodnienie DG-01/E3 (5a7212a4258c410b8716676bec352e2a85b29f22) i domknięcie 05/07/08 (304312fc2a41564907c0d079728237ddb473e49d). Zachowano dowody wcześniejszego odbioru 39 dowodów i 18 przykładów, nie ponawiano E3/DG-01 ani 2+1/1+1.

| Rozdział | Blob diagnostyczny | Blob przed rewalidacją | Blob końcowy | Ostatni commit |
|---|---|---|---|---|
| 05 | b04ed7020e3e6901df04d041e317a76e40529725 | bc51d32fbbe8866facb6b914afc37ae9ced04862 | a1569fa962b101008294c753851b3e89e5e78db9 | 6e20922b16065b58c6bc84df69661f93db6f0150 |
| 06 | a44eae77a50ba23a3df43f18da495609a50e40cd | f4b03f0c84dce54854129387d0663ca88d8d0969 | 3baea9cc8ffda56bc136d1d184a0302a7e7c85b3 | f005e761fead7899ae37308d1bcbe0ed174cd2e8 |
| 07 | 9cf7174cf3f46f2805009b10b2ceb0d3d450fea9 | 1b4bd305f4cab6bee6e11fca2f534e6465b94da9 | 13e140daaaa524211beae9b4283cf534bfff0951 | e72cb56a3e0becd9f284cad1bd16803d7e8593de |
| 08 | 10d7344d55ab6de4117a21af7d79472ac834a379 | 3ec91367cd01e8fdddb509ce313d23feacde38d8 | 0b4d1ddf68c094055c4987c853854ff48d0d95a8 | eda59f98fafd96cf76cd63cfc45056fb2abd3e48 |

Zakresy wierszy odnoszą się do blobów diagnostycznych; PASS wyłącznie lokalny dla poprawianej jednostki, nie formalny DG-01/E3. Każdy odczyt obejmuje aktualne zmienione sformułowanie i jego uzasadnienie. 

## AM2-05

| Zakres | R3 | S3 | Podstawa oceny |
|---|---|---|---|
| 1–17 | PASS | PASS | Konwencja obejmuje wyłącznie niezerowe czynniki; P_0 i indeksy jawne. |
| 18–30 | PASS | PASS | Iloczyn ogona i ilorazy w K; m=1, znak tylko w R. |
| 46–79 | PASS | PASS | Wspólne K, dodatnie B i dolne oszacowanie wykluczają zero; próg M+1. |
| 131–135 | PASS | PASS | Szereg modułów rzeczywisty, czynniki niezerowe w K. |
| 136–152 | PASS | PASS | Próg N_0, p,q, s<1; oszacowanie także dla N=0. |
| 153–157 | PASS | PASS | Przykład: P_N i P określone, s_N=2^{-N}. |
| 182–185 | PASS | PASS | Ciało i indeksy jawne; odróżniono iloczyn modułów od bezwzględnej zbieżności. |
| 186–205 | PASS | PASS | Bijekcja, indeks l zamiast K; najpierw l→∞, potem N→∞. |
| 206–212 | PASS | PASS | Definicja warunkowa w K, a_n=u_n-1. |
| 213–221 | PASS | PASS | Dodatnie czynniki i sumy parzyste; m i P_N określone. |
| 222–234 | PASS | PASS | Jawna bijekcja trzech klas indeksów, Q_N oraz próg M. |
| 235–245 | PASS | PASS | Ciąg rzeczywisty, P_0=1; parzyste i nieparzyste iloczyny. |
| 246–255 | PASS | PASS | Ciąg dodatni, t_k i a_n jawne; sumy obu parzystości. |
| 261–271 | PASS | PASS | Wykładnicza i logarytm z aktualnego AM1-19. |
| 272–299 | PASS | PASS | S_N i P_N w R; granice rozszerzone i podstawa e>1. |
| 300–320 | PASS | PASS | H i L, arctan oraz dodatni mianownik; exp L(w)=w. |
| 321–380 | PASS | PASS | Ogon w H, R_N i S_N w C; k_N określone dla dużych N, stabilizacja przez dyskretność. |
| 381–458 | PASS | PASS | F⊂N_+, maksimum także dla pustego początku; iloczyny blokowe, trzy implikacje. |
| 470–499 | PASS | PASS | L na H, a,b w C; wybór rho przez ciągłość, dodatnie oszacowania. |
| 500–535 | PASS | PASS | Wybór rho przed m; różnice sumowalne w C, domknięcie R w C. |
| 536–547 | PASS | PASS | Ciąg rzeczywisty, p=2, czynniki dodatnie. |
| 548–586 | PASS | PASS | Przestawienia ogona i szereg logarytmów; skończony wymiar C, porównanie. |

## AM2-06

| Zakres | R3 | S3 | Podstawa oceny |
|---|---|---|---|
| 15–35 | PASS | PASS | Rodzina do rozszerzonej półprostej; supremum niepustej rodziny sum. |
| 36–66 | PASS | PASS | A,B⊂I i rozłączne; osobne przypadki skończone i nieskończone. |
| 67–89 | PASS | PASS | Nośnik oraz A_m⊂I; oszacowanie ogona. |
| 90–107 | PASS | PASS | F∈Fin(I), S_F∈E, S_empty=0; skierowanie przez inkluzję, jednoznaczność. |
| 108–120 | PASS | PASS | Sumy w E, współczynniki w K, wspólny próg. |
| 121–155 | PASS | PASS | D_n,F_n∈Fin(I); dowód całej sieci i zupełność E. |
| 156–181 | PASS | PASS | Warunek ogonów tylko w pierwszej tezie, ograniczenie do nośnika w drugiej. |
| 182–205 | PASS | PASS | Bijekcja N_+→J; przypadek skończony i pusty. |
| 206–231 | PASS | PASS | Normy i ogon w R; G∈Fin(I) zawiera próg i F. |
| 232–243 | PASS | PASS | c00, e_n oraz odsyłacz do przykładu. |
| 244–254 | PASS | PASS | Sumowalność rodzin i bezwarunkowa zbieżność szeregów rozróżnione; obie implikacje i skończony wymiar. |
| 255–289 | PASS | PASS | I,J oraz części rozłączne; A=∞ i A<∞; b_j≤A z supremum. |
| 290–346 | PASS | PASS | S,y_j∈E, K∈Fin(J), progi w częściach; suma grupowania. |
| 347–359 | PASS | PASS | J=I=N_+, kontrprzykład z parami ±1. |
| 360–390 | PASS | PASS | Rodziny na I×J; skalarne i wektorowe sumy, puste zbiory. |
| 391–412 | PASS | PASS | Normy jako rodzina nieujemna, obie sumy iterowane. |
| 413–431 | PASS | PASS | R_mn∈E; kwantyfikacja Pringsheima i próg kwadratowy. |
| 432–491 | PASS | PASS | Rzeczywista rodzina; przekątna, obie sumy iterowane i prostokątne. |
| 492–504 | PASS | PASS | Wszystkie indeksy dodatnie, dwa rozbieżne szeregi wierszowe. |
| 505–539 | PASS | PASS | Bloki i k=(m+1)/2; granica prostokątna, niesumowalność. |
| 540–564 | PASS | PASS | r∈N_+, permutacja indeksów, indukcja dla r≥2. |
| 565–648 | PASS | PASS | T:E×F→G, x,y i X,Y, rzuty oraz ogony; przypadki zerowe, bez zupełności G. |

## AM2-07

| Zakres | R3 | S3 | Podstawa oceny |
|---|---|---|---|
| 15–33 | PASS | PASS | Norma i mnożenie jawnie typowane; jednostka jednoznaczna. |
| 34–47 | PASS | PASS | Potęgi rekurencyjne i ciągłość mnożenia, indeksy N_0. |
| 48–92 | PASS | PASS | L(E,E), C(K,K_skalarne), splot z przeciwdziedziną, macierze; zupełność i jednostki. |
| 101–109 | PASS | PASS | Jednostronne odwrotności, grupa i odwracanie. |
| 110–127 | PASS | PASS | R,L:E→E, e_1 i I; LR=I≠RL. |
| 128–164 | PASS | PASS | A algebra Banacha, q∈[0,1), odwracalność przed wzorem, N∈N_0. |
| 165–186 | PASS | PASS | S_N i f na otwartej kuli, B_r, skalar t; oszacowanie jednostajne i kontrprzykład. |
| 187–239 | PASS | PASS | Rozkład n=km+r, ogon i q_m=0; odwracalność obustronna. |
| 240–254 | PASS | PASS | Macierz U z normą euklidesową, I_2, drugi przykład w R. |
| 255–291 | PASS | PASS | Zaburzenie w A, t<1 i kolejność czynników. |
| 292–301 | PASS | PASS | Kula w A, a∈A^×, odwracanie ciągłe w topologii normowej. |
| 302–324 | PASS | PASS | Odwracalność a+h, liniowe ograniczone odwzorowanie h↦−a^{-1}ha^{-1}. |
| 325–357 | PASS | PASS | c_n,d_n, r,B_r,f,g,N, r=0 oraz dwuliniowość. |
| 358–390 | PASS | PASS | e z AM1-19 przed użyciem, exp:A→A, a,b komutują; odwrotność. |
| 391–415 | PASS | PASS | Macierze rzeczywiste, idempotent i e skalarne. |
| 416–458 | PASS | PASS | E≠0, T, I, q, x_N, r i ewaluacja; E=0 osobno. |

## AM2-08

| Zakres | R3 | S3 | Podstawa oceny |
|---|---|---|---|
| 14–41 | PASS | PASS | Kwantyfikatory n,N,epsilon; X pusty i jednoznaczność. |
| 42–74 | PASS | PASS | Y^X, M_n rozszerzone; wybór x_* i rosnących indeksów. |
| 75–116 | PASS | PASS | f_n,f na [0,1], supremum po jawnych przedziałach. |
| 117–201 | PASS | PASS | g_n:[0,1]→[0,1], punkty rysunku i granica zero; kod bez zmian. |
| 202–239 | PASS | PASS | Ciąg funkcji, warunek Cauchy'ego; f(x)∈Y i przejście do granicy. |
| 240–252 | PASS | PASS | Granica punktowa bez zupełności; kontrprzykład na X≠∅. |
| 253–298 | PASS | PASS | D:Y^X×Y^X→[0,1], kryterium Cauchy'ego i X pusty. |
| 299–315 | PASS | PASS | B(X,E), ograniczoność granicy, norma i X pusty. |
| 316–355 | PASS | PASS | f_n∈C(X,Y), f:X→Y, pusta dziedzina przed wyborem x_0; jednostajna ciągłość przy dodatkowym założeniu. |
| 356–369 | PASS | PASS | Ograniczenie D, ciąg Cauchy'ego w C(X,Y). |
| 370–390 | PASS | PASS | Ograniczenia do zwartych K i skończona dziedzina. |
| 391–406 | PASS | PASS | f_n:R→R, M i zwartość K; drugi przykład na [0,1]. |
| 407–437 | PASS | PASS | Metryki, ciąg x_j, kryterium ciągowe, osobny przypadek lokalnie zwartej dziedziny Hausdorffa. |
| 438–458 | PASS | PASS | K,V,f i promienie; suma zwartych i dodatnia różnica promienia od maksimum. |
| 459–527 | PASS | PASS | Obie inkluzje, K_i zwarte bez Hausdorffa, f∈W; GT-18. |
| 528–562 | PASS | PASS | Dini: globalna alternatywa kierunków, indeksy U_n i podpokrycia. |
| 563–584 | PASS | PASS | Nierosnący ciąg odległości dla każdego x,n; ciągłość d i argument pokrycia. |

## Zależności i technika

Sprawdzono rzeczywiste tezy AM1-06,09,15,19, AM2-01–04, ME-12, GT-14/18 i RTPC-18, w zakresie zastosowań lokalnych; odsyłacz do AM2-15 ma cel. GT-18 dopuszcza dowolną przestrzeń topologiczną X; RTPC-18 zawiera wersję operatorową Neumanna i pochodne odwracania; ME-12 jest odsyłaczem tematycznym, nie przesłanką dowodu dla dowolnych zbiorów indeksów. 148/148 unikatowych etykiet w 01–08, 112/112 ref/eqref z 05–08 (111 w bloku, jeden w AM2-15), 18 wystąpień atlasref (14 różnych celów) potwierdzonych na źródłach. Etykiety, sekwencje środowisk i bloki kodu identyczne z diagnostycznymi 4/4. Nie wykonano aktualnego CI/PDF, produkcyjnego resolvera, pełnego odbioru aplikacyjnego ani WebGL. CI/PDF 01–04 zachowane na udokumentowanym commicie, nie przypisywane nowym wejściom. Globalna migawka inventory pozostaje historyczna (snapshot_commit), nie zmieniamy pojedynczych blobów bez spójnego odświeżenia migawki. Rejestry M/E: pending_consolidation_revalidation, zachować historyczne reviewed_blob i statusy.

Stan: 77/77 lokalnie potwierdzonych, kampania 135/1377 napraw i 135/1377 lokalnych rewalidacji. Następnie żądanie CI najmniejszego istniejącego workflow AM2; naprawy 09–12, bez ponawiania odebranych zakresów.
