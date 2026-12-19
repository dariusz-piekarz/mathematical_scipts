# AM2-13–15 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 18 formalnych przykładów, nieoznaczone kontrprzykłady, uwagi, rachunki i źródła rysunków. Bez dodatkowej stabilizacji przykładów już spełniających E3. Formalny odbiór E3 wymaga nadal aktualnego CI i kontroli PDF.

## AM2-13 — cd3fe237f86b4ee295d26e5e544212328cece406

7 przykładów:
- Granice wzdłuż prostych: dla b≠0 iloraz ta²b/(t²a⁴+b²) dąży do zera, dla b=0 znika; na y=x² poza początkiem wartość 1/2, na osi 0. Mianownik niezerowy poza początkiem.
- Granice iterowane: każda granica wewnętrzna istnieje także dla ustalonej współrzędnej zerowej; obie iterowane równe 0.
- x²y/(x²+y²): oszacowanie przez |y|, niezależne od kierunku, zapewnia ciągłość przedłużenia.
- Ciągłość oddzielna: izometryczne zanurzenia przekrojów dają implikację, odwrotność obalona przez pierwszy przykład (mianownik dodatni przy ustalonej niezerowej współrzędnej).
- Odwzorowanie do R³: ciągłość wszystkich współrzędnych z rachunku wielomianów i sinusa.
- P(x,y)=x²+xy+y²: zwartość domkniętej kuli, ekstrema i jednostajna ciągłość; na całej płaszczyźnie punkty (k,0),(k+1/k,0) mają odległość 1/k i różnicę wartości 2+1/k².
- Kwadrat normy: odwrotna nierówność trójkąta daje stałą Lipschitza 2R na kuli promienia R>0.
Nieoznaczony kontrprzykład x sin(1/y): ograniczenie przez |x|, ciągi z sinusem ±1 przy x≠0, brak granicy wewnętrznej mimo istnienia wspólnej. Rysunki: podstawienie y=tx² daje t/(1+t²), parabole ±x² mają wartości ±1/2, punkt w początku oddzielony. Listing poprawnie pomija dzielenie przez zero.

## AM2-14 — 04b909f1f10cda3f02f86018c5e4cffa028f2434

5 przykładów:
- |x|+|y|: pochodna prawostronna |a|+|b|, lewostronna przeciwnego znaku, dwustronna istnieje wyłącznie dla zerowego kierunku.
- x²y+sin y i (x²+y,xy): poprawne pochodne cząstkowe, wymiary i kolejność składowych.
- Iloraz 1/g z dziedziną osią poziomą: pochodna wzdłuż e1 istnieje i jest zerowa mimo braku otwartego otoczenia w dziedzinie ilorazu.
- exp(xy): przyrost wykładnika t(av+bu)+t²uv, pochodna e^(ab)(bu+av).
- x²+2y²: dokładny iloraz różnicowy, liniowość kierunku, gradient (2,4), maksimum 2√5 i kierunek (1,2)/√5.
Nieoznaczone kontrprzykłady: xy/(x²+y²) ma zerowe pochodne cząstkowe i brak pochodnej w (1,1); x³/(x²+y²) ma wszystkie kierunkowe, lecz nieaddytywne; x³y/(x⁶+y²) ma zerową pochodną Gâteaux i brak ciągłości na y=x³. Pełne obliczenia dwóch ostatnich potwierdzono w RTPC-17. Rysunek przekroju: g(0)=1,15, g(1,2)=2,4484, styczna o nachyleniu 0,65; przekrój przestrzenny i listing mają współczynniki cos²θ+2sin²θ i cosθ+sinθ.
Zaktualizowano odsyłacze z AF do istniejących etykiet RTPC-17 (commit d11e78f688caa5cc5f9d31d3e089ad0fad7558ff). Zmiana odsyłaczy nie modyfikuje rachunków.

## AM2-15 — 3c120e15c80c918a43110d6079cd693308ae87ff

6 przykładów:
- x³y/(x⁴+y²): ciągłość przez |x|/2, zerowe pochodne kierunkowe, na paraboli iloraz reszty dąży do 1/2; pochodna Frécheta nie istnieje.
- Kwadrat w C([0,1]): ograniczone mnożenie dwuliniowe, DP(u)h=2uh, reszta o normie ||h||².
- Reguła łańcuchowa dla f=(x²+y,xy), g=u+v²: poprawny iloczyn macierzy, wynik (2x+2xy²,1+2x²y).
- Reguła wzdłuż krzywej: ewaluacja operatora na 1, poprawny iloczyn gradientu i prędkości; t⁵+sin t daje 5t⁴+cos t, na okręgu funkcja x²+y² jest stała.
- H(u,v)=uv+u²: pochodne blokowe (v+2u)h, uk, reszta h², ciągłość operatorów mnożenia, poprawne złożenie pochodnych.
- Płaszczyzna styczna do x²+2y²: w (1,1) wartość 3 i różniczka 2h+4k, reszta h²+2k²≤2(h²+k²), iloraz zanika. Na rysunku dla (u,v)=(0,7;0,4) płaszczyzna ma lokalną wysokość 3, powierzchnia 3,81. Ogólny wzór płaszczyzny w listingu poprawny.
Uwagi i nieoznaczone przykłady: c00 w normie l², ogon kwadratów 4^(-n)/3, granica ilorazu w uzupełnieniu nie należy do c00; reguła łańcuchowa dla samej pochodnej Gâteaux zawodzi na paraboli; f(x)=x²sin(1/x²) ma pochodną nieciągłą w zerze, obliczenia potwierdzone w RTPC-17. Przykład identyczności w nieskończonym wymiarze nie jest operatorem skończonego rzędu. Rysunek ilorazu reszty: podstawienie y=tx² daje |t|/((1+t²)√(1+x²t²)), krzywe dla t=±1 i otwarty punkt graniczny 1/2 są poprawne.
Zaktualizowano odwołania do RTPC-17, bez modyfikacji treści przykładów (commit c0b5602e35374f06aa6b7df4780fd2dac8980b81).

## Wynik

18/18 formalnych przykładów i wskazane konstrukcje nieoznaczone spełniają merytoryczne wymagania E3. Nie stwierdzono bezwzględnej potrzeby nowych przykładów. Zmiany jedynie w odsyłaczach. Kontrola rysunków na poziomie źródła, nie finalnego PDF. Właściwe CI i PDF pozostają do potwierdzenia. Identyfikatory zależności w rejestrze E.
