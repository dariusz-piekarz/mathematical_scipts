# AZ1-36 — pierwsza stabilizacja, sekcja 5

15.12.2026. Przydział: drafts/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex, gałąź az1-36-material-review-2026-12-15. Blob 97f1f06a7540cd10df342a6103613e60a4d14dc8, plan ITER6 f519a795a9fc842bb2f1c353a92d48e2c81c7aa4. Pełny odczyt sekcji 5, bez zmian źródła i ponawiania sekcji 1–4 (raporty 75bc5d0, e7964cd, 290d40a, ten sam blob).

## R3

1. az1:def:zero-divisor-equivalence — PASS. Suma punktowa nieujemnych krotności ma nośnik będący unią nośników; przecięcie z dowolnym zwartym K jest unią dwóch zbiorów skończonych. Działanie jest łączne, przemienne i neutralny jest dzielnik 0. Funkcje odwracalne dokładnie O_*(U): równanie uv=1 wyklucza zera, odwrotnie 1/u holomorficzna i bez zer. Zamkniętość iloczynu, odwrotności, jedynka, łączność i przemienność wynikają z działań punktowych. Na nieidentycznie zerowych funkcjach relacja przez mnożenie czynnikiem bez zer jest zwrotna (1), symetryczna (1/u) i przechodnia (vu). Nie utożsamiono O_* z O bez funkcji zerowej.
2. az1:thm:zero-divisor-classification — PASS (dowód). Efektywność m_f ustalona w sekcji 3. Lemat o równych dzielnikach daje dokładnie równoważność f~h iff m_f=m_h, stąd określoność i iniekcja; Weierstrass na obszarze daje surjekcję bez dodatkowej jednospójności. Dla dowolnego c oba lokalne rozkłady istnieją dzięki zasadzie tożsamości; wspólny promień jest dodatni. Mnożenie daje wykładnik sumy i czynnik bez zer; przekłute koło jest niepuste, więc fh nie jest identycznie zerowa i dopiero wtedy nu_c(fh) jest określone. Równość krotności punktowa daje addytywność dzielnika. Jeżeli zmienimy obu reprezentantów przez u,v z O_*, to uv należy do O_* i iloczyny są równoważne. Jedynka daje dzielnik zerowy; własności działania na klasach dziedziczone z mnożenia funkcji.
3. az1:cor:all-realizations-zero-divisor — PASS (dowód). Istnienie W z twierdzenia sekcji 4. Każda realizacja f ma jednoznaczny czynnik u bez zer przez lemat sekcji 3; odwrotnie Wu holomorficzna i nieidentycznie zerowa (punkt, gdzie W nie znika), a ten sam lemat daje m_{Wu}=m. Na jednospójnym U logarytm każdego u istnieje; odwrotnie exp(g) bez zer i holomorficzna z AZ1-03 i składania. Przy ustalonych W,f jednoznaczny u i dwa logarytmy różnią się o stałą z 2pi i Z, dodanie takiej stałej nie zmienia funkcji. Dla dowolnego U reprezentacja konkretnego u wykładniczą równoważna zerowaniu okresów u'/u. Nie przypisujemy dzielnika funkcji identycznie zerowej ani nie rozciągamy twierdzenia na ujemne krotności.

## S3

1. PASS. U ustalony obszar; Div^+(U) zbiór funkcji o właściwej dziedzinie i krotnościach; A_i nośniki, 0 funkcja zerowa, 1 stała jedynka, O_*(U) zgodne z definicją AZ1-02. Zakresy f,h,k,u,v jawne, [f] zbiór klasowy a nie reprezentant. Rozróżnienie sumy mnogościowej nośników od sumy krotności.
2. PASS. Phi z ilorazu względem relacji do Div^+(U), nie do wszystkich dzielników całkowitych. Kwantyfikatory po f,h i reprezentantach, c w U, wspólne koło dla f_c,h_c. Równości punktowe i równości klas rozróżnione. Działania punktowe i neutralne zgodne.
3. PASS. Ustalony m, W,f nieidentycznie zerowe, u w O_*, g w O(U). Jednoznaczność przy ustalonych W i f, różnica g jest funkcją stałą, nie dowolną funkcją o wartościach całkowitych. Warunek okresów dla wszystkich dróg zamkniętych z AZ1-07. Granica zakresu AZ1-37 jawna.

## Świadectwo

Aktualne odczyty ITER6: AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0 (definicja holomorficzności, reguły); AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (tożsamość i lokalny rozkład); AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4 (logarytm i jednospójność); AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2 (wykładnicza). 7/7 celów kwalifikowanych, 6/6 lokalnych odsyłaczy sekcji, 3 etykiety, zgodny stos środowisk. Kontrola statyczna bez wykonawczego resolvera.

R3 3/3 jednostek i 2/2 dowodów, S3 3/3 jednostek i 2/2 dowodów; brak poprawek. Pierwsza runda całego rozdziału: 16/16 jednostek, 12/12 dowodów, pięć sekcji na identycznym blobie. Stabilizacja 1/2 zakończona, sceptyczny odbiór później. Pełna kwerenda archiwalna, E3/DG-01 i odbiór techniczny pozostają otwarte. Bez aktywacji, kompilacji, zmian ITER6, mastera i rejestrów produkcyjnych.

Następnie AZ1-36 — druga stabilizacja sekcji 1–2: sześć jednostek i cztery dowody, niezależne sprawdzenie warunków granicznych, oszacowań i konwencji.
