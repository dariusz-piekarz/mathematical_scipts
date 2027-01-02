# TD4-17/GW-65 — izolowany odbiór techniczny (etap 65, 27.12.2026)

## Wejście i zakres

- Punkt odniesienia ITER6: `8951c5a8d18442303b63bce8b6ac48f4c8d42003`; wynik etapu 64 w [raporcie DK-01](TD4-17-GW65-DK01-delty-2026-12-27.md).
- Kandydat przed odbiorem: `c56337c824c7bb2cf4c2e85c0ced7488d2d55e8d`. Końcowy blob: `b797b54508854d00dcf1bba552c8ebacca8103f3`.
- Dane wejściowe: 18/18 źródeł zależności merytorycznych oraz 4/4 źródeł kontrolnych niezmienione. Nie otwierano ponownie zakończonych audytów.
- Przed zapisem sprawdzono zmianę HEAD do `62492b6b1f6a05791d8e5f05bc16f18cbd804300`: dotyczyła jedynie AF, bez zmiany wejść TD4-17 ani planu DG/TD.

## Kompilacja i poprawka techniczna

Preambuła identyczna z używaną w izolowanym podglądzie na etapie 61: master DG `032f7312468b17391d7219f6505833eb9cdaa47d`, awaryjna definicja atlasref z mastera AL `d8209f5c1cca96c4ae4614b8e022e725bc6acb0c`, numer rozdziału 17. Lokalnie odtworzono konfigurację TeX (TEXMF, TEXFORMATS i TEXFONTMAPS), bez zmian preambuły repozytorium.

Pierwsza kompilacja wskazała w wierszu 731 ostrzeżenie o polskim znaku w trybie matematycznym. Jedyna korekta: `s_{\rm koniec}` i `s_{\rm początek}` zastąpiono przez `s_{\text{koniec}}` i `s_{\text{początek}}`. Bez zmiany symboli, hipotez, rachunku, etykiet lub treści dowodu. Kontrola delty technicznej, nie ponowny audyt merytoryczny.

| Kontrola końcowa | Wynik |
|---|---|
| latexmk -pdf -halt-on-error -interaction=nonstopmode -file-line-error | kod 0 |
| PDF | 48 stron A4, 581491 bajtów |
| Błędy, ostrzeżenia LaTeX, brakujące znaki, niezdefiniowane lokalne odsyłacze, Overfull | 0 |
| Underfull hbox | 3 (wiersze 1775–1785, 1897–1901, 4392–4408); nieblokujące |
| Oględziny renderu | 48/48 stron w przeglądzie miniatur; szczegółowo strony 5, 35, 37 (rysunki) oraz 8 (korekta) |
| Etykiety źródłowe / AUX | 77/77, wszystkie unikatowe |
| Odsyłacze lokalne | 164/164 |
| Odsyłacze kwalifikowane | 42/42 źródłowo, 37 różnych celów w 18 zależnościach |
| TikZ | 3/3 zachowane, bez zmian |
| Ekstraktor jednostek | 283 segmenty bez luk; self-test 21/21 |
| Diagnostyka ekstraktora | 4 rozpoznane przypadki unknown_environment: scope wewnątrz zachowanych TikZ |
| Kontrola mapy/terminologii | 0 naruszeń |

Odciski SHA-256 lokalnych artefaktów:
- PDF: `ae6ff97cbbc4fac8b95bd9a2971a52ca41f122bd410dba51336d4aa08e5daae7`
- LOG: `af6feaa770e8436747166f8fb7126bbe99d773dc8e065c7e130552a5bc13b633`
- AUX: `b374c23d6300939ba847411fa553e48594d74aa8e640f0c48ba8328167989106`
- Wrapper: `816d90ac5c42b8ca388a8a09989a3e84aefb7f443e99b65e88d8de6b2b49d880`

## Przypięte źródła (22/22)

- `d7059bf199e2bb5bced28e132ea949f5a1e2d832` — `chapters/pl/algebraic_topology/26-kategorie-pochodne-struktury-hodge-a-cykle-zanikajace-i-monodr.tex`
- `2543a4ed5aa0e07b55215c6471a318ae209b697a` — `chapters/pl/algebraic_geometry/10-geometria-algebraiczna-a-topologia-od-cykli-do-twierdzen-lefsc.tex`
- `72853541e9f78dbc61faf23bf63bfabe5ce50a1c` — `chapters/pl/differential_geometry_and_topology/18-teoria-morse-a-punkty-krytyczne-uchwyty-i-przeplyw.tex`
- `b8318c2d0472c73df83520e7d3084bcc77248244` — `chapters/pl/differential_geometry_and_topology/19-kobordyzmy-i-rachunek-uchwytow.tex`
- `36f84b6cf5c4899a46ccb144aeb070837fb90db3` — `chapters/pl/graph_and_knot_theory/22-wezly-i-rozmaitosci-czterowymiarowe.tex`
- `48b0cbe63af983517b750df1fcc5d74f3963be95` — `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex`
- `2f9c415001ae94d1a5b61d542f3aa7733f178f40` — `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex`
- `39c91f05c6c841b0e85e7709ea35c574ad8b629c` — `chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex`
- `219564f485aa8370427054f4be40b0207358a199` — `chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex`
- `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` — `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`
- `e09e6f3267e4b3143cd05e653d547217deb6932d` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex`
- `6ca2a0ebab41272f9fe760022f040f85057b8af4` — `chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex`
- `21583003c5ade726c9691d1a839eb0f56e7788ce` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex`
- `71792a1a8946c2c0591c82a230c5fa220e584478` — `chapters/pl/graph_and_knot_theory/26-wymierna-kontrakcja-od-grafow-plumbingowych-do-egzotycznych-cz.tex`
- `15b6f1a33d60932dffc212cb6f5b8ce32dc4200c` — `chapters/pl/graph_and_knot_theory/27-uogolniona-wymierna-kontrakcja-i-lancuchy-cpq.tex`
- `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2` — `chapters/pl/topological_graph_theory/16-grafy-wazone-plumbing-i-operacje.tex`
- `70e61310256173a2798f7001f8e128b27c5a27ce` — `chapters/pl/graph_and_knot_theory/31-egzotyczna-czterorozmaitosc-parka-konstrukcja-i-topologia.tex`
- `0c3e19c313d18681e139453ae84fd0f091865c4b` — `chapters/pl/algebraic_geometry/02-geometria-rzutowa-punkty-w-nieskonczonosci-krzywe-i-przeciecia.tex`
- `33b374265b9251b13e637d32ae4a4e722bb688d8` — `chapters/pl/graph_and_knot_theory/65-rozwloknienia-lefschetza-i-monodromia.tex`
- `a3214d07f7fd2b33b399576b10421cf2aaa3dd9e` — `chapters/pl/graph_and_knot_theory/66-otwarte-ksiegi-i-chirurgia-kontaktowa.tex`
- `b3526526cf642ec40a86e81898cfd0966fd1a12b` — `chapters/pl/graph_and_knot_theory/28-wprowadzenie-do-teorii-seiberga-wittena-i-zastosowan-w-wymiarz.tex`
- `2ac2dc38b7752819fda6ff8655670dc019a28c7a` — `chapters/pl/graph_and_knot_theory/33-chirurgia-wzdluz-wezla-i-niezmienniki-czterorozmaitosci.tex`

## Decyzja

Izolowany odbiór techniczny końcowego kandydata PASS. Kwalifikowane odsyłacze sprawdzono w rzeczywistych źródłach, nie w produkcyjnym resolverze; awaryjny atlasref w podglądzie nie jest dowodem działania routingu. Kandydat pozostaje nieaktywny, GW-65 wciąż aktywny; bez formalnego awansu statusów i bez produkcyjnego CI/PDF. Kolejny krok: przygotowanie migracji P0 siedmiu rozdziałów, domknięcie kanonicznego właściciela TD4-17 oraz mapy aliasów/routingu GW-65; następnie rewalidacja wejść zmienionych przez migrację i CI.
