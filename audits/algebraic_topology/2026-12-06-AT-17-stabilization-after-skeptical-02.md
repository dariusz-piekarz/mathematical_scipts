# AT-17 — stabilizacja po poprawkach sceptycznych, odczyt 2/2 (2026-12-06)

Faza: stabilization; clean: true; stabilization: 2/2; blob: adaa2c41ff42e048463350bdeb640555a23fc2ce. Ten sam blob co w odczycie stabilization-after-skeptical-01. Nie zmieniano źródła ani formalnych rejestrów E3/DG-01.

## Niezależny odczyt zakresu zmienionego
- W. 375–425: warunek przecięcia z końcowymi poziomami działa także przy pustym M0 lub M1 oraz przy zamkniętych składowych W. Przy odwracaniu czasu normalna wiązka w pasach jest identyfikowana z tą samą wiązką przestrzenną; nie odwracamy ramy. Spłaszczenie parametru ramy zachowuje liniową odwracalność i pozwala sklejać na pasie, nie tylko na przekroju.
- W. 439–738: orientacja lokalnej mapy przy q, dodatnie skalowanie ramy i gładkość ściągnięcia w v=0 przez parzyste szeregi; przy punkcie bazowym wystarcza stałość na kołnierzu, również gdy afiniczna zmiana współrzędnych stereograficznych nie jest gładka w nieskończoności. Przy homotopii względnej zachowanie końcowych pasów daje również produktowość ram z pochodnej. W dowodzie odwrotności G normalna identyfikacja jest indukowana przez pochodną f, nie przez arbitralną trywializację.
- W. 665–724: sprawdzono znak porównania lewego i prawego zawieszenia. Niech q=n+k. Oba przestawienia bloków mają stopnie (-1)^q i (-1)^k. W przypadku znaku ujemnego odbicie w sferze docelowej można wybrać jako odbicie nowej współrzędnej: komutuje z f smash id po odpowiadającej zmianie współrzędnej źródłowej. Pozostaje prekompozycja stopnia (-1)^(q+k)=(-1)^n. Dotyczy to zawieszonego reprezentanta, nie dowolnej klasy niestabilnej. Sprawdzono zgodność korekt poziomów: (-1)^(n(k+1))(-1)^n=(-1)^(nk). Przy uzgodnionych identyfikacjach beta tau nie pojawia się ten dodatkowy znak. Przypadek n=0 i k=1 nie wymaga abelowości ogólnej grupy fundamentalnej, ponieważ pi_1(S^1)=Z.
- W. 1452–1851: w konstrukcji MSO orientacja otoczenia walca ma kolejność czas–stara przestrzeń, więc przy t=0 normalna zewnętrzna -dt daje -M0, a przy t=1 +dt daje M1. Nową prostą umieszczono za starymi kierunkami normalnymi, co zachowuje orientację M także dla n,k nieparzystych. Przesunięcie współrzędnych w nieskończonym grassmannianie jest wyborem iniekcji przestrzeni klasyfikującej; nie zmienia rzędu starej wiązki ani jej orientacji. Względna aproksymacja w skończonym etapie, odtworzenie klasy przez g_t i p_epsilon oraz porównanie map klasyfikujących nie wymagają wcześniejszego izomorfizmu kobordyzmu z homotopią widma. 
- W. 1881–1950: N<k uniemożliwia surjektywność pochodnej pionowej w zerze, zatem po perturbacji przeciwobraz pusty. Wersja względna nie wymaga gładkości całej przestrzeni Thoma.

## Kontrola zachowanego zakresu
W porównaniu z c3b51e4738df9b18ac56b4573463624a5ff3c2b0 identyczne są 10 bloków dowodowych, wszystkie 8 przykładów, listing i 2 schematy TikZ. Dwa zmienione dowody poddano ponownej kontroli powyżej. Wszystkie 7 sprawdzanych zależności pozostają identyczne z odczytem 1/2: DG-03, DG-15–17, DG-19, AT-11, AT-16. Zachowano wyniki wcześniejszych audytów tych niezmienionych jednostek oraz 13 celów odsyłaczy; nie powtarzano testu wykonania listingu.

Ponownie potwierdzono 12 dowodów, 8 przykładów, 18 unikatowych etykiet, brak brakujących lokalnych ref/eqref oraz poprawne zagnieżdżenie środowisk.

## CI na 1d1c22f
- AT-17–18: 47634597423 PASS.
- AT-17–DG-19: 47634597451 PASS.
- Bramka notacyjna: 47634597456 PASS.
- Globalny AT: 47634597487 FAIL.

Odbiór wizualny PDF, globalny audyt cykliczności i formalne E3/DG-01 pozostają otwarte. Następnie ponowiony niezależny odbiór sceptyczny (+1), bez automatycznego zaliczenia na podstawie dwóch stabilizacji.
