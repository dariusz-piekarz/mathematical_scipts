# LIE-25 — pierwsza stabilizacja, część 1 (10.12.2026)

Właściciel LIE-owner. Źródło `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`, commit 7ff43b91d81f6ede64468016d23b2332a1672565, blob ea3399199936356d087948cc7cd398e89395a12d. Odrębny odczyt po zakończeniu pełnej rundy naprawczej. Zakres: wiersze 1–984 (grupy 1–2), 9/30 dowodów, tekst ciągły. Porównanie potwierdza identyczność zakresu z blobem a64089e3c788523c644754b0572beab9d2ede43c po naprawie grup 1–2. W tej rundzie odczytano ponownie aktualne źródło, nie zaliczono automatycznie wcześniejszego raportu.

| Jednostka (wiersz etykiety lub zakres) | R3 | S3 |
|---|---|---|
| 1–29, wstęp | PASS — konstrukcja dla dowolnej GCM stopnia dodatniego, bez symetryzowalności | PASS — ciało, n, I, A, rząd i zakres hipotez |
| 33 lie:def:cartan-realization | PASS — wymiar minimalny weryfikowany dalej, niezależność obu rodzin i warunki izomorfizmu | PASS — typy i dziedziny funkcjonałów, rodziny i indeksy |
| 67 lie:lem:cartan-realization-dimension | PASS — macierz ograniczenia A, anihilator wymiaru m-n i dolne oszacowanie | PASS — U,L,R,U*, baza dualna i m |
| 117 lie:thm:cartan-realization-exists | PASS — dopełnienie przestrzeni wierszy, pełny rząd kolumn, przypadek k=0, niezależność i minimalność | PASS — B,M, współrzędne, h i funkcjonały |
| 174 lie:thm:cartan-realization-unique | PASS — surjekcje z niezależności, wspólny obraz, dopełnienie, podniesienia i obie bazy, zachowanie parowania | PASS — T_0,p,p',W,D i T z określonymi dziedzinami i warunkami |
| 268–280, uwaga o jednoznaczności | PASS — nie twierdzi, że izomorfizm jest zawsze jedyny; przypadek pełnego rzędu | PASS — rozróżnia rozpiętość h_i od całej h |
| 282 lie:def:kac-moody-root-lattice i komentarz do końca grupy 1 | PASS — niezależność współczynników, izomorfizm Z^n, monoid i rozłączność znaków poza zerem | PASS — Q w h*, Q_+, wysokość, zakres i znak |
| 324–336, kontekst grupy 2 | PASS — nie zakłada injektywności realizacji ani relacji Serre'a | PASS — odziedziczone A,I,h,Q, algebry bez warunku skończonego wymiaru |
| 338 lie:def:kac-moody-preliminary | PASS — wolna algebra na V, ideał relacji i iloraz | PASS — odrębne formalne generatory, obrazy q i ograniczenie iota |
| Komentarz po definicji (do w. 393) | PASS — ideał jako przecięcie, niezależność od bazy h | PASS — odsyłacz do znaczenia relacji Serre'a i zastrzeżenie zakresu |
| 395 lie:prop:kac-moody-preliminary-universal | PASS — własność uniwersalna, faktoryzacja, jednorodność czterech rodzin relacji, stopnie z addytywnej grupy Q | PASS — jawna definicja gradacji, warunek nawiasu i typy danych; również przy zerowym generatorze |
| 477 lie:prop:kac-moody-sign-involution | PASS — sprawdzono znaki wszystkich czterech rodzin, kwadrat id i transport stopni w obie strony | PASS — wartości na generatorach, dziedzina, przeciwdziedzina |
| Kontekst n^± i H_0 (przed w. 534) | PASS — podalgebry generowane i abelowość obrazu, transport przez omega | PASS — H_0 jako obraz, jeszcze nie utożsamienie z h |
| 534 lie:thm:kac-moody-preliminary-triangular | PASS — indukcja dla ujemnych nawiasów, transport przez omega, normalizator S jako podalgebra, rozłączność stopni; bez założenia zanurzenia h | PASS — S,N, zakres indukcji, relacja z wcześniejszym lematem ograniczona do metody |
| Przejście do reprezentacji (przed w. 660) | PASS — niezależny dowód injektywności i braku relacji wewnątrz jednego znaku | PASS — cel konstrukcji bez ilorazu tensorowego |
| 660 lie:thm:kac-moody-preliminary-tensor-module | PASS — baza słów, rekurencja z przypadkiem pustym, usuwanie litery, wszystkie cztery komutatory, liniowość przyporządkowania H_h | PASS — rho, nu, zbiór słów, argumenty operatorów i złożenia |
| 796 lie:thm:kac-moody-preliminary-free-parts | PASS — rozdzielenie funkcjonałami, wierne lewe mnożenie przez wartość na 1, transport izomorfizmów wolnych algebr i inwolucji | PASS — typ L_a, phi, przestrzenie V^±, W i T(W)^- |
| Utożsamienie po zanurzeniu (przed w. 898) | PASS — injektywność dowiedziona przed utożsamieniem | PASS — zachowanie znaczenia funkcjonałów |
| 898 lie:cor:kac-moody-preliminary-weights | PASS — oba zawierania, rozdzielenie funkcjonałów, gradacja wielostopniowa i zgodność z izomorfizmem, skończoność wymiarów i niezerowość generatorów prostych | PASS — zakres beta, indeksy, realizacja tensorowa jawna |

Wynik: czysty odczyt zakresu 1–984, 9 dowodów, 19 jednostek i fragmentów tekstu ciągłego, zero nowych koniecznych zmian. Nie wykonano zmian źródłowych ani nie dodano przykładów. Ocena dotyczy pierwszego odczytu stabilizacyjnego, nie niezależnej recenzji ludzkiej ani formalnego DG-01.

## Zależności i kontrola

- LIE-01: 00d7ba943406312085218c36b25ec1664bbd7e42, definicja GCM.
- LIE-02: 185d0df723aa0fea74bfe9782bbe824f105e7e2c, definicje algebry, ideału i reprezentacji.
- LIE-06: 503dadfefe755b62e34237a834c4329ce44ce1f1.
- LIE-07: 43dbbf00fe7400f236690ebd5f09f913117a61dd, porównanie metod trójkątnego rozkładu i modułu najwyższej wagi, nie stosowanie twierdzeń skończonego typu w szerszych hipotezach.
- LIE-24: 3734c30e487ae00a694d1b50faf1248debc34ab4, definicja gradacji, wolna algebra tensorowa, własność uniwersalna na zbiorze, gradacja wielostopniowa i jednorodne prezentacje (zależność szkicowa).

20/20 różnych celów ref w sprawdzonej partii, 61/61 w całym źródle w zakresie kontrolowanych plików, 45 unikatowych etykiet, stos środowisk PASS. Odczyt aktualnych standardów i rejestrów; brak wykonawczego checkoutu, ręczny wariant pilotażu, bez P2. Pełny resolver i skan archiwów otwarte, bez CI/PDF, aktywacji i zmian rejestrów produkcyjnych.

Pierwsza stabilizacja: 2/5 grup, 9/30 dowodów, 984/3468 wierszy. Pełne czyste rundy nadal 0/2. Następnie pierwsza stabilizacja grupy 3 na tym samym blobie, później grup 4–5 i styków między sekcjami. Pokrycie planu materiałowego 25/27, odbiór matematyczny 24/27.
