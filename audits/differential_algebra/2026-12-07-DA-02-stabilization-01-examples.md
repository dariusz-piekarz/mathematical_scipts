# DA-02 — pierwsza stabilizacja i czysty audyt przykładów, 07.12.2026

Zakres: projekt rozdziału Pierścienie i wielomiany różniczkowe.
Źródło: drafts/pl/differential_algebra/02-pierscienie-i-wielomiany-rozniczkowe.tex.
Blob początkowy 272f666040cd42ef974b68748058cc3e0be85a5c; końcowy 70b4f9096006590df3196ad5151792cabf5f5bb6.
Przed czystym odczytem doprecyzowano istniejące przykłady 3 i 6 (odsyłacz do pierwiastnika ideału, jawne m=1, dobre określenie odwzorowania na ilorazie, odsyłacz do własności uniwersalnej), bez zmiany danych ani wyników; poprawiono interpunkcję. Poniższe wyniki odnoszą się do końcowego blobu, bez dalszych poprawek. Dowody i twierdzenia zachowane.

## Pierwsza stabilizacja teorii (1/2)
1. Derywacja: addytywność i reguła Leibniza wystarczają do D1=0 również w pierścieniu zerowym i charakterystyce dodatniej. Podpierścień stałych zawiera zero i jedynkę, jest zamknięty na różnicę i iloczyn. Nie zakłada się liniowości nad całym R.
2. Generowanie: skończona suma wielokrotności iterowanych pochodnych jest zamknięta na D; minimalność w obie strony, także A puste. D na klasach reszt nie zależy od reprezentanta dzięki D(I) zawartemu w I. Działa również dla I=R; jedyność przez surjekcję. Jądro jest zwykłym ideałem (AA-09) i jest zachowywane przez D.
3. Pierwiastek: dla n=1 argument pozostaje poprawny. W indukcji wielomianowej współczynniki całkowite są stałe; po n różniczkowaniach n czynników tylko układ wszystkich indeksów równych 1 nie zawiera czynnika a. Pozostałe wyrazy leżą w (a), a ten ideał zawiera się w pierwiastniku. N! odwracalne nad Q, a pierwiastek jest radykalny na mocy AA-12. Lokalizacja: z rv=us i vDr+rDv=sDu+uDs różnica liczników po sprowadzeniu do wspólnego mianownika jest (su-rv)(vDs+sDv)=0. Dla iloczynu i sumy zastosowano zwykły rachunek ułamków z niezerowymi mianownikami; rozszerzenie D i jedyność wynikają z D1=0 oraz wzoru na odwrotność.
4. Własność uniwersalna: każdy wielomian ma skończony nośnik zmiennych; formalna pochodna dla wykładnika zero jest zerem. Zarówno część współczynnikowa, jak i suma po zmiennych spełniają regułę iloczynu. Zgodność podstawień na skończonych etapach wynika z ich jednoznaczności. Komutację z D na generatorach rozszerza addytywność i reguła Leibniza; wymuszone obrazy wszystkich iterowanych pochodnych zapewniają jedyność.
5. Separant: dla r=0 suma w Q_1 jest pusta; dla k>=1 indeksy w DS_P nie przekraczają r+1, a w DQ_k nie przekraczają r+k. Współczynnik najwyższej zmiennej jest niezerowy w charakterystyce 0 i niezależny od tej zmiennej. Nie użyto dzielenia przez separant.
6. Jądro podstawienia: homomorfizm różniczkowy jest unitalny, więc jądro jest właściwe, a brak dzielników zera w L daje pierwszość. Jeśli punkt zeruje A, zeruje wszystkie generatory [A] i każdą ich skończoną kombinację; pierwiastnik nie dodaje ograniczeń w ciele. Odwrotne zawierania wynikają z inkluzji ideałów. Przypadki A puste i [A] cały pierścień są zgodne.

Wynik: 6/6 sekcji, 6/6 dowodów, pierwszy czysty odczyt na końcowym blobie. Druga stabilizacja i sceptyczny odbiór pozostają otwarte.

## Jednorazowy czysty audyt rachunkowy przykładów (1+1)
1. Pochodna wielomianu: współczynnik przy x^(j-1) jest j*a_j. W Q i Z mnożenie przez dodatnie j jest różnowartościowe, więc dokładnie stałe wielomiany mają pochodną 0. Z nie jest ciałem (2 nie jest odwracalne).
2. D=d/dx: D(x)=1, więc różniczkowy ideał zawierający x zawiera jedynkę. D=x*d/dx: D(x²q)=x(2xq+x²q')=x²(2q+xq'); x nie może być wielokrotnością x² przez stopień. Przykład poprawny.
3. W F_p[x]: D(x^p q)=p*x^(p-1)q+x^pDq=x^pDq. Pierwiastek (x^p) to (x) na podstawie AA-12 dla p>=2; bezpośrednio, jeśli x^p dzieli f^n, to f(0)^n=0, stąd f(0)=0; odwrotnie f=xg daje f^p=x^pg^p. D(x)=1 nie należy do (x). Kontrprzykład poprawny.
4. D((y')²-xy)=2y'y''-y-xy'. Dla a=x², a'=2x i a''=2, P(a)=4x²-x³, DP(a)=2(2x)2-x²-x(2x)=8x-3x². Pochodna P(a) daje ten sam wynik.
5. P=(y')²-y ma rząd 1, stopień 2 i współczynnik wiodący 1. S=2y'; DP=2y'y''-y'; D²P=2(y'')²+2y'y'''-y''. Dla a=0 wszystkie iterowane pochodne są zerowe, więc P(a)=S(a)=0.
6. D^j(y'-y)=y^(j+1)-y^j przez indukcję. Derywacja na K[t] działa na iloczynie jednomianów c t^j oraz d t^k przez D(cd)+(j+k)cd=(Dc+jc)d+c(Dd+kd). Dt=t, wszystkie obrazy generatorów y^j są t. Mapy ilorazu i K[t] wzajemnie odwrotne na współczynnikach i generatorach, iloraz jest dziedziną. Dla niezerowych P_0,Q_0 stopień niezerowej lewej strony równania P_0'Q_0-P_0Q_0'=P_0Q_0 jest co najwyżej deg P_0+deg Q_0-1; gdy lewa strona jest zerowa, prawa nie jest zerowa. Brak niezerowego rozwiązania wymiernego; t w K(t) jest niezerowym rozwiązaniem.

Wynik: 6/6 przykładów po czystym odczycie, rachunki sprawdzone raz; nie powtarzać w kolejnych fazach bez zmiany lub konkretnej wątpliwości. Sceptyczny odbiór 0/6.

## Zależności i technika
- DA-01: 88b323410312d10d60d9fd39bf99ce2b6f4002b7
- AA-09: ee2571b14268c5b02146afc91da7cea83eb03fa7
- AA-11: 2f2acd42686a863c26294c0dcdf44ccad76a0954
- AA-12: 3b434de8c555b8ed7c86141e4f25947a94a77f74

Wszystkie zależności zgodne z raportem naprawczym. 16/16 unikalnych etykiet, 15/15 różnych celów odsyłaczy w lokalnych źródłach i źródłach zależnych; środowiska zbilansowane. Prefiks AA- wymaga importu przy integracji. Nie wykonano migracji, CI, PDF ani formalnego E3/DG-01. Aktywne rejestry dotyczą nadal dotychczasowego DA-02 (twierdzenia Liouville'a), dlatego nie przypisano im wyników szkicu.

Następnie: drugi czysty odczyt teorii, bez powtarzania rachunków przykładów, oraz odrębny sceptyczny odbiór przykładów.
