# TG-09–16 — niezależna rewizja A (M, DG-01, E3, R3/S3)

Odczyt wszystkich ośmiu historycznych rozdziałów z zamrożonej kopii sprzed
globalnych poprawek. W TG-12 i TG-14 pominięto wyłącznie osobno audytowane
nowe sekcje o wzorach Cardana i metodzie Ferrariego. Nie wykonywano
powtórnych prób numerycznych. Numery wierszy odnoszą się do tego wejścia
(w TG-12/14 odpowiednio 12-legacy.tex, 14-legacy.tex).

| TG | SHA-256 audytowanej części | Dowody formalne | Przykłady formalne |
|---|---|---:|---:|
| 09 | `55bd159302deebc0b1d81f7c5c1ae9585f05fcd858d3edc66759ba2b48027807` | 4 | 2 |
| 10 | `56e7e0991e63012cf23d82cf329464b44c0a02b7b4535a53dd644367d4bc4c7c` | 4 | 4 |
| 11 | `d2446e3ec235b7e15cbd77fb72050f495f6fe8bbfe995b16ef6e57b77139f3e9` | 5 | 4 |
| 12 | `5fe2bb4516484b6c1d459c1a1d41192222732f92be6755ad18e3593963cb0703` | 4 | 4 |
| 13 | `5a80958b62bbcf61cd29770364578e4db9bd9eed318ef717cd0763b839d258f2` | 4 | 3 |
| 14 | `1a4451e5722b97db90f296d4dde7812f51791f4b01902402c07c55e5dab9d11b` | 6 | 4 |
| 15 | `618450382d68b3d4e3dc6d286beeb811f1b6c07d1624dff8be4edc974f8ade9b` | 8 | 5 |
| 16 | `8457d388fdb3d67308b4f2b146b2042649e60198c7fd72c57c28cd6bd556baba` | 4 | 5 |
| Razem | | 39 | 31 |

Dodatkowo odczytano rachunki i kontrprzykłady w uwagach, w szczególności
rozbudowany kontrprzykład TG-11 i dodatkową przeszkodę dla siedmiokąta.
Wynik matematyczny: brak fałszywego twierdzenia lub błędnego końcowego
wyniku przykładów. Wskazane niżej niedopowiedzenia wymagają poprawek
przed formalnym DG/E3/R3/S3 PASS i rewalidacji delty. Nie edytowano źródeł.

## TG-09

- Istnienie i jednoznaczność wielomianu: rozdzielenie pierwiastków według
  dokładnych rzędów, moniczność, indukcja nad Z poprawne. Lemat redukcji
  modulo liczbę pierwszą poprawny: niezmienny stopień monicznych redukcji,
  różność f,g, podzielność fg, redukcja Frobeniusa, kwadrat czynnika w
  rozdzielczym X^n−1. Iteracja po rozkładzie k na liczby pierwsze
  rzeczywiście obejmuje wszystkie pierwiastki pierwotne.
- Izomorfizm grupy cyklotomicznej: dobrze określony, iniektywny,
  suriektywny i zgodny z mnożeniem klas. W n=1 można jawnie przyjąć grupę
  jednostek pierścienia zerowego jako grupę jednoelementową (już
  zaznaczono trywialność obu grup).
- L.253–288: w przykładzie n=5 niezdefiniowane E w E^H. Przy rozpoczęciu
  obliczeń grupy i podgrupy nazwać E=Q(ζ₅) oraz σ_k automorfizm wysyłający
  ζ₅ na ζ₅^k dla k względnie pierwszego z 5. Rachunek u²+u−1=0,
  stopień 2 i równość ciał poprawne; „wyróżnik równy 5, które” →
  „wyróżnik równy 5, a 5 nie jest kwadratem...”.
- Przykład n=8 poprawny, wyraźnie wskazać 3,5,7 jako klasy i że wybór
  dwóch niezależnych nietrywialnych daje C₂×C₂. Uwaga o redukcji Φ₃
  poprawna; zdanie o warunku p∤n dotyczy X^n−1, nie samego Φ_n.

## TG-10

- Dowód skończoności E_q, dokładnego okresu Frobeniusa, rozkładu wszystkich
  monicznych czynników, identyczności stopni, odwrócenia Möbiusa i
  nierówności gwarantującej istnienie każdego stopnia jest poprawny.
- L.64–72: określić Fr_q na wspólnym domknięciu algebraicznym
  `overline F_p→overline F_p` albo na każdym E_{q^s} dla s≥1.
  Pierwsze jest homomorfizmem z jedynką (przemienność i potęgowanie w
  char p), na skończonym podciele permutacją. Fr_q^0=id potrzebna w
  L.92 przy reszcie s=0. L.76: E_q⊆E_{q^r}, nie koniecznie ścisłe.
- L.109 i L.163: m,n,k,d, zależnie od fragmentu, dodatnie całkowite.
  Wzór na N_q jest rachunkiem w Z/Q (nie dzieleniem przez n w E_q).
- Wszystkie cztery przykłady poprawne. W L.262–265 należy mówić o
  przedstawicielu klasy v, tj. X²+X+1: gdyby v=0, wielomian ten należałby
  do ideału (X⁴+X²+1), a niezerowy wielokrotność generatora musi mieć
  stopień co najmniej 4. Klasa ilorazowa sama nie ma takiego stopnia.
- L.249–251 opcjonalnie rozwinąć X(X+1)(X²+X+1)=X⁴+X=X⁴−X.
  L.307–311 odróżnić wyróżnik disc(f) od nieskwadratowanego iloczynu
  różnic Δ z TG-12 i TG-16 (zgodnie z globalną korektą notacji).
  Wyliczenie trzech kwadratowych w F₃ poprawne.

## TG-11

- Kryterium konstrukcji: model izolowanych przecięć jest prawidłowy.
  L.65–79: symetralna odcinka [A,B] powstaje przez dwa okręgi o
  środku A,B i promieniu |A−B| (dwa przecięcia, ponieważ
  0<|A−B|<2|A−B|), wtedy od razu zdefiniowana. W konstrukcji
  prostopadłej do prostej przez P poza prostą zbędnie zapowiedziano
  „najpierw konstruujemy jego rzut”, skoro następująca procedura
  wyznacza samą prostopadłą przez P; rzut to jej przecięcie z prostą.
  Uzasadnić podwajanie promieni bez zakładania dodawania: na znanej
  prostej przez końce niezerowego odcinka AB okrąg o środku B i
  promieniu |AB| daje drugi punkt C≠A, |AC|=2|AB|. Powtarzać;
  z własności archimedesowej któryś promień przekracza odległość P
  od prostej. Gdy P na prostej, okrąg o dowolnym znanym dodatnim
  promieniu daje dwa symetryczne punkty.
- L.80–85: przy dodawaniu na osi rzeczywistej okrąg o środku a i
  promieniu |b| wskazuje a±|b|; wybrać a+b według znaku b,
  b=0 osobno. Odejmowanie analogicznie. L.93 „podpisaną
  współrzędną” → „współrzędną ze znakiem”.
- L.115–125: środek okręgu o średnicy [0,1+a] to przecięcie
  symetralnej z osią, promień odległość do 0. Wybrane przecięcie
  (1,y) daje dodatnie y=√a; odłożyć długość od poziomej projekcji
  (1,0) do (1,y) na dodatniej półosi rzeczywistej, aby otrzymać
  konstruowalny punkt √a, a nie tylko współrzędną pionową.
- Kryterium wieży: równania prostych i okręgów, stopień t≤2,
  odejmowanie równań obu okręgów poprawne. L.151 wyjaśnić R jako
  kwadrat odległości, dlatego w K. L.186 „skonstruowaliśmy wszystkie”
  → „każda liczba z K_{j−1} jest konstruowalna osobno” (nie jest to
  skończona konstrukcja wszystkich elementów naraz). L.189–198:
  u∈K_j\K_{j−1}, dwa elementy 1,u tworzą bazę, więc minimalny ma
  stopień 2; użyć różnych liter dla współczynników b wielomianu i
  b kombinacji. Ponieważ minimalny nierozkładalny i char≠2, wyróżnik
  >0, choć dowód z d≥0 poprawny. Wniosek o stopniu bez luk.
- Domknięcie normalne wieży kwadratowej L.218–264: wybrać wspólne
  domknięcie algebraiczne K i rozpatrywać w nim ciała. Z kwadratowości
  i dopełnienia do kwadratu pochodzi d∈K_{r−1}×; dla stopnia 1
  kończymy ten etap na E. F/E jest skończone normalne i rozdzielcze
  (σ(d)≠0, char≠2), rozdzielczość F/K z rozdzielczości w wieży.
  Nazywając dokładną restrykcję Gal(F/K)→Gal(E/K), wskazać przedłużanie
  zanurzeń oraz normalność F/K, nie samo „wynika z normalności obu”.
  Normalne domknięcie M=K_r^{norm}⊆F, ponieważ F/K normalne i zawiera
  K_r; M/K Galois, a Gal(M/K) jest *ilorazem Gal(F/K)* przez
  Gal(F/M), więc sformułowanie „ilorazem podgrupy odpowiedniej grupy”
  można zastąpić konkretnym ilorazem.
- Rozbudowany kontrprzykład X⁴−X−1 poprawny. Redukcja mod 2:
  w pierścieniu ilorazowym X³=1, X⁴=X, reszta 1; liniowe i
  kwadratowe dzielniki wykluczone. Rezolwenta Y³+4Y−1 i jej
  nierozkładalność poprawne. L.309–318 obliczenia są skrótowe, ale
  późniejszy dowód ogólnego wzoru TG-14 właścicielem; podać jawnie
  odsyłacz do tego twierdzenia (bez powielenia całego dowodu).
  Grupę S₄ określono na podstawie przechodniości obu działań,
  indeksu 2 i transpozycji; dopowiedzieć że każdy automorfizm
  ciała rozkładu rezolwenty przedłuża się do L/K albo że orbitą
  dowolnego u_i pod G są wszystkie pierwiastki jego wielomianu
  minimalnego. L.341–350 dokończyć: f(x₀)≤f(0)<0, ciągłość i
  granice +∞, monotoniczność po obu stronach dają dokładnie po
  jednym zerze. L.346–347 „parę sprzężoną zespolenie” →
  „parę liczb sprzężonych zespolenie”; wybrać realizację L⊆C
  dla sprzężenia. Redukcja modulo 7 i wszystkie podane wartości
  wielomianu sześciennego poprawne; wyróżnik −283 sprawdzić wprost
  przez wzór TG-14/TG-12. Wniosek z S₄ niebędącej 2-grupą poprawny.
- Podwojenie sześcianu poprawne; wartości kryterium Eisensteina
  można wskazać w jednym zdaniu. L.392–393 trysekcja:
  najpierw podać, że kąt 60° jest konstruowalny (przecięcie dwóch
  okręgów jednostkowych o środkach 0,1). Jego podzielenie przez
  trzy dawałoby przecięcie promienia kąta 20° z okręgiem jednostkowym;
  rzut na oś rzeczywistą i podwojenie daje c=2cos20°. Wartości
  X³−3X−1 dla ±1 są −3 i 1, czyli brak wymiernych pierwiastków.
  Wniosek o przeszkodzie stopnia stosuje się wtedy do c. Identyczność
  trygonometryczna z cos3θ=4cos³θ−3cosθ, można wyprowadzić przez
  rozwinięcie (cosθ+i sinθ)³; kąt 90° dzielimy na trzy kąty po 30°
  przez dwusieczną kąta 60° i kolejne konstrukcje.
- Wielokąt foremny: już przyjęta jest normalizacja z okręgiem
  jednostkowym i wierzchołkiem 1 (L.395–401). L.409–411 zamiast
  nieuzasadnionego obracania wystarczy od razu „z przyjętej
  normalizacji ζ_n jest konstruowalny”. Gdy wyjaśnia się równoważność
  z konstrukcją przy danym boku, środek jako przecięcie symetralnych
  dwóch boków, promień przez odcinek, podobieństwo za pomocą działań
  na współrzędnych; bez wymuszenia zbędnego dowodu. Łańcuch podgrup
  2-grupy abelowej: jawnie użyć rozkładu skończonych grup abelowych,
  następnie podgrupy indeksu 2 są przeciwobrazami podgrup G/H; dla
  G/H trywialnej łańcuch pusty. Wzór na φ(n) uzasadnić: dla p^e
  odjąć p^{e−1} klas podzielnych przez p, dalej chińskie twierdzenie
  o resztach; oznaczenie s=0 i p_i Fermata dopuszczalne.
  L.460–462 i L.508–511: po ustaleniu dwóch kolejnych wierzchołków
  wybierać przecięcie inne niż poprzedni wierzchołek; ponieważ
  odległości od poprzedniego wierzchołka równe cięciwie, daje to
  jednoznacznie następny (n≥3). Pięciokąt jawny: wzory poprawne,
  sin dodatni i rachunek 1−cos²θ dają wskazany pierwiastek.
  W siedmiokącie wzór u³+u²−2u−1, obie wartości ±1, stopień 3
  i przeszkoda poprawne.

## TG-12 (część historyczna)

- Wszystkie cztery twierdzenia i cztery przykłady poprawne; wzór na
  wyróżnik sześciennego oraz oba przypadki grupy zostały sprawdzone
  algebraicznie, również char 2/3 w zakresie podanych hipotez.
- L.116–121: zamiast dowolnej transpozycji z nieprecyzyjnym zdaniem
  „znak zmienia się dokładnie raz” wziąć transpozycje *sąsiednich*
  indeksów (dla dowolnej transpozycji nie wszystkie pozostałe
  skierowane czynniki tylko przestawiają się bez zmiany znaku);
  wtedy rzeczywiście tylko wspólny czynnik zmienia znak, pozostałe
  tworzą pary przechodzące jedna w drugą. Sąsiednie transpozycje
  generują S_n. L.126–127 σ jako permutacja wynikająca z ustalonej
  inkluzji G→S_n; znak ±1 interpretowany w K.
- L.168–170 zadeklarować ustalone domknięcie algebraiczne K.
  W.89–93 dowód nierozkładalności kwadratowego bez pierwiastka
  w K (w ciele rozkładalny kwadratowy ma pierwiastek).
- L.282–288 i L.315–322: określić biegun w ciele funkcji wymiernych
  czysto algebraicznie: dla A/B≠0, nieskracalnego, rząd bieguna w
  nieskończoności = max(deg A−deg B,0); gdy deg A>deg B, z
  (A³+AB²)/B³ wynika rząd 3(deg A−deg B), bo najwyższe stopnie
  licznika są różne. Przy deg A≤deg B brak bieguna i stopień
  różnicy ≤0. Dla α transcendentalnego, funkcji z=P(α)/Q(α)
  w punkcie α=0 liczymy krotności czynnika α w Q minus P.
  Różne dodatnie rzędy biegunów nie znoszą się (wspólny mianownik).
  Jeśli z ma biegun prosty, zapisać z=P(α)/(α Q₀(α)),
  P(0)Q₀(0)≠0. W F₂ obie wartości są 1,
  zatem P−Q₀ jest podzielny przez α i
  z=α^{-1}+(P−Q₀)/(αQ₀) z drugim składnikiem regularnym.
  To uzasadnia użyty argument bez niejawnego odwołania do
  funkcji meromorficznych. Pozostałe kroki kontrprzykładu char 2
  (transcendencja α, rozkład h, nierozkładalność drugiego czynnika,
  stopień 6 i wyróżnik t²) są poprawne.

## TG-13

- Konwencja znaku poprawna, również dla niepełnych formalnych stopni.
  W L.38–42 lepiej użyć w pierwszym rachunku R_{1,1}, bo
  nie założono a_1,b_1≠0 i realnych stopni. W L.53–55 ρ działa na
  współczynnikach wielomianów i jest homomorfizmem z jedynką
  (zachowuje znak całkowity). Sprawdzone R_{1,2}=10,
  R_{2,1}=−5 z podanego przykładu.
- Kryterium wspólnego czynnika poprawne. L.74 „nieoba zerowe”
  → „nie jednocześnie zerowe” lub „(u,v)≠(0,0)”.
  L.84–85 przyznać osobno v=0, albo użyć konwencji deg 0=−∞;
  jeśli v≠0 i f|v, deg v≥deg f. W L.89–93 dla wspólnego
  pierwiastka w dowolnym rozszerzeniu algebraicznym wystarczy
  jego wielomian minimalny; można uniknąć przejścia do szczególnej
  kopii domknięcia algebraicznego.
- Wzór przez pierwiastki (również wielokrotne) poprawny z
  blokami, wyznacznikiem T i macierzą trójkątną. L.149–157
  zdefiniować P_k dla 1≤k≤m, nie tylko k<m, bo chwilę później
  P_m=f/a_m; oznaczyć klasę X jako [X], w L.140
  „przedstawicielem M_g([v])”. Uzasadnić baza klas P_k przez
  moniczność i stopnie 0,…,m−1, więc zmiana bazy trójkątna z 1
  na przekątnej. Typy Q:L[X]_{<m}→L[X]_{<n},
  I_n macierz jednostkowa. Wyznacznik mnożenia przez g zamienić
  w g(M_X) konsekwentnie (odwzorowanie i macierz odróżnić).
- Symetria R(g,f) i wyróżnik jako wypadkowa, z formalną
  pochodną nawet zerową, poprawne. Przy regule Leibniza L.199–203:
  rozwinięcie sumy po i, wszystkie wyrazy poza i zawierają
  (α_i−α_i)=0; działa też dla powtarzanych pierwiastków.
- Przykłady eliminacji, pierwiastka wielokrotnego i kontrprzykład
  Z/4Z wszystkie poprawne. W ostatnim zakładać niezerową
  przemienną *unitalną* A-algebrę.

## TG-14 (część historyczna)

- Działanie na podziałach, jądro V₄, wzór rezolwenty i równość
  wyróżników poprawne. Przy działaniu na podziałach jawnie
  ρ(στ)=ρ(σ)ρ(τ) z definicji, 1 działa identycznie,
  dobrze określone względem zamiany kolejności par i elementów.
  Sprawdzenie trzech podwójnych transpozycji w L.67–69:
  każda zachowuje jeden podział przez permutowanie wewnątrz
  par, a dwa inne przez wymianę par. Można dopisać zwięźle.
  Rachunek sumy iloczynów β_iβ_j i iloczynu β_i poprawny,
  z zachowaniem wszystkich znaków. L.170 podać jawnie trzecią
  różnicę (już obliczoną L.204).
- Rezolwenta grupy: separowalność r_f i normalność M/K
  uzasadnione. L.181 restrykcja surjektywna z odpowiedniości
  Galois (M/K normalne) lub przedłużania zanurzeń; wszystkie
  założenia spełnione. Ograniczenie charakterystyki w tym
  konkretnym twierdzeniu jest silniejsze niż konieczne,
  zgodnie z następującą uwagą o char 2; nie trzeba zmieniać zakresu.
- Klasyfikacja grup przechodnich rzędu 4,8,12,24: poprawna.
  L.243–251 konieczne dopowiedzenie dla V₄ regularnie osadzonej
  w S₄: trzy nietrywialne elementy mają rząd 2 i nie mają
  punktów stałych (regularność), zatem są dokładnie trzema
  podwójnymi transpozycjami; G jest standardową V₄, nie tylko
  abstrakcyjną kopią. Gdy zachodzi rząd 8, D₄ ma rząd 8,
  relacje srs=r^{-1} i różność ośmiu r^j,sr^j można
  stwierdzić przez jawne działanie na wierzchołkach. L.261–265
  homomorfizm do C₂ z jądrem G zgadza się ze znakiem na
  transpozycjach, więc na całej grupie.
- L.280–311: zdefiniować Gal(f/K) jako skrót Gal(L_f/K),
  L_f ciało rozkładu. Suma rzędów obrazów wymaga dokładnego
  krótkiego wyjaśnienia: dla C₄ działającej regularnie,
  generator to cykl długości 4, jego kwadrat jest podwójną
  transpozycją, a oba generatory nie są w V₄, więc obraz rzędu
  2. Każda podgrupa Sylowa rzędu 8 w S₄ zawiera normalną V₄
  (jej iloczyn z V₄ jest 2-grupą, zatem nie może mieć
  większego rzędu); obraz D₄ ma rząd 8/4=2. A₄ zawiera V₄,
  obraz 12/4=3; S₄ daje 24/4=6. W przypadku trzech orbit
  jednoelementowych G=V₄ z przechodniości. Opis czynników
  przez orbity przywołać z podstawowej teorii Galois.
- Wszystkie cztery przykłady poprawne. L.323–324 przy
  Φ₅(T+1) hipotezy Eisensteina dają się podać jednym zdaniem.
  L.358–359 „f jest nierozkładalny nad F₂” zmienić na
  „redukcja f modulo 2 jest nierozkładalna nad F₂, stąd
  moniczny f nierozkładalny nad Q”. L.361–374 jawnie rachunek
  w Q (ogólniej char≠2), bo występuje 1/4; rozwinąć
  ∏(d+3ct_i/4)=d³+d²kΣt_i+dk²Σ_{i<j}t_it_j+k³t₁t₂t₃
  z k=3c/4, stąd d³−27c⁴/256; znak wzoru na disc wynosi
  (−1)^6=1, symetria wypadkowej jest **wnioskiem** nie
  twierdzeniem (L.371), a f nierozkładalny w char 0 jest
  rozdzielczy. W D₄: L.389–391 uzupełnić [L:Q(α)]=2
  z minimalnego X²+1 nad rzeczywistym ciałem. L.398–401
  sprawdzić relacje na generatorach α,i: srs(α)=−iα=r^{-1}(α),
  srs(i)=i; sr^k wysyłają i→−i, r^k ustalają i, w każdej
  rodzinie obrazy α są parami różne. W V₄ niezależność √2,√3
  i dwukrotny stopień poprawne; cztery pary znaków odpowiadają
  czterem pierwiastkom i automorfizmom, bo działają na √2,√3
  jak wskazane zanurzenia i L/Q normalne. Można wykorzystać
  rząd 4 i jawny rozkład rezolwenty, już udowodnione wnioski.

## TG-15

- Pełny dowód podnoszenia Frobeniusa poprzez pierścień
  generowany przez pierwiastki jest poprawny. Skończoność B
  nad Z, argument Cayleya–Hamiltona bez wolności B, całkowitość
  i B∩Q=Z, konstrukcja CRT, działanie na ideałach nad p i
  lifting automorfizmu ciała reszt nie mają błędów.
  L.149–154 dla każdego k≥0 b^kz=C^kz z przemienności skalaru b
  z macierzą C; P(C)=0 nad Z (współczynniki oznaczone),
  ponieważ 1 jest kombinacją Z-liniową z_i, P(b)·1=0.
  L.225 kontrakcja p∩Z=pZ, bo jest właściwym ideałem Z
  zawierającym maksymalny pZ. L.204–213 dla różnych maksymalnych
  ideałów ich suma jest B (w przeciwnym razie obie byłyby
  tym samym maksymalnym); e_i podnoszą niezależne reszty w
  B/p_i. „przedstawiciele klas” zgodnie z ustaleniem.
  L.237 wybór elementu b z resztą c≠0 jest możliwy
  jednocześnie względem wszystkich ideałów na mocy kroku 2.
  Element σ(b) ma resztę niezerową, dlatego σ^{-1}(p)=p;
  prawidłowy argument stabilizatora. Przed użyciem Galois
  i cykliczności ciał skończonych jawnie odsyłać do TG-03/TG-02.
- L.278 niezdefiniowana w dowodzie litera G – zapisać
  G=Gal(L/Q). L.292 „wszystkie pierwiastki w dowolnym
  domknięciu algebraicznym F_p” wymaga wyboru zanurzenia
  κ→overline F_p; właściwie wystarczy, że κ zawiera wszystkie
  n różnych pierwiastków redukcji oraz jest skończonym
  rozszerzeniem F_p. Bijekcja zestawów pierwiastków jest
  zgodna z działaniami, co przenosi typ cykli. L.78 r∈N+.
  L.84–113 automorfizm Fr_q na E wynika z twierdzenia TG-10
  i skończonego wymiaru E nad F_q (zatem E jest skończone).
- Przykłady redukcji poprawne. Dla pierwszego L.360 nazwać
  typ (3), a nie konkretną permutację (123) bez numeracji.
  Mod 5 rozkład, wyróżnik i typ (1,2) prawidłowe; wynika
  rząd S₃. Redukcja mod 23 (X−3)(X−10)² i mod 59 trzy
  pierwiastki 4,13,42 poprawne. L.411–412 „element
  identycznościowy” → „identyczność” albo „element neutralny”.
  L.425–429 wzór disc(fg) wyjaśnić przez podzielenie par
  różnic pierwiastków na pary w f, w g i mieszane; iloczyn
  mieszany to R(f,g)² na mocy TG-13. Dla f=(X²−2)(X−3)
  wyróżnik 392, modulo 5 drugi stopień nierozkładalny. Końcowy
  przykład T³−2 i typy mod 5 oraz 7 również poprawne.
- Alternatywna metoda p-adyczna: granica odwrotna Z_p,
  kompletność, kryterium jednostek, rozkład niezerowych
  elementów przez potęgę p oraz ideały główne poprawne.
  L.445–453 formalnie zapis zgodnego układu reszt i mapy
  Z_p→Z/p^kZ; Cauchy w topologii ideałów oznacza, że dla
  każdego k istnieje N z a_i−a_j∈p^kZ_p dla i,j≥N.
  Czytelny odsyłacz do konstrukcji Z_p w GRTOP-06 można
  dać jako nawiązanie (nie trzeba przenosić dowodu).
  L.465–469 dla z=p^k u, w=p^ℓv, u,v jednostki, produkt
  p^{k+ℓ}uv≠0, bo p^{k+ℓ} ma niezerową resztę modulo
  p^{k+ℓ+1}. W L.486 „skończoną i wolną” doprecyzować
  „skończenie generowaną i wolną” nad Z_p; nie znaczy to
  skończonego zbioru. L.493–496 p^kA odpowiada iloczynowi
  (p^kZ_p)^N w ustalonej bazie; daje zupełność, ideały
  domknięte i Hausdorff. Dowód prostego podnoszenia jest
  pełny, ciąg przyrostów z p^kA daje Cauchy, jedyność przez
  różnicę F(b)−F(c) i jednostkę działa bez hipotezy dziedziny.
  L.542–553 N dodatnia całkowita; jeśli N=1, także działa.
  Odwrotność σ i τ poprawna przez jednoznaczność Hensela.
  L.604 wymienić, że przez α_1,…,α_n oznaczamy otrzymane
  zera f w U (nowa numeracja), L' ich ciało rozkładu.
  Przeniesienie automorfizmu przez Q-izomorfizm zachowuje
  typ cykli. Bez błędu matematycznego.

## TG-16

- Niezależność elementarnych wielomianów symetrycznych,
  wielomian ogólny nad dowolnym ciałem, grupa S_n,
  nierozkładalność, niewykonalność przez pierwiastniki
  w char 0 dla n≥5, ciało niezmienników i stopień n!
  poprawne. L.9 wprowadzić ciało k, L.29 n≥1 (lub n≥2
  zgodnie z rozdziałem) i j=1,…,n już obecne.
  L.46–49 i L.99 „injektywny” → „różnowartościowy”.
  L.80 ciało rozkładu f rozdzielczego ⇒ skończone
  rozszerzenie Galois. L.83–104 jawnie odwzorowanie
  σ↦τ_σ jest homomorfizmem, bo τ_σ∘τ_π(x_i)=x_{σ(π(i))}
  oraz oba automorfizmy ustalają k; generatory x_i
  jednoznacznie je wyznaczają. Sama równość liczności grup
  nie jest uzasadnieniem izomorfizmu, choć konstrukcja
  bijekcji jest poprawna.
  L.133–136 dopisać indukcję H^{(j)}≤G^{(j)} od H≤G
  przez zawieranie komutatorów i generowanie podgrup
  pochodnych. Wskazać kryterium rozwiązywalności
  rozdzielczego wielomianu w char 0 z TG-05.
- Przykład funkcji wymiernych poprawny wraz z e₃≠0.
  L.201–208 Δ≠0, bo wszystkie różnice niezerowe z
  niezależności algebraicznej; znak ze wzoru TG-12,
  ustalenie Δ² daje D∈K przez tw. o ciele niezmienników.
  L.209–212 duży nieudokumentowany przeskok:
  wzór na wyróżnik dowolnego monicznego sześciennego,
  także w char 3. Proponowany pełny krótki dowód:
  najpierw dla formalnych współczynników e₁,e₂,e₃ nad Q
  przesunąć X=Y+e₁/3, co nie zmienia różnic pierwiastków.
  Współczynniki zredukowane to
  p=e₂−e₁²/3, q=−e₃+e₁e₂/3−2e₁³/27.
  Z TG-12 disc=−4p³−27q². Rozwinięcia:
  −4p³=−4e₂³+4e₁²e₂²−(4/3)e₁⁴e₂+(4/27)e₁⁶;
  −27q²=−27e₃²−3e₁²e₂²−(4/27)e₁⁶
  +18e₁e₂e₃−4e₁³e₃+(4/3)e₁⁴e₂.
  Suma daje dokładnie wyrażenie podane w przykładzie.
  Obie strony (pierwotny kwadrat iloczynu różnic i wynik
  z e_i) są wielomianami w trzech formalnych pierwiastkach
  o współczynnikach w Z. Ich równość w Q[X₁,X₂,X₃]
  implikuje identyczność w Z[X₁,X₂,X₃], następnie po
  redukcji w każdym ciele, także char 3. Pozostała część
  przykładu (D niekwadrat, K(Δ)=L^{A₃}) poprawna.
- Pozostałe trzy przykłady poprawne. W specjalizacji
  X⁴−2 odsyłacz do wyliczenia D₄ w TG-14 trafny
  (etykieta historyczna quartic-v4 mimo treści D₄).
  L.258 „jej osiem automorfizmów” powinno odnosić się do
  grupy/ciała; „osiem automorfizmów tego ciała nad Q”.
  L.271 „pierwszy element t” → „element pierwszy t”;
  jawnie F_p[t] dziedzina z ideałami głównymi, t
  nieodwracalny pierwszy, Eisenstein i Gauss dają
  nierozkładalność, a α^p=t i Frobenius jedyny pierwiastek.
  Objaśnienie specjalizacji sign poprawne: dla p
  nieparzystego (−1)^p=−1, dla p=2 w charakterystyce 2
  1=−1, zatem otrzymujemy dokładnie X^p−t.
