# AZ2-01 — przygotowanie materiałowe i szkic (26.12.2026)

- Właściciel AZ2-owner (czat AZ II), zatwierdzony zakres AZ2-01–16.
- Baza odczytów `d166b3dc0828b59536abf5b3af1a8b5a7818edd0`; rodzic zapisu `d8b0672721403ee3049438c170b1fca751c76c5c`.
- Szkic nieaktywny `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex`, blob `67dcf9e7789b2d14577d3ce7731f7f1b9d282102` (606 wierszy).
- Docelowe źródło `chapters/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` i master nie istnieją; nie zmieniamy katalogu ani formalnych rejestrów.
- Przed rozpoczęciem odczyt AGENTS, lokalnego i globalnego planu, pilotażu, standardów, katalogu, inwentaryzacji i trzech rejestrów.

## Pokrycie i właściciele

1. DG-01, sekcja atlasów i rozmaitości zespolonych: ogólny atlas maksymalny, konstrukcja CP^n i model gładki. AZ2-01 specjalizuje konstrukcję do wymiaru 1, uzasadnia dodatni wyznacznik zmian map i definiuje spójność powierzchni. Bez ponownej konstrukcji rzutowej w wymiarze n.
2. AZ1-01, AZ1-15: topologia uzwarcenia, metryka sferyczna i zgodność dwóch standardowych map. W szkicu przypomniane wzory, dowód zgodności przez odsyłacz do AZ1-15, nie powtórzono go. AZ1-04 rozpoznany jako właściciel geometrii Möbiusa; klasyfikacja automorfizmów pozostaje poza AZ2-01.
3. AZ1-02/09: pochodna zespolona, reguła łańcucha, analityczność i rzeczywista różniczka; użycie do przejść lokalnych i orientacji, bez ponawiania dowodów płaskich.
4. GT-05/07/09: Hausdorff, przeliczalna baza, zwartość. AT-04: topologiczne nakrycia, model torusa; ogólna teoria nakryć odłożona do AZ2-03. AZ1-49: definicja kraty, jej dyskretność i domkniętość; nowy dowód struktury zespolonej ilorazu, przeliczalność, Hausdorff, lokalne translacje, zwartość, schodzenie funkcji okresowych. Bez funkcji meromorficznych i twierdzeń o rodzaju.
5. ALG-04: ogólne aksjomaty snopa (`def:snop`); w AZ2-01 rzeczywiste sprawdzenie tych aksjomatów dla funkcji holomorficznych, a nie powtarzanie teorii snopów. Status rozdziału ALG pozostaje otwarty, nie zakładamy jego twierdzeń kohomologicznych.

Sprawdzono nazwy ścieżek aktywnych i archiwalnych w drzewie ITER6 oraz historycznej gałęzi `az1-integration-2026-12-08` na `4464cf9cc1fad2c7545b73e0989e438f362168c0`. Brak plików AZ1-51/52 i AZ2 w tych drzewach; historyczny plan AZ I (blob `a2bf9d649a5d29ac2a0fb52400f66f27d7c9caa7`) wprost potwierdza, że AZ1-51/52 były jeszcze nienapisane i przeniesione jako tematy do AZ II. Nie oznacza to pełnego semantycznego przeszukania wszystkich historycznych commitów. Żadne źródło nie zostało przeniesione.

### Bloby wejściowe rozpoznania

| Ścieżka | Blob |
|---|---|
| `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` |
| `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` | `99a844b81bb8d224104e155350ca3988dcb67e85` |
| `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` |
| `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` |
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` |
| `chapters/pl/complex_analysis_i/49-funkcje-eliptyczne.tex` | `a24382cf2861046fcac04b0dc930eadebf22a2a4` |
| `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex` | `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` |
| `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex` | `462acd8f3e1e350478d921429118ec19ac7f4ca8` |
| `chapters/pl/general_topology/07-zwartosc.tex` | `68938a73015cb1857de29369f0d6939d0420fb18` |
| `chapters/pl/general_topology/09-aksjomaty-przeliczalnosci.tex` | `f483271af93842198c094c95f73a68584e835215` |
| `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` |

Statusy odczytane w rejestrach (nie nadawano żadnych nowych):

| Rozdział (ścieżka skrócona) | E | DG-01 | S | E i DG zgodne z blobem |
|---|---|---|---|---|
| algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | E2 | in_progress | stale | nie / brak |
| algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex | E3 | verified | in_progress | tak |
| complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex | E3 | verified | pass | tak |
| complex_analysis_i/02-rozniczkowalnosc-zespolona.tex | E3 | verified | pass | tak |
| complex_analysis_i/04-przeksztalcenia-mobiusa.tex | E3 | verified | pass | tak |
| complex_analysis_i/09-analitycznosc.tex | E3 | verified | pass | tak |
| complex_analysis_i/49-funkcje-eliptyczne.tex | E3 | verified | pass | tak |
| differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex | E0 | pending | brak | nie / brak |
| general_topology/05-aksjomaty-oddzielania.tex | E0 | pending | brak | nie / brak |
| general_topology/07-zwartosc.tex | E0 | pending | brak | nie / brak |
| general_topology/09-aksjomaty-przeliczalnosci.tex | E0 | pending | brak | nie / brak |
| complex_analysis_i/15-funkcje-meromorficzne.tex | E3 | verified | pass | tak |

Skrypt korzysta z elementarnych definicji, konkretnych wskazanych dowodów i samodzielnych lokalnych sprawdzeń; nie nadaje statusów właścicielom. Odbiór rzeczywistych kontraktów przed formalizacją zostaje otwarty.

## Szkic

1. Mapy zespolone, atlasy, maksymalizacja, definicja powierzchni i składowe; obszar płaski.
2. Gładkość i orientacja, lokalne funkcje holomorficzne, niezależność od mapy, snop strukturalny.
3. Sfera Riemanna (odsyłacze AZ1-15/DG); torus z pełną konstrukcją topologii i atlasu ilorazowego.
4. Odwzorowania i biholomorfizmy, niezależność od pary map, składanie, zgodność z AZ1-15, rzutowanie na torus i schodzenie funkcji okresowych.

Tylko trzy uzgodnione przykłady. Nie dodano rysunków ani nowych zadań spoza planu. Nie wykorzystywano późniejszych wyników AZ2.

## Kontrola statyczna

- Parser `tools/audit_unit_extract.mjs` w wersji przypiętej do bazy (blob `5c582c0b7b16ba2f94eb6df56d98e00b826c9b13`); uruchomiono lokalną funkcję scan na kopii tekstu (Node 24.24.0, Python 3.12.16; nie pełne CLI zależne od checkoutu). Self-test 21/21, 47 segmentów, pełna rekonstrukcja znakowa zakresów, 0 diagnostyk; 4 definicje, 6 stwierdzeń, 6 dowodów, 3 przykłady oraz 4 węzły strukturalne. Fragmenty tekstu ciągłego wymagają osobnego odczytu semantycznego.
- 18 unikalnych etykiet i 10 lokalnych wystąpień odsyłaczy (cele istnieją).
- 24 wystąpienia kwalifikowanych odsyłaczy (21 różnych celów), wszystkie deklaracje etykiet istnieją w odpowiednich odczytanych plikach. Sprawdzenie statyczne, nie wynik wykonawczego resolvera.
- `check_chart_terminology.py --paths`: 1 plik, 0 naruszeń. `check_terminology.py --paths`: 1 plik, 0 naruszeń na identycznej lokalnej kopii pod ścieżką chapters/pl, ponieważ narzędzie pomija szkice. Kopia nie została aktywowana. Brak nietangencjalnej terminologii w nowym tekście.
- Weryfikacja skrótu Git lokalnego źródła: `67dcf9e7789b2d14577d3ce7731f7f1b9d282102`.
- Brak CI/PDF i pełnego indeksu aplikacji, nie deklarujemy PASS tych bramek. Brak formalnego E3/DG-01, DK-01 S3/R3; to przygotowanie.

## Uzgodnienie ruchomej gałęzi i wznowienie

Między bazą a rodzicem zapisu drzewo zmieniło się w niezwiązanych kolejkach GMT, HA, GMET oraz ich metadanych. Porównano wszystkie odczytane pliki właścicieli, instrukcje, lokalny plan i skanery: zgodne bloby. Ponownie odczytano cztery zmienione rejestry/katalog, zgodny zakres 12 właścicieli rozpoznania i brak AZ II w katalogu. Zachować zmiany innych czatów.

Następnie: jeden audyt naprawczy całego szkicu, w tym ręczna kontrola tekstu ciągłego i zależności. Potem E3/DG-01, S3/R3 i odbiór techniczny według AGENTS. Nie powtarzać odbiorów AZ I.
