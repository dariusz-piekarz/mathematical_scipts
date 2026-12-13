# AZ1-14 — sceptyczny odbiór przykładów (1+1)

Źródło 83e42709cd35b5bf7ae58f3d12383da12ad61dbe, identyczne z pierwszym odbiorem. Wynik 4/4; wszystkie przykłady zachowane bez zmian.

## Niezależne rachunki
1. Usuwalność: dla f(z)=(exp z-1-z)/z² alternatywnie H(z)=exp z-1-z ma H(0)=H'(0)=0 i H''(0)=1, więc lokalny rozkład przy zerze daje czynnik z² i wartość przedłużenia H''(0)/2!=1/2. Sprawdzono symbolicznym rozwinięciem SymPy: 1/2+z/6+z²/24+z³/120+z⁴/720+O(z⁵), granica 1/2. Wzór ogólny 1/(j+2)! jest zgodny z szeregiem wykładniczej; promień nieskończony z kryterium ilorazowego. Brak przypisywania wartości f(0) funkcji na kole nakłutym.
2. Biegun: po podstawieniu t=z-1 symboliczne rozwinięcie ((1+t)²-1)/t⁴ daje t^(-2)+2t^(-3), granica t³f=2. Niezależnie szereg odwrotności przez SymPy daje t³/2-t⁴/4+O(t⁵), potwierdza krotność 3. Dziedzina |t|<1/2 gwarantuje |2+t|>3/2, zatem odwrotność określona na całym kole nakłutym, przedłużenie na pełnym. Rząd nie zależy od nieskróconego mianownika.
3. exp(1/z): dla x_n=1/n i y_n=-1/n wartości odpowiednio e^n i e^-n; odległość sferyczna pierwszej od ∞ wynosi (1+e^(2n))^(-1/2), drugiej od 0 wynosi e^-n/√(1+e^(-2n)), obie dążą do zera. Dla dowolnego w≠0 i b z exp b=w nierówność |b+2πin|≥2πn-|b| zapewnia od pewnego miejsca poprawność i przynależność do koła nakłutego, a okresowość daje w. Pomijana wartość 0 jest wartością skupienia. Wykładnicza nigdzie nie znika; brak sprzeczności z gęstością.
4. sin(1/z): u_n=1/(nπ) ma moduł <1 dla n≥1; v_n=i/(n+1) ma moduł ≤1/2. Odwrotność v_n to -i(n+1); SymPy potwierdza sin(-i(n+1))=-i sinh(n+1), czyli -i(e^(n+1)-e^(-n-1))/2. Wzdłuż u_n wartości dokładnie 0, więc moduł nie dąży do ∞, natomiast wzdłuż v_n rośnie bez ograniczenia. Oba ciągi dążą do 0, stąd nieograniczoność w każdym nakłutym otoczeniu. Alternatywnie szereg sin(1/z) ma nieskończenie wiele niezerowych współczynników ujemnych (-1)^k/(2k+1)! przy potęgach -(2k+1). Klasyfikacja istotna.

Obliczenia symboliczne są kontrolą pomocniczą, nie zastępują dowodów. Wszystkie cztery przykłady przeszły odbiór 1+1, R3/S3 bez nowych defektów. Formalny E3 jeszcze nie nadany; brak aktywacji, kompilacji, zmian ITER6.
