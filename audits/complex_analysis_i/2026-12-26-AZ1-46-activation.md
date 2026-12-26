# AZ1-46 — aktywacja (26.12.2026)

Baza sprawdzenia `4a003611d2276568489ec2f88cf0dc323e542836`, rodzic przygotowania `985fbe98537ba833d519e51acc0be9965ea56374`. Zachowano niezwiązany commit HA-24 wraz z rejestrami, bez zmian jego zakresu. Źródło szkicu `762783f097c2a0d3d85b89ed78837f1d54be8240` → aktywne `d3309f6d7f15860cd4445055e3ca27dad9439f5a`, SHA256 `a8538e284cb4286bc3900cb5c4d32674fe4bf2c41e6145350e4d4a893911c20b`, 55056 bajtów. Różni się tylko komentarzem pierwszego wiersza; szkic pozostaje do formalizacji.

## Świadectwa i rewalidacja delty

- Audyt naprawczy, wspólny E3/DG-01 i DK-01: raporty z 26.12.2026 w tym katalogu. 15/15 jednostek numerowanych, 11/11 dowodów, 2/2 przykłady, DK-01 osobno 15/15 i 11/11 grup tekstu na obu osiach. Nie powtarzano pełnego odczytu.
- 11/12 blobów bezpośrednich właścicieli niezmienionych. ME-12: `f19810777ce1c0780a1ccb53636b76199a9ffa0f` → `936b0af4f84192cf46584ecc78cd2e3daaf3da88`. Odczytano różnicę w twierdzeniu `thm:tonelli-12` i jego dowodzie oraz zastosowanie w AZ1-46 w. 187–197. Treść twierdzenia (dwie miary sigma-skończone, mierzalna nieujemna funkcja i równość trzech całek także przy nieskończoności) oraz etykieta niezmienione; zmieniono tytuł, doprecyzowano skończone współczynniki funkcji prostych, argumenty funkcji i zapis rachunku. Stosowany w dowodzie wzór warstwowy nadal wynika z Tonellego dla mierzalnej nieujemnej funkcji p t^(p-1) χ_{t<u(x)}, miar sigma-skończonych; bez zmiany AZ1-46. Aktualne ME-12 ma verified/E3 na nowym blobie. FA-06/11/12 pozostają pending/E0 z wcześniejszym rozliczeniem używanych wyników. Nie zmieniano statusów właścicieli.
- Zależności bieżące:
  - `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`
  - `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex`: `d4158fe476e07f3252fc37b62875fd9324c8b03c`
  - `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex`: `39f3eac7553a2c262bbd8e58e89503203e320c42`
  - `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex`: `36f80c73dc9607692892084528bd825f78ac022e`
  - `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`: `4211c95875af495a0bc03592668b238388a3c468`
  - `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex`: `53b676f0db93df56b9e1a286131d7201f0709a43`
  - `chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex`: `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865`
  - `chapters/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex`: `d54d87f30457db5167f630e0f0b9bee11414b60a`
  - `chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex`: `4979dd42f42c84bc97491a79baff40933fc080a5`
  - `chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex`: `cb593cb1da27f83de06925d4bd3b02a64386f88d`
  - `chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex`: `1054d3936c5cb3977bf7075087c242ea97add9e7`
  - `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex`: `936b0af4f84192cf46584ecc78cd2e3daaf3da88`

## Aktywacja i technika

Master, katalog, manifest i cztery rejestry: 50/50 rozdziałów z zachowaniem identyfikatorów oraz numeracji AZ1-46–50. Regresja final_scope rozszerzona o AZ1-46 (22 etykiety, 32 kwalifikowane i 20 lokalnych odsyłaczy) i trzech właścicieli FA; zaktualizowana kontrola etykiet rozdziałów AUX oraz nazwa artefaktu. 82/82 blobów lokalnych danych (50 AZ, 28 zewnętrznych rozdziałów, 4 narzędzia) zgodne z przypiętą bazą lub nowym aktywnym źródłem. 3/3 testy final_scope PASS na tej kopii (projekcje rejestrów zawierały tylko pola wymagane przez test); pełne rejestry zaktualizowane przez wstawienie jednego wpisu, w inwentaryzacji z korektą display_order 47–50. Generator manifestu --check --book AZ1 PASS. Nie uruchomiono lokalnej pełnej kompilacji.

DK-01 pass merytoryczny, DG-01 in_progress, E0 formalnie, R/CI/PDF/S otwarte do odbioru na aktualnych wejściach. AZ1-40 ma odrębną otwartą formalizację; globalne S pozostaje do rozliczenia. Następnie odbiór techniczny i formalizacja, bez ponawiania odebranych audytów.
