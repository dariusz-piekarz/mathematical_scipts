# AZ1-44 — rozpoznanie materiałowe i przygotowanie (20.12.2026)

Właściciel roboczy AZ I. Zakres edycji wyłącznie `drafts/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex`, lokalny plan i ten raport. Baza odczytów `3d784dd7d37d2c502d42f3e3c1a41919164c087a`, rodzic `b271ff8f0bb17da582dd65a5a9971bf055e5c723`; delta wyłącznie nieaktywna ekspansja TD4-19, bez wpływu na wejścia AZ I. Szkic `7322e8a7b35f3abcbf342555bce8bc2871394145` (731 wierszy).

## Rozpoznanie i rozdzielenie właścicieli

- Przeszukano aktywny katalog, dostępny indeks kodu GitHub (Bergman, Bergmana, Szegő, reprodukujące) oraz materiał archiwalny OP-25. Wyniki ograniczone do dostępnego indeksu i zidentyfikowanych archiwów, nie pełne przeszukanie historii wszystkich gałęzi.
- OP-25, aktywny blob `26aac2c4549fe31d13f05c34edeacf6ce1b0498b`, archiwalny `sources/pl/operator_theory_candidate/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex`, blob `56cf87276c262a91c1ef675406b35a406332fedb`. Przypisano OP-25 ogólną teorię RKHS, jądra dodatnie, Moore'a–Aronszajna, interpolację minimalnej normy i mnożniki. Przypomniano z odsyłaczami istniejące obliczenia jąder dysku, bez powielania ich pełnych dowodów. Rozdział OP-25 ma E3, DG-01 in_progress; użyte kontrakty odczytane, bez awansu.
- Plan AZ I w pozycji 44 wskazywał OP-25,42; w aktywnym katalogu OP kończy się na OP-28, zatem nie tworzono fikcyjnego celu OP-42. Konkretne zależności wyznaczono według poniższej listy (w tym AZ1-42, AF-13 oraz HA-12). Wielowymiarowe jądra i metryki pozostają w planie AZ III; nie rozbudowywano ich w AZ I.
- Zachowano właścicieli wyników metrycznych, całkowych, Hilbertowskich, analitycznych i brzegowych. 14 rzeczywistych właścicieli, aktualne bloby i statusy szczegółowości/przykładów:
  - `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`, M=verified, E=E3.
  - `chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex`: `364977f823fb630b0b4527625b960e003c1d8ba8`, M=verified, E=E3.
  - `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`, M=verified, E=E3.
  - `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`, M=verified, E=E3.
  - `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex`: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1`, M=verified, E=E3.
  - `chapters/pl/complex_analysis_i/25-odwzorowania-konforemne.tex`: `8e0d4ffef53e6a087cfc66c2c046a9a17f108344`, M=verified, E=E3.
  - `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`: `4211c95875af495a0bc03592668b238388a3c468`, M=verified, E=E3.
  - `chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex`: `a929412e3ed8784163d6fd3101c468d518a836a3`, M=pending, E=E2.
  - `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex`: `f3b6b0a687891c507585dabd9738ef8acad83c7b`, M=pending, E=E0.
  - `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex`: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`, M=pending, E=E0.
  - `chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex`: `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4`, M=pending, E=E0.
  - `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex`: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`, M=pending, E=E0.
  - `chapters/pl/harmonic_analysis/12-transformacja-hilberta.tex`: `ff9c0e93d56aaa70b3604f38ebf1938aca05177b`, M=verified, E=E3.
  - `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex`: `26aac2c4549fe31d13f05c34edeacf6ce1b0498b`, M=in_progress, E=E3.
  Statusy pending/in_progress nie są PASS; nie zmieniano ich. Właściwe twierdzenia/definicje sprawdzono w rzeczywistych źródłach.

## Przygotowany zakres

1. Definicje A^p dla 0<p≤∞, quasi-norma dla p<1 i metryka potęgowa, ewaluacja z nierówności średniej, zupełność, aproksymacja radialna i gęstość wielomianów na dysku, osadzenie H^p w A^p.
2. Jądro Bergmana na dowolnym obszarze, również możliwość zdegenerowanego jądra, przekątna i ekstremum ewaluacji, baza ortonormalna i jednostajna bezwzględna zbieżność rozwinięcia na zwartych, wzór dyskowy, rzut ortogonalny L² i ograniczoność rzutu dyskowego na L^p dla 1<p<∞ (ważone oszacowanie Schura z dowodem).
3. Zmiana zmiennych i transformacja jądra Bergmana przez dowolny biholomorfizm oraz przeplatanie rzutów.
4. Jądro Szegő z H², rzut brzegowy i wzory Fouriera, zgodność normalizacji, transformacja wraz ze wzorem całkowym dla obrazu dysku przez biholomorfizm przedłużony na większy dysk. Nie utożsamiano miar powierzchniowej i brzegowej ani nie uogólniano transformacji na nieregularny brzeg.

12 jednostek formalnych (3 definicje, 7 twierdzeń, 2 stwierdzenia), 9 dowodów, 4 sekcje, 0 nowych samodzielnych przykładów. Tekst ciągły i dowody do audytu naprawczego.

## Kontrole

- Parser i resolver z aktualnej bazy, 47 rzeczywistych rozdziałów AZ I (niezmienionych od poprzedniego odbioru) i rzeczywiste zewnętrzne źródła użytych właścicieli. 17/17 etykiet unikatowych, 31/31 wystąpień kwalifikowanych do 28 celów, 11/11 lokalnych odsyłaczy, 0 kolizji z aktywnym AZ I. Bilans środowisk PASS.
- Skaner standardów (`tools/check_math_standards.py`, blob `c5ad8265c6a759780b7f42447ea257a9c890bf1f`) na szkicu: 0 kandydatów; self-test PASS. Terminologia: granice niestyczne.
- Nie wykonano audytu naprawczego, E3/DG-01, DK-01, aktywacji, formalizacji, kompilacji PDF ani produkcyjnego resolvera. 47/50 aktywnych; istniejący odbiór AZ1-43 i osobna formalizacja AZ1-40 bez zmian.

**AZ1-44 — Następnie:** jeden audyt naprawczy 12 jednostek, 9 dowodów, wprowadzenia i 4 sekcji tekstu ciągłego, potem wspólny E3/DG-01 oraz wspólny S3/R3; bez ponawiania AZ1-43.
