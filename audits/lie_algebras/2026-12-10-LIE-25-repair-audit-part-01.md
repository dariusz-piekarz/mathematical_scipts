# LIE-25 — audyt naprawczy, część 1 (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Wejście: commit 8df99b35c982ecc066d8f2152da98e3f7220646e, blob 308f84c9be1a07a57362f933a4c30155fa86f323. Wyjście: commit 1c1e88843f4712bfdd925b9054d44d1adf2ca157, blob a64089e3c788523c644754b0572beab9d2ede43c. Odczyt aktualnego AGENTS.md, standardów, planu i rejestrów; zgodność 5 kontrolowanych zależności potwierdzona. Pilotaż: odczyt ręczny, bez wykonawczego checkoutu i bez deklaracji wykonania P2.

## Pokrycie i rozliczenie R3/S3

Odrębny odczyt grup 1–2, w tym tekst ciągły; na wejściu wiersze 1–962, na wyjściu 1–984. 9/30 dowodów. Poniżej PASS oznacza lokalny wynik odczytu naprawczego, nie stabilizację ani formalną DK-01.

| Jednostka | R3 | S3 |
|---|---|---|
| Wstęp i kontekst globalny | PASS — A dowolna GCM, C, n>=1, rząd | PASS — rodziny, indeksy, ciało i zakres hipotez |
| lie:def:cartan-realization | PASS — obie niezależności, parowanie i wymiar, izomorfizm | PASS — typy i dziedzina funkcjonałów, kwantyfikatory |
| lie:lem:cartan-realization-dimension | PASS — rząd ograniczenia, anihilator U, nierówność wymiarów | PASS — U,L,R, baza dualna, przestrzenie i współrzędne |
| lie:thm:cartan-realization-exists | PASS — uzupełnienie wierszy, pełny rząd kolumnowy, niezależność, k=0, minimalność | PASS — M, B, współrzędne i funkcjonały |
| lie:thm:cartan-realization-unique | PASS — surjekcje p,p', wspólny obraz, dopełnienie, podniesienia, odwracalność T | PASS — U,U',W,D, dziedziny i bazy, przypadek pustych rodzin |
| Komentarz po jednoznaczności | PASS — nie orzeka jednoznaczności izomorfizmu w ogólności | PASS — odróżnia h i rozpiętość h_i |
| lie:def:kac-moody-root-lattice i komentarz | PASS — jednoznaczność współczynników, grupa, monoid, przecięcie z ujemnym monoidem | PASS — Q w h*, Q_+, wysokość, zakres i znak |
| Wstęp grupy 2 | PASS — brak relacji Serre'a w algebrze wstępnej | PASS — kontekst odziedziczony jawnie |
| lie:def:kac-moody-preliminary | PASS — wolna algebra na V, ideał relacji i iloraz, brak założenia injektywności | PASS — klasy i formalne generatory rozróżnione |
| Komentarz po definicji algebry wstępnej | PASS — przecięcie ideałów i niezależność od bazy h | naprawiono S3 — odsyłacz do wcześniejszego znaczenia relacji Serre'a, z zastrzeżeniem ogólnego przypadku |
| lie:prop:kac-moody-preliminary-universal | PASS — faktoryzacja, jednoznaczność i jednorodność wszystkich czterech rodzin relacji | naprawiono S3 — jawna definicja gradacji, suma prosta, warunek nawiasu, zakres indeksów i przynależność także elementów zerowych |
| lie:prop:kac-moody-sign-involution | PASS — zachowanie czterech rodzin relacji, kwadrat identycznością, odwracanie stopni | PASS — jawne obrazy generatorów, zakres beta |
| Kontekst części jednego znaku i H_0 | PASS — generowanie i abelowość obrazu | PASS — podalgebry i obraz liniowy rozróżnione |
| lie:thm:kac-moody-preliminary-triangular | PASS — indukcja dla nawiasów z H_0 i e_i, transport przez omega, normalizator sumy, rozłączność stopni | PASS — S i N są podprzestrzenią i podalgebrą; nie utożsamia H_0 z h przed dowodem zanurzenia |
| Przejście do reprezentacji | PASS — nie zakłada wcześniejszego zanurzenia h | PASS — cel konstrukcji jasno wskazany |
| lie:thm:kac-moody-preliminary-tensor-module | PASS — rekurencja po długości, słowo puste, usuwanie litery, wszystkie cztery komutatory | naprawiono S3 — odsyłacz do definicji reprezentacji przed użyciem, zbiór słów bazowych i dziedzina nu, nawiasy przy złożeniu rho z iota |
| lie:thm:kac-moody-preliminary-free-parts | PASS — rozdzielenie funkcjonałami, homomorfizm lewego mnożenia, wartość na 1, transport przez inwolucję i izomorfizm baz | naprawiono S3 — jawna dziedzina i przeciwdziedzina przyporządkowania a↦L_a |
| Utożsamienie po zanurzeniu | PASS — oparte na injektywności | PASS — utrzymuje znaczenie funkcjonałów |
| lie:cor:kac-moody-preliminary-weights | PASS — oba zawierania, rozdzielenie różnych funkcjonałów, składowe wielostopniowe, skończoność, niezerowe generatory proste | naprawiono S3 — jawna realizacja tensorowa przed użyciem zawierania w potędze tensorowej |

Siedem lokalnych zmian S3 w pięciu jednostkach. Bez zmiany tez i argumentów matematycznych, bez nowych przykładów. Grup 3–5 nie zaliczono; ich źródło pozostało identyczne bajtowo. Nie zalicza się tego odczytu jako czystej stabilizacji; odbiór poprawek w kolejnej wymaganej rundzie.

Etykiety pokryte: 3: \label{lie:ch:kac-moody}; 30: \label{lie:sec:cartan-realization}; 33: \label{lie:def:cartan-realization}; 67: \label{lie:lem:cartan-realization-dimension}; 117: \label{lie:thm:cartan-realization-exists}; 174: \label{lie:thm:cartan-realization-unique}; 282: \label{lie:def:kac-moody-root-lattice}; 322: \label{lie:sec:kac-moody-preliminary}; 338: \label{lie:def:kac-moody-preliminary}; 395: \label{lie:prop:kac-moody-preliminary-universal}; 477: \label{lie:prop:kac-moody-sign-involution}; 534: \label{lie:thm:kac-moody-preliminary-triangular}; 660: \label{lie:thm:kac-moody-preliminary-tensor-module}; 796: \label{lie:thm:kac-moody-preliminary-free-parts}; 898: \label{lie:cor:kac-moody-preliminary-weights}.

## Kontrole i ograniczenia

- LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1
- LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd
- LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 (szkic)

3199 wierszy, 30 dowodów, 45 etykiet, 59/59 różnych celów ref potwierdzonych w kontrolowanych źródłach, stos środowisk i lokalna unikatowość etykiet PASS. Nie wykonano pełnego resolvera, skanu archiwów, CLI pilotażu, CI ani PDF. Brak zmian rejestrów produkcyjnych i manifestów, bez aktywacji i formalnych statusów.

Następnie audyt naprawczy grupy 3 — jednorodność ideałów, największy ideał, iloraz i relacje Serre'a. Następnie grupy 4–5 i dopiero po zakończeniu pełnej rundy dwie czyste stabilizacje i sceptyczny odbiór. Pokrycie planu materiałowego 25/27, odebranego matematycznie 24/27.
