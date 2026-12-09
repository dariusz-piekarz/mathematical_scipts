# AZ1-13 — pierwsza czysta stabilizacja teorii i przykładów

Odczyt aktualnego szkicu drafts/pl/complex_analysis_i/13-szeregi-laurenta.tex, blob 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85. Bez zmian źródła. Pierwsza stabilizacja teorii 1/2 oraz pierwszy odbiór przykładów 1+1. Nie nadano formalnych statusów.

## Teoria (12 etykietowanych jednostek, 10 dowodów)
- Definicje pierścienia i szeregu: rozróżnienie zbioru pustego i obszaru, spójność łukowa, osobna zbieżność dwóch części, środek wyłączony z dziedziny szeregu dwustronnego.
- Promienie zbieżności: zamiana w=1/(z-c), równoważność nierówności także dla 0 i +∞, majoranty przez minimum i maksimum na niepustym zwartym podzbiorze, holomorficzność sumy przez AZ1-11. Przypadek równych promieni nie wymusza zbieżności na brzegu.
- Wzór pierścieniowy: cykl gamma_s−gamma_t ma indeks 1 między okręgami i 0 poza A, więc globalny wzór Cauchy'ego ma spełnione hipotezy. Niezależność całek przez ten sam cykl i holomorficzność funkcji podcałkowej.
- Istnienie rozwinięcia: r<t<|z-c|<s<R, obie proporcje geometryczne mniejsze od 1, znak minus wewnętrznego jądra znosi minus wzoru pierścieniowego. Oszacowanie |a_n|≤M(rho)rho^(−n), dla M=0 wszystkie współczynniki zerowe, dla M>0 przejście do limsup daje r_a≤rho≤R_a, następnie granice promieni.
- Jednoznaczność: zbieżność na całym A wymusza objęcie A pierścieniem zbieżności. Przy jednostajnej zbieżności obu części na jednym okręgu całkowanie z potęgą −m−1 wydziela dokładnie b_m. Związek z Taylorem: każde domknięte koło o promieniu wewnętrznym zawiera się w dziedzinie przedłużenia.
- Rozkład: dziedziny części pokrywają C, ich przecięcie to A. Różnica skleja się do funkcji całkowitej z granicą zero w nieskończoności; ograniczoność i Liouville dają jednoznaczność. Znikanie współczynników z oszacowania przy rho↓0 albo rho→∞.
- Różniczkowanie: osobno obie części, wyraz n=0 znika, b_m=(m+1)a_(m+1), w szczególności b_−1=0. Normalna zbieżność z twierdzenia o promieniach dla otrzymanego szeregu.
- Całkowanie: zwarty ślad drogi, normalna zbieżność daje bezwzględną zbieżność sum całek, całka potęgi n≠−1 po zamkniętej drodze znika dzięki pierwotnej. Dla n=−1 definicja indeksu.
- Pierwotna: konieczność z całki po okręgu; dostateczność z oszacowania składnika przez M razy składnik wyjściowy, holomorficzność przed różniczkowaniem, spójność A dla stałej. Lokalna gałąź logarytmu daje poprawkę a_−1 L po usunięciu składnika a_−1/(z−c).

R3/S3: brak nowych usterek wymagających zmiany źródła w odczytanym zakresie. Zachowano globalny kontekst c i A oraz lokalne wyjątki dla przykładów, typy obiektów, zakresy indeksów, skończoność promieni całkowania i oznaczenia dziedzin.

## Pierwszy odbiór przykładów (4/4)
1. Funkcja wymierna: rozkład −1/(z−1)+1/(z−2), współczynniki regularne 1−2^(−n−1) wewnątrz, w środku ujemne −1 i regularne −2^(−n−1), na zewnątrz 2^(k−1)−1. Promienie (0,1), (1,2), (2,+∞).
2. exp(1/z): współczynniki 1/k!, r_a=0, R_a=+∞, część regularna 1.
3. Całki: a_−1 odpowiednio 0,−1,0, indeks okręgu 1. Pierwotna na zewnętrznym pierścieniu różniczkuje się do szeregu wyjściowego.
4. Pochodna exp(1/z): −k/k!=−1/(k−1)!, przesunięcie indeksu daje −exp(1/z)/z²; a_−1 pochodnej zero, funkcji 1.

## Kontrola statyczna i zależności
17 unikatowych etykiet, 16 lokalnych wystąpień z istniejącymi celami, 21 kwalifikowanych wystąpień (13 różnych celów), poprawne zagnieżdżenie środowisk. Na gałęzi kandydackiej odczytano AZ1-05 (6222a5802e34522ed653c221130382be4ec78243), AZ1-07 (0d5943891f4f73a96bde6b81d0f84c0c32684ed4), AZ1-10 (fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c), AZ1-11 (d65646d3192f9a5a5396e7f7d8767c84af357ffe). AZ1-09 (a4d65eb2a4b36b2d7c34be313b291b8da818c559) i AM2-11 (e44d2457e289f3ddaf34a90d937859e61bdc5c70) odczytano po udokumentowanych SHA, bez aktualnego porównania z ITER6. Wszystkie 13 celów istnieje w odczytanych źródłach; brak bezpośrednich kwalifikowanych odsyłaczy powrotnych AZ1-13 w tych sześciu plikach. Nie oznacza to globalnego audytu cykliczności ani wykonawczego testu resolvera.

Wynik pierwszego czystego odczytu: teoria 12/12, dowody 10/10, przykłady 4/4. Bez aktywacji, kompilacji, PDF, pełnego przeszukania archiwów, formalnego DK-01/E3/DG-01 i zmian ITER6. Następnie druga niezależna stabilizacja teorii i sceptyczny odbiór przykładów.
