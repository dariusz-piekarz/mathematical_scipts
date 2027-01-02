# AZ1-45 — rozpoznanie materiałowe i przygotowanie, partia 1 (20.12.2026)

Baza: `3ed07b6cd789108b83791b9765982a459840a971`; rodzic: `8da1bc3943d3805b472e7d1bdfbc91e1814d1ad0`. Trzy równoległe commity: HA-20 (teoria rzeczywistych przestrzeni Hardy'ego i dwa rejestry) ilustracje innych tomów oraz przygotowanie nieaktywnego DG4-13; brak zmian AZ I i przejrzanych właścicieli, ich wpisy M/E po delcie identyczne. Niezwiązane zmiany zachowane.

Przydział właściciela AZ I wyłącznie do `drafts/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex`, lokalnego planu i raportów AZ1-45. Brak aktywnego rozdziału AZ1-45 i wcześniejszego szkicu w drzewie ITER6; 48/50 rozdziałów aktywnych. Zakres zgodny z decyzją użytkownika o przywróceniu planu 50 rozdziałów. Bez ingerencji w OP, LA, HA i inne rozdziały AZ I.

## Rozpoznanie

- Aktualne drzewo Git (10535 wpisów, nieobcięte) i katalog; przeszukanie nazw rozdziałów, szkiców i archiwów oraz indeksowane wyszukiwanie tekstowe (`Nevanlinny`, `Carathéodory`, `Fejér` w TeX). Odczytano aktywne OP-21, OP-25, OP-27 i archiwalne odpowiedniki z `sources/pl/operator_theory_candidate/`. Archiwalny OP-21 zawiera twierdzenie skalarne; aktualny OP-21 ma dodatkowo wniosek o osobliwej macierzy i przykład ścisły/osobliwy. Archiwalny OP-25 nie obejmuje aktualnego macierzowego kryterium mnożnika, a archiwalny OP-27 nie obejmuje aktualnego macierzowego twierdzenia Aglera. Przyjmujemy obecnych właścicieli i ich stabilne cele. Wyszukiwanie indeksowane nie jest dowodem przeszukania każdej historycznej gałęzi; nie znaleziono odrębnego aktywnego ani archiwalnego rozdziału o rekurencji Schura lub interpolacji Carathéodory'ego--Fejéra w rozpoznanym materiale.
- OP-21 (`thm:op21-pick`, `cor:op21-singular-pick`, `ex:op21-two-points`, `ex:op21-singular-strict`): właściciel dowodu skalarnego kryterium przez podnoszenie komutantu oraz jednoznaczności/wymierności przy osobliwej macierzy. AZ I ma analityczny dowód i parametryzację, nie przepisuje dowodu OP ani przykładów OP.
- OP-25 (`thm:op25-minimal-interpolation`, `rem:op25-singular-gram`, `thm:op25-matrix-multiplier`): właściciel interpolacji minimalnej normy Hilberta i macierzowego kryterium mnożnika; nie utożsamiać minimum normy H² z minimum normy H∞. OP-27 (`thm:op27-matrix-interpolation`): wielowymiarowy macierzowy warunek Aglera, który dla d=1 redukuje się do blokowej macierzy Picka. OP-19 (`thm:op19-complete-von-neumann`) daje pełną nierówność von Neumanna; OP-26 i wielowymiarowe wyniki pozostają poza AZ I. Nie istnieją aktywne OP-36–37/42–44 w katalogu (historyczne oznaczenia planu); rzeczywisty OP kończy się na 28.
- AZ1-35: Walsh, aproksymacja z interpolacją na łukach; odmienny zakres. AZ1-36 i AZ1-37: Weierstrass na obszarze i Mittag-Leffler, z których wyprowadzamy realizację lokalnie skończonych danych pochodnych. AZ1-26: Schwarz, automorfizmy dysku, Schwarz–Pick; AZ1-42, 43, 44: H∞, iloczyny Blaschkego i jądro Szegő. HA-20 dotyczy rzeczywistych przestrzeni Hardy'ego, nie jest właścicielem planowanej interpolacji; nie modyfikujemy go.
- LA-16: dopełnienie Schura i kongruencja dodatnich macierzy, `thm:lin-positive-block-generalized-schur`, `prop:lin-positive-block-congruence`; LA-18 normy macierzowe. Nie dublować ogólnych twierdzeń liniowych.

## Przygotowana partia

Szkic `4041571be27b74f7450abcdb16bd63904724d08c`, SHA256 `55a3b3cd18708cb256bb34be5db3e1ea185013c42bdb6fa7ed818aff0b91cb4a`. Wprowadzenie i §1–2: 6 jednostek (2 definicje, 2 twierdzenia, 2 wnioski), 4 dowody, 342 wiersze.

1. Dane interpolacyjne przy lokalnie skończonym zbiorze i krotnościach; wybór W z zadanymi zerami; części główne p_a/W, realizacja G przez Mittag-Lefflera, holomorficzne przedłużenie WG, klasyfikacja F₀+W O(U), przypadek pusty, jednoznaczny interpolant wielomianowy stopnia < sumy krotności przy skończonych danych.
2. Klasa Schura (domknięta kula H∞), wartości poza dyskiem i brzegowe, redukcja w jednym węźle przy |w|<1, usuwalność i wartość pochodnej, odwrotna transformacja, bijekcja zbiorów rozwiązań dla pozostałych wartości i pustych danych.

Rzeczywiści właściciele odsyłaczy partii 1:
| Źródło | Blob | M/E |
|---|---|---|
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | verified/E3 |
| `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` | verified/E3 |
| `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex` | `39f3eac7553a2c262bbd8e58e89503203e320c42` | verified/E3 |
| `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex` | `1e646c4b27adfb1de2d23f45969f8b704c361a0d` | verified/E3 |
| `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex` | `e8d4fdfb483b4feb7833b5ef88b1ee69b1172503` | verified/E3 |
| `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified/E3 |
| `chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex` | `914b21362f0cc1b3822691baf806bf04dae1104e` | in_progress/E3 |
| `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex` | `26aac2c4549fe31d13f05c34edeacf6ce1b0498b` | in_progress/E3 |

Rozpoznani dalsi właściciele (jeszcze nie przypisani jako odsyłacze szkicu):
| Źródło | Blob | M/E |
|---|---|---|
| `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex` | `d65646d3192f9a5a5396e7f7d8767c84af357ffe` | verified/E3 |
| `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` | verified/E3 |
| `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex` | `36f80c73dc9607692892084528bd825f78ac022e` | verified/E3 |
| `chapters/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex` | `77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c` | verified/E3 |
| `chapters/pl/complex_analysis_i/41-przestrzen-funkcji-holomorficznych.tex` | `f4b2203940cf7486402a69efa0132bf6f2820e1e` | verified/E3 |
| `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex` | `53b676f0db93df56b9e1a286131d7201f0709a43` | verified/E3 |
| `chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex` | `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865` | verified/E3 |
| `chapters/pl/operator_theory/19-nierownosc-von-neumanna-i-zbiory-spektralne.tex` | `c006e9d4d02a2790869fc4128e9bd0f93b2313d1` | in_progress/E3 |
| `chapters/pl/operator_theory/20-podnoszenie-komutantu-i-modele-funkcyjne.tex` | `11e72bf74a7632e6a2fdd7eb1a0f858ef4b320a3` | in_progress/E3 |
| `chapters/pl/operator_theory/26-przestrzen-druryego-arvesona-i-kontrakcje-wierszowe.tex` | `b77edbce8fb59257d5b425387a0df0d7495f27e8` | in_progress/E3 |
| `chapters/pl/operator_theory/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex` | `65e93a6044b9e9cc12d3bd745c14f79d609b7f0f` | in_progress/E3 |
| `chapters/pl/linear_algebra/16-macierze-dodatnie-i-rachunek-blokowy.tex` | `fe3437900b1899f83fad97659bd94cd43aece2bc` | verified/E3 |
| `chapters/pl/linear_algebra/18-normy-macierzowe-i-uwarunkowanie.tex` | `c7cc1f25bb74d61d31274725ffc57c370d29285d` | verified/E3 |

## Dalsze przygotowanie (bez awansu audytowego)

3. Macierz Picka, jawna redukcja dopełnienia Schura po normalizacji pierwszej wartości automorfizmem dysku (dodatni pivot; kongruencja, mnożniki diagonalne). Dowód indukcyjny skalarnego twierdzenia: wartości spoza dysku, `P_{ii}=0` i znikający wiersz, przypadek jednoelementowy i pusty w rekurencji, nieosobliwa i osobliwa macierz. Parametryzacja przez złożenie odwrotności redukcji; przy dodatniej określoności dowolny parametr z klasy Schura, przy osobliwej macierzy wymuszona stała brzegowa w etapie redukcji. Rozliczyć dokładny stopień skończonego iloczynu Blaschkego i minimalną normę, w tym zerowe dane, minimum normy przez skalowanie macierzy Picka i dodatnią określoność macierzy Grama.
4. Wielokrotne węzły / dane pochodnych. Redukcja formalnych obciętych szeregów przy węźle bazowym obniża krotność o jeden; w pozostałych węzłach zachowuje krotności. Warunek brzegowy wymusza stałą i zerowe wyższe współczynniki. Związek z macierzą Picka dla mieszanych pochodnych (czynniki kongruencji i pivot albo poprawnie uzasadniony argument przez zbieżność danych), a przy węźle 0 kryterium kontrakcyjności dolnotrójkątnej macierzy Toeplitza z zadanymi współczynnikami Taylora. Parametryzacja rekurencyjna. Nie używać limitu dodatnich macierzy do wniosku o dodatniej określoności ani na odwrót bez uzasadnienia.
5. Wersja macierzowa: rozmiary prostokątne p×q, norma operatorowa, blokowa macierz na (C^p)^n; konieczność z dodatniości jądra mnożnika albo skalarnego dysku, dostateczność z OP-27 dla d=1, z dokładnym sprawdzeniem hipotez. Bez kopiowania dowodu wielowymiarowego. Uzgodnić OP-19 i OP-25 w rozróżnieniu Schura i Schura–Aglera. Nie twierdzić, że skalarne kryterium jednoznaczności działa automatycznie dla macierzy.

## Kontrola statyczna partii 1

50/50 lokalnych źródeł właścicielskich (48 aktywnych AZ I + OP-21 i OP-25) zgodnych z blobami bieżącej bazy. Parser `d826d084c226c8391dbc5787a1e196fbb1405c76`, resolver `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, skaner `c5ad8265c6a759780b7f42447ea257a9c890bf1f`: parser bez ostrzeżeń, 9 unikatowych etykiet bez kolizji z AZ I, 12/12 kwalifikowanych do 12 celów oraz 4/4 lokalne odsyłacze, środowiska zbilansowane, skaner 0 kandydatów, self-test PASS. Terminologia zgodna (w szczególności nie wprowadza się „nietangencjalnych” granic). Brak pełnego checkoutu, bez formalizacji, pełnego resolvera i CI/PDF. Nie uruchamiamy audytu naprawczego przed zakończeniem przygotowania całego uzgodnionego rozdziału.

**AZ1-45 — Następnie:** przygotowanie sekcji 3 (skalarne twierdzenie Nevanlinny–Picka, ścisły/osobliwy przypadek, wszystkie rozwiązania i minimum normy), potem sekcje 4 i 5. Bez ponawiania AZ1-44.
