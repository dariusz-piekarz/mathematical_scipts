# AM2-16–18 — bezpośredni pełny odbiór przykładów (04.12.2026)

Zakres: 16 formalnych przykładów, nieoznaczone konstrukcje, uwagi i źródła rysunków. Bez dodatkowej stabilizacji przykładów spełniających E3. Odbiór techniczny i ogólny audyt dowodów pozostają odrębne.

## AM2-16 — c51d03004dba572723fb1e16c09621cb4ef72977

Pięć przykładów formalnych:
- Krzywa jednostkowa: końce równe, pochodna o normie 1, brak wektorowej równości Lagrange'a i Rolle'a. Rysunek w π/4 ma prawidłowy kierunek styczny (-1/√2,1/√2).
- Kwadrat w algebrze Banacha: DP(x)h=xh+hx, całkowanie przyrostu daje xh+hx+h², norma różnicy operatorów ≤2||x-y||. Nie wymaga przemienności. Całka Riemanna wektorowa wykorzystana zgodnie z definicją w RTPC-19.
- Obszar z usuniętą półprostą: otwarty i łukowo spójny, ścieżki przez x=-1 pozostają w obszarze; funkcja klasy C¹ (także dla x=0 i dla y=0 przy x<0), norma pochodnej ≤4; punkty (1,±1/n) dają iloraz n/2. Spójność nie zastępuje wypukłości w oszacowaniu globalnym.
- f(x,y)=(x+y²,y+x²): norma Df-I równa 2 max(|x|,|y|), maksimum na jednej z osi, kula promienia 1/4 jest wypukła; dolne i górne oszacowanie 1/2 i 3/2 oraz różnowartościowość wynikają z właściwego wniosku.
- Gâteaux w l²: pochodna t³/(a_n²+t²) równa t²/(a_n²+t²)+2a_n²t²/(a_n²+t²)², ograniczona przez 2. Współrzędnościowa zbieżność ilorazów i ogony kwadratów ograniczone przez 16|h_n|² dają zbieżność w normie, analogicznie ciągłość dla ustalonego h. W 0 pochodna Gâteaux zerowa, lecz dla h=a_ne_n iloraz reszty równy 1/2 i φ_n'(a_n)=1. Brak pochodnej Frécheta oraz ciągłości w normie operatorowej.
Nieoznaczone konstrukcje: f(s,t)=t pokazuje, że Rolle nie wymusza zerowego operatora; funkcja stała na dwóch składowych z różnymi wartościami pokazuje konieczność założenia geometrycznego przy oszacowaniu globalnym (iloraz n/2). Dla Ls²/2 stała L/2 w reszcie jest ostra. Rysunek i listing reszty x²+2y² wobec 2(x²+y²) poprawnie pokazują równość dla x=0.

## AM2-17 — 049d9f02abcf7839ed2231c384532a74dc5dfaee

Pięć przykładów formalnych:
- x²y: pochodna pierwsza (2ab,a²), druga macierz [[2b,2a],[2a,0]], trzecia ma trzy składniki po 2, czwarta zerowa. Ewaluacja iterowanych operatorów poprawna.
- Druga pochodna wzdłuż krzywej: składnik Hessianu i składnik przyspieszenia wynikają z reguły łańcuchowej; dla x²y+sin y i (t²,t) pierwszy wynosi 16t³-sin t, drugi 4t³, suma 20t³-sin t. Dla okręgu i kwadratu normy składniki 2 i -2 znoszą się; dla krzywej afinicznej przyspieszenie znika.
- Sześcian w nieprzemiennej algebrze: wszystkie trzy wyrazy DP, sześć wyrazów D²P i sześć permutacji D³P, bez przestawiania czynników. Oszacowanie symetryzacji trójliniowej z podmultiplikatywności.
- Nierówne pochodne mieszane: xy(x²-y²)/(x²+y²), ograniczenie przez |xy|≤(x²+y²)/2. Na osiach ∂₂f(x,0)=x i ∂₁f(0,y)=-y; kolejność ∂₁∂₂ i ∂₂∂₁ daje 1 i -1. Poza zerem pochodne obliczone regułą ilorazu, ograniczone odpowiednio przez 2|y|,2|x|, więc C¹ również w zerze. Punktowe twierdzenie Schwarza wyklucza drugą pochodną Frécheta, bez założenia jej ciągłości. Parametryzacja biegunowa wykresu r²cosθ sinθ(cos²θ-sin²θ) i listing z wartością 0 w początku zgodne z definicją.
- Hessian x²y+sin y: współczynniki 2y,2x,-sin y, forma kwadratowa 2yu²+4xuv-v²sin y. Rysunki form x²+y² i x²-y² poprawne.
Nieoznaczone konstrukcje: dowolne symetryczne A realizowane jako pochodna wielomianu A(x-p,...,x-p)/k!, nieskończenie wymiarowa forma iloczynu skalarnego nie jest skończoną sumą iloczynów funkcjonałów, ponieważ odpowiadający operator jest iniektywny; rzeczywiście D²(||x||²/2)=iloczyn skalarny. Forma alternująca x₁y₂-x₂y₁ znika na przekątnej mimo niezerowości. Sprawdzono etykiety źródłowe w RTPC-18, LA-08, LA-10 i LA-11.

## AM2-18 — 9c29df852c7597b763131b678456ca76325834c1

Sześć przykładów formalnych:
- x⁴sin(1/x): g'(0)=g''(0)=0, poza zerem g'=4x³sin(1/x)-x²cos(1/x), g''=12x²sin(1/x)-6xcos(1/x)-sin(1/x). W podanych ciągach granice -1 i 1, a reszta g=o(x²). Punktowy Taylor nie wymaga ciągłości g''.
- x⁴sin(1/x²): f'(0)=0, f' poza zerem 4x³sin(1/x²)-2xcos(1/x²), ciągłość f'; iloraz f'(x)/x na dwóch ciągach wynosi dokładnie -2 i 2, więc mimo reszty Peana rzędu 2 druga pochodna nie istnieje.
- γ(t)=(t³,t⁴): brak wspólnego θ dla reszty Lagrange'a, gdyż 3θ=1 i 6θ²=1 nie mają wspólnego rozwiązania. Całki 6(1/2-1/3)=1 i 12(1/3-1/4)=1 dają wektorową resztę (1,1).
- exp(xy): gradient w zerze 0, pochodne czyste 0, mieszana 1; wielomian 1+xy. Z oszacowania |xy|≤||h||²/2 i skalarnego Taylora reszta ≤e^(1/2)||h||⁴/8 na kuli jednostkowej.
- x²+y²+x³/2: poprawny gradient i Hessian, wielomian drugiego rzędu x²+y², reszta x³/2 ograniczona przez ||h||³/2 i zmieniająca znak. Statyczne powierzchnie, przekrój y=0 i listing zgodne z wzorami.
- Sześcian w algebrze Banacha: osiem słów rozwinięcia (x+h)³, grupy według liczby h, symetryzacja i jednoznaczność wielomianu Taylora; reszta po drugim rzędzie h³ o normie ≤||h||³.
Uwaga o funkcjonale liniowym i zależności punktu pośredniego od funkcjonału jest zgodna z kontrprzykładem AM2-16. Etykieta thm:taylor15 istnieje w RTPC-18.

## Wynik

16/16 formalnych przykładów wraz z konstrukcjami nieoznaczonymi spełnia merytoryczne wymagania E3. Nie stwierdzono konieczności nowych przykładów ani modyfikacji istniejących. Kontrola rysunków dotyczy źródeł, nie finalnego PDF. CI i odbiór wizualny pozostają wymagane. Bloby zależności zapisuje rejestr E.
