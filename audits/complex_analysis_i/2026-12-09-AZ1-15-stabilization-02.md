# AZ1-15 — druga czysta stabilizacja teorii

## Wznowienie
AGENTS.md odczytany na gałęzi roboczej: 618c1b2f9e100ef6d42383c81d6e18c3a866d656. Ponownie pobrano dokumenty §1 i porównano bloby z poprzednim punktem wznowienia; nie zmieniły się. Plan lokalny c0a4ad9e6be2a0e3e45b9137ddf4b1cd2c8bc15c. Zakres właściciela AZ I: wyłącznie szkic AZ1-15, raporty i plan. Rejestry nie zawierają jeszcze AZ1-15; nie nadano statusów formalnych.

Źródło drafts/pl/complex_analysis_i/15-funkcje-meromorficzne.tex, blob 3069de24d94968db4b7f016c192c1badbea7f516 (ostatnia zmiana beb5eee9b9274959711f0ed0f86491df1413fc95), identyczne z pierwszym czystym odczytem. Odczyt wszystkich 1361 wierszy. Drugi odczyt teorii: 18/18 jednostek etykietowanych, 12/12 dowodów, tekst ciągły. Brak koniecznych poprawek. Lokalna stabilizacja teorii 2/2; odrębny sceptyczny odbiór teorii nadal otwarty.

## Drugi odczyt jednostkowy
| Jednostka lub zakres | R3 | S3 | Niezależne sprawdzenie |
|---|---|---|---|
| 1–39, konwencje | PASS | PASS | Dwie metryki, dodatni skończony promień, O(U) nad C, obszar w rozważanej przestrzeni; spójność domknięcia gęstej C. |
| az1:def:riemann-sphere-charts, 40–63 | PASS | PASS | Dziedziny pokrywają sferę, inwersja przy ∞ daje 0, przy skończonym niezerowym punkcie zwykłą odwrotność. Para nie jest mylona z odwzorowaniem. |
| az1:prop:riemann-sphere-transitions, 65–92 | PASS | PASS | Obie odwrotności z C do odpowiednich zbiorów; wspólny obszar to C bez 0 i na nim obie zmiany są odwrotnościami 1/w. |
| az1:def:sphere-holomorphic-map, 94–154 | PASS | PASS | Przy zmianie obu map reprezentacja na przecięciu jest złożeniem nowej zmiany współrzędnych celu, starej reprezentacji i odwrotnej zmiany współrzędnych dziedziny; ciągłość pozwala ograniczyć otoczenia. Dopuszczona stała ∞ ma reprezentację zerową. |
| az1:def:meromorphic-function, 156–165 | PASS | PASS | Wykluczenie stałej ∞ dotyczy całego spójnego obszaru, zero dopuszczone; nie wprowadzono arytmetyki punktów sfery. |
| az1:prop:sphere-identity, 167–208 | PASS | PASS | Zbiór zgodności jest domknięty jako przeciwobraz przekątnej. Punkt skupienia przechodzi przez homeomorfizm do koła; zasada identyczności obowiązuje na spójnym kole, nie na dowolnym niespójnym otoczeniu. Domknięcie względne wnętrza nie może zawierać nowego punktu, stąd otwartość i domkniętość. |
| az1:thm:meromorphic-characterizations, 210–358 | PASS | PASS | P bez skupienia wyklucza F≡∞ na niepustym otwartym U. W (1)→(2) q=1/F poza c, q(c)=0, nieidentycznie zerowa; w (2)→(1) zmniejszenie koła zapewnia h bez zer i ciągłość w odpowiedniej mapie. (3)→(1) obejmuje b(c)≠0, lokalnie zerowy licznik oraz trzy relacje m<n, m=n, m>n; r,s,t wspólne i dodatnie. Warunek graniczny konieczny dla wartości w zerze mianownika, a istnienie granicy wynika z faktoryzacji. |
| 388–412, P_F,Z_F | PASS | PASS | Osobno F=0; skończoność na zwartym K nie oznacza globalnej skończoności na niezwartym U. |
| az1:thm:meromorphic-local-factorization, 414–464 | PASS | PASS | Dla c regularnego lokalny wykładnik jest nieujemny, dla bieguna ujemny. Porównanie dwóch wykładników wymusza ich równość, a czynnik jest jednoznaczny na wspólnym kole, nie wymaga jednoznaczności promienia. |
| az1:def:meromorphic-order, 466–481 | PASS | PASS | Funkcja identycznie zerowa ma rozszerzony rząd +∞, różny od punktu sfery. Wszystkie odejmowania i dodawania rzędów w następnym twierdzeniu ograniczone do liczb całkowitych. |
| az1:thm:meromorphic-field, 483–582 | PASS | PASS | Sprawdzono mianowniki bv i bu, nieidentyczne zerowanie na kole. Zgodność lokalnych reprezentacji na gęstych zbiorach w każdym przecięciu (nie wymaga spójności przecięcia). Aksjomaty ciała wymagają tylko skończonej liczby wykluczeń na daną tożsamość. Odwrotność wyłącznie dla G≠0, zero i jedynka różne na niepustym U. |
| az1:thm:meromorphic-order-rules, 584–649 | PASS | PASS | Iloczyn/iloraz czynników bez zer ma rząd 0. Dla sumy z k<ℓ współczynnik h(c) nie może się skasować, przy k=ℓ decyduje h(c)+u(c), także suma identycznie zerowa. Dla obu funkcji zerowych minimum +∞, dla jednej zerowej minimum to rząd drugiej. |
| az1:thm:meromorphic-derivative, 651–713 | PASS | PASS | Konstrukcja g na U bez biegunów przed F'. Dla k=1 rząd pochodnej 0, dla k<0 biegun o rzędzie −k+1; dla k=0 h' może znikać dowolnie lub być zerowa. Lokalna zgodność w c regularnym i na przecięciach zapewnia jednoznaczne globalne przedłużenie. |
| 774–787, E_R,W_R | PASS | PASS | E_R obszar na zewnątrz domkniętego koła, W_R obraz pełnego otwartego koła pod odwrotnością mapy; zakres obu sekcji jawny. |
| az1:def:singularity-at-infinity, 788–815 | PASS | PASS | Zwiększanie R zmniejsza promień w zmiennej w i nie zmienia klasyfikacji. Nie dotyczy funkcji z biegunami o nieograniczonych modułach. |
| az1:thm:infinity-singularity-characterization, 817–938 | PASS | PASS | Zmiana n↦−n odwraca dodatnie/ujemne indeksy, a a_0 pozostaje a_0. Dla dowolnego z z E_R, w=1/z, oba szeregi jednostronne zbiegają. Warunek granicy f/z^m odpowiada dokładnie w^m g. Przedłużenie na pełne W_R z wartością skończoną albo ∞; odwrotność przez ciągłość, nie samo ograniczenie na pojedynczym kierunku. |
| az1:thm:entire-infinity-classification, 940–992 | PASS | PASS | Ograniczoność przy ∞ nie musi obejmować brzegu zewnętrza, ale zwarty dysk uzupełnia oszacowanie. Taylor na C i Laurent na E_R mają te same współczynniki; niezerowy najwyższy współczynnik określa dokładny rząd. |
| az1:def:rational-function, 1054–1065 | PASS | PASS | P=0 dopuszczone; Q≠0, przedłużenie z jawnej dziedziny ilorazu, bez założenia względnej pierwszości. |
| az1:thm:rational-extension-orders, 1067–1148 | PASS | PASS | p,q≥0, odwrócone wielomiany mają niezerowe wyrazy stałe również dla stałych wielomianów. q>p daje zero, q=p skończoną niezerową wartość, q<p biegun. Wspólny czynnik zmienia oba stopnie tak samo, więc różnica jest niezmiennikiem. |
| az1:thm:sphere-meromorphic-rational, 1150–1258 | PASS | PASS | Bieguny skończone i ewentualny biegun w ∞ należą do zbioru bez skupienia na zwartej sferze. Przy N=0 Q=1; przy N>0 w każdym c_j czynniki pozostałe niezerowe, rzędy się znoszą. H jest całkowita. W ∞ w^(m+q)H(1/w) przedłuża się holomorficznie, więc co najwyżej biegun. Charakterystyka funkcji całkowitych kończy dowód bez residuów. |
| az1:cor:rational-order-balance, 1260–1305 | PASS | PASS | Niezerowe P,Q, również stałe; sumy krotności skończone, wspólne zera liczone przez różnicę. Rząd w ∞ dopełnia sumę do 0. Funkcja zerowa wyłączona. |
| 1307–1329, utożsamienie ciał | PASS | PASS | Ograniczenie dobrze określone, iniektywne, obraz dokładnie ilorazy wielomianów; przeniesienie struktury ciała przez bijekcję na obraz, nie punktowe działania w sferze. |

Sześć przykładów ma odrębny sceptyczny raport. Nie ponawiano rachunków.

## Statyka i zakres wyszukiwania
Odczytano wszystkie 13 aktywnych rozdziałów AZ I; 21/21 różnych kwalifikowanych celów (29 wystąpień) w 7 plikach o blobach zgodnych z pierwszą stabilizacją. 25 unikatowych etykiet, 35/35 lokalnych wystąpień, poprawne zagnieżdżenie, 0 zakazanych form chart. Brak kolizji etykiet i bezpośrednich kwalifikowanych odsyłaczy powrotnych AZ1-15 w 13 aktywnych plikach. Wyszukiwanie GitHub na gałęzi domyślnej dla haseł funkcje meromorficzne, sphere-meromorphic-rational, meromorphic-order-rules zwróciło 0 wyników; nie stanowi dowodu braku odpowiedników w pełnym archiwum gałęzi roboczej. Brak checkoutu, wykonawczego resolvera i pełnego archiwum; globalny audyt cykli pozostaje otwarty. Bramka terminologiczna 48386765027 PASS na zgodnym źródle; brak kompilacji i PDF.

Nie zmieniono TeX, ITER6, formalnych rejestrów. Następnie odrębny sceptyczny odbiór teorii i przygotowanie integracji.
