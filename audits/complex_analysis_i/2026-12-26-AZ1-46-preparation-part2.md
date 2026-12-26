# AZ1-46 — przygotowanie, partia 2 (26.12.2026)

Baza: `aa75ffa94c0a2f2145829360fdf4bf7cc8aa6353`, rodzic: `a05ccadffddc33146f41ef174b05a14661c8d58e`. Delta: niezwiązany odbiór produkcyjny GW i jego rejestry, żadne źródło, plan ani narzędzie AZ I niezmienione; zachowano całość delty. Wpisy M/E w tabeli odczytano na przypiętej bazie, bez ponownego odczytu pełnych zmienionych rejestrów na rodzicu, bez ich modyfikacji. Przydział właściciela AZ I nadal wyłącznie do `drafts/pl/complex_analysis_i/46-zaawansowana-teoria-h-infinity.tex`, lokalnego planu i raportów AZ1-46. Aktualny szkic partii 1 `a0e8932731d425518c40b297a62c97e6c0005a91` jest identyczny z zachowanym lokalnym źródłem. Dokończono niezapisaną partię §2, dopisując ją do niezmienionych 276 wierszy wprowadzenia i §1 (bez ponawiania audytu). Nowy blob `c38ab15257a063cab1dbd84dd3387f9b8b5e3880`, SHA256 `930a8954b178a0af74959ffbc357584be60226a8dfa4b5c9841563923ddfa57f`, 833 wierszy, 32532 bajtów. 49/50 aktywnych; szkic nadal poza masterem.

## Przygotowana partia

§2: 8 jednostek (3 definicje, 1 stwierdzenie, 2 lematy, 2 twierdzenia; 5 dowodów) i tekst ciągły.
- Zdefiniowano ciąg interpolacyjny dla H-infinity, operator ewaluacji do l-infinity; z twierdzenia o odwzorowaniu otwartym uzyskano jednolitą stałą interpolacji. Sprawdzono rzeczywiste hipotezy FA-11 i FA-12, a nie tylko nazwy etykiet.
- Nieskończone kryterium Nevanlinny–Picka: konieczność ze skończonych problemów, dostateczność przez Montela; obsłużono M=0 i dowolne niepuste skończone podzbiory indeksów.
- Rozróżniono separację parami od jednostajnej separacji iloczynowej. Udowodniono równoważność tej drugiej z separacją parami i dyskretną miarą Carlesona, z kontrolą sum przy każdym węźle i pokryciem okna przez maksymalne zajęte komórki dyadyczne. Uwzględniono masę w zerze, łuk pełny i puste zbiory indeksów. Rozliczono warunek Blaschkego i lokalną skończoność.
- Znormalizowane jądra Szegő, macierze Grama i ich jednorodne oszacowania. Górna granica z zanurzenia Carlesona H², dolna przez jawne skończone funkcje biortogonalne i oszacowanie norm sum na brzegu (nie tylko norm pojedynczych funkcji); oszacowanie macierzowe d²/beta ≤ G ≤ beta w porządku hermitowskim, z jednostką po obu stronach.
- Pełny dowód twierdzenia interpolacyjnego Carlesona, 4 warunki równoważne. Implikacja interpolacja → separacja iloczynowa przez jednolitą stałą i dzielenie przez dowolny skończony iloczyn Blaschkego (nie zakłada się, że obejmuje wszystkie zera). Grama → interpolacja z kongruencji z macierzą Picka i normą interpolantu nie większą od sqrt(beta/alpha) razy norma danych. Kontrola zerowych danych, n=1 i pustych iloczynów.
- Zachowano cały uzgodniony zakres; bez opcjonalnych twierdzeń ani nowych samodzielnych przykładów. Rachunki w dowodach do wspólnego E3/DG-01; nie nadano statusu audytowego.

## Rozliczenie właścicieli

Poniżej rzeczywiste źródła odsyłaczy obu dotychczasowych sekcji; aktualne bloby odczytano na bazie. Wszystkie właścicielskie źródła AZ I zgodne z odbiorami M/E. FA-11, FA-12 i ME-12 mają status pending/E0; nie nadano im nowych statusów. Konkretne zastosowania: przestrzenie Banacha są Frécheta, R_Z jest ciągły, liniowy i surjektywny w przesłance; l-infinity jest Banacha; Tonelli na skończonych miarach i mierze Lebesgue'a. Odczytano właściwe twierdzenia i hipotezy, nie powielano dowodów ogólnych. AZ1-43, AZ1-44, AZ1-45 pozostają właścicielami odpowiednio faktoryzacji, jądra i skończonego kryterium.

| Ścieżka | Blob | M/E |
|---|---|---|
| `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex` | `39f3eac7553a2c262bbd8e58e89503203e320c42` | verified/E3 |
| `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex` | `36f80c73dc9607692892084528bd825f78ac022e` | verified/E3 |
| `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified/E3 |
| `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex` | `53b676f0db93df56b9e1a286131d7201f0709a43` | verified/E3 |
| `chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex` | `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865` | verified/E3 |
| `chapters/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex` | `d54d87f30457db5167f630e0f0b9bee11414b60a` | verified/E3 |
| `chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex` | `cb593cb1da27f83de06925d4bd3b02a64386f88d` | pending/E0 |
| `chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex` | `1054d3936c5cb3977bf7075087c242ea97add9e7` | pending/E0 |
| `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex` | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` | pending/E0 |

## Kontrola statyczna

52/52 aktualnych lokalnych źródeł (49 AZ I, ME-12, FA-11, FA-12) zgodne z drzewem. Parser bieżący `a7ddb5c1fabfd705831230c2b29f37ceb14f08f8` (pobrany w miejsce starszej wersji), resolver `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, skaner `c5ad8265c6a759780b7f42447ea257a9c890bf1f`. Cały szkic: 14 etykiet bez kolizji z AZ I, 16/16 wystąpień kwalifikowanych, 11/11 lokalnych (w tym eqref); środowiska zbilansowane, parser bez ostrzeżeń, skaner kontekstowy bezpośrednio na szkicu 0 kandydatów, self-test PASS. To nie jest odbiór matematyczny ani pełny CI/PDF. Nie uruchomiono zbędnych kompilacji.

**AZ1-46 — Następnie:** §3: twierdzenie o koronie. Przygotować dowód dostateczności dla skończonego układu H-infinity z uniformnym dolnym ograniczeniem sumy kwadratów: potrzebne oszacowania Green/Carleson pochodnych, rozwiązanie równania d z kreską z kontrolą normy śladu L-infinity, korekta Bézouta i przejście od dylatacji radialnych do ogólnego przypadku. Dopiero po pełnym przygotowaniu §3 przejść do jednego audytu naprawczego całego rozdziału.
