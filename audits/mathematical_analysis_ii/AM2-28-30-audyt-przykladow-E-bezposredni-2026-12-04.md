# AM2-28–30 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 24 formalne przykłady, konstrukcje nieoznaczone, wzory i źródła 12 rysunków statycznych oraz 7 listingów wizualizacji. Odbiór merytoryczny, nie pełny audyt wszystkich dowodów ani odbiór techniczny PDF.

## AM2-28 — a8d06373773fd4206f120f22c55e41e6390376e4

Cztery formalne przykłady:
- f(x,y)=x na [-1,1]×[0,1]: symetryczne znaczniki znoszą wkłady, suma środkowa dla |f| na połowie prostokąta wynosi (1/N²)sum(i-1/2)=1/2. Całki odpowiednio 0 i 1; rozkład na części dodatnią i ujemną poprawny.
- xy na kwadracie: sumy dolna i górna (N-1)²/(4N²), (N+1)²/(4N²), różnica 1/N, granica 1/4. Rachunek nie wymaga Fubiniego.
- Trójkąt x+y≤1: brzeg zerowy, liczba komórek zawartych N(N-1)/2, liczba wykluczonych (N-1)(N-2)/2. Uwzględniono komórki dotykające brzegu w wierzchołku, obie sumy dążą do 1/2.
- x²/(x²+y²) na kwadracie bez zera: ograniczoność, brak ciągłego przedłużenia, brzeg zerowy. Zamiana współrzędnych permutuje komórki kwadratowej siatki ze znacznikami środkowymi. f+g=1 daje 2I_A(f)=4, czyli I_A(f)=2.

Konstrukcje nieoznaczone: odcinek w R³ mieści się w prostokątach objętości 4ε². Dla f=(1+x+y)/3 sumy Darboux to 2/3±1/(3N), przy N=2 dolne wysokości 1/3,1/2,1/2,2/3, górne 2/3,5/6,5/6,1; wysokości środkowe 1/2,2/3,2/3,5/6. Rysunki i listingi pokazują właściwe bryły, wykres oraz znaczniki w odpowiedniej wizualizacji. Charakterystyczna Q^n ma całkę Lebesgue'a 0, lecz sumy Darboux 0 i |Q| na niezdegenerowanym prostokącie; poprawne rozróżnienie zmiany na zbiorze zerowym i o zerowym domknięciu. Etykiety AM1-29, AM1-35, ME-04, ME-08 istnieją.

## AM2-29 — 7ae6e234a5474244f9f2dcf4d6830d974758027a

Trzy formalne przykłady:
- Iloczyn zbioru Smitha–Volterry–Cantora i kostki: zwartość, puste wnętrze, brzeg równy zbiorowi. Długość F_j=1/2+2^(-j-1), taka sama miara iloczynów, zbieżność zmajoryzowana daje 1/2 bez Fubiniego. Brak mierzalności Jordana i całkowalności Riemanna funkcji charakterystycznej.
- Koncentracja j^n na [0,1/j]^n: zbieżność do 0 poza początkiem, całki 1, brak całkowalnej wspólnej majoranty; analogicznie przesuwane prostopadłościany jednostkowe na R^n, punktowa zbieżność do 0, wspólne ograniczenie 1 nie jest całkowalną majorantą.
- f=1-max x_i: zbiory nadpoziomowe [0,1-t)^n, miara (1-t)^n, całka 1/(n+1). Dla n=2 objętość 1/3, przekrój kwadratowy o boku 1-t, również na końcowych wysokościach z dokładnością do zbiorów zerowych.

Konstrukcje nieoznaczone: dyadyczne obcięcie 2^(-m)floor(2^m min(f,m)) monotonicznie rośnie do f, również przy wartości nieskończonej. Charakterystyczna wymiernych jest mierzalna z całką 0, nie jest całkowalna Riemannowsko. Pasy wartości funkcji (1+x+y)/3 odpowiadają 2j/N≤x+y<2(j+1)/N, wysokości (1+2j/N)/3, przy N=4 poprawne granice i wysokości 1/3,1/2,2/3,5/6. W kodzie pole wielokąta obliczane przez wzór sznurowadłowy; triangulacja ścian poprawna na poziomie konstrukcji. Ostrosłup pod wykresem 1-max(x,y) ma przekrój na t=.4 o boku .6 i polu .36; zgodność rysunku i listingu. Etykiety ME-04, ME-07, ME-08, AM1-35 istnieją.

## AM2-30 — 4e60dc6a42f34cdd53c31aff96609a19524c2439

Siedemnaście formalnych przykładów:
- Obszar x²≤y≤x na [0,1]: równoważne przekroje y≤x≤sqrt(y), pole 1/6; całka e^x daje 3-e z funkcji pierwotnej (-x²+3x-3)e^x.
- Trójkąt 0≤x≤y≤1: zamiana kolejności daje całkę y exp(y²), wynik (e-1)/2.
- Usunięty pas |x|<1/2 z obszaru x²≤y≤1: przekroje od y=1/4 i pole 5/12 zarówno z 2sqrt(y)-1 jak i z symetrii.
- {0}×V dla zbioru Vitaliego: mierzalność przez zupełność, niemierzalny przekrój przy x=0, zastąpienie funkcji miary przekroju na zbiorze wyjątkowym nie przypisuje miary V.
- Charakterystyczna {0}×(Q∩[0,1]): całka Riemanna 0 przez kryterium Lebesgue'a, przekrój Dirichleta niecałkowalny Riemannowsko, wszystkie przekroje całkowalne Lebesgue'owsko z całką 0.
- (x²-y²)/(x²+y²)²: pochodne y/(x²+y²) i -x/(x²+y²) dają całki iterowane ±π/4. Na 0<y<x/2 dolna granica 12/(25x²), całka dodatniej części ≥ całce 6/(25x), nieskończona; symetria daje nieskończoność części ujemnej. Całka Lebesgue'a nieokreślona.
- Sympleks: indukcja z przekrojami S_(d-1)(t-u) daje t^d/d!.
- Czworościan: moment x równy (1/2)int_0^1 x(1-x)² dx=1/24, symetria, poprawne granice całki potrójnej.
- (u³,v): po wyłączeniu odpowiednich prostych dyfeomorfizm, jakobian 3u², całka 3|u|⁵ po kwadracie wynosi 2.
- Podstawienie afiniczne: |det A|, elipsoida o półosiach a_i ma objętość v_d prod a_i.
- (u,uv): obraz 1<x<2, 0<y<x, odwrotność (x,y/x), jakobian u, całka y/x² daje całkę v po prostokącie, 1/2.
- u=xy,v=y/x: odwrotność sqrt(u/v),sqrt(uv), wyznacznik 2v, odwrotny 1/(2v), pole prostokąta parametrycznego z wagą daje 3log 3.
- Całka Gaussa: skończoność z exp(-|t|), Tonelli i biegunowe dają I²=π, I=sqrt(π).
- Bryła pod paraboloidą: 0≤r≤R, wysokość R²-r²; całka 2πr(R²-r²) daje πR⁴/2.
- Stożek i paraboloida: 0≤r≤1, wysokość 2-r²-r, całka 2πr(2-r²-r) daje 5π/6.
- Kula: objętość 4πR³/3, moment dla p>-3 równy 4πR^(p+3)/(p+3), usunięto punkt 0.
- Sektor kuli: 0≤φ≤α, wynik 2πR³(1-cos α)/3, granica połowy objętości kuli.

Konstrukcje i wizualizacje: bryła x+2y ma pola przekrojów A(x)=x+1, B(y)=1/2+2y i objętość 3/2; trapez przy x=.5 ma pole 1.5. Rysunek zmiany kolejności ma prawidłowe końce odcinków. Czworościan przy x=.27,y=.25 ma wysokość .48. Mapa liniowa (2u+v,v) skaluje pole przez 2, niezależnie od orientacji. Dla (u,uv) stosunek pól komórki o środku u wynosi dokładnie u; slider ogranicza komórki do domknięcia prostokąta. Komórki biegunowe mają pole (r h+h²/2)k, łuk wewnętrzny rk, walcowe dodatkowy czynnik długości. Wyróżniony odcinek pod paraboloidą przy (.45,.15) ma wysokość .775. Rysunek sferyczny: długości ρk i ρ sin(φ+k)ℓ, poprawny rzut fragmentu sfery. W listingu sześciu ścian komórek i dwunastu krawędzi dokładne stosunki objętości do δ³ wynoszą r+δ/2 i ((r+δ)³-r³)(cos φ-cos(φ+δ))/(3δ²), granice r i r²sin φ. Podwójny obrót 4π daje dwukrotne pole dysku, właściwy kontrprzykład dla braku iniektywności. Sprawdzono etykiety ME-04, ME-12, ME-13 oraz AM2-21 i AM2-31. Kontrola rysunków dotyczy źródeł i wzorów, nie renderowania i działania HTML.

## Wynik

24/24 formalnych przykładów spełnia merytoryczne wymagania E3. Nie stwierdzono potrzeby nowych przykładów, rozbudowy ani zmian w treści. Bez dodatkowej stabilizacji. CI, finalny PDF i uruchomienie wizualizacji pozostają niepotwierdzone.
