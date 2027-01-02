# DA-10 — druga stabilizacja teorii i sceptyczny odbiór przykładów

2026-12-08. Źródło szkicu 229900dd337ee902eab58ceb6a691c7e476d272a, DA-02 70b4f9096006590df3196ad5151792cabf5f5bb6, AA-12 3b434de8c555b8ed7c86141e4f25947a94a77f74. Wszystkie trzy bloby zgodne z pierwszą stabilizacją. TeX niezmieniony.

## Druga stabilizacja (10/10)
1. Lemat o separancie: także dla współczynników o niezerowej pochodnej składnik wynikający z różniczkowania współczynników nie podnosi zmiennej wiodącej. DS_A zależy od zmiennych najwyżej Du_A; dla k≥1 są one ściśle niższe od D^{k+1}u_A. Niezerowy separant w char. 0.
2. Pseudodzielenie: r=0, stopień f niższy od stopnia g, g stały i nieodwracalny — wszystkie przypadki objęte. Stopień niezerowej reszty ściśle maleje, N≤max(0,deg f-deg g+1), nie zakładamy odwracalności a.
3. Autoredukcja: dwóch liderów z jednej rodziny pochodnych nie może wystąpić ani przy różnych rzędach, ani przy równych rzędach (sprzeczne nierówności stopni). Ograniczenie m jest poprawne.
4. Redukcja: faza pierwsza działa także gdy f zawiera dozwolone zmienne większe od eliminowanej; współczynniki dzielnika nie wprowadzają większych zmiennych, a wybór współczynnika f nie tworzy nowych zmiennych. Faza druga nie może wprowadzić właściwej pochodnej innego lidera z uwagi na autoredukcję. Stopień względem już zredukowanego większego lidera nie wzrasta. Niezmiennik Mf-g zachowany dla każdego kroku. Wykładniki dla M liczymy z krotności użycia poszczególnych czynników, nie z rozkładu na nierozkładalne; uzupełnienie do H^N nie wymaga faktoryzacji. Lr nie musi być zredukowane. Przypadek pustej A i f=0 prawidłowy.
5. Minimalna ranga: preferencja dłuższego ciągu o wspólnym początku nie powoduje nieskończonego zstępowania, ponieważ długość ograniczona m. Wybór kolejnego minimum rangi jest argumentem egzystencjalnym, nie skutecznym algorytmem dla dowolnej rodziny.
6. Kryterium: mniejsza ranga implikuje redukcję względem wielomianu o większej randze; przy tej samej zmiennej wiodącej konieczna jest ścisła nierówność stopnia, przy mniejszej zmiennej stopień względem większej wynosi 0. Porównanie ciągów obejmuje przypadek przedłużenia, a warunki redukcji zależą tylko od rangi dzielnika. Niezerowe elementy K nie należą do właściwego ideału.
7. I_A i S_A są niezerowe, zredukowane względem własnego A i wszystkich pozostałych. Pobieranie współczynnika i różniczkowanie formalne nie podnoszą innych stopni. Dla d_A=1 separant jest równy I_A.
8. Nasycenie: H≠0 daje zbiór multiplikatywny bez zera; właściciel ogólnego wyniku AA-12. W różniczkowaniu H^Nf mnożenie przez H pozwala uniknąć dzielenia przez element nieodwracalny. N=0 osobno.
9. Przedstawienie pierwszego ideału: H poza p wynika z pierwszości, nie z samej autoredukcji. Dla f∈p otrzymana reszta należy do p i jest zredukowana, zatem 0. Uzupełnienie potęg M wystarcza. Przypadek p=0 ma H=1.
10. Test przynależności nie wymaga jednoznaczności reszty: każdy wynik procedury z odpowiednim świadectwem daje równoważność zerowości i przynależności do zadanego pierwszego ideału. Nie zakłada się pierwszości dowolnego nasycenia.

## Sceptyczny odbiór 7 przykładów — rzeczywiście wykonane obliczenia Python/SymPy
W kontenerze wykonano formalną derywację D(f)=sum(partial(f,a)*Da) na zmiennych y,z,t,u,v,w,p,q odpowiadających y,z,y',z',y'',z'',y''',z'''. Własna implementacja pseudodzielenia utrzymywała Q,r,N, zatrzymując się przy r=0 lub deg r<deg g; dodatkowo w każdorazowym wywołaniu sprawdzała tożsamość a^N f=Qg+r.

1. (4) Porównanie DA,D²A z TeX; współczynnik 2yu przy q oraz stopień 1.
2. (4) Q=yt+1, r=1+y³, N=2; niezależne podstawienie t=1/y potwierdza y²f=r w ciele ułamków.
3. (5) Pseudodzielenie f=v+y przez D(t²-y) względem v daje Q=1, r=t+2yt, N=1; rozwiązanie zerowe oraz podstawienie y=t², v=1/2 (Dt=1/2) potwierdzają wartość f.
4. (7) Dla A=yt²-1 pierwsze pseudodzielenie daje Q=1, g=(2y-1)t³, drugie Q2=(2y-1)t, r=(2y-1)t, oba N=1; sprawdzono 2y²tf-r=yDA+Q2 A. Niezależna parametryzacja w Q(t), Dt=-t⁴/2, y=t^{-2}, daje Dy=t i D²y=-t⁴/2; wartość f=-t⁴/2+t² jest zgodna z (2y-1)/(2y²).
5. (4) Zweryfikowano świadectwo przynależności w-4z=D²A1+2yDA2+2(t+2y)A2-4A1. Baza Gröbnera skończonego ideału (A1,DA1,D²A1,A2,DA2) dla kolejności w,v,u,t,z,y daje reszty odpowiednio 0 dla w-4z, 4y²+y dla w+y oraz niezerową dla y.
6. (4) Baza Gröbnera (A,DA,hy-1), A=y(t-1), zmienne v,t,h,y, daje reszty 0 dla t-1 i v. Podstawienie y=t=0 zeruje A, ale t-1=-1.
7. (6) Baza Gröbnera (A,DA,D²A), A=y²-1, zmienne v,t,y, daje reszty zero dla t,v,(y-1)(y+1),y²-1 oraz niezerowe reszty dla y-1 i y+1.

Wynik wykonania: {1:4,2:4,3:5,4:7,5:4,6:4,7:6}, 34/34 jawne asercje PASS; wszystkie 7 przykładów PASS. Dodatkowe wewnętrzne asercje pseudodzielenia nie są doliczane do 34. Rachunki w skończonych pierścieniach są kontrolą przykładów, nie dowodem twierdzeń o nieskończonym pierścieniu.

## Stan
Druga stabilizacja 10/10 PASS; przykłady 1+1 domknięte merytorycznie. Sceptyczny odbiór teorii jako odrębna faza 2+1, integracja, CI/PDF i formalne E3/DG-01 pozostają otwarte. Nie powtarzano CI ani odbiorów DA-01–09.
