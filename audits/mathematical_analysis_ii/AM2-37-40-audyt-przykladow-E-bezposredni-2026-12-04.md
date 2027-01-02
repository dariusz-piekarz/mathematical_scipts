# AM2-37–40 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 48 formalnych przykładów, konstrukcje obliczeniowe i kontrprzykłady w tekście, 11 rysunków statycznych oraz 10 listingów wizualizacji. Odbiór merytoryczny przykładów, nie ponowny pełny audyt wszystkich dowodów ani odbiór PDF.

## AM2-37 — 8ca83dcef74ac7f1574d8b4e04cb83a90fb5b8ad

- Wykres funkcji skalarnej: Gram I+∇g∇g^T, czynnik sqrt(1+||∇g||²), poprawna nierówność i warunek jej ostrości.
- Paraboloida: 2π∫₀ᴿ r√(1+4r²)dr = π((1+4R²)^(3/2)-1)/6.
- Płaszczyzna w R⁴: kolumny ortogonalne o kwadratach norm 3; Gram 3I, J₂=3.
- Sfera: normy pochodnych R i R sin θ, ortogonalność; pominięty południk ma H²=0. Pole 4πR², czasza 2πRh, również końcowe h=0,2R.
- Cienka półsfera: masa 2πR², moment πR³, środek R/2 w odróżnieniu od pełnej półkuli 3R/8. Naprawiono nieaktualną zapowiedź wcześniejszego wyniku, odsyłacz do konkretnego przykładu AM2-33 (commit e54f9809e534ce11b810a3077daff7a4ba238cc2).
- Drugi moment sfery: 4πR⁴/3, niezależna kontrola sumą trzech momentów.
- Torus: prędkość b i promień obrotu R+b cos t, pole 4π²Rb; pominięty okrąg H²-zerowy.
- Nieskończona krotność walca: J₂=1, całka po R×(0,1) nieskończona, jednokrotne półotwarte pokrycie daje 2π; odwrotność nieskończonej krotności nie odzyskuje pola.
- Dwukrotne pokrycie: J₂=R, całka 4πRH, pole 2πRH, wyjątkowa tworząca H²-zerowa.
- Hipersfera: pierwsze momenty i mieszane drugie momenty zerowe przez odbicia, diagonalne v_n R^(n+1) przez symetrię i sumę.
- Koobszar: q=||x||², norma gradientu 2√t, pole poziomicy 4πt, całka daje 4π(b³-a³)/3.

Rysunek rzutu i listingi: płaski fragment nachylony; styczne komórki paraboloidy o polach sqrt(1+4a²(u²+v²))/n²; gęstość 1+u²+v² mnoży pole, nie zastępuje go; numeryczna referencja oznaczona jako przybliżona. Czasza jednostkowa h=1/2 ma pole π, torus z R=2,b=.6 odpowiada parametryzacji względem osi x. Potwierdzono etykiety GMT-05 i AM2-33/34.

## AM2-38 — 691db2f807d4807f9a0b1927c2c5c17d87341d61

- Iloczyn zewnętrzny: (dx+2dy)∧(3dx-dy)=-7dx∧dy; kwadrat formy parzystego stopnia 2dx₁∧dx₂∧dx₃∧dx₄.
- Cofnięcie dx∧dy w biegunowych r dr∧dθ; zamiana kolejności zmienia znak formy, nie moduł jakobianu.
- d(Pdx+Qdy)=(Q_x-P_y)dx∧dy; dla -y dx+x dy współczynnik 2.
- Sfera: zewnętrzna normalna p, dodatnia baza spełnia det(p,v,w)>0, zmiana funkcji definiującej na przeciwną zmienia orientację.
- Brzeg przedziału -a,+b (znaki orientacji, nie wartości współrzędnych); na okręgu det(p,(-sin t,cos t))=1.
- Möbius: F(t+2π,s)=F(t,-s), odzyskanie s z lokalnego kąta, niezależność pochodnych z dodatniej składowej e_θ. Na krzywej środkowej jedna pochodna zmienia znak; ciągły współczynnik nigdzie niezerowej 2-formy musiałby zmienić znak bez zera. Pole dodatnie i skończone dzięki lokalnej immersji i ograniczeniu Lipschitza na zwartym prostokącie.
- Dwa kwadraty o przeciwnych orientacjach: pole obrazu 1, całka modułu jakobianu 2, całka formy 0.
- Nieskończone znoszenie: przeliczalna rodzina przedziałów o naprzemiennych znakach pochodnej; obie części nieskończone, wyczerpania parzyste i nieparzyste dają 0 i 1. Nie istnieje całka Lebesgue'a z współczynnika.

Dwa rysunki: zmiana kolejności wektorów przy tym samym polu; reguła zewnętrzny-wektor-najpierw, strzałki brzegu koła w kierunku dodatnim. Potwierdzono etykiety DG-10.

## AM2-39 — 8ce5c4f9876058510b48dc0a1dd72443a11e047b

- Półokrąg: F=(-y,x) daje π, radialne G daje 0, odwrócenie drogi daje -π, całka skalarna pozostaje 2π.
- Paraboloida nad kwadratem: normalna nieunormowana (-2x,-2y,1); strumień cos α-sin α, przeciwny przy zmianie orientacji.
- Sfera: F=p, a=p/R, strumień 4πR³.
- Wykres: pionowe pole daje pole rzutu, nie pole powierzchni; cross product (-g_x,-g_y,1).
- Przejście i powrót: długość i całka skalarna podwajają się, całka skierowana znika.
- Parametr Cantora: obie całki w parametrze długości wynoszą 1/2, błędne użycie pochodnej pierwotnego parametru dałoby 0.
- Cofnięcie 1-formy: całka z F·γ' po parametrach, pominięte skończenie liczne punkty zerowe, bezwzględna całkowalność i absolutnie ciągłe przedłużenie zapewniają zgodność z W.
- Okrąg promienia R: W=2πR², po zmianie orientacji minus.
- Przebita płaszczyzna: mieszane pochodne równe (y²-x²)/(x²+y²)², okres 2π; brak potencjału i jednospójności.
- Helisa: I=√(R²+h²)(R²T+h²T³/3), W=h²T²/2; zgodność z potencjałem.
- Dwie drogi: F=(0,x), całki 2/3 i 1/2, różnica 1/6 zgodna z polem między parabolą i prostą.
- Wykres (t,t²/2): I=(2√2-1)/3, W=1/3.
- Łamana 0→2→1→3: krotność 3 na (1,2), 1 poza; I=15/2, całka po obrazie 9/2, W=9/2.
- Potencjał xy+z²: odcinek i łamana mają pracę 2, długości √3 i 3; bezpośrednie rachunki zgodne.
- Powtórne przejście drutu: długość 2, masa geometryczna 1, praca stałego pola 0.
- Pole sprężyste -kx: praca k(||a||²-||b||²)/2 jako ujemna zmiana energii potencjalnej.

Sześć rysunków: rzut styczny (ortogonalność reszty), rozkład normalny, siatka homotopii z przeciwnymi kierunkami wspólnych krawędzi, pole styczne okręgu, dwie drogi płaskie i dwie drogi przestrzenne. Dwa listingi: strumień paraboloidy z jednostkową normalną i poprawnym znakiem składowej normalnej oraz całką; okrąg z niezmiennym rzutem wektorowym (F·T)T mimo zmiany znaku F·T. Potwierdzono etykiety RTPC-05, DG-10, AT-09, GMT-03 i przywołanych przykładów AM2.

## AM2-40 — 3496c9d56c723db8d6ce20d283e4be8345322b6a

- Brak zwartego nośnika: arctan na R, całka dω=π, brzeg pusty; wyczerpanie przedziałami zachowuje niezerowy wkład w nieskończoności.
- Newton–Leibniz: orientacja brzegu przedziału -,+, f(b)-f(a); poprawne zastrzeżenie o braku niezależnego dowodu.
- Półsfera: rot F=e_z, zewnętrzna normalna i wektor zewnętrzny półsfery na równiku -e_z dają T=a×w przeciwnie do ruchu wskazówek zegara; obie całki πR².
- Gauss dla pola x: div=n, normalna radialna, strumień R H^(n-1)=nv_nR^n.
- Osobliwość x/||x||^n: dywergencja 0 poza zerem, strumień nv_n, wewnętrzna sfera pierścienia ma przeciwną orientację; nie stosujemy Gaussa przez osobliwość.
- Reynolds dla pierwszego momentu kuli: po rozwinięciu iloczynu i użyciu momentów hipersfery otrzymujemy v_n r^n c₁'+nv_n r^(n-1)r'c₁, zgodnie z pochodną v_n r^n c₁.
- Pole elipsy: forma (-y dx+x dy)/2, dodatnia orientacja z wyznacznika normalnej i stycznej, całka πab.
- Pierścień: okresy ±2π, zamknięta forma, suma 0; brak zastosowania Greena przez zero.
- Jednoznaczność rozwiązania harmonicznego: z pierwszej tożsamości Greena energia gradientu różnicy 0, ciągłość i spójność dają stałość, warunek brzegowy zero. Bez twierdzenia o istnieniu.
- Ostrosłup: cztery promienie ekstremalne stożka stycznego wykluczają ortant; dwa czworościany po przekątnej mają przeciwne orientacje wspólnej ściany. Objętość 4/3, całka div=4, ściany boczne strumień 0, podstawa 4.
- Prostokąt: Green daje 2ab, bezpośrednio dwa niezerowe boki po ab.
- Prostopadłościan: Gauss daje 3abc, trzy niezerowe ściany po abc.
- Składana powierzchnia: normalne e_z,e_y, wspólne orientacje +e_x,-e_x; strumień rotacji 1+0, cyrkulacja po pozostałych sześciu krawędziach 1.

Dwa rysunki statyczne: przeciwne kierunki wspólnego boku prostokątów i poprawne orientacje pierścienia. Cztery listingi: czasza sferyczna o osi n=(1/2,0,√3/2), kąt π/4, wektorowa powierzchnia (π/2)n, obie całki (π/2)c_α·n; Gauss na nieruchomej kuli 4π z przesuwaniem symboli strzałek; Green na elipsie 3π cos α/2, rotacja cos α; div/rot pola (ax-by,bx+ay) odpowiednio 2a,2b, aktywny stan odpowiada a=1,b=0. Kontrola źródłowa wzorów i geometrii, nie wykonania wizualizacji. Potwierdzono przywołane etykiety AM2-32 i AM2-37.

## Wynik

48/48 formalnych przykładów spełnia merytoryczne wymagania E3. Jedna korekta odsyłacza AM2-37, bez zmiany matematyki. Nie dodano ani nie rozbudowano przykładów; bez dodatkowej stabilizacji. Kończy to merytoryczny etap audytu przykładów AM2 (40 rozdziałów). Formalne E3, CI, odbiór PDF i działanie interakcji pozostają do potwierdzenia.
