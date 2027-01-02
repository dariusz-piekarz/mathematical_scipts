# DG-06 — izolowany odbiór techniczny i przekazanie centralne (02.01.2027)

## Zakres i przypięte wejścia

- Kandydat `sources/pl/dg_td_split_2026_12_16/dg06_09/DG-06-metryki-dlugosc-i-objetosc.tex`, blob `26c8372baf032102f943bc718c4265622156304f`; podstawa odczytu i zapisu `9d0d78d7d60151c07d94daecf3fc80938c441430`.
- Bez zmian w źródłach DG01–06; wcześniejsze świadectwa [E3/DG-01](DG-06-E3-DG01-02.md) i [S3/R3 z DK-01](DG-06-DK01-02.md) zachowują moc. 37/37 jednostek, 14 dowodów, 13 przykładów, 7 ilustracji; nie powtarzano audytów i 500 kontroli numerycznych.
- 17/17 zależności zgodnych z DK-01, sprawdzonych ponownie na przypiętym commicie; hash-object lokalnych wejść DG01–06, mastera, listingów i skanerów zgodny. Preambuła i listingi bez zmian względem odzyskanego izolowanego składu DG01–05. Rejestry i aktywne źródła tylko do odczytu.

| Zależność | Blob |
|---|---|
| `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-rozmaitosci-gladkie.tex` | `8903ab26a5e4b474c284344ea41f1a7b850bcde7` |
| `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-wiazki-wektorowe.tex` | `d8907d0d22b035d655d53da89b276927eb9a89e0` |
| `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-03-pola-wektorowe-i-przeplywy.tex` | `280f6ab487f27bb85f1f7ae24cf49424cccdb8dc` |
| `sources/pl/dg_td_split_2026_12_16/dg04_05/DG-04-pola-tensorowe-formy-i-rachunek-Cartana.tex` | `0f909e7429893843cd07cf2b622add80a1709f3f` |
| `sources/pl/dg_td_split_2026_12_16/dg04_05/DG-05-orientacja-calkowanie-i-Stokes.tex` | `4feeca669a6b94d654b70f02288a8ba2fed3502b` |
| `chapters/pl/differential_geometry_and_topology/12-koneksje-i-transport-rownolegly.tex` | `f48e3bf423b972633da5ea1c541e955cacf11a0c` |
| `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex` | `3273de577f24aadcc87866a52cd897c5c8ceb80f` |
| `chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex` | `45c2743fb8e2a5c5d923a31967251b283316c3b2` |
| `chapters/pl/geometric_measure_theory/05-wymiary-hausdorffa-minkowskiego-i-pakowania.tex` | `a28f765c063aa4cda9e6db8dea4992c33ca53947` |
| `chapters/pl/geometric_measure_theory/07-miary-na-rozmaitosciach-ujecie-miarowo-teoretyczne.tex` | `4d4047ed86b112f940e124a6d1b885a2a0070f0c` |
| `chapters/pl/mathematical_analysis_ii/34-miara-hausdorffa-i-calkowanie.tex` | `0c3369d2e2e5a9797a746060590e6e5cd036b0cf` |
| `chapters/pl/mathematical_analysis_ii/37-calki-powierzchniowe-i-miara-hausdorffa.tex` | `b645220893a2a20606088ddcd34ee6b87adeaf4b` |
| `chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex` | `b4a344846faff198e5c6bf3636086e4601277636` |
| `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` | `273a00c2d55f5e4bb2add3e9728d9d5504e62d1b` |
| `chapters/pl/geometric_measure_theory/10-wzor-na-pole-powierzchni-i-krotnosci.tex` | `c744356fe3c0a4e5af7ec9904f345ffd59fa59c7` |
| `chapters/pl/differential_geometry_and_topology/11-tensor-metryczny-dlugosc-i-miara.tex` | `e7bc28c89740e9e183277abbfdd16862397def6c` |
| `sources/pl/dg_td_split_2026_12_16/raw/DG/DG11-11-tensor-metryczny-dlugosc-i-miara.tex` | `e7bc28c89740e9e183277abbfdd16862397def6c` |
| `books/pl/differential_geometry_and_topology.tex` | `032f7312468b17391d7219f6505833eb9cdaa47d` |
| `latex/pl/code-listings.tex` | `272631f441b09f5b53048026970490ebcef0d39d` |
| `tools/check_math_standards.py` | `c5ad8265c6a759780b7f42447ea257a9c890bf1f` |
| `tools/check_chart_terminology.py` | `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef` |
| `tools/check_lebesgue_notation.py` | `0a3ac7bb7cb32ca1eb4756c947cbed5a27401b61` |

## Statyka i odsyłacze

- 268/268 unikatowych etykiet w DG01–06, 0 kolizji; 70/70 DG06 w aux. Z 74 zwykłych wystąpień 69/74 rozwiązuje aux, pozostałe 5/5 wskazuje na istniejące etykiety przyszłego DG07 (stary DG12) i DG09 (stary DG14). Nie wprowadzano sztucznych etykiet.
- 18/18 kwalifikowanych wystąpień, 17/17 różnych celów rozliczonych źródłowo; lokalny `atlasref` drukuje drugi argument, zatem nie jest to dowód globalnego resolvera.

| Cel kwalifikowany | Liczba | Fizyczna ścieżka |
|---|---:|---|
| `AM2-40::ma2:thm:green-circulation` | 1 | `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` |
| `GMT-07::thm:riemann-radon-27` | 1 | `chapters/pl/geometric_measure_theory/07-miary-na-rozmaitosciach-ujecie-miarowo-teoretyczne.tex` |
| `GMT-10::thm:immersion-area-28` | 1 | `chapters/pl/geometric_measure_theory/10-wzor-na-pole-powierzchni-i-krotnosci.tex` |
| `GMT-10::thm:gmt10-manifold-area` | 1 | `chapters/pl/geometric_measure_theory/10-wzor-na-pole-powierzchni-i-krotnosci.tex` |
| `AM2-37::ma2:ex:surface-graph` | 1 | `chapters/pl/mathematical_analysis_ii/37-calki-powierzchniowe-i-miara-hausdorffa.tex` |
| `AM2-37::ma2:ex:surface-paraboloid` | 1 | `chapters/pl/mathematical_analysis_ii/37-calki-powierzchniowe-i-miara-hausdorffa.tex` |
| `AM2-37::ma2:ex:surface-sphere-moment` | 1 | `chapters/pl/mathematical_analysis_ii/37-calki-powierzchniowe-i-miara-hausdorffa.tex` |
| `AM2-39::ma2:ex:flux-graph` | 1 | `chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex` |
| `AM2-39::ma2:thm:flux-form` | 1 | `chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex` |
| `GMT-04::def:hausdorff-measure-26` | 1 | `chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex` |
| `GMT-05::def:hausdorff-dimension-26` | 1 | `chapters/pl/geometric_measure_theory/05-wymiary-hausdorffa-minkowskiego-i-pakowania.tex` |
| `GMT-07::thm:gmt07-intrinsic-hausdorff` | 2 | `chapters/pl/geometric_measure_theory/07-miary-na-rozmaitosciach-ujecie-miarowo-teoretyczne.tex` |
| `GMT-04::thm:hausdorff-borel-26` | 1 | `chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex` |
| `GMT-04::thm:hausdorff-lipschitz-26` | 1 | `chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex` |
| `GMT-04::rem:hausdorff-convention-26` | 1 | `chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex` |
| `GMT-04::thm:gmt04-geometric-calibration` | 1 | `chapters/pl/geometric_measure_theory/04-miara-hausdorffa-i-wymiar-hausdorffa.tex` |
| `AM2-40::ma2:thm:gauss-divergence` | 1 | `chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex` |

- Self-testy standardów matematycznych, terminologii map i notacji Lebesgue'a (6 testów) zaliczone; bezpośrednio wywołane funkcje skanerów kontekstowych dla wszystkich 6 plików: 0 naruszeń standardów matematycznych i terminologii map; 0 błędów notacji Lebesgue'a. Trzy nieautomatyczne wskazania DG06 (w. 1899, 2014, 2043) to element pola/strumień, obok jawnego zapisu $\\dd\\lambda_2$ dla całki Lebesgue'a. Nie zmieniano poprawnej notacji. Pięć wskazań zamrożonego DG05 pozostaje w historycznym zakresie, brak błędów. Nie uruchamiano globalnych gate'ów ani checku listingów bez pełnego checkoutu.

## Izolowany PDF

- Preambułowy wzorzec z mastera, 6 dokładnych kandydatów zamiast listy produkcyjnej. Lokalny `candidate.tex` SHA-256 `1d31b0d8f8d8214c1409723f3befac7d3272b89b6b1d667574170795419851d2`. TeX Live 2025/dev Debian; jawne ścieżki TEXMF, istniejący format i mapa fontów, bez zmian repozytorium.
- `latexmk -pdf -g -interaction=nonstopmode -halt-on-error -file-line-error candidate.tex`: 2 przebiegi, kod 0, 178 stron, DG06 str. 151–178 (28 stron); 1557200 bajtów, SHA-256 PDF `00233448d2d706aea30efb1843ed90b10749c00cd13340b58a01c7e6031a6338`. Artefakt lokalny, nie PDF produkcyjny.
- 0 overfull, 4 niekrytyczne underfull DG06 (w. 1449–1455, 1649–1655, 1810–1817, 1868–1883), 5 underfull i 2 ostrzeżenia float z kontekstu. Wzrokowo żaden z czterech akapitów nie wymaga korekty. Brak zmian składu źródłowego.
- Kontrola automatyczna 178/178 stron: 0 pustych stron, 0 bloków tekstu poza stroną; 9 wystąpień znaków zapytania odpowiadających wyłącznie izolowanym odsyłaczom. Cztery znane z DG01–05: `sec:kolnierz-15`, `sec:uchwyt-morse-17`, `thm:poincare-hopf-16`, `thm:holonomia-lokalny-produkt`. Pięć w DG06:
  - `thm:levi-civita`, `eq:pochodna-kowariantna-krzywa` — fizycznie DG12, docelowo DG07.
  - `eq:riemann-def`, `ch:krzywizna` (2 wystąpienia) — fizycznie DG14, docelowo DG09.
- Wzrokowo 28/28 stron w arkuszach kontrolnych, 7/7 rysunków w powiększeniu 1,7× (153, 159, 160, 161, 164, 168, 173). Brak obcięć, kolizji etykiet i przepełnień. Zachowano wszystkie rysunki bez modyfikacji.

## Przekazanie

DG06 merytorycznie zakończony, izolowany odbiór techniczny zakończony w zakresie dostępnego kontekstu; zamrozić blob do centralnego odbioru produkcyjnego. 70/90 dawnych etykiet fizycznie w DG06, 20/90 przypisanych w archiwalnym podziale do późniejszych rozdziałów, bez utraty treści:
- DG-19: w. 823–825, `sec:metryki-lorentzowskie`.
- DG-19: w. 845–1131, `prz:poincare-czas-urojony`, `eq:poincare-minkowski`, `eq:poincare-complex-metric`, `eq:poincare-complex-boost`, `fig:poincare-boost`, `prz:metryka-schwarzschild`, `eq:schwarzschild`, `prz:metryka-kerr`, `eq:kerr`, `prz:flrw-metryka`, `eq:flrw-metryka`.
- DG-16: w. 1132–1477, `sec:rozmaitosci-spinowe`, `def:rozmaitosc-spinowa`, `thm:spin-kryterium-w2`, `def:spin-torsor`, `thm:spin-klasyfikacja-h1`, `prz:spin-cp2-nie-spin`, `def:lorentzowska-rozmaitosc-spinowa`, `prop:spin-lorentz-kryterium`.
Centralnie pozostają: formalne E3, DG-01, DK-01, kanoniczny routing i aliasy, docelowy resolver, bramka regresji, docelowe CI/PDF, rejestry i aktywacja. Nie nadajemy formalnego PASS na podstawie izolowanego składu.

Następnie DG-07 — koneksje i transport równoległy, odczyt istniejącego DG12 oraz pełniejszych zgodnych odpowiedników w innych skryptach. DG01–06 pozostają zamrożone.
