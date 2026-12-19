# AM2-28 — diagnostyka R3/S3 (11.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Druga część partii 7/10, odczyt AM2-28 (1–1234) na blobie a8d06373773fd4206f120f22c55e41e6390376e4; zgodność źródła i planu przed zapisem na e8e69c183950c4d7cd33185e196e44c3af68cdbf. P=PASS dla osi w odczytanej jednostce tekstowej, D=defekt, jedno zgłoszenie na wiersz z D. Zakresy obejmują sformułowania, dowody, tekst ciągły i podpisy; dane TikZ i listingi wyłączono z odczytu semantycznego, nie wykonano renderowania ani kodu. Nie jest to formalne DK-01 PASS ani ponowne DG-01/E3.

Rejestry global_detail_audit.json i example_detail_audit.json wskazują ten sam reviewed_blob: a8d06373773fd4206f120f22c55e41e6390376e4. Raport AM2-25-28-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md dokumentuje 12 dowodów i 4 przykłady odebrane merytorycznie na tym blobie. Formalne DG-01 in_progress i E0 pozostają bez zmian. Nie ponawiać odebranych rachunków ani stabilizacji; po naprawach lokalna rewalidacja zmienionych jednostek. Zastosowano AGENTS.md i dokument DK-01; nie deklaruje się ponownego pełnego audytu wszystkich zależności i dokumentów normatywnych.

R3: dla A=∅ należy jawnie obsłużyć normę supremum w końcowym oszacowaniu (konwencja normy zero lub osobny przypadek); nie zmienia to twierdzeń dla A niepustego. Kryterium Lebesgue’a zachowuje względną ciągłość na Q, warunki ograniczoności i przypadki M=0, C_T=0. Konstrukcja objętości pod wykresem dopuszcza zerową wysokość. R3 poza wskazanym przypadkiem bez rozpoznanego defektu w odczycie.

Odsyłacze: aktualny AM1-30 (18657333469cfc952e6b459c653db0bad836dc40) zawiera ma1:ch:riemann-integral, AM1-36 (d05864848c4d212b856af5bd25075f0fb123787e) zawiera it:thm:jordan-criterion. Źródło używa historycznych identyfikatorów AM1-29 i AM1-35; zgłosić do uzgodnienia z aktualnym resolverem/aliasami i właścicielami podczas napraw. Nie stwierdzono awarii resolvera (nie uruchamiano). ME-04 i ME-08 mają te same bloby jak w historycznym raporcie merytorycznym.

| Wiersze | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| 1–19 | P | D | Ustalić n∈N_+, przestrzeń R^n, typ prostokątów i jawny zakres konstrukcji; aktualny właściciel odsyłacza ma1:ch:riemann-integral to AM1-30, nie historyczny AM1-29. |
| 20–73 | P | D | Q⊂R^n ograniczony prostokąt, C⊂Q, ξ∈C, f:Q→R ograniczona; przy bryłach f≥0, B_f⊂R^3 dla n=2 i B_f⊂R^{n+1} ogólnie; \|C\| jako n-wymiarowa objętość, także przy zerowej wysokości. |
| 74–111 | P | D | Q=[−1,1]×[0,1], f:Q→R, \|f\|:Q→R; odcinek w R³, ε>0, H^k jako k-wymiarowa miara Hausdorffa i zakres k; odróżnić zwykłą objętość od bilansu. |
| 112–141 | P | D | n,N_j∈N_+, a_j,b_j,x_{j,i}∈R, j=1,…,n, i=0,…,N_j; P jako rodzina podziałów osi, α∈∏_j{1,…,N_j}; \|Q\|, \|Q_α\|, δ(P)>0; norma euklidesowa. |
| 142–164 | P | D | Jawnie Q z ustalenia 112–141; m_α,M_α∈R, L,U: pary (ograniczona funkcja, podział Q)→R, kresy po wszystkich podziałach Q; I_Q na klasie całkowalnych; λ_n jako miara Lebesgue’a w R^n, przed użyciem. |
| 165–200 | P | D | P,T,R podziały Q; ε>0, I∈R; kwantyfikacja dla wszystkich podziałów oraz monotoniczność przy rozdrobnieniu, zakres α. Bez zmiany argumentu wspólnego rozdrobnienia. |
| 201–231 | P | D | f:[0,1]^2→R, P_N dla N∈N_+, i,j=1,…,N; m_α,M_α nieujemne, objętości w R³, granica N→∞; interpretacja podpisu rysunku. |
| 232–334 | P | D | Podpis: f:[0,1]^2→R, podział P_2, bryły w R³; odróżnić wysokości i znaczniki. Dane TikZ i listing 283–331 pominięte w odczycie semantycznym; nie uruchamiano. |
| 335–350 | P | D | f:Q→R ograniczona w ustalonym kontekście, rodzina ξ=(ξ_α)_α∈∏_α Q_α, S(f,P,ξ)∈R; I∈R, ε,η>0 i kolejność kwantyfikacji. |
| 351–388 | P | D | M≥0, ε>0, T,P podziały, t wewnętrzny węzeł T, j=1,…,n, r_j∈N_0, C_T≥0; suma po złych komórkach, pusty iloczyn dla n=1. |
| 389–435 | P | D | R wspólne rozdrobnienie, dowolne znaczniki ξ, warunek δ(P)>0 i jego ograniczenie; ξ^±_α∈Q_α, I∈R, istnienie ciągu podziałów o średnicy→0. Zachować rozdzielenie M=0,C_T=0. |
| 436–443 | P | D | Jawnie Q=[0,1]^2, f i P_2 jak w przykładzie Darboux; znaczniki środkowe i ich indeksowanie. |
| 444–531 | P | D | Podpis: funkcja na [0,1]^2, znaczniki w komórkach P_2, punkty nad nimi na wykresie w R³. Dane TikZ i listing 480–528 pominięte; nie uruchamiano. |
| 532–554 | P | D | Q niedegenerowany jak w sekcji 2, ε,ρ>0, x,y∈Q, norma euklidesowa, P podział; maksimum/minimum na Q_α, zakres α. |
| 556–565 | P | D | Algebra rzeczywista z operacjami punktowymi, f,g:Q→R całkowalne; \|\|f\|\|_∞=sup_{x∈Q}\|f(x)\|, funkcjonał I_Q do R oraz monotoniczność w porządku punktowym. |
| 566–587 | P | D | Rozszerzyć jawnie definicję osc_C h z komórek na dowolny niepusty C⊂Q przed późniejszym użyciem w otoczeniach względnych; h,f,g ograniczone na Q, x,y∈C, α,β∈R przed nierównościami. |
| 588–611 | P | D | f,g całkowalne na Q, K>0, ε>0, P wspólne rozdrobnienie; c∈R jako funkcja stała, rodzina wspólnych znaczników i kwantyfikacja f≤g na Q. |
| 613–643 | P | D | Przywrócić Q i f z wprowadzenia, N∈N_+, indeksy i=1,…,N, połowy Q oraz ich wspólny zerowy brzeg; f^±:Q→[0,∞) dla dowolnej całkowalnej f na Q. |
| 645–664 | P | D | N∈N_+, P_N jako podział siatkowy, i,j=1,…,N, granice N→∞; zachować rachunek bez Fubiniego. |
| 665–698 | P | D | α w skończonym zbiorze indeksów P, f\|_{Q_α}:Q_α→R, K∈N_+, R podział Q, podziały indukowane na komórkach; ε>0; wartości całek skalarne. |
| 700–706 | P | D | Podprostokąty domknięte Q'⊂Q, boki nieujemne, co najmniej jeden bok zerowy w przypadku zdegenerowanym; jawny typ ograniczonej funkcji Q'→R i umowa I_{Q'}=0. |
| 707–730 | P | D | B(Q,R)={h:Q→R ograniczona}, norma supremum, R(Q)⊂B(Q,R), I_Q:R(Q)→R liniowy; h_m,h∈B(Q,R), m,k,m_0∈N_+, h(x) skalarne, ε>0. |
| 731–759 | P | D | f_m,f∈B(Q,R), m∈N_+, f_m∈R(Q), C komórka P, x,y∈C; norma operatorowa I_Q, funkcja 1_Q; zbieżność m→∞. |
| 760–777 | P | D | λ_n na σ-ciele Lebesgue’a w R^n, λ_n^* jako miara zewnętrzna; domknięte/półotwarte prostokąty ograniczone; jawna kwantyfikacja szerokości pokryć ścian. ME-04 i ME-08 zachowane. |
| 778–806 | P | D | ω_f:Q→[0,∞), B(x,r) otwarta kula w R^n, r>0, x,y∈Q; D_t⊂Q dla t>0, D(f)⊂Q, m∈N_+; borelowskość względna i w R^n. |
| 807–828 | P | D | D(f) zbiór względnych nieciągłości f, H_P=∪_α∂Q_α⊂Q, C komórka, t>0; λ_n(D_t) i sumowanie skończone po komórkach. |
| 829–864 | P | D | M>0, ε>0, t>0, otwarty O⊂R^n, V_x względnie otwarty w Q, x∈Q\D_t, ℓ>0, A_m⊂Q niepuste, m,j∈N_+, x_m∈A_m; norma/średnica euklidesowa; puste D_t dopuszczalne. |
| 866–902 | P | D | Mierzalność f względem ograniczenia λ_n do Q, V⊂R otwarty, D(f)⊂Q; funkcje proste ℓ_P,u_P:Q→R na jawnie rozłącznych komórkach półotwartych; całki po Q. |
| 904–914 | P | D | χ_{Q_wym^n∩Q}:Q→{0,1}, gęstość względna na niedegenerowanych komórkach, rozróżnić zmianę funkcji na mierzalnym zbiorze zerowym dla całki Lebesgue’a i brak gwarancji dla Riemanna. |
| 915–935 | P | D | E⊂Q, domknięcie w R^n, λ_n(closure E)=0, D(g),D(f) względnie w Q, równość f=g na Q\E, ograniczoność g; kompletność miary dla podzbiorów E. |
| 937–957 | P | D | n∈N_+, zbiory elementarne jako skończone unie produktów ograniczonych przedziałów (w tym puste i singletony); \|E\|=λ_n(E); aktualny właściciel etykiety it:thm:jordan-criterion to AM1-36, nie AM1-35. |
| 958–976 | P | D | A⊂R^n ograniczony (także ∅), E,H elementarne w R^n; c_*,c^*: rodzina ograniczonych podzbiorów→[0,∞), c na zbiorach mierzalnych w sensie Jordana, jawnie c(∅)=0. |
| 977–1023 | P | D | Q ustalony niedegenerowany, χ_A:Q→{0,1}; P podział Q, ∂A w R^n, względny brzeg ∂_Q A, E,H elementarne; ε>0; przy wniosku mierzalności wykorzystać zupełność λ_n i zgodność całek. |
| 1025–1048 | P | D | Algebra zbiorów w Q z jednostką Q i dopełnieniem względnym; A=Q_wym^n∩Q przed pierwszym użyciem c^*(A); odróżnić c^* (zawartość zewnętrzna, brak podaddytywności przeliczalnej) od c na zbiorach Jordana. |
| 1049–1078 | P | D | A⊂[0,1]^2, λ_2, N∈N_+ (N≥2 w zliczaniu), P_N podział kwadratu, i,j,i',j'∈{1,…,N}; χ_A na Q=[0,1]^2; granice N→∞. Zachować wcześniejszy rachunek. |
| 1080–1105 | P | D | A⊂R^n ograniczony i mierzalny w sensie Jordana, Q,Q' domknięte niedegenerowane; f:A→R ograniczona, jawna reguła przedłużenia f̃:Q→R i I_A; komórki zewnętrzne oraz zerowe ściany; przypadek A=∅ dopuszczalny. |
| 1106–1130 | P | D | D_A(f)⊂A względem topologii podprzestrzeni, D(f̃)⊂Q, Q z closure A⊂int Q; jawnie różnica symetryczna zawarta w ∂A, mierzalność podzbiorów brzegu z zupełności; A=∅ przypadek trywialny. |
| 1131–1140 | D | D | Dla dopuszczonego A=∅ zapis \|\|f\|\|_∞ jako supremum wartości bezwzględnych wymaga konwencji \|\|f\|\|_∞=0 (lub osobnego przypadku pustego); jawnie f:A→R całkowalna, 1_A funkcja stała na A; nierówność i liniowość na klasie całkowalnych. Nie zmieniać niepustego przypadku. |
| 1141–1176 | P | D | Q=[−1,1]^2, A=Q\{0}, f,g:A→R, g(x,y)=f(y,x), 0∈R²; znaczniki i podziały obu osi, f+g=1_A; λ_2 i I_A. Bez ponawiania rachunku symetrii. |
| 1178–1217 | P | D | Q jak w sekcji 2, B_f⊂R^{n+1}, t∈R, P podział, m_α,M_α≥0, α ze zbioru indeksów P, E_P,H_P elementarne w R^{n+1}; c_*,c^*,c w wymiarze n+1, λ_{n+1}; zerowa wysokość dopuszczalna. |
| 1218–1234 | P | D | f:Q→R ograniczona i całkowalna, f^±:Q→[0,∞), B_{f^±}⊂R^{n+1}; bilans objętości a całka z modułu, różnica między całką Riemanna i Lebesgue’a na odpowiednich dziedzinach. |

## Liczniki

AM2-28: 41 jednostek zakresowych, 40 tylko S3, 1 R3+S3, 41 zgłoszeń. Partia 7/10 (AM2-25–28): 145 jednostek, 140 zgłoszeń (138 tylko S3, 2 R3+S3).

Kampania łącznie: 880 jednostek, 811 zgłoszeń (801 tylko S3, 10 R3+S3); diagnostyka 28/40, naprawy 0/811, rewalidacja 0/811. Następnie AM2-29–32, partia 8/10. Bez zmian TeX, nowych przykładów, nowych statusów audytowych, CI/PDF/WebGL.
