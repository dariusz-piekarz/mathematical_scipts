# AA-13–16 — centralny odczyt R3/S3 (08.12.2026)

Przypięty ref 647748ee84a70ed2a8e3adbb41d8442cb0571d6b. Źródła pod chapters/pl/abstract_algebra:
- AA-13 13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex, b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76, 1–503.
- AA-14 14-pierscienie-artinowskie-lokalne-i-lemat-nakayamy.tex, 68b8a9a6a5e45767d19f72b2d3af2e955952ac21, 1–716.
- AA-15 15-pierscienie-nieprzemienne-i-algebry-grupowe.tex, 466b858b938d36245160d3d6e019f0d8878e2d1d, 1–542.
- AA-16 16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex, c0ccd6903a604d28fa98c2e536dae5643c2561ef, 1–1122.

Centralny odczyt diagnostyczny wszystkich sformułowań, przykładów i tekstu poza proof. Celowane dowody wymieniono na końcu. P = brak zidentyfikowanego defektu w danej osi zgłoszenia, nie formalny PASS; D = defekt. Pozostałe jednostki pozostają formalnie otwarte. Nie powtarzano historycznej kontroli prawdziwości dowodów.

## AA-13

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA13-01 | 138–161, 184–190, 220–231 | P | D | Definicję modułu i homomorfizmu można odziedziczyć z AA-08, jednak pojęcie podmodułu oraz konstrukcja R^r jako lewego modułu z działaniem współrzędnym wymagają jawnego wcześniejszego ustalenia lub odsyłacza do AA-16. W lemacie r∈Z_{\ge0}, R^0=0. |
| AA13-02 | 248–260 | P | D | Ciąg dokładny i moduł wolny rangi jeden użyte przed formalnymi definicjami AA-16; dopowiedzieć, że dokładność oznacza tutaj równość obrazu i jądra oraz surjektywność ostatniego nietrywialnego homomorfizmu. Wolność rangi jeden oznacza izomorfizm z modułem regularnym R. |
| AA13-03 | 271–333 | D | D | W dowodzie Hilberta 328–330 stwierdzono, że w obu przypadkach uzyskuje się wielomian o ściśle mniejszym stopniu, choć może to być zero, którego stopnia AA-11 nie określa. Dopisać „zerowy albo o ściśle mniejszym stopniu”. W 292–302 przeindeksować listę po usunięciu generatorów zerowych, aby wszystkie d_i i D były określone. Nie kwestionować twierdzenia ani odtwarzać dowodu. |
| AA13-04 | 335–341, 390–409 | P | D | Przy n=0 ustalić pierścień wielomianów bez zmiennych jako R; n∈Z_{\ge0}. W przykładzie K[t²], K[t²,t³] wskazać, że są to podpierścienie K[t] generowane przez K i podane elementy (skończone K-kombinacje odpowiednich jednomianów), a,b∈Z_{\ge0}; działanie R na S przez mnożenie w K[t]. |
| AA13-05 | 436–443, 464–503 | P | D | W definicji pierwotności ustalić n∈Z_{>0}. W przykładzie sprecyzować homomorfizm K[x,y]→K[x]/(x²), F↦F(x,0)+(x²); w kryterium pierwotności u,v należą do ilorazu, a warunek należy przenieść na przedstawicieli a,b∈K[x,y]. |

Zależności: AA13 100–136 jawnie zapowiada przyszłe twierdzenie Hilberta. Własność noetherowska przykładu zależy od twierdzenia późniejszego, nie odwrotnie. Do uzgodnienia z właścicielem kolejność oraz odsyłacz; nie klasyfikować jako samodzielny błąd matematyczny. AA13 204–217 korzysta z konstrukcji nieskończenie wielu zmiennych zgłoszonej w AA12-06; nie dublować tego defektu.

## AA-14

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA14-01 | 18–26, 279–313 | P | D | Jawnie ustalić N,n jako dodatnie indeksy całkowite oraz r∈Z_{>0}; m_1,…,m_r parami różne, enumerują wszystkie ideały maksymalne. Dla iloczynów potęg ideałów odwołać się do AA-09 i podać wspólną konwencję I^0=R. |
| AA14-02 | 181–208, 364–401 | P | D | W przykładzie K[t]/(t^n) określić a_0,…,a_{n−1}∈K, klasę t oraz ideał przez nią generowany w ilorazie, odróżniając od ideału (t) w K[t]. Przy CRT oznaczyć R=Z/12Z przed późniejszym użyciem R/m_i²; u,v jako klasy modulo 4 i 3, a wzór odwrotności przez dowolne całkowite reprezentanty. |
| AA14-03 | 404–411, 495–502, 531–539, 610–616 | P | D | Brak wcześniejszej jawnej definicji iloczynu ideału i modułu IM. Wprowadzić dla ideału I pierścienia przemiennego R z jedynką i R-modułu M zbiór wszystkich skończonych sum a_j m_j (a_j∈I,m_j∈M), włącznie z sumą pustą; wykazać podmodułowość. Definicję przywołać także w lemacie Nakayamy dla radykału Jacobsona. Dowód 503–529 używa właściwego znaczenia, ale nie może zastępować ram sformułowania. |
| AA14-04 | 552–581 | P | D | Zdefiniować działanie K=R/m na M/mM wzorem (r+m)(x+mM)=rx+mM, z typami r∈R,x∈M i wskazaniem niezależności od obu przedstawicieli. Ustalić d=0 oraz N=0 przy pustej bazie. Dowód zawiera ideę niezależności od skalara; nie powtarzać poprawnego rozumowania. |
| AA14-05 | 637–666 | P | D | F=K(x)=Frac(R) wymaga określenia K(x)=Frac(K[x]) oraz naturalnej identyfikacji R z podpierścieniem tego ciała. Zdefiniować R-moduł F przez mnożenie i iloraz F/R, ze wzorem na działanie na klasach. Ustalić całkowite n,N≥0. |

AA14 550: kontekst odmiany i punktu jest zapowiedzią geometryczną z odsyłaczem ALG-03. Do sprawdzenia zakres hipotez w celu odsyłacza, nie zaliczać jako nowy błąd R3 bez jego odczytu. AA14 668–702: skończone generowanie m jest jawne z m=(x̄,ȳ); brak nowej hipotezy Nakayamy nie występuje. AA14 244–277 odczytano celowo; argument o minimalnym ideale nie wymaga jeszcze noetherowskości.

## AA-15

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA15-01 | 93–109 | P | D | W nowym przykładzie R=M₂(K) nie ustalono lokalnie K jako ciała (poprzedni przykład zakończony). Dopisać K ciało; E_ij z wcześniejszej jawnej konwencji. |
| AA15-02 | 148–154, 173–181, 190–197, 244–248 | P | D | Podać kanoniczny izomorfizm a+ker f↦f(a) albo jawnie odesłać do identycznego twierdzenia AA-09; w wynikach macierzowych n∈Z_{>0}, i,j,k,l∈{1,…,n}, I_n jednostkowa macierz w M_n(R). |
| AA15-03 | 284–301 | P | D | W pierścieniu przeciwnym jawnie a,b,c∈R; w zmianie strony działania ustalić a∈R^op,m∈M i zdefiniować lewy moduł nad R^op albo odwołać się jawnie do pełnej definicji lewych i prawych modułów AA-16. AA-08 nie podaje pełnych aksjomatów prawego modułu. |
| AA15-04 | 317–342 | P | D | Określić R[G] jako rodziny (r_g)_{g∈G} o skończonym nośniku; [g] to rodzina z 1_R przy g i 0_R poza nim; ustalić s_h∈R, sumę wewnętrzną po parach (g,h)∈G² z gh=k i niezerowymi składnikami, g,h∈G w stwierdzeniu. Dopiero wtedy [g] jest jednoznacznym elementem pierścienia, nie niezdefiniowanym symbolem. |
| AA15-05 | 407–426, 428–459 | P | D | Jawnie ustalić działanie K na K[G] przez mnożenie współczynników i zanurzenie K→K[G], a↦a[1_G]. W przykładzie cyklicznym reprezentant jest zerowy lub stopnia <n (nie przypisywać stopnia zeru). Ustalić j∈{0,…,n−1}. W ostatnim przykładzie odróżnić u w F_p[C_p] od analogicznego elementu w Q[C_p]. |
| AA15-06 | 462–481, 500–542 | P | D | W definicji wolnych wielomianów określić W(X)=zbiór skończonych słów, a_w∈K, równość i dodawanie współczynnikowe, zanurzenie K przez słowo puste i X przez słowa jednoliterowe; konkatenację z pustym słowem. Dzięki temu własność uniwersalna F(a)=f(a), F(x)=u(x) odnosi się do jawnie wskazanych obrazów. Dla X={x,y} wskazać różność x,y i całkowite nieujemne wykładniki. |

Konwencja otwarta: 14–16 wyklucza pierścień zerowy, a 340 zawiera warunek R≠0. Nie jest to sprzeczność merytoryczna, lecz nadmiarowa hipoteza w tym kontekście. Albo konsekwentnie utrzymać konwencję i wyjaśnić rozszerzenie wyniku na pierścień zerowy, albo dopuścić go globalnie. W 230–234 zdanie o ideałach jednostronnych nie oznacza twierdzenia, że dla n=1 istnieją nietrywialne ideały; warto jawnie wskazać n≥2 dla kontrprzykładu. AA15 336–371 odczytano celowo.

## AA-16

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA16-01 | 119–126, 166–173, 174–199 | P | D | W Hom_R(M,N) ustalić f,g∈Hom_R(M,N), m∈M, r∈R. Konstrukcja M/L dla dowolnego podmodułu L znajduje się dopiero wewnątrz dowodu pierwszego izomorfizmu; wyodrębnić wcześniejszą definicję modułu ilorazowego: (m+L)+(m'+L)=(m+m')+L, r(m+L)=rm+L, r∈R,m,m'∈M. Dobrą określoność wykazano w istniejącym dowodzie. |
| AA16-02 | 229–246, 274–283, 344–365 | P | D | S,T,I jako zbiory indeksów, e_s w odpowiednim module, m_i∈M_i w rodzinie, nośnik {i∈I:m_i≠0_{M_i}}, operacje współrzędne, dla I=∅ moduł zerowy. W prezentacji odróżnić standardowe wektory e_s∈R^(S), e_t∈R^(T) i podać typy d,p. |
| AA16-03 | 367–379, 381–395, 445–462 | P | D | W krótkim ciągu ustalić A,B,C jako lewe R-moduły oraz i,p jako homomorfizmy, skrajne 0 jako moduł zerowy. W (iii) użyć F:B→A⊕C z F(i(a))=(a,0), pr_C∘F=p, a∈A; zamiast nieprecyzyjnego „przeprowadzający p na rzut”. W przykładzie 445–462 podać π(n)=n+2Z i typ π. |
| AA16-04 | 513–519, 550–562, 801–877 | P | D | W kryterium prostoty jawnie L maksymalny właściwy ideał lewostronny, R/L jako iloraz lewego modułu regularnego, a nie pierścień ilorazowy. Kontekst 471–482 ustala stronę; doprecyzowanie ilorazu jest konieczne dla czytelnika. Zbiór typów prostych modułów opisać jako iloraz zbioru maksymalnych właściwych ideałów lewostronnych przez podaną relację równoważności, nie klasę wszystkich modułów. W lemacie 557–562 f jawnie R-liniowe. |
| AA16-05 | 776–781, 879–886, 931–952 | P | D | W twierdzeniu o istnieniu szeregu wprowadzić M przed użyciem ell_R(M); w definicji warunków łańcucha ustalić indeksy n∈Z_{>0} i N∈Z_{>0} takie, że M_n=M_N dla n≥N. W argumencie o długości modułu półprostego ustalić rozkład M=⊕_{i∈I} S_i na proste podmoduły. |
| AA16-06 | 1027–1045, 1065–1080 | P | D | W przykładzie K×K podać K ciało, działanie R na P przez mnożenie współrzędne oraz rozkład jako lewego modułu regularnego; w kolejnym przykładzie z macierzami przed użyciem notacji _RR określić ją jako lewy moduł regularny (znaczenie opisano 478–482, symbol dopiero 1087–1089). Podać h:R→R. |

AA16 1107–1120 potwierdza prawidłowy kierunek uzgodnienia AA08-07 i dodatkowej uwagi o tensorze: nad nieprzemiennym R prawy moduł oraz lewy moduł. Nie naliczać tu ponownie defektu. Konwencja pierścienia zerowego przy bazach: AA16 231–245 definiuje bazę jako rodzinę, z jednoznacznością rodziny współczynników. Nad pierścieniem zerowym wszystkie współczynniki są zerowe, więc nie można bez dodatkowych założeń wyciągać wniosku o jednoznacznej kardynalności bazy. Nie stwierdzono tu takiego wniosku; przekazać do sprawdzenia w rozdziałach o randze.

## Pokrycie i bilans

Pełny odczyt sformułowań poza proof w czterech rozdziałach; AA-13 i AA-14 wspólny wydruk bez sygnalizowanego obcięcia, AA-15 oddzielny, AA-16 dwa zakresy 1–575 i 576–1122. Odczyty celowane: AA-13 271–333; AA-14 244–277,503–529,553–581; AA-15 336–371; AA-16 174–199,801–877. Nie nadawano formalnego PASS pozostałym jednostkom; pełne pokrycie konstrukcji w dowodach i kanonicznych zależności pozostaje otwarte.

22 zgłoszenia (5+5+6+6), z czego 1 R3+S3 (AA13-03, lokalna sensowność stopnia wielomianu zerowego w dowodzie), 21 tylko S3. Nie jest to nowy fałszywy wynik matematyczny. Łącznie z wcześniejszymi 70: 92 zgłoszenia (84 tylko S3, 8 R3+S3), niekoniecznie niezależne przyczyny. Pierwszy odczyt diagnostyczny 16/26. Bez zmian TeX, rejestrów i formalnych statusów; nie uruchamiano CI/PDF. Następnie AA-17–20 po sprawdzeniu katalogu.
