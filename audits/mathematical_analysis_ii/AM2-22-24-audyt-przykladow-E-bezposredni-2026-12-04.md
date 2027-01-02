# AM2-22–24 — bezpośredni odbiór przykładów (04.12.2026)

Zakres: 13 formalnych przykładów, dodatkowe konstrukcje, matematyczna kontrola źródeł wizualizacji i wskazanych etykiet. Nie jest to pełny ponowny audyt dowodów ani odbiór techniczny PDF.

## AM2-22 — ade47f5eb33875c9e4809c6000c8951007234812

Trzy formalne przykłady:
- Sfera: D_yF=2y, dodatnia gałąź sqrt(1-||x||²), Dφ(x)h=-<x,h>/φ(x), D²φ(x)[h,k]=-<h,k>/φ(x)-<x,h><x,k>/φ(x)^3. W zerze Hessian -I, płaszczyzna styczna y=1 i poprawna reszta Peana. Przy równiku dwie gałęzie ±sqrt(2ε-ε²) nad tym samym punktem wykluczają wykres tej współrzędnej; inna współrzędna ma niezerową pochodną częściową.
- y²-x=0: dwa rozwiązania dla małego x>0 i brak dla x<0. (y-x)^3=0: globalny gładki wykres mimo zerowej pochodnej względem y. Poprawnie rozróżniono wystarczalność i konieczność założenia.
- F(t,u)=u-tKu-b: reszta -sKh jest kwadratowa, DF=(I-tK)h-sKu, D²F=-sKk-rKh. Dla t=0 pochodne rozwiązania Kb i 2K²b; dla |t| ||K||<1 szereg Neumanna w normie operatorowej daje jedyne rozwiązanie w E. Uwzględniono przestrzeń zerową.

Konstrukcje i wizualizacje:
- Sfera: punkt (sin a,0,cos a), kierunki styczne (cos a,0,-sin a) i (0,1,0) ortogonalne do normalnej; wartość 2cos a zgodna z D_zF.
- Dwutorus: q=x⁴-x²+y² ma wartości krytyczne 0 i -1/4. Dla H=q²+z²/4-.03 gradient nie znika na H=0: gdy z=0, q=±sqrt(.03) nie jest wartością krytyczną. Obszar pomiędzy poziomicami ma dwa otwory, podwojenie daje powierzchnię rodzaju 2. Przekroje regularne q=±sqrt(.03-h²/4), krytyczne wysokości ±sqrt(.12). Na regularnej poziomicy ekstremum x wymaga y=0. Rozwiązanie równania x⁴-x²=c daje dodatnie końce 0.4721027830, 0.8815435113 i 1.0726332755 dla h=0, zgodne z sześcioma punktami oznaczonymi w źródle. Sprawdzono algorytm przekrojów i wzór pola skalarnego siatki, nie renderowano tysięcy trójkątów ani nie uruchamiano HTML.
- Etykiety RTPC-18 thm:implicit15 i ex:implicit-operator15 istnieją.

## AM2-23 — 730c9ab4e3075d44f0f80aba2f023931f53bdfa6

Dwa formalne przykłady:
- f(x,y,z)=z-x²-y²: DF=l-2xh-2yk, reszta -h²-k², surjektywność przez kierunek z. Paraboloidy jako poziomice; globalna zmiana współrzędnych (z-x²-y²,x,y) i jej jawna odwrotność prawidłowe.
- f(x,y)=(x,y²): Jacobian diag(1,2y); rząd 1 dla y=0 i 2 poza osią, brak normalnej postaci stałego rzędu. Reszta (0,k²) kwadratowa.

Nieoznaczone konstrukcje: na l²×R dla f(u,t)=(u,t²) obrazy pochodnych są izomorficzne, ale wymiar jądra zmienia się z 1 na 0. Izomorfizm przez przesunięcie współrzędnych i oszacowania norm poprawne; reguła łańcuchowa zachowuje wymiar jądra. Rodzina G_a(x,y)=(x,y(a+x²+y²),y²) ma poprawny Jacobian; pierwsza kolumna ma pierwszą współrzędną 1, druga znika dokładnie gdy a=x=y=0 dla a≥0. Rysunki dla a=0,1 i listing parametryczny zgodne ze wzorami, zakres osi obejmuje przedstawiony kwadrat. Etykiety DG-01 i FA-11 istnieją.

## AM2-24 — 9a32bf18a7a1065cc2a21b44fe07492e41558541

Osiem formalnych przykładów:
- exp(-1/x²) przedłużona przez zero: rekurencja P_(j+1)=-t²P'_j+2t³P_j, każde t^m exp(-t²) dąży do zera. Indukcja daje wszystkie pochodne w zerze równe zero oraz ich ciągłość. Funkcja dodatnia poza zerem nie jest analityczna. Porównano wszystkie 161 współrzędnych wykresu z exp(-1/x²): maksymalny błąd 4.985e-9 zgodny z zaokrągleniem do 8 miejsc dziesiętnych.
- x²y²/(x²+y²): na prostych przez zero wielomian stopnia 2, poza zerem funkcja wymierna; ograniczenie f≤||h||²/4 i pochodne 2xy⁴/(x²+y²)², 2yx⁴/(x²+y²)² dają C¹. Jednorodność i wartości na osiach oraz przekątnych wykluczają kwadratowy wielomian Taylora, więc brak D²f(0).
- 1/(1+x²): analityczna na R, lecz szereg w zerze o promieniu 1. Sprawdzona etykieta AM2-11 ex:power-log-arctan.
- Identyczność: f(x,y)=x ma nieizolowane zera bez tożsamościowego zerowania, funkcja stała 0 i 1 na dwóch składowych pokazuje konieczność spójności.
- y-y²-x=0: D_yF(0,0)=1, rekurencja a_j=sum a_i a_(j-i) daje 1,1,2,5; gałąź (1-sqrt(1-4x))/2 odpowiada g(0)=0. Zbieżność wynika z twierdzenia, a nie formalnej rekurencji.
- x+x³: dodatnia pochodna i granice ±∞ dają bijekcję, odwrotność analityczna i nieparzysta. Współczynniki 1,-1,3 oraz oszacowanie ogona O(y^7) poprawne.
- x³: analityczna bijekcja, odwrotność nie ma skończonej pochodnej w zerze; iloraz |y|^(-2/3).
- sqrt(x²+1/j): analityczność przez dodatni argument pierwiastka, jednostajny błąd względem |x| ≤1/sqrt(j); brak analityczności granicy.

Sprawdzono także etykiety Taylora i Schwarza, ME-04 ch:lebesgue. Konstrukcja pokrycia zbioru zer przez regularne poziomice pochodnych i oszacowanie objętości pokrycia wykresu są zgodne z przedstawionym argumentem.

## Wynik

13/13 formalnych przykładów spełnia merytoryczne wymagania E3. Nie stwierdzono konieczności zmian ani dodatkowych przykładów; bez stabilizacji. Odbiór techniczny CI, PDF i wykonania wizualizacji pozostaje niepotwierdzony.
