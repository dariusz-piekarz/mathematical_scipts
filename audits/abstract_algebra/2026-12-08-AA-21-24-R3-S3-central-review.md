# AA-21–24 — centralny odczyt R3/S3 (08.12.2026)

Przypięty ref d431a34606be6ab9cff0f72e228f7f206212edb6. Źródła pod chapters/pl/abstract_algebra:
- AA-21 21-algebraiczna-niezaleznosc-i-bazy-transcendencji.tex, 6ca214b4608359ce02ebbe42c5fb2e8368852f8c, 1–506.
- AA-22 22-lemat-normalizacyjny-noether.tex, bdc116b28c4518d16167e295ef5fd15c055cdb9d, 1–387.
- AA-23 23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex, 79c95c573b2abd7c75f2fc24011fa1b24451c5d8, 1–611.
- AA-24 24-calokowitosc-i-twierdzenia-o-idealach-pierwszych.tex, 5966b50b98f2de8ae8c857f15af6707a38968f8a, 1–753.

Odczyt sformułowań, przykładów i tekstu poza proof; celowane odczyty wymieniono na końcu. P = brak zidentyfikowanego defektu w danej osi zgłoszenia, nie formalny PASS; D = defekt. R3 odróżniać od S3: istnienie standardowej interpretacji nie oznacza fałszywości twierdzenia.

## AA-21

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA21-01 | 5–22, 27–38 | P | D | We wprowadzeniu ustalić K⊆L jako rozszerzenie ciał i u,v∈L albo skonstruować formalne zmienne w K(U,V); nie mieszać formalnych zmiennych i elementów rozszerzenia. Elementy algebraiczne definiować w określonym rozszerzeniu. W definicji niezależności m∈Z_{>0}, K(B) jako najmniejsze podciało L zawierające K i B. |
| AA21-02 | 145–150, 172–178 | P | D | W lemacie o nierozkładalności wprowadzić F⊆L, z∈L transcendentalny nad F, F(z)⊆L; analogicznie K⊆L, D⊆L w lemacie o zmiennej istotnej. Jawnie stosować zanurzenia F[T]→F(z)[T]. Standardowe twierdzenia są prawdziwe; chodzi o ustalenie kontekstu. |
| AA21-03 | 362–386 | P | D | W przykładzie ustalić ciało K i rozszerzenie zawierające u,v albo formalne K(U,V); w drugim akapicie E było już zdefiniowane jako K(u+v). W zastosowaniu trdeg_E L=0 wprowadzić E'=K(u+v,uv), nie przypisywać tej wartości wcześniejszemu E, dla którego wykazano trdeg_E L=1. |
| AA21-04 | 388–415 | P | D | Ustalić rozszerzenie zawierające wszystkie t_j, j∈Z_{>0}; zaznaczyć, że rodzina jest algebraicznie niezależna w sensie indeksowanym, w szczególności t_j parami różne. L=K({t_j:j≥1}). Konstrukcja K[t_1,t_2,…] zależy od AA12-06; nie naliczać powtórnie braku definicji wielomianów nieskończenie wielu zmiennych. |
| AA21-05 | 418–445, 448–506 | P | D | W każdym przykładzie z u,v lub t ustalić ciało K i rozszerzenie zawierające te elementy (lub model formalnych funkcji wymiernych); m≥2 całkowite. Dla 448–476 przywołać definicję czysto nierozdzielczego rozszerzenia z TG i podać pochodną formalną w K(t^p)[T]. W 497–499 odróżnić izomorfizm K[S,T]→K[U,V] od automorfizmu jednego pierścienia po utożsamieniu nazw zmiennych. |

Odczyt 151–211 potwierdza, że dowody korzystają z dobrze określonych ciał po uzupełnieniu ram. Własność przecięcia jest stosowana do kolejnych podzbiorów E; argument nie wymaga dodatkowego założenia skończoności D.

## AA-22

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA22-01 | 6–27, 141–155 | P | D | Ustalić przemienną K-algebrę z jedynką jako pierścień z homomorfizmem strukturalnym η:K→A zachowującym jedynkę, skończone generowanie jako A=K[a_1,…,a_n], n∈Z_{≥0}; K utożsamić z obrazem dla A≠0. Dla niezależności zapisać mapę podstawienia także na stałych, a K[y_1,…,y_r] jako jej obraz. W 21–27 ustalić podpierścień B ze wspólną jedynką, d∈Z_{>0}, zakres j i działanie modułowe przez mnożenie. |
| AA22-02 | 30–40, 41–93 | D | D | W sformułowaniu lematu dopisać, że przekształcony wielomian jest moniczny **dodatniego stopnia** względem Y_n. Moniczność sama dopuszcza stopień zero, a późniejsze zastosowania potrzebują d>0. Dowód 82–84 (fragment końcowy kroku 3) już wyraźnie ustala dodatniość wagi; nie jest to luka w dowodzie istnienia. Określić n∈Z_{≥2} i typ izomorfizmu K[X_1,…,X_n]→K[Y_1,…,Y_n] zamiast nieokreślonego automorfizmu. |
| AA22-03 | 95–109, 262–277, 279–308, 369–387 | P | D | W nowych przykładach jawnie ustalić K jako ciało (w 95–109 również f∈K[X_1,X_2] i całkowite M>4). Nie przenosić lokalnego K z zakończonego twierdzenia/przykładu. W 264–277 i 369–387 określić podalgebrę generowaną przez klasę i współczynniki z K; stosować definicję transcendentalności elementu algebry jako iniektywności mapy K[T]→A, nie wymagać, by A było ciałem. |
| AA22-04 | 226–260 | P | D | Wniosek: K ciało, A skończenie generowana K-algebra będąca dziedziną całkowitości, η:K→A unitalne. W dowodzie zdefiniować C=(c_ij)∈M_s(B), I_s, v=(v_1,…,v_s)^T∈A^s; wskazać s≥1 i działanie macierzy w A^s. Ustalić Frac(B)⊆Frac(A) przez kanoniczne zanurzenie; K(y_1,…,y_r)=Frac(B), przy r=0 K. |
| AA22-05 | 310–344 | P | D | Ustalić K ciało oraz rozszerzenie L⊇K zawierające t∈L transcendentalny; K[t]⊆K(t)=Frac(K[t]). W zaprzeczeniu skończonej generowalności m∈Z_{≥0}, dla m=0 pusty iloczyn D=1; K[t,D^{-1}] jako podpierścień K(t) generowany przez K[t] i 1/D. |

Pozytywne: główny lemat normalizacyjny 141–155 ma jawne założenie A≠0, przemienność, jedynkę i homomorfizm strukturalny; nie wymaga niepotrzebnie nieskończoności K ani całkowitości A. Dowód indukcyjny 156–223 poprawnie rozpatruje n=0 i zależność generatorów. Nazwa „normalizacja Noether” i domknięcie całkowite to różne konstrukcje: uzgodnić słownik z AA-24 i ALG.

## AA-23

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA23-01 | 17–30, 117–123, 134–141 | P | D | W definicji wysokości p ideał pierwszy A, ht_A(p) gdy kontekst wymaga rozróżnienia pierścieni; kres górny w N_0∪{∞}. W ogólnej nierówności I⊆J⊊A jawnie J ideał A; w definicji N m∈Z_{>0}. Nie zmieniać przyjętej konwencji wyłączającej pierścień zerowy. |
| AA23-02 | 181–238 | P | D | Tekst po zakończeniu dowodu powinien ponownie ustalić A przemienny z jedynką, S⊆A multiplikatywny z 1∈S, 0∉S; p⊊A pierwszy i p∩S=∅. Przy Φ ustalić a∈A,s∈S i S̄ obraz S przez rzut A→A/p. Nie wymagać, aby S było podgrupą jednostek. |
| AA23-03 | 304–310, 311–383 | P | D | W dowodzie ustalić zanurzenia K[U][V]→K(U)[V] i strukturę K-przestrzeni na R/(f,g) przez obrazy skalarów; przypadek ilorazu zerowego jest obsłużony. Przy rozkładzie a∈p\\{0} odnotować, że a nie jest jednostką, gdyż p jest właściwy. Nie tworzyć dodatkowego twierdzenia o pierwszości. |
| AA23-04 | 384–415, 561–581 | P | D | W przykładzie przecinających się prostych ustalić (x),(y),(x,y) jako ideały A, a łańcuch p_0,…,p_r jako ideały pierwsze A, r∈Z_{\ge0}. W przykładzie nieskończonego wymiaru odsyłacz do konstrukcji pierścienia wielomianów w przeliczalnie wielu zmiennych (AA12-06), jawny homomorfizm podstawienia X_1=…=X_r=0 o jądrze p_r. |
| AA23-05 | 582–593, 595–611 | P | D | Przed lokalizacją Z_(p) ustalić p jako liczbę pierwszą; w uwadze końcowej K ciało, n∈Z_{>0}, A skończenie generowana K-algebra będąca dziedziną. W trdeg_K Frac(A) jawne zanurzenie K przez homomorfizm strukturalny. |

Pozytywne: definicja wymiaru jawnie wyłącza pierścień zerowy i uwzględnia łańcuch długości zero; twierdzenia o ilorazach mają właściwe ideały i nie wprowadzają wymiaru pierścienia zerowego. Odpowiedniość lokalizacyjna jest zgodna z AA-12; możliwe powtórzenie właściciela, nie nowy defekt matematyczny.

## AA-24

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA24-01 | 8–31, 33–45, 97–107, 140–148 | P | D | Kontekst wspólnej jedynki jest już ustalony na początku rozdziału; objąć nim jawnie również wieże A⊆B⊆C. Definicja: n∈Z_{>0}, m∈Z_{\ge0}, pusta suma modułów =0; B jako A-moduł przez mnożenie. W przykładzie √2 ustalić Z⊆R (lub Q(√2)), √2∈R; 3+2√2 całkowity nad Z. W A[b] podać podpierścień B generowany przez A i b albo odsyłacz. |
| AA24-02 | 47–56, 57–95 | D | D | W dowodzie metoda wyznacznikowa jest poprawna, ale opis „równość wektorów w M^r” i „każdy współczynnik macierzy z pierścienia B działa na odpowiedniej składowej modułu” sugeruje B-moduł M, którego nie założono. M jest tylko A-podmodułem B z bM⊆M. Wykonać mnożenie przez adj(bI_r−C) w B^r, korzystając z M⊆B; ewentualnie wykazać stabilność M względem A[b], bo wszystkie współczynniki należą do A[b]. Nie dodawać hipotezy B-modułowości. Ustalić r≥1 po wyłączeniu pierścienia zerowego. |
| AA24-03 | 203–208, 254–259, 303–311, 331–336 | P | D | Wprowadzić termin „ideał q leży nad p” jako q∩A=p dla q pierwszego B i p pierwszego A; wskazać kontrakcję jako przeciwobraz przez zanurzenie A→B. W going-up ustalić r∈Z_{\ge0}, indeks i=0,…,r, p_i⊊A oraz q_i⊊B. |
| AA24-04 | 357–365, 366–423 | P | D | W dowodzie włókien κ(p)=Frac(A/p) z homomorfizmem strukturalnym A→κ(p). C=B⊗_Aκ(p) wymaga konstrukcji algebry tensorowej, nie tylko modułu: mnożenie (b⊗x)(b'⊗x')=bb'⊗xx', rozdzielne rozszerzenie na sumy, jedynka 1_B⊗1, działanie κ(p) przez drugi czynnik. Uzasadnić poprawność za pomocą własności uniwersalnej AA-18 lub podać wcześniejszy kanoniczny wynik; w AA-18 nie podano w odczytanych sformułowaniach tej struktury pierścieniowej. W S^{-1}(B/pB) określić pB jako ideał generowany przez obrazy p, S̄ jako obraz A\\p w B/pB, lokalizować względem S̄; z lying-over wynika 0∉S̄. Ustalić wszystkie typy map i reprezentantów. |
| AA24-05 | 575–578, 579–627, 629–650 | P | D | Dla n=0 K[X_1,…,X_n]=K, powiązać z konwencją AA13-04. W dowodzie nazwać obraz K[Y_1,…,Y_{n−1}] w ilorazie przez (f), wskazać kanoniczne zanurzenie, d∈Z_{>0} dzięki uzupełnieniu AA22-02. Wniosek 629–637: jawnie K ciało, r∈Z_{\ge0}, y_i∈A, K[y_1,…,y_r] izomorficzna z K[T_1,…,T_r] jako K-algebra, działanie modułu przez mnożenie. |
| AA24-06 | 670–743, 744–753 | P | D | Przed „domknięciem całkowitym” określić dla rozszerzenia A⊆B zbiór elementów B całkowitych nad A; całkowicie domknięta dziedzina to taka, której domknięcie w Frac(A) jest równe A. W przykładzie wskazać f,g∈K[t], g≠0, ν:K[t]\\{0}→N_0, formuła multiplikatywna dla niezerowych h,k. Odsyłacz do normalizacji Noether nie utożsamia jej z domknięciem całkowitym. W ostatnim przykładzie ustalić A,B jako dziedziny z naturalnymi zanurzeniami ciał ułamków. |

Uwaga redakcyjna: w 557 tytuł „Bez całkowitości nie ma wznoszenia” może sugerować konieczność całkowitości; przykład dowodzi tylko możliwości niepowodzenia lying-over, a nie równoważności. Zalecany tytuł „Bez całkowitości istnienie ideału leżącego nad danym może zawieść”. Nie liczyć ponownie jako odrębnego defektu hipotez. W 525–555 odróżniać (2) w Z i jego rozszerzenie w Z[i]; tekst końcowy częściowo już to czyni.

## Pokrycie i bilans

Odczyt poza proof: AA-21/22 wspólny wydruk, AA-23 i AA-24 oddzielne, bez widocznego obcięcia. Celowane proof: AA-21 151–211; AA-22 41–93,156–223,234–260; AA-23 311–383; AA-24 57–95,366–423,579–627,638–650. Nie przeprowadzano pełnego odbioru konstrukcji wewnątrz wszystkich dowodów ani pełnej weryfikacji właścicieli zależności w TG/ALG/KAT/LA. Nie nadawano formalnego PASS innym jednostkom.

21 zgłoszeń: 5+5+5+6; 19 tylko S3, 2 R3+S3 (AA22-02 kompletność konkluzji lematu, AA24-02 poprawny kontekst mnożenia macierzowego). Te dwa zgłoszenia nie oznaczają fałszywych twierdzeń. Razem z wcześniejszymi 112: 133 zgłoszenia (122 tylko S3, 11 R3+S3), niekoniecznie niezależnych przyczyn. Pierwszy odczyt diagnostyczny 24/26 aktywnych rozdziałów. Bez zmian TeX, rejestrów i formalnych statusów. CI/PDF nie uruchamiano. Następnie AA-25–26 i zestawienie wspólnych przyczyn.
