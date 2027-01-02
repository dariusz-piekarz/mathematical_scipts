# AA-17–20 — centralny odczyt R3/S3 (08.12.2026)

Ref: 56c11d9fa74e8ebabb1c258eb6615089236b2170. Źródła pod chapters/pl/abstract_algebra:
- AA-17 17-moduly-nad-dziedzinami-idealow-glownych-i-postac-smitha.tex, ea0c015f718cf24c16e274f8177226a16aabf2b4, wiersze 1–586.
- AA-18 18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex, be03b5ffdaef6e8833da46e147799df82b0c322c, 1–813.
- AA-19 19-ciala-ulamkow-i-konstrukcje-liczb.tex, 6c3168fdb5170625112b35f855137f31011dc7ee, 1–507.
- AA-20 20-wielomiany-symetryczne-i-wzory-viete.tex, 907ce71ffc90f0dab6962b8732601880a0a6f313, 1–311.

Odczyt wszystkich sformułowań, przykładów, uwag, tekstu ciągłego poza proof, z celowanym odczytem dowodów. P = brak zidentyfikowanego defektu w danej osi zgłoszenia, nie formalny PASS; D = defekt. Nie ponawiano pełnej kontroli dowodów; pozostałe jednostki formalnie otwarte. Jedno zgłoszenie może obejmować kilka wystąpień tej samej przyczyny.

## AA-17

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA17-01 | 55–60, 82–89 | P | D | Ustalić n,m∈Z_{\ge0}, R^0 jako moduł zerowy. W prezentacji odróżnić homomorfizm A:R^m→R^n od reprezentującej go macierzy n×m, przy standardowych bazach i wektorach kolumnowych; oznaczyć ostatni homomorfizm do M. |
| AA17-02 | 99–106, 550–575 | P | D | W dwóch nowych przykładach nad K nie zadeklarowano lokalnie, że K jest ciałem. W pierwszym odróżnić ε jako zmienną od jej klasy w R. W drugim ustalić I jako S-moduł przez mnożenie oraz przywołać definicję torsji modułu (w tym rozdziale wprowadzono ją tylko wewnątrz dowodu twierdzenia 376). |
| AA17-03 | 109–127, 156–173, 249–266, 298–309 | P | D | Ustalić m,n,k jako całkowite nieujemne, GL_j(R) jako grupę odwracalnych macierzy j×j, z GL_0(R) grupą trywialną (macierz pusta jest jedynką); 0≤s≤min(m,n) i pozycje niezerowej przekątnej 1,…,s. W definicji operacji na wierszach/kolumnach ustalić typy mnożników i różność wybranych indeksów. Dla minorów wskazać wybór k różnych wierszy i k różnych kolumn; obecne konwencje D_0 i D_k dla k>min(m,n) zachować. |
| AA17-04 | 359–373 | P | D | Przed opisem relacji ustalić R=Z, M=Z²/im(A), u,v jako klasy standardowych generatorów i kolumny A jako generatory relacji. Obecnie symbol M pojawia się dopiero w M/3M. Wskazać działanie Z/3Z na tym ilorazie. |
| AA17-05 | 390–510 | P | D | Zdefiniować coker(A)=R^n/im(A) przed użyciem. W dowodzie jednoznaczności nazwać T=T(M), p element nierozkładalny ustalony z klasy stowarzyszenia, k,e∈Z_{>0}, e_{i,p}=0 gdy p nie dzieli d_i. W izomorfizmie R/(p)→L[p^k]/L[p^{k−1}] element cp^{e−k} należy najpierw wziąć jako klasę w L=R/(p^e); nie dodawać formalnie elementu R do podmodułu L. Działanie R/(p) na ilorazie określić przez klasy skalarów. Istniejący dowód uzasadnia niezależność reprezentanta. |
| AA17-06 | 577–586 | P | D | Przy konstrukcji K[t]-modułu V podać pełną regułę f(t)·v=f(T)v=Σ a_j T^j(v), dla f=Σ a_j t^j, a_j∈K,v∈V, T^0=id_V. Sama reguła dla t nie definiuje jeszcze jawnie działania wszystkich skalarów. |

Uwaga zależnościowa: 586 etykieta LA-22 w celu, tekst LA-21. Sprawdzić resolver aktualnego katalogu (nie kontrolowano w tej partii); nie liczyć jako defekt R3/S3 przed ustaleniem kanonicznego celu. Powtórne definicje PID i stowarzyszenia w 17–25 zestawić z AA-10 przy globalnym audycie właścicieli, nie jako błąd prawdziwości.

## AA-18

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA18-01 | 49–62, 107–124 | P | D | Wprowadzić m⊗n:=τ(m,n) (m∈M,n∈N) w sformułowaniu własności uniwersalnej lub bezpośrednio po nim, nie tylko wewnątrz dowodu 63–105. W diagramie po dowodzie przypomnieć A dowolna grupa abelowa i b zbilansowane. Warunek jednoznaczności pary zapisać jako jedyny izomorfizm grup h:T→T' z h∘τ=τ'. |
| AA18-02 | 127–137, 198–207 | P | D | Przed użyciem określić R-dwuliniowość dla przemiennego R: addytywność i R-liniowość w każdej zmiennej. W R⊗_R N ustalić R jako prawy moduł regularny, w M⊗_R R jako lewy; podać drugą regułę m⊗r↦mr, m∈M,r∈R. |
| AA18-03 | 226–237, 270–281, 355–361 | P | D | W ogólnym wzorze dla sum prostej ustalić rodzinę (M_i)_{i∈I}, I zbiór, zapisać (⊕_i M_i)⊗P≅⊕_i(M_i⊗P), regułę (m_i)⊗p↦(m_i⊗p)_i. Dla dwóch ilorazów podać mapę (r+I)⊗(s+J)↦rs+(I+J), r,s∈R. Nie dopisywać dodatkowych hipotez. |
| AA18-04 | 410–424, 486–498 | P | D | Ustalić A,B,C jako R-moduły, f,g jako R-liniowe homomorfizmy o podanych typach. Przed prawostronną dokładnością wprowadzić dla dowolnych homomorfizmów f:M→M', g:N→N' mapę f⊗g:M⊗N→M'⊗N' o regule m⊗n↦f(m)⊗g(n), z jednozdaniowym uzasadnieniem przez własność uniwersalną. W definicji płaskości podpisać strzałki f⊗id_N i g⊗id_N; nie dowolne strzałki. Dowód 425–462 uzasadnia szczególną mapę f⊗id_N. |
| AA18-05 | 541–546, 547–652 | P | D | W twierdzeniu ustalić K=Frac(R) i strukturę R-modułu przez kanoniczne zanurzenie ι(r)=r/1, r·x=ι(r)x. W dowodzie lokalizacji określić S^{-1}f:S^{-1}M→S^{-1}N dla R-liniowego f:M→N, a przy naturalnym izomorfizmie sprecyzować Θ_M jako R-liniowe odwzorowanie. Przy wprowadzaniu relacji podać m,m'∈M,s,s'∈S i pełne klasy. Konstrukcja i niezależność reprezentanta są już wykazane. |
| AA18-06 | 681–692, 732–754, 759–766 | P | D | W sprzężeniu zapisać typ odwzorowania F↦G_F, gdzie G_F:M→Hom_R(N,P), G_F(m)(n)=F(m⊗n); wskazać strukturę R-modułu na Hom przez AA-16. W przykładzie cyklicznym m,n dodatnie całkowite, f homomorfizm Z-modułów, y∈Z/nZ, klasa [1]_m. Przy bazie tensorowej ustalić m,n∈Z_{\ge0} i dopuścić pustą bazę. |

Pozytywne ustalenie: AA18 22–27, 30–47 oraz 49–62 jawnie rozróżniają prawy i lewy moduł nad nieprzemiennym R, a tensor jest tylko grupą abelową bez dodatkowych struktur. Nie stwierdzono brakującego założenia przemienności w głównych twierdzeniach tej partii. AA18 320–331 określa IN; jest to właściwy opis, ale pojawia się za późno wobec AA14-03 (należy ustalić właściciela wcześniejszego wprowadzenia, nie dublować defektu). Naturalność izomorfizmów jest terminem z teorii kategorii: tam, gdzie jest istotna dla tezy, podać regułę i odpowiednie zmienne albo kanoniczny odsyłacz. Nie powtarzać dotychczasowych dowodów naturalności.

## AA-19

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA19-01 | 15–32, 47–62 | P | D | W definicji podciała ustalić F⊆K dla ciała K, z tymi samymi 0_K,1_K. Przy homomorfizmie a∈K w zdaniu o odwrotności. W uwadze o kwaternionach określić H jako czterowymiarową przestrzeń rzeczywistą z bazą 1,i,j,k i mnożeniem R-dwuliniowym o wskazanych relacjach lub podać kanoniczny odsyłacz do pełnej konstrukcji H; reguły dla generatorów nie zastępują struktury bazowej. |
| AA19-02 | 65–72, 92–106, 178–186, 244–260 | P | D | Ustalić (a,b),(c,d)∈R×S i jawnie nazwać K=Frac(R) jako zbiór klas po relacji równoważności; przy wzorze uniwersalnym a∈R,b∈S. W przykładzie K[t]⊆K(t) wskazać identyfikację przez p↦p/1. Ujednolicić z AA-11 (właściciel konstrukcji do uzgodnienia). |
| AA19-03 | 299–305, 382–404, 434–447 | P | D | Zdefiniować „najmniejsze podciało” jako podciało zawarte w każdym podciele K; w konstrukcji C jako par a,b,c,d∈R, ι:R→R², a↦(a,0), symbol C dla R² z podanymi działaniami. W twierdzeniu ilorazowym ustalić [a+bX] jako klasę modulo (X²+1), a,b∈R, i że reprezentant tej postaci jest jednoznaczny (w tym zero). |
| AA19-04 | 480–505 | P | D | W równaniu kwadratowym z∈C oraz −1 jako obraz −1∈R pod zanurzeniem. W ostatniej zapowiedzi ustalić K ciało także w przykładzie K[X]/(X²) oraz regułę zanurzenia K w ilorazie przez klasy stałych; wskazać [X] jako pierwiastek w rozszerzeniu zbudowanym dla nierozkładalnego f. |

Konwencja odsyłaczy i duplikatów: definicja charakterystyki (275–282) oraz konstrukcja ciała ułamków mają wcześniejsze wystąpienia w AA-09 i AA-11. Nie jest to samodzielny błąd R3/S3; uzgodnić właścicieli przy globalnym odbiorze. W 238–241 łańcuch zanurzeń rozpoczyna N_0, więc pierwsze zanurzenie dotyczy półpierścieni, nie ciał ani pierścieni; warto dopowiedzieć typ w AA19-02.

## AA-20

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA20-01 | 13–37, 53–65 | P | D | Wskazać S_n jako grupę ze składaniem bijekcji i homomorfizm podstawienia X_i↦X_{σ(i)}; zbiór niezmienników jest podpierścieniem (suma i iloczyn niezmienników pozostają niezmiennikami, jedynka jest niezmiennicza). Wprowadzić k∈{0,…,n}, n∈Z_{>0} również w twierdzeniu. Nie wymaga nowego twierdzenia o działaniu. |
| AA20-02 | 67–154, 156–166, 181–200 | D | D | Dowód surjektywności operuje d=deg f (stopień całkowity), bez wydzielenia f=0 przed rozpoczęciem eliminacji; dopisać f∈A[X_1,…,X_n]^{S_n}, dla f=0 wziąć P=0, dalej f≠0. Zdefiniować stopień całkowity jako max sum wykładników niezerowych wyrazów. Porządek leksykograficzny jest określony wewnątrz dowodu; przykłady powinny jawnie odesłać do ustalonego porządku X_1>…>X_n i reguły M_a (lokalna notacja dowodu). |
| AA20-03 | 213–221, 238–251, 253–268 | P | D | W twierdzeniu n∈Z_{>0}, L rozszerzenie K, w którym f rozkłada się na n czynników liniowych (odsyłacz TG występuje we wstępie), e_k odczytane w L. W każdym przykładzie ustalić α_1,α_2,α_3∈L jako pierwiastki z krotnościami, L ciało rozkładu nad odpowiednim K; w sumie sześcianów j=1,2,3. Bez tego α_j nie są lokalnie zdefiniowane. |
| AA20-04 | 270–291, 293–311 | P | D | Dla kontrprzykładu ustalić ambient Z[X_1,X_2]; dla uwagi o charakterystyce 2 ustalić ciało K o char K=2 i K[X_1,X_2]. W uwadze Galois ustalić n=deg f, α pierwiastek w L i wielomian symetryczny P∈K[X_1,…,X_n]; rozróżnić przypadek rozdzielczy i końcowy wniosek bez rozdzielczości z krotnościami. Odsyłacze TG-01/02 zachować, nie odtwarzać teorii Galois. |

## Pokrycie i bilans

Wydruki AA-17, AA-18 oddzielne oraz AA-19/20 wspólne, bez widocznego obcięcia. Odczyty celowane: AA-17 390–510; AA-18 63–105, 425–462 (pobrano 411–462), 547–652; AA-20 67–154. Pełny odbiór konstrukcji wewnątrz proof i kanonicznych właścicieli zależności pozostaje otwarty. Nie nadawano formalnego PASS poszczególnym jednostkom.

20 nowych zgłoszeń: 6+6+4+4; 19 tylko S3, 1 R3+S3 (AA20-02: lokalna sensowność stopnia wielomianu zerowego). Nie stwierdzono nowego fałszywego twierdzenia. Razem z wcześniejszymi 92: 112 zgłoszeń (103 tylko S3, 9 R3+S3), niekoniecznie niezależnych przyczyn. Pierwszy odczyt diagnostyczny 20/26 aktywnych rozdziałów. Bez zmian TeX, rejestrów i formalnych statusów; CI/PDF nie uruchamiano. Następnie AA-21–24 po sprawdzeniu katalogu.
