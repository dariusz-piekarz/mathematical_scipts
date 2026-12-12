# DA-10 — pierwsza stabilizacja teorii i niezależny audyt przykładów

2026-12-08. Szkic 229900dd337ee902eab58ceb6a691c7e476d272a. DA-02 70b4f9096006590df3196ad5151792cabf5f5bb6, AA-12 3b434de8c555b8ed7c86141e4f25947a94a77f74. Wszystkie trzy bloby zgodne z audytem naprawczym. TeX niezmieniony.

## Pierwsza stabilizacja — 10 dowodów
1. Wielozmiennowy lemat o separancie: wzór DA-02 rozdziela składnik od zmiennej wiodącej, a zachowanie porządku przez D daje ścisłą nierówność dla pochodnych zmiennych niższych. W kroku indukcyjnym DS_A ma zmienne najwyżej Du_A, które są niższe od D^{k+1}u_A dla k≥1. Niezerowość d_A I_A w charakterystyce zero gwarantuje rzeczywisty stopień 1.
2. Pseudodzielenie: aktualizacja Q,r,N zachowuje tożsamość, najwyższy składnik znika, a pozostałe mają niższy stopień. Dla g stopnia 0 pojedynczy krok nie musi kończyć algorytmu, lecz ograniczenie deg f+1 wystarcza. Przypadek f=0 oraz deg f<deg g poprawny.
3. Skończoność autoredukcji: wspólna zmienna wiodąca wymusza sprzeczne nierówności stopni, a dwa różne rzędy tej samej rodziny pochodnych naruszają częściową redukcję. Stąd s≤m.
4. Redukcja: niezmiennik Mf-g należy do ideału różniczkowego także po mnożeniu przez separant i odjęciu wielokrotności pochodnej A_i. Największa zabroniona zmienna ściśle maleje w porządku o skończonych zbiorach poprzedników. W drugiej fazie autoredukcja zapewnia brak właściwych pochodnych wszystkich zmiennych wiodących w dzielnikach i ich współczynnikach wiodących; stopień względem każdej większej zmiennej nie może wzrosnąć przy odejmowaniu i mnożeniu przez wielomiany od niej niezależne. M jest iloczynem nieujemnych potęg czynników, uzupełnienie wykładników daje LM=H^N; Lr nie musi być zredukowane. Przypadek zbioru pustego i f=0 poprawny.
5. Minimalna ranga: dobrze uporządkowane rangi pojedyncze i ograniczona długość ciągów dają minimum przez wybór kolejnego najmniejszego elementu w rodzinie o ustalonym prefiksie, z preferencją przedłużenia. Nie jest to algorytm efektywny dla dowolnej rodziny.
6. Kryterium charakterystyczności: właściwy ideał nie zawiera niezerowego współczynnika z K. Zredukowany f nie może mieć tej samej rangi co A_i. Początkowy odcinek o mniejszych rangach jest zredukowany względem f i na odwrót. W przeciwnym kierunku pierwszy element konkurencyjnego ciągu o mniejszej randze jest zredukowany względem poprzednich elementów dzięki zgodności rang, względem dalszych dzięki mniejszej randze. Argument obejmuje zbiór pusty.
7. Współczynniki wiodące i separanty są niezerowe i mają stopnie niższe od d_A; operacje wyodrębnienia współczynnika i formalnej pochodnej nie zwiększają innych stopni ani nie wprowadzają zmiennych. Brak ich w ideale wynika z kryterium charakterystyczności.
8. Różniczkowość nasycenia: AA-12 zapewnia własność ideału dla zbioru potęg niezerowego H; po zróżniczkowaniu H^N f i pomnożeniu przez H składnik N(DH)H^N f należy do J, więc H^{N+1}Df należy do J. N=0 bezpośrednio.
9. Przedstawienie pierwszego ideału: H poza p na mocy pierwszości i wyniku 7. Redukcja f∈p daje r∈p, a charakterystyczność r=0; uzupełnienie potęg daje przynależność do nasycenia. Odwrotny kierunek korzysta z pierwszości. Dla p=0, H=1.
10. Test przynależności: zerowość dowolnej reszty uzyskanej procedurą jest równoważna przynależności do zadanego pierwszego ideału. Nie wymaga jednoznaczności reszty ani wyznaczania charakterystycznego zbioru dla dowolnego ideału.

Wynik 10/10 PASS; 6/6 sekcji odczytanych.

## Niezależny audyt rachunkowy
Uruchomiono w kontenerze Python/SymPy 30 dokładnych asercji. Pierwsze uruchomienie zatrzymało się na błędnym założeniu testu, że sympy.pdiv stosuje minimalną liczbę kroków: pdiv uzupełnia wykładnik do deg(f)-deg(g)+1. Skorygowano test, nie tekst. Ponowny przebieg 30/30 PASS, rozkład 3,3,4,7,3,4,6.

1. Obliczono bezpośrednio D A i D² A przy pomocy funkcji symbolicznych y(x),z(x), oraz formalną pochodną względem z'. Trzy tożsamości zgodne.
2. sympy.pdiv(t²+y,yt−1,t) daje Q=yt+1, r=1+y³, sprawdzono y²f=Qg+r. Trzy asercje.
3. Zweryfikowano relację 2y'f−DA=r, rozwiązanie zerowe oraz podstawienie a=x²/4, dla którego a'^2=a i a''+a=(1+2a)/2. Cztery asercje.
4. Dla A=yt²−1, f=v+t², DA=t³+2ytv, pierwsze pdiv daje Q=1, g=(2y−1)t³. Drugie pdiv zwraca Q=y(2y−1)t, resztę y(2y−1)t (dodatkowy czynnik y z konwencji stałego wykładnika). Tekst stosuje pojedynczy krok i otrzymuje r=(2y−1)t; sprawdzono dokładnie tożsamość 2y²tf−r=yDA+(2y−1)tA. Niezależnie a=(3x/2)^(2/3) dla x>0 spełnia a(a')²=1 oraz a''+(a')²=(2a−1)/(2a²). Siedem asercji.
5. Bezpośrednie różniczkowanie potwierdza świadectwo przynależności z''−4z. Baza Gröbnera skończonego ideału (Z−Y²,Z1−2YT,Z2−2T²−2YV,T−Y,V−T) względem Z2,Z1,Z,V,T,Y daje resztę 0 dla Z2−4Z oraz 4Y²+Y dla Z2+Y. Trzy asercje.
6. Baza Gröbnera ideału (Y(T−1),T(T−1)+YV,UY−1) w skończonym pierścieniu daje reszty 0 dla T−1,V. Dodatkowo podstawienie Y=T=0 zeruje A, lecz T−1=−1. Cztery asercje.
7. Baza Gröbnera (Y²−1,2YT,2T²+2YV) daje reszty 0 dla T,V i (Y−1)(Y+1), niezerowe Y−1 i Y+1 oraz resztę 1 dla 2Y(Y/2). Sześć asercji.

Testy skończonych pierścieni potwierdzają konkretne obliczenia, nie zastępują dowodów dotyczących całego nieskończonego pierścienia różniczkowego. Przykłady 7/7 PASS w pierwszym audycie rachunkowym.

## Stan
TeX bez zmian. Szkic nie jest jeszcze zintegrowany z aktywnym skryptem; CI/PDF, E3/DG-01 formalne otwarte. Następnie druga stabilizacja teorii i sceptyczny odbiór przykładów.
