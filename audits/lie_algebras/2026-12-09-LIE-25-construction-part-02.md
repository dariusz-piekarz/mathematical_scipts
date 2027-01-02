# LIE-25 — tworzenie grupy 2 (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Commit źródłowy a53ce4f6b93372087892d3b3a373665829919ecf, blob ee5e39fd9d8b67cd27553f7c38c39170a12a8094. Grupa 1 zachowana bajtowo (poprzedni blob 7b83c92bc73d702e7a6fe886fdcd567bd71369c0). Odczyt AGENTS.md, aktualnego planu, standardów, rejestrów i raportu przeglądu; sprawdzenie źródeł i zgodności blobów bezpośrednich zależności.

## R3/S3 przy tworzeniu

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst sekcji | Bez skończoności algebry i bez symetryzowalności A | Odziedziczona realizacja, ciało C, I, Q |
| lie:def:kac-moody-preliminary | Wolna algebra na sumie prostej V, iloraz, istnienie ideału, nie zakłada injektywności | Rozróżnienie formalnych generatorów, klas i mapy iota; wszystkie relacje indeksowane |
| lie:prop:kac-moody-preliminary-universal | Przejście przez ideał, jednoznaczność i jednorodność czterech rodzin relacji | Dziedziny i przeciwdziedziny, baza V, stopnie w Q |
| lie:prop:kac-moody-sign-involution | Cztery rodziny relacji zachowane, kwadrat identycznością, odwracanie stopni | Automorfizm określony na wszystkich generatorach |
| Kontekst części dodatniej i ujemnej | Istnienie najmniejszych podalgebr, abelowość obrazu realizacji | H_0 jako obraz iota, rozróżnienie od samej h |
| lie:thm:kac-moody-preliminary-triangular | Indukcja po nawiasach, stabilność sumy, argument podalgebry normalizującej sumę, bezpośredniość przez gradację | Trzy podprzestrzenie, zakresy stopni, osobno stopień zero |
| lie:thm:kac-moody-preliminary-tensor-module | Jednoznaczna rekurencja, usuwanie jednej litery, wszystkie cztery komutatory, słowo puste | T(W), lambda, nu, operatory i reprezentacja jawnie określone |
| lie:thm:kac-moody-preliminary-free-parts | Rozdzielanie wektorów przez funkcjonały, wierność mnożenia z lewej przez wartość na 1, transport przez inwolucję | Kanoniczne homomorfizmy z wolnych algebr i ich obrazy |
| Utożsamienie po zanurzeniu | Dopiero po dowodzie injektywności | h utożsamiona z obrazem, zachowane funkcjonały |
| lie:cor:kac-moody-preliminary-weights | Oba zawierania dla przestrzeni wag, skończoność wszystkich składowych, niezerowe generatory proste | beta w Q jako funkcjonał, rozmiar składowych, przypadek zero i mieszane znaki |

Kontrola przy pisaniu, nie odrębna stabilizacja ani formalna DK-01. Grupa 2: 1 definicja, 6 dowodów, 642 dodatkowe wiersze. Łącznie 961 wierszy, 9 dowodów, 15 etykiet, 18 różnych celów ref. Etykiety: 3: \label{lie:ch:kac-moody}; 30: \label{lie:sec:cartan-realization}; 33: \label{lie:def:cartan-realization}; 67: \label{lie:lem:cartan-realization-dimension}; 117: \label{lie:thm:cartan-realization-exists}; 174: \label{lie:thm:cartan-realization-unique}; 282: \label{lie:def:kac-moody-root-lattice}; 322: \label{lie:sec:kac-moody-preliminary}; 338: \label{lie:def:kac-moody-preliminary}; 392: \label{lie:prop:kac-moody-preliminary-universal}; 462: \label{lie:prop:kac-moody-sign-involution}; 519: \label{lie:thm:kac-moody-preliminary-triangular}; 645: \label{lie:thm:kac-moody-preliminary-tensor-module}; 777: \label{lie:thm:kac-moody-preliminary-free-parts}; 878: \label{lie:cor:kac-moody-preliminary-weights}.

## Zależności i kontrola techniczna

- LIE-01: 00d7ba943406312085218c36b25ec1664bbd7e42.
- LIE-02: 185d0df723aa0fea74bfe9782bbe824f105e7e2c.
- LIE-07: 43dbbf00fe7400f236690ebd5f09f913117a61dd; wykorzystano argumenty przed ilorazowaniem przez relacje Serre'a, nie zastosowano twierdzeń o skończonym układzie korzeni do dowolnej macierzy.
- LIE-24: 3734c30e487ae00a694d1b50faf1248debc34ab4; wolna algebra, gradacja wielostopniowa, prezentacja jednorodna. Zależność pozostaje szkicowa.

4/4 bezpośrednich zależności zgodne. Wszystkie cele ref istnieją w szkicu lub odczytanych źródłach. Stos środowisk i unikatowość etykiet lokalnie PASS. Nie narzucono relacji Serre'a. Nie dodano przykładów. Pełny resolver i skan archiwów otwarte, brak wykonawczego checkoutu i P2. Bez aktywacji, formalnych E3/DG-01/DK-01, zmian rejestrów produkcyjnych i manifestów, CI/PDF.

## Punkt wznowienia

2/5 grup napisanych w LIE-25. Pokrycie ukończonego materiału i odbioru matematycznego 24/27 według planu. Następnie grupa 3: jednorodność ideałów, największy ideał z zerowym przecięciem z h, konstrukcja g(A), dowód relacji Serre'a i naturalna surjekcja z prezentacji przez te relacje; nie utożsamiać prezentacji z g(A) bez odrębnego twierdzenia. Integracja LIE-18–24 odrębnie.
