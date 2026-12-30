# AZ2-06 — przygotowanie materiałowe (30.12.2026)

- Właściciel: AZ2-owner, przygotowanie własnego przydziału AZ2-06.
- Baza odczytów: `17e91da93b63a4b62295c09f71902006b89ab3c7`. Uzgodniony rodzic: `67715b044fac18278cd7251ad74e3c4e40b66d4a`.
- Źródło: `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex`, blob `33b864455bde2d097d4fdadca4e6aabdb4b27499`, 901 wierszy.
- Tryb: szkic nieaktywny katalogowo. Nie jest to audyt naprawczy, stabilizacja, E3/DG-01, S3/R3 ani odbiór techniczny.

## 1. Kwerenda i granice właścicieli

W katalogu drafts/pl/complex_analysis_ii były wyłącznie rozdziały AZ2-01–05 i mastery, a AZ2 nie ma aktywnego wpisu książki. W sprawdzonych wykazach drafts/pl/complex_analysis_i oraz archive/pl nie wystąpił gotowy rozdział AZ2-06. Sprawdzono dotychczasowe źródła ALG-04, ALG-15 (także starszy szkic ALG-15: 118b84c73f455ce68034584a95714c09c8915851), KAT-29, AZ2-01/02/05, AZ1-15; porównano zakres ALG-09, ALG-14, TOP-24. Nie przenosimy ani nie usuwamy istniejących źródeł. Kwerenda jest ograniczona do obecnych ścieżek i wskazanych materiałów, nie jest dowodem braku materiału w całej historii repozytorium.

| Właściciel i ścieżka | Blob odczytany | Granica wykorzystania |
|---|---|---|
| ALG-04: `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` | Snopy odwracalne, Pic i algebraiczne dzielniki; nie przenosić dowodu wykorzystującego punkt generyczny ani założeń Zariski. |
| ALG-15: `chapters/pl/algebraic_geometry/15-dywizory-weila-i-cartiera-grupy-picarda.tex` | `2e68046d3f47c900c3c7ab23dee497b2e112a64d` | Dzielniki Cartiera i odpowiadające wiązki na schematach; zachować algebraicznego właściciela. |
| KAT-29: `chapters/pl/category_theory/29-presnopy-snopy-i-topologie-grothendiecka.tex` | `3d8de4c42ba711ae30bfb99d222ecbb0c37b849d` | Ogólny formalizm snopów i sklejania; tu lokalna konstrukcja analityczna. |
| AZ1-15: `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` | Arytmetyka rzędów, bez ponownego dowodu lokalnych faktów AZ1. |
| AZ2-01: `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | Powierzchnia Riemanna i snop strukturalny. |
| AZ2-02: `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex` | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` | Meromorficzność, zasada identyczności, rzędy i stała krotność włókna zwartego źródła. |
| AZ2-05: `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` | Wiązka kanoniczna, różniczki oraz modele sfery i torusa. |

**Formalne zależności:** ALG-04 i ALG-15 mają M/E linked, R/CI/PDF stale, E2 na starszych blobach odpowiednio ae439f8c70f08db07b339bf94118b71202a7ca52 oraz 5a42d552294d3f1057a226698d576a5c1132b152 i detail in_progress. KAT-29: M/E linked, R/CI/PDF unknown, E0, detail pending. AZ1-15: E3 i detail verified na identycznym blobie, R/CI/PDF pass. AZ2-01/02/05 to nieaktywne szkice po własnych lokalnych odbiorach; nie przenosić formalnego PASS. Odczyt konkretnych źródeł uzasadnia wykorzystanie lokalnych faktów; nie zastępuje formalnego odbioru wejść.

## 2. Zakres w przygotowanym szkicu

| Wiersze | Treść |
|---|---|
| 1–39 | Cel, spójność, topologia analityczna, właściciele snopów i dzielników algebraicznych |
| 40–233 | Snop funkcji meromorficznych, lokalnie skończony nośnik, dzielnik główny, efektywność, równoważność liniowa, stopień na powierzchni zwartej; rachunek zer i biegunów z AZ2-02 |
| 234–466 | Holomorficzne lokalne bazy, funkcje przejścia, ilorazowe sklejanie, lokalnie wolne snopy rzędu jeden, iloczyn tensorowy, dualność, Pic |
| 467–601 | Definicja O_X(D), lokalna baza z^{-n_p}, praca na wszystkich otwartych podzbiorach, L(D), lokalne ideały, iloczyn i równoważność liniowa |
| 602–802 | Przekroje meromorficzne, ich rzędy i dzielniki, iloraz, przekrój kanoniczny, izomorfizm wiązki mającej taki przekrój z L_D, jądro Div→Pic i dokładny opis obrazu |
| 803–901 | Stopień na obrazie Div→Pic dla zwartego X, warunki istnienia przekrojów holomorficznych, dzielnik różniczki, dwa modele (sfera i torus) |

O_D nie jest zdefiniowany przez arytmetykę z nieskończonością; dla zerowego zarodka nierówność rzędów jest spełniona automatycznie. Przyjęto konwencję e_j=g_{ij}e_i, zatem współczynniki s_i=g_{ij}s_j. Dla bazy 1/q_i snopa O_X(D) przekrój kanoniczny ma współczynnik q_i, stąd dzielnik D (a nie -D). Przy E=D+div f mnożenie przez f daje izomorfizm O_X(E)→O_X(D). Na powierzchniach niezwartych dopuszcza się nieskończony lokalnie skończony nośnik i nie wprowadza ogólnej sumy stopnia. Nie stwierdza się, że Div→Pic jest surjekcją, że każda wiązka ma globalny meromorficzny przekrój, że ell(D) jest skończony ani że deg K_X=2g−2. Riemann–Roch, Dolbeault, dualność i twierdzenia globalne pozostawiono kolejnym rozdziałom.

Przykłady wykorzystują już obliczone rzędy w AZ2-05: sfera dz=-w^{-2}dw, div(dz)=-2[infty], torus globalna różniczka bez zer, div=0. Bez nowych modeli i bez rysunków na siłę.

## 3. Kontrola przygotowawcza techniczna

- 5 sekcji, 8 definicji, 9 stwierdzeń, 2 twierdzenia, 11 dowodów, 2 przykłady.
- 27/27 etykiet unikatowych, 0 kolizji z 98 etykietami wcześniejszych AZ2-01–05; 2 lokalne odsyłacze (do własnych etykiet); 21/21 kwalifikowanych wystąpień (17 różnych celów) w 7 zgodnych źródłach, każda etykieta istnieje dokładnie raz w przypisanym źródle.
- Izolowany skan funkcją scan z audit_unit_extract.mjs (nie wykonano pełnego ekstraktora na aktywnym katalogu, bo szkic jest nieaktywny): 65 segmentów, 34322/34322 znaków, 0 diagnostyk; 21/21 self-test. Odczyt leksykalny nie daje statusu matematycznego.
- check_terminology.py oraz check_chart_terminology.py: 1/1 plik, 0 naruszeń; self-test chart PASS. check_math_standards.py: izolowany skan 0 kandydatów/0 nierozliczonych; self-test PASS. Bloby narzędzi: extractor 5c582c0b7b16ba2f94eb6df56d98e00b826c9b13, chart 01add403cf2cdfbd85a7cd8e2ff2c37638a65fef, standardy c5ad8265c6a759780b7f42447ea257a9c890bf1f, terminologia 12e51cec5a3c92ce2e97c7751606dbd6dde02162.
- Od bazy do uzgodnionego rodzica 12 commitów, 46 ścieżek (ANI1/DG/TD4), brak kolizji z zakresem AZ2 oraz źródłami właścicieli, katalogiem, rejestrami i standardami. Wymagana rewalidacja jedynie zmienionych wejść.
- Nie wykonywano CI, kompilacji/PDF, produkcyjnego resolvera ani nie zmieniano katalogu, rejestrów i AZ2-01–05. Wspólne blokady AZ2 z przekazania AZ2-05 nadal otwarte.

## 4. Następny etap

Jeden pełny audyt naprawczy AZ2-06 na blobie `33b864455bde2d097d4fdadca4e6aabdb4b27499`: odczyt wszystkich sekcji i tekstu ciągłego, definicji, argumentów, dowodów i przykładów; ocena konwencji znaków i domen, dowodu równoważności wiązek i snopów, zakresu stopnia oraz granic właścicielskich. Nie ponawiać odbioru AZ2-01–05, o ile wejścia się nie zmieniły. Bez automatycznego nadania statusu po kontroli przygotowawczej.
