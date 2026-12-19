# AL-11–12 — sceptyczny odbiór i lokalne korekty, 06.12.2026

Odczyt źródeł i wcześniejszych dowodów 2/2 na niezmienionych blobach. Porównano stan gałęzi przed zapisem z 17dee3fb03d9bb4e5c54c11da78ac0e7f1fa4e7b; równoległe zmiany ALG/AT poza zakresem AL zachowano. Odbiór sceptyczny nie jest czysty w poprawionym zakresie. Nie dodano twierdzeń ani przykładów.

## AL-11
92d8f488f4407689d76222368c66c0de201de26d -> ce18ca718b03e5169c2f6720b5026a0aec1012af
W 19 dowodach, 6 przykładach, 2 uwagach i 2 schematach zakwestionowano przede wszystkim niezależność od charakterystyki i ukryte założenie o skończonym wymiarze.
- Iloraz algebry: obustronność ideału potrzebna dla aj+ib+ij, jednorodność dla jednoznacznego stopniowania. W T(V) trzy argumenty łączności; uściślono, że rozszerzenie równości na sumy wynika z trójliniowości obu nawiasowań, nie tylko ze wskazania dwuliniowości. Własność uniwersalna uwzględnia stopień zero i jednoznaczność na generatorach.
- Symetryczna: dowód niezależności używa formalnych wielomianów, nie funkcji nad K, więc działa także nad ciałem skończonym. W przykładzie charakterystyki 2 jawnie określono 2_K przed rachunkiem. Przypadek n=0 i k=0 poprawny.
- Zewnętrzna: ideał kwadratów, nie tylko antykomutatorów; naprzemienność bez dzielenia przez 2. Faktoryzacja w danym stopniu przez rozpiętość tensorów z powtórzonymi argumentami, także k=1. Bazy przez funkcjonały determinantowe; wprowadzono bazę dualną przed pierwszym wzorem D_I. Przypadki k>n, n=0. Minory przykładu (1,1,2), nieprosty dwuwektor nad R ma kwadrat 2e1234; nie przeniesiono argumentu na char 2.
- Potęgi odwzorowań: sprawdzono oba złożenia i k=0. Minory przy prostokątnych macierzach i pustych bazach, Cauchy–Binet także k>n i k=0; rachunek 1+2-2=1. Najwyższa potęga dla n=0 daje identyczność; schemat zorientowanego pola ma det 5.
- Formy: identyfikacja z przestrzenią funkcjonałów nie wymaga skończonego wymiaru, E_k go wymaga. Alt^k(V*) zdefiniowano przed izomorfizmem, z jawnym k=0. Przetasowania Sh(p,q) zdefiniowano przed sumą, z pustym warunkiem dla bloku długości 0; permutację blokową zdefiniowano przed jej użyciem w rozkładzie. Rozkład jest jednoznaczny, znak multiplikatywny, sumy rozdzielają się na dwa wyznaczniki; przykład znaków +,-,+ daje 1. Bez dzielenia przez silnie.
- Symetryzatory: k!1_K odwracalne wyłącznie przy niezerowości, para (sigma,tau) dla każdej rho, znak iloczynu. Surjektywność przez qP=q, iniektywność przez zerowanie jądra i idempotencję; parowanie transpozycji w alternatorze nie wymaga dzielenia przez 2. Nie zastosowano normalizacji poza hipotezą. 
Zakres lokalny do stabilizacji 0/2: thm:lin11-tensorowa-uniwersalna, prz:lin11-sym2, thm:lin11-zew-baza, thm:lin11-formy-alt, cor:lin11-shuffle (teza i dowód). Pozostały zakres bez zmian, dwa odczyty i sceptyczne pokrycie zachowane.

## AL-12
16d66ad1a02f06cd8c2251092f766504519726bc -> 171edf2ced4448e5c4c00f9c111edaaa930e51bc
13 dowodów, 7 przykładów, 2 uwagi. Sprawdzono rzeczywiste i zespolone przypadki, bez użycia zupełności.
- Dodatnia określoność po hermitowskości, znikanie w zerze, konwencja liniowości w drugim argumencie. Przykład b(z,w)=zw nie jest hermitowski ani dodatnio określony. Zmieniono sformułowanie sugerujące jedyność iloczynu skalarnego na C: standardowy iloczyn jest przykładem, nie jedynym.
- Polaryzacja: 4Re z i -4Im z, współczynnik -i, brak wymogu dodatniości. Przykład h(1,i)=i. Kongruencja P*GP, kierunek zmiany bazy i odwracalność; przykład macierzy z i daje -2Im(conj(z1)z2) oraz sumę kwadratów z 3/2.
- Cauchy–Schwarz: v=0 oddzielnie, c=h(v,u)/h(v,v) przy v!=0, równość u=cv, norma i trójkąt. Pitagoras z ortogonalności, równoległobok bez dodatkowych założeń.
- Rodzina ortonormalna: delta zdefiniowana przed pierwszym użyciem w warunku. Gram–Schmidt: niezależność zapewnia niezerową resztę, obie rozpiętości, m=0. Rachunek (1,i),(1,0) daje (1,-i)/sqrt(2). Parseval i współrzędne z liniowości w drugim argumencie.
- Riesz: sprzężone współczynniki, jednoznaczność przez dodatnią określoność, liniowość na przestrzeni sprzężonej. Bessel: równość w obie strony i przypadek pustej rodziny.
- Grama: c*Gc=||sum c_j v_j||², zależność Gc=0, niezależność przez R*R i dodatnią przekątną; det G>=0 także m=0. Rachunki det 4 i 0.
- Izometria: jawnie zdefiniowano q_V oraz q_W przed użyciem w dowodzie przez polaryzację. Liniowość potrzebna do zachowania argumentów u+iv; iniektywność. A*A=I, odwracalność tylko dla endomorfizmu skończonego wymiaru, |det A|=1 i AA*=I. Przykład faz oraz zmiana bazy i n=0 poprawne.
Zakres lokalny do stabilizacji 0/2: prz:lin12-nie-dwuliniowa, def:lin12-ortonormalna, prop:lin12-norma-izometrii. Pozostały zakres bez zmian, wcześniejsze dowody i sceptyczne pokrycie zachowane.

## Zależności i technika
AL-01–12 i tematyczne cele DG-03, FA-13 przed korektami zgodne z raportem drugiej stabilizacji; cele odsyłaczy i kolejność środowisk po korektach porównano znak w znak, bez zmian. Nie dodano nowych etykiet, przykładów ani rysunków, nie zmieniono AL-09–10. Manifest, kontrola standardów, synchronizacja listingów, CI i PDF pozostają do odbioru technicznego; nie nadano formalnego E3/DG-01. Następnie lokalne stabilizacje poprawionych jednostek (2+1), bez powtarzania pozostałych.
