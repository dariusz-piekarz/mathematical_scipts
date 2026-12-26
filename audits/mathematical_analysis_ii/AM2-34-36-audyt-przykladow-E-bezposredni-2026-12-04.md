# AM2-34–36 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 18 formalnych przykładów, dodatkowe konstrukcje obliczeniowe, źródła 11 rysunków statycznych i 5 listingów interaktywnych. Nie jest to ponowny pełny audyt wszystkich dowodów ani odbiór techniczny PDF.

## AM2-34 — 997dae2c286749e0673ea354bfff79813b44741f

Cztery formalne przykłady:
- Ten sam wzór 1+x+y na odcinku i kwadracie: całki względem H¹ i H² to 3/2 i 2; obie względem λ₃ są zerowe. Symetria i sumy środkowe poprawnie uzasadniają 2.
- F(u,v)=(u,v²,0) na (-1,1)²: macierz Grama diag(1,4v²), J₂=2|v|, rząd jeden dla v=0. Obraz (-1,1)×[0,1)×{0}; krotność dwa poza odcinkiem H²-zerowym. Dla gęstości 1+y całka po parametrach 8∫₀¹(v+v³)dv=6, po obrazie 3. Właściwe zastosowanie ogólnego wzoru na pole mimo utraty rzędu.
- Nachylony równoległobok: φ(u,v)=(u,v,u+v), Gram [[2,1],[1,2]], J₂=√3, pole √3 i całka 2√3. Po zmianie parametrów (2s,3t) Gram [[8,6],[6,18]], wyznacznik 108, J₂=6√3 i pole prostokąta 1/6, więc niezmienność wyniku.
- Dwukrotne obejście okręgu: półotwarte przedziały eliminują dodatkową krotność końca. Na [0,2π) miara obrazu 2π, na [0,4π) krotność dwa, długość drogi 4π.

Konstrukcje: pokrycie odcinka m odcinkami daje sumy średnic 1 i kwadratów 1/m; pokrycie kwadratu m² kwadratami daje sumy kwadratów 2 i sześcianów 2√2/m. Poprawnie zastrzeżono brak dolnego oszacowania z samego pokrycia. Model ważonej objętości używa dodatkowej współrzędnej i blokowej macierzy Grama, nie pola wykresu w pierwotnej przestrzeni. Rysunki: miary jednostkowego odcinka, kwadratu i sześcianu, komórka na z=x+y o polu √3/16, model objętości nad płaską dziedziną. Listing zmiennego nachylenia wykorzystuje det G=1+α²+β² i pole wyróżnionej komórki sqrt(det G)/16; indeksy aktualizowanych śladów zgodne z konstrukcją. Potwierdzono wszystkie przywołane zewnętrzne etykiety GMT-03, GMT-05, ME-07, ME-08, ME-12.

## AM2-35 — d111578ad499a3a7bc54e67e00db86a521b7a163

Dziewięć formalnych przykładów:
- Okrąg: długość cięciwy 2R sin(π/m), łamana 2mR sin(π/m) dąży do 2πR; m=2 obejmuje dwukrotne przejście średnicy, podziały dyadyczne zagnieżdżone.
- Przejście tam i z powrotem: długość 2, obraz o H¹=1; krotność dwa poza prawym końcem, gdzie jeden; zerowe przemieszczenie.
- Helisa H(q)=(cos 2πq,sin 2πq,2q) z parametrami t i t²: stała prędkość ℓ=√(4π²+4) oraz 2tℓ, funkcje długości ℓt i ℓt²; wspólna jednostkowa parametryzacja H(s/ℓ), mimo zaniku pochodnej drugiej w zerze.
- Okrąg przebyty m razy: długość 2mπR, krotność m poza punktem startowym, w którym m+1 dla przedziału domkniętego. Punkt H¹-zerowy.
- Helisa o promieniu R i składowej pionowej ht: długość T√(R²+h²), parametr długości t√(R²+h²).
- Krzywa z funkcją Cantora: ciągłość i monotoniczność, C'=0 p.w., długość 1 z teleskopowania, całka z prędkości 0. Brak absolutnej ciągłości; parametr długości C(t) prowadzi do odcinka z jednostkową prędkością.
- Ostrze (t²,t³): prędkość |t|√(4+9t²), długość 2(13^(3/2)-8)/27. Iloraz całki od 0 do |t| przez t² dąży do 1, jednostronne pochodne w parametrze długości (-1,0) i (1,0). Przykład poprawnie rozróżnia regularność i prostowalność.
- Wykres t sin(1/t): naprzemienne wartości w t_j=(π/2+jπ)^(-1), długości łamanych ograniczone od dołu przez rozbieżną sumę harmonicznego rzędu. Różnowartościowość i nieskończona H¹ obrazu.
- Wykres t^α sin(1/t): dla 0<α≤1 rozbieżność sumy potęgowej; dla α>1 pochodna zmajoryzowana przez αt^(α-1)+t^(α-2), całkowalna. Newton–Leibniz na odciętych przedziałach i absolutna ciągłość funkcji pierwotnej dają prostowalność oraz L≤2+1/(α-1).

Konstrukcje: liniowe przybliżenia C_j mają błąd ≤2^(-j), nachylenie (3/2)^j na 2^j przedziałach długości 3^(-j), całkę pochodnej 1; brak wspólnej całkowalnej majoranty przez DCT. Sprawdzono źródła siedmiu rysunków: łamane na okręgu, dwukrotne przejście odcinka, łamana wpisana, funkcje długości t i t², helisa (pełny obrót odpowiada wysokości 2), oscylacje z obwiedniami i przybliżenia Cantora. Listing helisy porównuje łuki przy wspólnym t; listing oscylacji podaje prawidłowy próg α>1 i używa siatki równomiernej w 1/t; rekurencja C_j w listingu Cantora poprawnie skaluje współrzędne przez 3 i 2 oraz przesuwa prawą część. Potwierdzono etykiety AM1-33, RTPC-05, GMT-03, GMT-05, ME-17.

## AM2-36 — 28a24e1e5f713a9bdbafa47738910b8b66398fb2

Pięć formalnych przykładów:
- Półokrąg jednostkowy, wysokość 2: prędkość 1, całka 2π, połowa powierzchni bocznej walca o wysokości 2.
- Okrąg promienia R i f=x²: R³∫cos²t dt=πR³, przy m przejściach mπR³, miara obrazu nie zmienia się.
- Wykres (t,t²/2), f=x: całka t√(1+t²) od 0 do 1 daje (2√2-1)/3; różnowartościowość zapewnia zgodność z H¹ po obrazie.
- Drut półkolisty: masa πR, momenty 0 i 2R², środek (0,2R/π). Dla płyty półkolistej masa πR²/2, moment pionowy 2R³/3, środek na wysokości 4R/(3π). Poprawne rozróżnienie gęstości względem różnych miar.
- Drut jednostkowy pokonany tam i z powrotem: I_γ(1)=2, korekta przez krotność daje masę 1, moment 1/2, środek (1/2,0).

Konstrukcja nieoznaczona: półokrąg z gęstością 1+.4y ma całkę π+.8. Rysunek pokazuje wysokości 1+.4 sin t, listing używa cięciw długości 2sin(π/(2n)) oraz wysokości w środkach przedziałów; pole każdej prostokątnej komórki i suma w tytule odpowiadają wzorowi. Interpretacja pionowej powierzchni używa dodatkowego wymiaru i zakłada różnowartościowość regularnej krzywej; znaki przez różnicę miar powierzchni, krotność przez ogólny wzór ważony. Potwierdzono zewnętrzne etykiety ME-02, ME-13.

## Wynik

18/18 formalnych przykładów spełnia merytoryczne wymagania E3. Brak zmian w źródłach rozdziałów, nowych przykładów i rozbudowy istniejących. Bez dodatkowej stabilizacji. Kontrola rysunków na poziomie źródłowym, nie renderowania; CI, finalny PDF i działanie interakcji pozostają niepotwierdzone.
