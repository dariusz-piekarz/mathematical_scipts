# LIE-25 — audyt naprawczy, część 4 i domknięcie rundy (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Wejście: commit cdc18afa816e0265048bacf84131c511290a7494, blob f5589b63835a269dea8b9bd0a8230c9f08805eb4. Wyjście: commit 7ff43b91d81f6ede64468016d23b2332a1672565, blob ea3399199936356d087948cc7cd398e89395a12d. Odczyt aktualnego AGENTS.md, standardów, planu i rejestrów; zgodność 5 kontrolowanych zależności potwierdzona. Pilotaż: odczyt ręczny, bez wykonawczego checkoutu i bez deklaracji wykonania P2.

## Pokrycie i rozliczenie R3/S3

Odrębny odczyt grupy 5, 6 dowodów, definicje i tekst ciągły; na wyjściu wiersze 2394–3468. Poniżej PASS oznacza lokalny wynik odczytu naprawczego, nie stabilizację ani formalną DK-01.

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst sekcji | PASS po naprawie — symetryzowalność i nierozkładalność dotyczą wskazanych kryteriów, nie całej sekcji | naprawiono S3 — zakres hipotez każdego twierdzenia |
| lie:lem:kac-moody-symmetrizer-unique | PASS — niezerowe wpisy na krawędziach, ilorazy, spójność, n=1, dodatnie skalowanie | PASS — D,D',c określone |
| lie:def:kac-moody-matrix-types i trójpodział | PASS — przypadki rozłączne i wyczerpujące w zakresie symetryzowalnych nierozkładalnych; dodatnia przekątna wymusza oba znaki w typie nieokreślonym | naprawiono S3 — wpisy B i kolumnowa konwencja wektorów |
| Kontekst V_R | naprawiono lukę zakresu definicji: przestrzeń potrzebna także przy dowolnej GCM w kierunku 2=>1 | naprawiono S3 — definicja niezależna od symetryzowalności, baza, Q i Delta |
| lie:prop:kac-moody-symmetric-form | PASS — macierz DA, symetria, niezerowy mianownik, wzór odbicia i rachunek niezmienniczości | naprawiono S3 — dziedzina, przeciwdziedzina, kwantyfikatory, zachowanie przestrzeni jako zbioru |
| Komentarz o normach korzeni rzeczywistych | PASS — wartość 2d_i dodatnia, element jądra nie może być rzeczywisty | naprawiono S3 — definicja jądra formy |
| lie:thm:kac-moody-finite-dimension | PASS — descent wysokości, przypadek jednego generatora i wielokrotności, ograniczenie całkowitych współczynników, skończoność wymiaru z sumy prostej, uśrednianie po skończonej grupie ograniczeń, odtworzenie dodatniego symetryzatora; nie zakłada symetryzowalności w kierunku 2=>1 | naprawiono S3 — baza, generator wstępny, wielostopnie, norma, G i odwracalność ograniczeń, bijekcja grupowa |
| lie:thm:kac-moody-finite-serre-agreement | PASS po uzupełnieniu — pełny rząd, symetryzatory bloków, realizacje skończone i suma ortogonalna, hipotezy LIE-07 i LIE-06, obie własności uniwersalne, transport ideału przez izomorfizm, injektywność ograniczenia sigma | naprawiono S3 i uzasadnienia — podział I, bloki, zanurzenia, q_S i trzy odrębne algebry, jawne obrazy generatorów, L, psi, phi, H_l, jądro |
| Wniosek o prostocie w typie skończonym | PASS — wynika z rozkładu Dynkina; nie wykorzystuje Gabbera–Kaca | PASS |
| lie:thm:kac-moody-affine-kernel | PASS — PSD, moduły współrzędnych, diagonalizacja i równoważność zerowania formy z jądrem, propagacja zer przez spójność, jednowymiarowość, rząd nad Q/R/C, istnienie dodatniego wektora całkowitego, Bézout i pierwotność; jawnie wykluczono n=1 | naprawiono S3 — jądra nad poszczególnymi ciałami, przestrzenie i współrzędne diagonalizacji, zakres rodziny Bézouta |
| lie:cor:kac-moody-affine-null-lattice | PASS — delta niezerowa z niezależności, Aa=0, zachowanie przez W, całkowite jądro, jądro formy, wymiary; nie zakłada delta jako korzenia | naprawiono S3 i uzasadnienie — dowolny dodatni D, forma i jej jądro, kolumny x,y, wymiar zespolony |
| Uwaga o delta i centrum | PASS — A i A^T mają odmienne role, nie utożsamia delta z elementem centrum | naprawiono S3 — typ c i podprzestrzeń zawierająca centrum |
| Uwaga o typie nieokreślonym | PASS — nieskończony wymiar i zbiór korzeni; brak nieuprawnionego wniosku o rzędzie | PASS |

27 lokalnych zmian tekstu, obejmujących S3 i konieczne uzasadnienia oraz naprawy zakresów definicji. Nie wykryto fałszywej tezy ani błędu zasadniczego argumentu. Nie dodano przykładów ani nowych twierdzeń. Grupy 1–4 zachowane bajtowo. Nie zalicza się tego odczytu jako czystej stabilizacji.

## Łączne rozliczenie rundy naprawczej

- Grupy 1–2: 9 dowodów, 7 zmian; raport part-01, commit 8e13695d93e074469906ee1c6ddf10e516f61b89.
- Grupa 3: 6 dowodów, 14 zmian; raport part-02, commit 81a46535688f35ff77a35cf8da4d64ba1bd1a628.
- Grupa 4: 9 dowodów, 25 zmian; raport part-03, commit e4a236152a1516a275f363ab75517751c203f053.
- Grupa 5: 6 dowodów, 27 zmian; niniejszy raport.

5/5 grup, 30/30 dowodów i cały tekst ciągły wiersze 1–3468, 73 lokalne zmiany w rundzie naprawczej. Pokrycie jest historycznym pokryciem odczytu naprawczego kolejnych części z udokumentowanym zachowaniem bajtowym pozostałych części, a nie czystym odczytem końcowego bloba. Konieczna w pierwszej stabilizacji kontrola styku grup 3–5 po rozróżnieniu kopii realizacji i generatorów, a także ponowna ocena wszystkich zmienionych jednostek i wszystkich pozostałych jednostek w ramach pełnego odczytu.

Etykiety pokryte w tej partii: 2395: \label{lie:sec:kac-moody-types}; 2433: \label{lie:lem:kac-moody-symmetrizer-unique}; 2473: \label{lie:def:kac-moody-matrix-types}; 2547: \label{lie:prop:kac-moody-symmetric-form}; 2630: \label{lie:thm:kac-moody-finite-dimension}; 2860: \label{lie:thm:kac-moody-finite-serre-agreement}; 3143: \label{lie:thm:kac-moody-affine-kernel}; 3340: \label{lie:cor:kac-moody-affine-null-lattice}.

## Kontrole i ograniczenia

- LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1
- LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd
- LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 (szkic)

3468 wierszy, 30 dowodów, 45 etykiet, 61/61 różnych celów ref potwierdzonych w kontrolowanych źródłach, stos środowisk i lokalna unikatowość etykiet PASS. Nie wykonano pełnego resolvera, skanu archiwów, CLI pilotażu, CI ani PDF. Brak zmian rejestrów produkcyjnych i manifestów, bez aktywacji i formalnych statusów.

Następnie pierwsza pełna czysta stabilizacja LIE-25, grupy 1–5, w partiach z dokumentacją zakresu na zgodnym blobie. Stabilizacja 0/2 i sceptyczny odbiór otwarte. Pokrycie planu materiałowego 25/27, odebranego matematycznie 24/27.
