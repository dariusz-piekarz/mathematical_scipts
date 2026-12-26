# AL-09–12 — odbiór sceptyczny i stabilizacja, 06.12.2026

Źródła odczytano na 5662c642dde5e80af64422f3e9e32eaf1bc7344d; porównano równoległe zmiany ALG i AT przed zapisem. Przydział AL-09–12 potwierdzony, aktualne AGENTS.md i standardy audytowe odczytane. Zachowano wcześniejsze dowody.

## AL-09 — sceptyczny odbiór
Blob 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3; 14 dowodów, 7 przykładów, uwaga i schemat.
- Ortogonalność: L=M*J_V, równość rzędów w skończonym wymiarze, wzór dla zdegenerowanego V; suma ortogonalna wymaga niezdegenerowania ograniczenia, nie całego V. Przykład radykału i U0=span(e3) daje wymiar 3 i sumę niebezpośrednią.
- Polaryzacja: 2q(v), jednoznaczność a_i,c_ij przez e_i oraz e_i+e_j również nad F2, kongruencja macierzy symetrycznej poza char 2. Przykład q i q0 różnią się na e1 mimo tej samej polaryzacji.
- Diagonalizacja: niezerowa przekątna z 2b(u,v), indukcja na dopełnieniu i identyfikacja radykału. Uzupełnienie 2(x+y)^2+3y^2, odwracalność zmiany; kontrprzykład char 2.
- Sylvester: oba maksymalne wymiary, również p=0 lub m=0; z=n-p-m; izometria zachowuje maksima. Trójki bezwładności, kryterium dodatniości, det S_j=Delta_(j+1)/a; n=0 i 1 oraz y=0. Minory 2,3,4.
- Cauchy–Schwarz: v=0, równość u=tv, trójkąt. Gram–Schmidt: niezerowa reszta i oba zawierania. Rzut: liniowość, jednoznaczność, współrzędne i minimalizacja. Schemat elipsy: u1=x1, u2=2x2 (kontrola źródła, nie PDF).
- Naprzemienne: antysymetria bez dzielenia przez 2, niezależność u,v, rozkład x_U=a(x,v)u-a(x,u)v, przecięcie zerowe, indukcja n-2 i rząd 2r; przykład nad F2 nie przesądza nieizometryczności.
Czysty pełny sceptyczny odczyt; merytoryczne 2+1 zaliczone, CI/PDF otwarte.

## AL-10 — sceptyczny odbiór
Blob 91f14ea934623c83a80989c2553ced96b55fa759; 20 dowodów, 5 przykładów, 2 uwagi, kontrprzykład tekstowy i diagram.
- F/N: cztery generatory, zerowanie przez L_b, dobrze określona faktoryzacja; rozpiętość dowolnej realizacji przez q:T->T/S. Diagram zgodny.
- Zerowanie tensora: funkcjonały z baz także w nieskończonym wymiarze. Bazy tensorowe, delta i puste wymiary. Rząd: oba oszacowania przez macierz współczynników i rozkład kolumn, t=0; przykład I2.
- Indukowane odwzorowania: składanie, identyczność, odwrotność i transpozycja Kroneckera; rachunek (0,-3,0,-3). Rząd ab z baz dopełnień jąder również przy a lub b=0.
- Zamiana i kontrprzykład determinantowy, łączność przez L_w oraz R_u i oba złożenia, obie jednostki. Wieloczynnikowa linearyzacja, redukcja nawiasowań i niezależność drogi przez rozpiętość; przykład L_b(t)=4.
- Hom: obraz dokładnie odwzorowania skończonego rzędu, iniektywność przez niezależne u_i i zerowanie psi_i. Rozwinięcie operatora i niezależność od bazy; izomorfizmy dualne i brak surjektywności przy obu nieskończonych wymiarach.
- Sumy proste i obie kompozycje; iloraz przez dopełnienie, kanoniczność niezależna od H; przykład 6-2=4. Kontrakcja i ślad przez bazę dualną, również przy n=0.
Czysty pełny sceptyczny odczyt; merytoryczne 2+1 zaliczone, CI/PDF otwarte.

## AL-11 — pierwszy lokalny odczyt po korektach
Blob 92d8f488f4407689d76222368c66c0de201de26d; porównano diff 5b638ffd1a1fb58be40415db7e263b31995687cc.
- Definicja naprzemiennego odwzorowania do dowolnej Z poprzedza twierdzenie o potędze zewnętrznej: k=1 warunek pusty; dla k>=2 faktoryzacja przez ideał działa bez dzielenia.
- Delta Kroneckera, S_k i znak wprowadzone przed użyciem; S_0 ma jedną permutację znaku 1.
- Delta_I,J przed rachunkiem: przy I=J macierz identyczności, w przeciwnym przypadku zerowy wiersz; zgodność z bazą form naprzemiennych i przypadkami k>n, k=0.
- Przetasowania: dla p=0 lub q=0 jedyne przetasowanie jest identycznością; E_0=id_K i mnożenie przez skalar. Dla dodatnich stopni rozkład permutacji i znak nie wymagają dzielenia.
Lokalny odczyt czysty; z zachowanym pokryciem niezmienionego zakresu AL-11 osiąga 1/2. Nie powtarzano całego rozdziału.

## AL-12 — pierwszy pełny odczyt stabilizacyjny
Blob 16d66ad1a02f06cd8c2251092f766504519726bc; 13 dowodów, 7 przykładów, 2 uwagi.
- Formy półtoraliniowe: sprzężenie w pierwszym argumencie, rzeczywistość przekątnej przed dodatniością, zerowanie i standardowy iloczyn; kontrprzykład zw sprawdza dodatniość i hermitowskość.
- Polaryzacja: 4Re z i -4Im z, współczynnik -i, przykład u=1,v=i daje i; rzeczywisty przypadek bez składników i.
- Macierze: (AB)*=B*A*, h=X*GY, kongruencja P*GP, jednoznaczność. Przykład G: -2Im(conj(z1)z2), 2|z1+(i/2)z2|²+(3/2)|z2|²; diag(1,-1) kontrprzykład.
- Cauchy–Schwarz: c=h(v,u)/h(v,v), sprzężenia, równość u=cv, v=0 i trójkąt. Pitagoras i równoległobok. Gram–Schmidt: h(e_l,v_j), oba zawierania, normowanie; przykład (1,i),(1,0) daje (1,-i)/sqrt(2) i sprawdzenie ortogonalności.
- Współrzędne i Parseval, Riesz: a=sum conj(F(e_j))e_j; jednoznaczność, antyliniowość i przestrzeń sprzężona, wymiar zero. Bessel: ortogonalność p,w, oba kierunki równości, m=0.
- Grama: c*Gc=||sum c_j v_j||², zależność daje Gc=0, niezależność daje trójkątną R z dodatnią przekątną, det G=|det R|². Przykłady det 4 i 0.
- Izometrie: polaryzacja i liniowość, iniektywność, A*A=I, odwrotność i moduł wyznacznika, przykład faz, dwie bazy ortonormalne i puste macierze.
Pierwszy pełny czysty odczyt 1/2.

## Kontrola zależności
Bloby AL-01–08 zgodne z poprzednim raportem: 8a6f013, 1c73ece, 640ffe6, c075855, f9d89ce, c6d7e6c, a46d4d5, b7f12d0. Sprawdzono 28+22+27+12=89 celów lokalnych odsyłaczy (unikalne w każdym rozdziale), brak brakujących i brak odsyłaczy do późniejszych rozdziałów AL w tym zbiorze. Cele atlasref sprawdzone semantycznie: AA-18 (be03b5ffdaef6e8833da46e147799df82b0c322c): tensor-universal, tensor-vspace-dimension, tensor-right-exact; DG-03 (206cda331f391b2ae8f46fe23e27796c3f6ac14d): tensor-istnienie, wedge-algebra-universal; FA-13 (a929412e3ed8784163d6fd3101c468d518a836a3): riesz-hilbert13, z przeciwną konwencją liniowości. Odsyłacze tematyczne, nie przesłanki lokalnych dowodów.
Bez zmian TeX, przykładów, rysunków, testów i manifestu. Pełne CI, synchronizacja listingów i odbiór PDF niewykonane. Formalne E3/DG-01 nadal 8/25. Następnie druga pełna stabilizacja AL-11–12, potem sceptyczny i techniczny odbiór.
