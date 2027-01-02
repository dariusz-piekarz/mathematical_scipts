# AZ1-46 — odbiór techniczny i formalizacja (26.12.2026)

Kandydat techniczny i rodzic zapisu rejestrów: `283a18a36e3a9217262eaf0cdb50488d14505fdf`. Aktywny rozdział `chapters/pl/complex_analysis_i/46-zaawansowana-teoria-h-infinity.tex`, blob `d3309f6d7f15860cd4445055e3ca27dad9439f5a`. Zachowano wszystkie świadectwa przygotowania, audytu naprawczego, wspólnego E3/DG-01 oraz wspólnego R3/S3; rewalidacja ME-12 rozliczona w raporcie aktywacji. Brak nowej zmiany źródła i brak powtarzania matematyki.

## Odbiór techniczny

- 51968274189 PASS (job 160678128087): 39 zestawów, 90/90 testów; shared-listings i scope PASS, trzy przebiegi LaTeX i stabilne AUX/TOC; manifest/migracje 51968274240 PASS.
- 51968274094 PASS (job 160677633429): 1154 dokumenty, 25527 etykiet, 0 nierozwiązanych, niejednoznacznych i kolizji wewnątrz skryptu; 5666 external_resolved, 237 alias_resolved, 3 included_resolved, 30818 resolved; 0 ostrzeżeń parsera; 5774 kwalifikowanych, 0 legacy i 0 nieprawidłowych odsyłaczy czytelniczych. AZ1-46: 5 międzydziałowych, 27 wewnątrzdziałowych odsyłaczy, 0 nierozwiązanych; lokalnie 32/32 kwalifikowane i 20/20 lokalnych.
- 671 stron fizycznych; AZ1-46 drukowane 611–625 (fizyczne 621–635), oględziny 15/15 i stron sąsiednich 610, 626. Artefakt 17919518784, SHA256 PDF dc669a9024c2f277226602bf6b9e2728543d982ad26b245d81ac533565526a45. Brak overfull, brakujących znaków, niezdefiniowanych lub wielokrotnie zdefiniowanych odsyłaczy; AUX/TOC stabilne.
- ZIP PDF SHA256 `5ca7a500b471f42b6710bce9b42dcb1b81c8ac906ce2abbfaf44d52be1bb87d6`, ZIP resolvera (artefakt 17919368320) SHA256 `bc95136ae3130121c8483062982e90a88cdad321b6accb6a5a89fcdcfc97c6e1`. AUX/TOC pass 2 i 3 identyczne. Pozycje drukowane 45–50: 591, 611, 626, 633, 645, 653. Obejrzano render 17 stron (15 rozdziału i 2 sąsiednie), sprawdzono bloki, marginesy i brak znaków zastępczych. Nie oglądano pozostałych 654 stron.
- Scope PDF 17919758853: wyłącznie complex_analysis_i, 50 rozdziałów i master, brak nieklasyfikowanych ścieżek, reference_required=true.
- Pozostałe bramki: terminologia polska, mapa, gradacja/najwyższa waga, zwartość ciągowa i ogólna bramka standardów PASS. Pełne application checks 51968273954 jeszcze oczekują; nie jest to potwierdzenie odbioru całej aplikacji ani globalnego S skryptu.
- W momencie przygotowania HEAD jest równy kandydatowi. Aktualne 12/12 bezpośrednich właścicieli zgodne z raportem aktywacji, w tym ME-12 po lokalnej rewalidacji; nie zmieniono ich statusów.

## Formalizacja

- DG-01: 15/15 jednostek, 11/11 dowodów, tekst ciągły; E3: 2/2 przykłady i rachunki w tekście. Zachowano bezpośredni odczyt na `6a1ce735cc4dcc955a43515e93f1ad27577a19c7`. DK-01: 15/15 R3 i S3, 11/11 grup tekstowych na każdej osi. Formalnie DG-01 verified, E3, DK-01 pass na aktualnym blobie. R/CI/PDF pass, S unknown do globalnego odbioru; cztery rejestry uzgodnione wyłącznie dla AZ1-46.
- Właściciele bieżący:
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
- Wycofano nieaktywny szkic `762783f097c2a0d3d85b89ed78837f1d54be8240` po porównaniu bajtów poza komentarzem pierwszego wiersza; zachowany w historii. Regresja final_scope 3/3 PASS z usuniętym szkicem na izolowanej kopii (projekcje rejestrów do pól testu). Nie zmienia się wejść kompilacji, nie uruchamiano dodatkowego CI/PDF.

50/50 aktywnych; AZ1-40 ma odrębną otwartą formalizację. Następnie uzgodnienie pozostałych formalnych świadectw i jeden globalny S 50 rozdziałów bez ponawiania zgodnych audytów.
