# AM2-31–33 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 26 formalnych przykładów, konstrukcje nieoznaczone, wzory i źródła 8 rysunków statycznych i 1 listingu interaktywnego. Nie jest to pełny ponowny audyt dowodów ani odbiór techniczny PDF.

## AM2-31 — 9ddeadbd7d41180afb6870fb2cc45726fae98f35

Sześć formalnych przykładów:
- Potęgi w R³: r^(-2) całkowalna przy zerze, nie w nieskończoności; r^(-4) odwrotnie; r^(-3) rozbieżna na obu końcach. Funkcja 1/(r²(1+r)²) ma właściwe majoranty.
- Dokładna całka po pierścieniu: nv_n(b^(n-p)-a^(n-p))/(n-p) przy p≠n, nv_n log(b/a) przy p=n. Dla poprzedniej funkcji całka 3v_3=4π. Usunięto nieaktualną zapowiedź wyprowadzenia v_3 i dodano odsyłacz do wcześniejszego AM2-30 (commit 3f69d91c2870f974485cb59aaef558f689ce6019).
- Przypadek logarytmiczny: podstawienia t=log(1/r), t=log r prowadzą do całki t^(-q) od 1 do nieskończoności. Próg q>1, wynik nv_n/(q-1), dla q=1 rozbieżność log-log.
- Osobliwości poprzeczne: próg p<kowymiar; w R³ odpowiednio 3, 2 i 1 dla punktu, osi, płaszczyzny. Nie wolno wnioskować z samej miary zero.
- Asymetryczne odcięcie w zerze: dodatnia i ujemna część mają nieskończone całki; c=nv_n/2, wynik c log(β/α). Wybór β=exp(L/c), α=1 daje L. Wariant zwartych zbiorów Jordana zachowuje wynik przez zniesienie wspólnego składnika c log(1-ε); brzegi zerowe i ograniczoność zapewniają całkowalność Riemanna na każdym odcięciu.
- Asymetryczne odcięcie w nieskończoności: analogicznie c log(α/β); α=exp(L/c), β=1. Funkcja ograniczona, ale wynik zależy od wyczerpania.

Konstrukcje: niezależna kontrola dwóch błędów odcięcia przez bezwzględną ciągłość całki i DCT. Wkład dyadycznej warstwy rzędu r^(n-p); wykres dla p=n-1 i p=n przedstawia 2^(-j) i 1. Prostowanie lokalnego wykresu T(u,v)=(u,g(u)+v), det DT=1, odległość porównywalna z normą v, próg p<n-k. Zwartość daje skończone pokrycie lokalne, bez wniosku o nieskończoności. Cztery rysunki: rosnące pierścienie, wkłady warstw, trzy kowymiarowe otoczenia, asymetryczne odcięcie; zgodność parametrów i interpretacji. Listing kostkowych otoczeń daje 8r³,8r²,8r, rozróżnia normę supremum od euklidesowej; sprawdzono widoczność stanów i wzór tytułu na poziomie źródła. Etykiety AM1-31, ME-02, ME-04, ME-07, ME-08, GMT-03 i AM2-30 potwierdzone.

## AM2-32 — 07af47da4b4b335537959cc34751f5794e7e550d

Jedenaście formalnych przykładów:
- F(t)=t+t³/2: poprawny rozkład przyrostu dla h dodatniego i ujemnego; pochodna 1+3t²/2 jako t²/2+1+t².
- Radialna całka z exp(-ar-b): v_n n! exp(-b)a^(-n); majoranty r^j exp(-a_0 r), momenty nv_n exp(-b)(n+j-1)!/a^(n+j).
- Parametr w osobliwości: nv_n/(n-p) dla p<n; logarytmiczne momenty nv_n j!/(n-p)^(j+1). Majoranta z b<n po podstawieniu log(1/r) całkowalna.
- Uciekający gładki nośnik |t|ψ(x-e_1/t): lokalnie identycznie zero przy (0,x_0), całka |t| nie ma pochodnej w zerze. Rozłączne kule o środkach 3je_1 i dolne oszacowanie c/(3j) dowodzą braku wspólnej całkowalnej majoranty także z wyjątkami zależnymi od j.
- Koncentracja η(x/|t|) na (0,1): wspólna ograniczona majoranta istnieje, funkcja gładka na otwartej dziedzinie, całka |t|; majoranta funkcji nie zastępuje majoranty pochodnych.
- Wędrujące przedziały dyadyczne: miara 2^(-m) dąży do zera, brak punktowej zbieżności wskaźników w [0,1); bezwzględna ciągłość całki daje zbieżność całek dowolnej funkcji całkowalnej.
- Ruchoma kula: punktowa zbieżność wskaźników poza sferą miary zero; lokalnie wspólna zwarta kula i ograniczenie u dają DCT.
- Moment drugiego rzędu: v_n r^n||c||²+nv_n r^(n+2)/(n+2); symetria zeruje część liniową, gradient 2v_n r^n c, hesjan 2v_n r^n I.
- Gęstość stała a(t): pochodna a'v_n r^n+a nv_n r^(n-1)r'; środek nie wpływa na objętość.
- Radialna reguła Leibniza: składnik brzegowy nv_n ρ^(n-1)h(t,ρ)ρ' i całka z ∂_t h po kuli; poprawne założenia lokalnej ograniczoności promienia i ciągłości.
- Kontrola ogonów uciekającego nośnika: dla R>2 i |t|≥1/(R-1) nośnik mieści się w kostce, inaczej całkowita masa <1/(R-1); jednostajne ogony zapewniają ciągłość, nie różniczkowalność.

Konstrukcje: rozkład różnicy po części wspólnej, dodanej i usuniętej; twierdzenie o wartości średniej kontroluje ilorazy różnicowe przy wspólnej majorancie pochodnych. Dla Φ=c+ru pole prędkości c'+(r'/r)(x-c), dywergencja nr'/r; właściwe powiązanie ze wzorem transportowym. Rysunki: dla t=1,h=1/4 górne wysokości 2.25 i 2.5625, trójkąt zmiany gęstości i trapez zmiany dziedziny; schemat nośników 2,4,7 i wysokości proporcjonalne do 1/2,1/4,1/7; koła z częścią wspólną i różnicami zbiorów. Potwierdzono etykiety AM1-29, AM1-32, ME-04, ME-11 i AM2-40.

## AM2-33 — a26108f3d7d9223e77efdc4387940136e7551685

Dziewięć formalnych przykładów:
- Ostrosłup i stożek: przekrój (1-z/H)D+(z/H)p, pole A(1-z/H)², objętość AH/3 niezależna od p.
- Bryła Steinmetza: przekrój kwadrat o boku 2sqrt(R²-z²), całka 4(R²-z²) od -R do R daje 16R³/3.
- Gęstość x^(-2) na [1,∞): masa 1 i nieskończony moment pierwszy, brak skończonego środka masy.
- Półkula pełna: masa 2πR³/3, moment πR⁴/4, c_z=3R/8. Rysunek dla R=1, z=.6 i promienia przekroju .8, środek .375 poprawny.
- Trójkąt o gęstości 1+x: masa 2/3, momenty 1/4 i 5/24, środek (3/8,5/16).
- Walec jednorodny: J_z=MR²/2, moment z²=MH²/12, J_x=J_y=M(R²/4+H²/12); pozadiagonalne składniki znikają przez symetrię.
- Kula jednorodna: moment radialny 3MR²/5, moment względem osi 2MR²/5, przesunięcie osi dodaje Md².
- Gęstość Gaussa: masa (π/a)^(n/2), całkowalna majoranta pochodnej, moment radialny nM/(2a), moment każdej współrzędnej M/(2a), moment względem osi (n-1)M/(2a).
- Torus R>a: pole πa² i środek podstawy w odległości R, Pappus daje 2π²Ra².

Etykiety AM1-33 oraz przywołane przykłady AM2-30 potwierdzone. Nie stwierdzono konieczności rozszerzania zestawu.

## Wynik

26/26 formalnych przykładów spełnia merytoryczne wymagania E3. Jedna korekta odsyłacza AM2-31, bez zmian obliczeń i konstrukcji. Porównano pełne źródło przed i po korekcie: jedyną zmianą jest zastąpienie nieaktualnej zapowiedzi obliczenia v_3 odsyłaczem do AM2-30. Zależność AM2-30 od twierdzenia o całkach radialnych pozostaje merytorycznie niezmieniona; w rejestrze zaktualizowano blob tej zależności. Bez dodatkowej stabilizacji przykładów. CI, finalny PDF i działanie interakcji pozostają niepotwierdzone.
