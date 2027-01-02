# AZ1-46 — przygotowanie, partia 3 (26.12.2026)

Baza `9c924af5931ebb0c8b509e70863c80c892a47019`, rodzic `2d0275bf19d6652b2aa8ea06d1a81ff2cf5f30c3`. Pomiędzy bazą i rodzicem przyjęto niezwiązane delty HA-24 i ME-01 wraz z rejestrami; porównanie wykazało brak zmian szkicu, lokalnego planu, źródeł właścicieli i narzędzi sprawdzenia. Rejestry M/E odczytano na przypiętej bazie, bez ponownego odczytu pełnych zmienionych rejestrów na rodzicu i bez ich modyfikacji. Właściciel AZ I wyłącznie szkic, lokalny plan i raporty AZ1-46.

Blob szkicu z partii 2 `c38ab15257a063cab1dbd84dd3387f9b8b5e3880` → `20a4a484dc478a975ac22abb8c70333ffe2070d9`; niezmienione wprowadzenie oraz §1–2 (poza aktualizacją komentarza technicznego w pierwszym wierszu). Nowe źródło: 1349 wierszy, 51326 bajtów, SHA256 `3ef9e5c5e12b96b4906e766a7343ced5f0728d5a6232b08f465948577bde31f1`.

## Przygotowana partia

- §3: trzy lematy z dowodami, twierdzenie Carlesona o koronie z pełnym dowodem, wniosek o gęstości charakterów ewaluacji z dowodem. Bez twierdzenia o optymalności stałych.
- Ważona tożsamość dla pochodnych H² z normalizacją miary pola i jawnym rachunkiem współczynników Taylora; oszacowanie miary |f'|² log(1/|z|²) dA, z kryterium Carlesona §1.
- Rozkład H¹ jako iloczyn dwóch funkcji H² z dokładną normą, z faktoryzacji Hardy'ego oraz nierówności Jensena dla miary Poissona.
- Lemat d-bar: ważony wzór Greena na pierścieniu, kontrola członu przy wewnętrznym okręgu, trzy oszacowania Cauchy'ego–Schwarza, funkcjonał na śladach wielomianów o zerowym wyrazie wolnym, Hahn–Banach, dual L¹ oraz usunięcie ujemnych współczynników Fouriera śladu. Uzyskano ograniczoną normę śladu L-infinity i kontrolę radialną L², nie twierdzono, że rozwiązanie nieholomorficzne jest ograniczone w dysku.
- Dla gładkich danych korony: funkcje phi_j, wyliczone pochodne Wirtingera, kontrola danych g_jk i ich pochodnych, antysymetryczna korekta zachowująca równanie Bézouta, holomorficzność i ograniczenie normy przez reprezentację Poissona. Dla dowolnych danych: dylatacje, Montel i skalowanie. Konieczność warunku dolnego, kontrprzykład tekstowy do samego braku zer i dowód gęstości ewaluacji. Nie utożsamiono gęstości z równością zbioru ewaluacji i przestrzeni charakterów.

## Rozliczenie właścicieli

Wspólne dla §1–3; rzeczywiste bloby zgodne z przypiętą bazą. AZ1-07: zespolony wzór Greena wraz z orientacją i czynnikiem; AZ1-12: transformata Cauchy'ego dla gładkiej funkcji testowej; AZ1-42: normy, Fatou, charakterystyka Fouriera i reprezentacja Poissona; AZ1-43: faktoryzacja wewnętrzno-zewnętrzna; FA-06: wersja Hahna–Banacha dla przestrzeni unormowanych nad C, bez wymagania domknięcia podprzestrzeni; FA-12: dual L^p dla 1 ≤ p < ∞ na przestrzeni o mierze skończonej, w szczególności p=1 dla m. Pozostałe zastosowania rozliczone w partiach 1 i 2. Pending/E0 nie zmienia się.

| Źródło | Blob | M/E |
|---|---|---|
| `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex` | `0d5943891f4f73a96bde6b81d0f84c0c32684ed4` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex` | `d4158fe476e07f3252fc37b62875fd9324c8b03c` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex` | `39f3eac7553a2c262bbd8e58e89503203e320c42` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex` | `36f80c73dc9607692892084528bd825f78ac022e` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex` | `53b676f0db93df56b9e1a286131d7201f0709a43` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex` | `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex` | `d54d87f30457db5167f630e0f0b9bee11414b60a` | verified/E3 (blob zgodny) |
| `chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex` | `4979dd42f42c84bc97491a79baff40933fc080a5` | pending/E0 |
| `chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex` | `cb593cb1da27f83de06925d4bd3b02a64386f88d` | pending/E0 |
| `chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex` | `1054d3936c5cb3977bf7075087c242ea97add9e7` | pending/E0 |
| `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex` | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` | pending/E0 |

## Kontrola przygotowania

- 53/53 źródeł i 4/4 narzędzi zgodnych z bazą.
- 22 etykiety, 27/27 odsyłaczy kwalifikowanych, 20/20 lokalnych; brak duplikatów, ostrzeżeń parsera i nierozwiązanych odsyłaczy. Skaner standardów: 0 kandydatów, self-test PASS.
- Terminologia: granice niestyczne; bez wystąpień nietangencjal*.
- Rozdział kompletny w uzgodnionym zakresie trzech sekcji. Nadal nieaktywny, 49/50 aktywnych; bez odbiorów formalnych, bez CI/PDF i zmian M/E. Następny krok: jeden audyt naprawczy całego AZ1-46, następnie wspólne E3/DG-01 oraz R3/S3.
