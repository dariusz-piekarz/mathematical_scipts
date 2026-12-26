# AZ1-02–03 — druga stabilizacja uzupełnień według Błockiego

Odrębny odczyt na f753897847af7ddef35458a98ec769c23960117e, po zapisaniu pierwszej stabilizacji. AZ1-02 5cde1393831bfd91502f6b5ab7d45dbd82367242, AZ1-03 ac367ce65a7fcf30ff1f669c96c7c3f2110546e3, oba bez zmian. ITER6 zaobserwowany 819ff67fd7a7fee689ae1298707231e6dedec860. Odczyt w kolejności odwrotnej, koncentracja na typach i przejściach dowodowych.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| AZ1-03 az1:thm:fundamental-algebra i dowód, rozkład | PASS | PASS | Oszacowanie przez |z|^{n-1}(|a_n||z|-sum); wybór R>1 także przy P(0)=0. Domknięte koło zwarte, minimum wewnątrz, promień R-|p| dodatni. Dzielenie liniowe obniża stopień dokładnie o jeden. |
| AZ1-03 az1:lem:dalembert i dowód | PASS | PASS | Współczynnik b_n pozostaje a_n, m∈[1,n]. Dla m=n ogon pusty i B=0. v^m=-P(p)/b_m niezerowe, wybór t przez trzy górne ograniczenia (trzecie automatyczne gdy B=0). |R(tv)|≤Bt^{m+1}|v|^{m+1}<t^m|P(p)|. |
| AZ1-03 ma2:thm:principal-log — zmienione zdanie | PASS | PASS | Na D reprezentant globalnego Arg nie przyjmuje -π; wzór z arctan wybiera dokładnie ten sam reprezentant. Ograniczenie ciągłe, bez przypisywania globalnej ciągłości. |
| AZ1-03 az1:def:principal-argument i uwaga | PASS | PASS | Przedział półotwarty ma dokładnie jednego reprezentanta każdej klasy modulo 2π; z_n na okręgu r>0 ma argument π-1/n w przedziale dla n≥1, granica -r. |
| AZ1-03 az1:cor:exp-ode i dowód | PASS | PASS | Krzywa t↦tλ w C dopuszczalna także przy λ=0. Produkt e^{-tλ}g(t) różniczkowalny rzeczywiście i stały. W zespolonej wersji U spójny i otwarty, czynnik wykładniczy holomorficzny i niezerowy, F(p)=c. |
| AZ1-03 az1:cor:exp-geometry i dowód | PASS | PASS | e^a>0; t↦e^t przyjmuje wszystkie dodatnie wartości, a t↦e^{it} cały okrąg jednostkowy. Równość obrazów na L_a równoważna różnicy parametrów w 2πZ. |
| AZ1-02 az1:thm:wirtinger-curve-chain i dowód | PASS | PASS | W punkcie t reguła dla przestrzeni rzeczywistych daje Df(gamma(t))gamma'(t); w wersji zespolonej różniczkowalność Frécheta i C-liniowość z wcześniejszej charakterystyki. |
| AZ1-02 az1:thm:local-holomorphic-inverse-c1, dowód i uwaga | PASS | PASS | Dziedziny U_0,V_0 otwarte, odwrotność ma C¹ rzeczywiste. Odwracalność mnożenia przez f'(z) równoważna niezerowości, odwrotne mnożenie jest C-liniowe. Nie zakłada się przedwcześnie ciągłości pochodnej holomorficznej. |
| AZ1-02 az1:cor:wirtinger-conjugation i dowód | PASS | PASS | Rzeczywisty parametr ilorazu różnicowego pozwala przenieść sprzężenie do licznika. Sprzężenie i w definicji zmienia znak. |
| AZ1-02 az1:cor:wirtinger-forms i dowód | PASS | PASS | dx,dy:R²→R, dz,dbar z:R²→C, równość w przestrzeni R-liniowych odwzorowań. Wartości na 1,i dają oba współczynniki. |
| AZ1-02 az1:cor:holomorphic-algebra i dowód | PASS | PASS | f,g na U, g∈O_* dla ilorazu, V,W otwarte dla złożenia. Brak dzielenia w zerze, obraz złożenia w W. Reguła rachunku poprzedza wniosek po reorganizacji. |
| AZ1-02 az1:def:complex-derivative — rozszerzona notacja | PASS | PASS | U,f ustalone na początku sekcji, V jawnie otwarty, O(U,V) interpretowane jako funkcje do V, nie utożsamia się holomorficzności w punkcie z samą pochodną. |

Drugi czysty odczyt 12/12 grup. TeX niezmieniony. Brak ponownego audytu niezmienionych dowodów, formalny DK/E3/DG otwarty. Sceptyczny odczyt osobno. CI 48183607574 success; pobrano artefakt 16227374512, kontrola PDF niezależna od matematyki.
