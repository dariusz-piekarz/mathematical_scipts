# AP — inwentaryzacja archiwów i struktura, partia 04

AP-owner; migawka 88ed43897ef00a62bb97e008c7e0f2d66de8d148. Drzewo Git recursive bez obcięcia: 142 pliki .tex/.md w sources/pl i drafts/pl. Odczytano wszystkie 125 pozostałych po partii 03. Porównanie drzewa z 9690eb5217383a8ee78cee8a68923eb9f2866283: brak zmian w plikach .tex/.md w tych katalogach oraz aktywnych AA i ALG. Pokrycie oznacza skan leksykalny, nie pełny audyt ani całą historię Git.

| Grupa | Pliki | Ustalenie |
|---|---:|---|
| drafts/pl/abstract_algebra | 4 | partia 03 |
| drafts/pl/algebraic_geometry | 10 | partia 03 |
| drafts/pl/differential_algebra | 11 | DA-17 fppf; DA-19 zewnętrzny Buchberger i dwa dowody eliminacyjne |
| drafts/pl/lie_algebras | 10 | 0 trafień |
| drafts/pl/linear_algebra | 8 | 0 trafień |
| drafts/pl/mathematical_analysis_i | 9 | 0 trafień |
| drafts/pl/mathematical_analysis_ii | 1 | 0 trafień |
| sources/pl/algebraic_topology_candidate | 5 | jedno trafienie: uzupełnienie 2-adyczne grupy abelowej |
| sources/pl/differential_geometry_and_topology | 20 | 0 trafień |
| sources/pl/legacy_model_theory_2026_11_28 | 21 | 0 trafień |
| sources/pl/operator_theory_candidate | 28 | 0 trafień |
| sources/pl/operator_theory_migration_archive | 5 | 0 trafień |
| sources/pl (monolity) | 10 | ALG/CAT/AT w partii 03; 7 pozostałych w tej partii |
| Razem | 142 | 53 drafts + 89 sources |

Słownik: Buchberger, Gröbner/Grobner, going-down, Dedekind, Lasker, Fitting, Auslander, Buchsbaum, wierna płaskość (odmiany), prymarny, pierwotny ideał, uzupełnienie adyczne/ideału. W aktywnych źródłach także wybrane warianty schodzenia łańcuchów, kohomologii lokalnej i uzupełnień Krulla. Nie deklarować braku wyników zapisanych innym słownictwem. Nie przeskanowano wszystkich aktywnych skryptów Atlasu.

Archiwum teorii węzłów sources/pl/teoria grafów i węzłów w topologii rozmaitości.tex, w.8150: użycie zerowego ideału Fittinga dla modułu Alexandera z prezentacją tV-V^T. Potwierdzone aktywne GKT-18 (blob 748027deb833426e2dfd7ee2a52c3a0b0a7a2a66, w.1131). Nie odnaleziono w tym fragmencie pełnego dowodu niezależności ideałów Fittinga od prezentacji. AA-17 ma twierdzenia o minorach. AP-05 kandydat na właściciela ogólnej teorii, GKT pozostaje właścicielem zastosowania.

## Aktywne źródła

51/51 rozdziałów AA (26) i ALG (25) rozpoznanych w partiach 01–04. Nowe: AA-01–08/25/26 i ALG-02/05–11/13/14. Dodatkowy skan 26 wcześniej rozpoznanych. ALG-09 przywołuje wierną płaskość analityfikacji, ALG-13/14 zastosowania płaskiej zmiany bazy. ALG-01 w.662 zapowiada Gröbnera; AA-13 w.524 zapowiada rozkład pierwotny; ALG-04 w.1056–1057 wskazuje Laskera–Noether bez dowodu. Pełny Buchberger i Lasker–Noether nieodnalezione w zbadanym zakresie.

## Mapa luk (propozycje)

Buchberger — uzgodniony nowy dowód. Lasker–Noether — priorytetowa propozycja (istnieją definicje, przykłady, przypadek k[x] i Ass). Going-down — sprawdzić inne aktywne skrypty i jawne hipotezy. Dedekind — lokalna normalność/DVR istnieją, rozkład ideałów i odwracalność niepotwierdzone. Fitting — zastosowanie w GKT-18, minory w AA-17, propozycja niezależności od prezentacji i zmiany bazy. Uzupełnienia adyczne — Artin–Rees istnieje, dokładność i płaskość uzupełnienia do uzgodnienia. Wierna płaskość — istnieją zastosowania, proponowany rdzeń kryteriów; pełne zejście jako osobne rozszerzenie. Auslander–Buchsbaum, globalny wymiar homologiczny, lokalna kohomologia i dualność lokalna — nieodnalezione pełne dowody w rozpoznanym zakresie, bez automatycznej decyzji o dodaniu.

## Projekt v2: 22 rozdziały

| AP | Temat | Źródło / kandydat | Główne wcześniejsze AP |
|---|---|---|---|
| AP-01 | Ideały, pierwiastniki i spektrum | AA-12, ALG-00/04 | — |
| AP-02 | Lokalizacja pierścieni i modułów | AA-12/23, ALG-04 | AP-01 |
| AP-03 | Noetherowskość i twierdzenie Hilberta o bazie | AA-12/13, ALG-01/04 | AP-01, AP-02 |
| AP-04 | Pierścienie artinowskie, lokalne i Nakayama | AA-14, ALG-04 | AP-02, AP-03 |
| AP-05 | Moduły skończenie prezentowane i ideały Fittinga | AA-13/16/17, GKT-18 (zastosowanie) | AP-03, AP-04 |
| AP-06 | Płaskość, kryteria lokalne i wierna płaskość | ALG-04/12/18, AA-18, CAT-24 | AP-02, AP-03, AP-05 |
| AP-07 | Całkowitość, domknięcie całkowite i rozszerzenia ideałów pierwszych | AA-24, ALG-01/03/04/15 | AP-01, AP-02, AP-03 |
| AP-08 | Normalizacja Noether, lemat Zariskiego i Nullstellensatz | AA-22, ALG-01/04 | AP-03, AP-07 |
| AP-09 | Wymiar Krulla i wysokość ideałów | AA-23/24, ALG-04 | AP-02, AP-07, AP-08 |
| AP-10 | Rozkład prymarny, ideały stowarzyszone i nośnik | AA-13, ALG-04/17 | AP-01, AP-02, AP-03, AP-09 |
| AP-11 | Bazy Gröbnera i twierdzenie Buchbergera | Nowy dowód | AP-03 |
| AP-12 | Eliminacja, nasycenie i syzygie | DA-19, AA-12/16 | AP-02, AP-05, AP-11 |
| AP-13 | Algebra stopniowana, szereg i wielomian Hilberta | ALG-16 | AP-03, AP-05, AP-08, AP-09, AP-10 |
| AP-14 | Filtracje, Rees, Artin–Rees i przecięcie Krulla | ALG-17/18 | AP-03, AP-04, AP-13 |
| AP-15 | Uzupełnienia adyczne | Rozwinięcie Artina–Reesa | AP-06, AP-14 |
| AP-16 | Hilbert–Samuel, parametry i twierdzenie Krulla o wysokości | ALG-17 | AP-09, AP-13, AP-14 |
| AP-17 | Normalne dziedziny, DVR i pierścienie Dedekinda | ALG-04/15 | AP-04, AP-07, AP-09, AP-16 |
| AP-18 | Regularne pierścienie lokalne, ciągi regularne i Koszul | ALG-17/18 | AP-14, AP-16, AP-17 |
| AP-19 | Głębokość, Ext i Cohen–Macaulay | ALG-17, CAT-23/24 | AP-10, AP-16, AP-18 |
| AP-20 | Warunki Serre'a, normalność i przecięcia zupełne | ALG-15/17 | AP-17, AP-18, AP-19 |
| AP-21 | Moduły kanoniczne, Gorenstein i wymiar injektywny | ALG-17, CAT-23/24 | AP-18, AP-19, AP-20 |
| AP-22 | Różniczki Kählera, gładkość formalna i étale | ALG-04/12/18/22 | AP-05, AP-06, AP-18 |

Kontrola projektowa: 22 węzły, 58 krawędzi, wszystkie od wcześniejszego do późniejszego rozdziału. To kontrola listy planowanej, nie produkcyjnego grafu dowodowego. Wysokość Krulla po Hilbercie–Samuelu, normalny lokalny pierścień wymiaru 1 przed kryterium Serre'a, Koszul przed modułami kanonicznymi. Równoważność regularność–DVR w AP-18. Kompleks lokalizacji w AP-02 wymaga samodzielnej różniczki; bez zależności od kohomologii snopów. Nullstellensatz z lokalną notacją zer. AA/CAT zachowują ogólne moduły, tensor, Ext/Tor; AP używa ich przez interfejs. Nowe tematy poza uzgodnionym Buchbergerem są propozycjami. Nie aktywowano AP.

Następnie mapa migracyjna AA-12/13/14: wszystkie etykiety, również rozdziałowe, odsyłacze wewnętrzne i kwalifikowane, właściciele, statusy na blobach, rozdzielenie wyników na kilka AP. Sprawdzić kompatybilność aliasów przed jakąkolwiek migracją. Nie zmieniano źródeł matematycznych ani statusów, nie uruchamiano CI/PDF.
