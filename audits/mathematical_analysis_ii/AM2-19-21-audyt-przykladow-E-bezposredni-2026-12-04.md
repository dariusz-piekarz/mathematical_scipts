# AM2-19–21 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 12 formalnych przykładów, konstrukcje w tekście, źródła wizualizacji, etykiety odsyłaczy między skryptami. Nie jest to pełny ponowny audyt dowodów ani odbiór PDF.

## AM2-19 — 6e3f1da7166066f7b1032c9ca5394c435dd71d61

Brak środowisk przyklad; konstrukcje nieoznaczone:
- sqrt((x_1-p_1)^2+m^(-2))v: jednostajna zbieżność do modułu i zerowe pochodne w p; granica nieróżniczkowalna. Funkcje m^(-1)sin(m(x_1-p_1))v mają pochodne w p normy 1 pomimo jednostajnej zbieżności do 0.
- (1-t)^2 sin(1/(1-t)): pochodna ograniczona, na ciągach przy prawym brzegu wartości ±1, bez ciągłego przedłużenia pochodnej. Konstrukcja z AM1-22 przez k-1 całkowań zachowuje rozdzielenie pochodnych rzędu k.
- Rozkład na współrzędne i utożsamienie przestrzeni operatorowych: oszacowania norm poprawne. x^m: na [-r,r] pochodna rzędu j ograniczona przez m^j r^(m-j), supremum na (-1,1) pozostaje 1.
- Funkcje o nośniku poza K_M i rodzina cosinusów na kostce ilustrują nienormowalność: pochodna rzędu M+1 w zerze ma normę cl.
- |x_1|v jest Lipschitzowska, ale nie jest różniczkowalna na x_1=0. Rozłączne garby r_m^(k+alpha) phi((z-x_m)/r_m): pochodne do k ciągłe w zerze, skalowanie zachowuje iloraz Höldera; oszacowanie 2M dla różnych przedziałów oraz rozdzielenie rodziny binarnej poprawne.
- t_+^(k+alpha)v: k-ta pochodna ma współczynnik iloczynu (alpha+j); na parze 0,re_1 iloraz Höldera równy tej dodatniej stałej. Dla alpha=1 małe ilorazy wymuszają stałość, zaś x_1^(k+1)v jest gładka.
- Garby skupiające się przy brzegu otwartej kostki z amplitudą r_m^k zachowują ograniczoność pochodnych i rozdzielenie. Funkcje stałe o wartościach w nieskończenie wymiarowej przestrzeni wartości obalają zwartość zanurzeń; pojedyncze garby obalają zwartość identyczności.
- Niezerowa funkcja stała na otwartej kostce nie należy do C_0; exp(-x²)v należy do C_0(R,F), lecz nie do C_c. W l^infty ciągi binarne są 1-rozdzielone, w L^infty(J) funkcje charakterystyczne [a,t] również. Przybliżanie funkcji prostych za pomocą przedziałów wymiernych z kontrolą miary różnicy symetrycznej poprawne.
- Etykiety AM1-22, DT-01, PDE-09 i PDE-16, OP-04, RTPC-03, FA-12 istnieją. Poprawiono wskazanie AF 29 na OP 04 zgodnie z istniejącym atlasref (2b3dec7ebd8c0b5a57d43fbcc19a030c54f8dc76). Bez zmian przykładów.

## AM2-20 — 1cb06e9d73e1ab9b84b54e03954380d5ae08c250

Sześć formalnych przykładów:
- Dodatnia określoność bez koercywności: forma sumy h_n²/n dodatnia dla h≠0, na e_n wartość 1/n. Dla e_n/n funkcjonał ma wartość -1/(2n³), brak minimum.
- x²+y⁴, x²-y⁴, x²: gradienty w zerze zerowe, Hessiany diag(2,0), odpowiednio ścisłe minimum, siodło, minimum nieścisłe.
- (y-x²)(y-2x²): gradient i Hessian poprawne; na każdej ustalonej prostej minimum ścisłe, na y=3x²/2 wartość -x⁴/4; na osi y wartości dodatnie.
- x⁴+y⁴: 4t³ ściśle rosnąca; ścisła wypukłość sumy mimo zerowej macierzy Hessego.
- (x+1)² na [0,infty): 2-silna wypukłość, jedyne minimum na brzegu i nierówność wariacyjna 2y≥0 mimo f'(0)=2.
- Funkcjonał kwadratowy z ograniczonym samosprzężonym koercywnym A: reszta ≤||A||||h||²/2, Df(x)h=<Ax-b,h>, D²f(x)[k,h]=<Ak,h>. Silna wypukłość daje minimizator i równanie Ap=b.

Dodatkowe konstrukcje: kryterium Hessianu w dwóch wymiarach przez dopełnienie kwadratu; silna wypukłość bez osiągania infimum na otwartym przedziale. Źródła dwóch wizualizacji: rodzina (ax²+by²)/2 i powierzchnia siodłowa z krzywymi y=cx², wysokość (c-1)(c-2)x⁴; poprawna parametryzacja powiększenia. Etykiety RTPC-18, FSG-04 i AM1-25 istnieją.

## AM2-21 — 3e51cfbd4e69847b85fac72f41dd2168cf954015

Sześć formalnych przykładów:
- (x_1+x_2²,x_2+x_1²): determinant 1-4x_1x_2; Dg(0)=I, D²g(0)=-D²f(0), przybliżenie odwrotności (y_1-y_2²,y_2-y_1²)+o(||y||²).
- (x,y+x²): determinant 1, jawna obustronna odwrotność (u,v-u²), pionowe proste zachowane, poziome przechodzą w parabole. Rysunki siatki i dwóch składowych, wzory rodziny z parametrem a zgodne z konstrukcją.
- (exp(s)cos(t),exp(s)sin(t)): determinant exp(2s), okresowość; ograniczenie do pasa (-pi/2,pi/2) ma obraz u>0, wzór odwrotności i oba wiersze Jacobiego poprawne.
- x³: ciągła odwrotność z ilorazem |y|^(-2/3), bez skończonej pochodnej w zerze.
- x+2x²sin(1/x): f'(0)=1, pochodna na ciągach 1/(2pi n) i 1/((2n+1)pi) wynosi -1 i 3. Sprzeczność z monotonicznością ciągłej iniekcji na przedziale wyklucza lokalną iniektywność.
- f(x)=x+||x||²v w H: Df(x)h=h+2<x,h>v, D²f=2<k,h>v; na kuli r=1/(4||v||) norma perturbacji ≤1/2, odwrotność Lipschitzowska ze stałą ≤2; punkt -v/||v||² ma ten sam obraz co 0.

Sprawdzono źródła dwóch wizualizacji statycznych i listingu, etykiety RTPC-18 istnieją.

## Wynik

12/12 formalnych przykładów oraz wskazane konstrukcje nieoznaczone spełniają merytoryczne wymagania E3. Brak potrzeby nowych przykładów i dodatkowej stabilizacji przykładów; jedyna zmiana to wskazanie rozdziału przy prawidłowej etykiecie w AM2-19. Odbiór techniczny (CI, PDF, uruchomienie interakcji) pozostaje niepotwierdzony. Kontrola rysunków dotyczy źródeł i wzorów, nie renderowania.
