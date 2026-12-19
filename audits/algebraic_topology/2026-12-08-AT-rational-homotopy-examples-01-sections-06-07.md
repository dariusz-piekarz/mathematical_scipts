# AT — wymierna teoria homotopii: pierwszy niezależny odbiór przykładów sekcji 6–7

08.12.2026. Blob d3af05b8e25ae7e2b247713717daf9050738f673, po domknięciu teorii 2+1. Zakres trzech pozostałych przykładów. TeX niezmieniony.

## Odczyt rachunkowy

| Przykład | Wynik |
|---|---|
| ex:at-rat-lie-sphere | PASS. Dla j=m−1 parzystego wolna algebra Liego jest jednowymiarowa. Dla j nieparzystego ma bazę u,[u,u] o stopniach j,2j. Ponieważ różniczka jest zerowa, po przesunięciu otrzymuje się odpowiednio stopnie m albo m,2m−1. Dla m=2 samonawias jest niezerowy, co daje niezerowy wymierny kwadrat Whiteheada; nie wyznaczono integralnej normalizacji ani konwencji znaku. Porównanie z dy=x² opiera się na twierdzeniu porównawczym, nie tylko na wymiarach. |
| ex:at-rat-product-fibration | PASS. D(x^ky)=x^{k+2}, D(x^kyz)=x^{k+2}z, D(x^k)=D(x^kz)=0. Z niezależności monomianów wynika H*=Q[x]/(x²)⊗Λ(z), z bazą 1,x,z,xz. Iloraz przez (x,y) daje Λ(z), dz=0. Każdy sympleks punktu pochodzi z jedynego sympleksu zerowego, więc A_PL(*)=Q; cofnięcia do włókna są zgodne z augmentacją. Algebra całkowita jest minimalna. |
| ex:at-rat-quaternionic-hopf | PASS. Dla prawych prostych (ar,br) daje (br)(ar)^{-1}=ba^{-1}; na przecięciu ab^{-1}=(ba^{-1})^{-1}. Normy i lokalne reprezentanty jednostkowe dają jawne ciągłe trywializacje, współczynnik jednostkowy jest pierwszą (lub drugą) współrzędną razy dodatni rzeczywisty czynnik normalizujący. Wszystkie przestrzenie spełniają hipotezy twierdzenia o modelu względnym. W stopniu 4 jedynym monomianem jest x, a w stopniu 3 z; zatem D(z)=cx z c≠0, bo przy c=0 H⁴≠0. Dla nowego z'=c^{-1}z, D(z')=x. t=y−xz' jest cyklem stopnia 7, zmiana generatorów odwracalna. Czynnik Q[x]⊗Λ(z') ma kohomologię Q, gdyż D(x^kz')=x^{k+1}; zatem H* całkowitej algebry = Λ([t]). Model włókna Λ(z') ma zerową koróżniczkę po ilorazie przez (x,y), podczas gdy algebra całkowita nie jest minimalna. |

## Kontrola obliczeniowa
W JavaScript ponownie zbudowano macierze koróżniczek, z rangami obliczonymi bez zaokrągleń na całkowitych współczynnikach BigInt. Dziewięć modeli: iloczyn S²×S³, względny model Hopfa dla c=-3,-1,1,2,5, kontrolny przypadek c=0, model rozszczepiony w generatorach x,z,t oraz model włókna. Dla n=0,…,32 sprawdzono 297 wymiarów kohomologii i 200 współczynników złożeń D², bez rozbieżności. Przy c=0 kontrola rzeczywiście daje klasy w 0,3,4,7, a przy c≠0 tylko w 0,7. Dodatkowo dla m=2,…,12 (11 przypadków) sprawdzono samonawias w modelu komutatora z gradacją [u,u]=(1−(-1)^{j²})u² i znikanie [u,[u,u]] oraz przesunięcie stopni. Testy skończone uzupełniają rachunki ogólne, nie zastępują dowodów. Zachowano uprzedni odbiór źródłowy twierdzeń zewnętrznych, nie przeprowadzano nowej kwerendy.

## Wynik
Pierwszy niezależny odbiór przykładów zakończony: 7/7 (4 w sekcji 5, 3 w sekcjach 6–7). Sceptyczny odbiór przykładów 0/7. Teoria 2+1 pozostaje aktualna 29/29 jednostek, 13/13 dowodów i 7/7 sekcji. Zachowano 43 unikalne etykiety, 13 dowodów i 7 przykładów. Bez zmian TeX, CI, PDF, integracji i globalnej kontroli zależności.

Następnie sceptyczny odbiór przykładów sekcji 5, później sekcji 6–7.
