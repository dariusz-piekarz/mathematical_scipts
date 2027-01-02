# TD4-12/GW-31/32 — izolowany odbiór techniczny (etap 72, 27.12.2026)

## Wejście

- Przypięty commit ITER6: `08824317e7a18310b9a100d30ce6941582ea383a`.
- Wynik etapów 69–71 zachowany: audyt naprawczy, wspólny E3/DG-01 i odrębny wspólny S3/R3 z DK-01. [Raport etapu 71](TD4-12-GW31-32-DK01-delty-2026-12-27.md).
- Wejściowy blob `d94cb9d328298995c93e657d2ebd934e55acbe8d`; końcowy blob `5eda9c6ff80081c57ac907264b216a9b190476b9`.
- 10/10 rzeczywistych przypiętych źródeł odsyłaczy zgodnych, w tym 23 różne cele w 29 wystąpieniach. Nie powtarzano odebranych rachunków.

## Izolowany skład

TD4 nie ma jeszcze aktywnego mastera. Użyto preambuły DG (`032f7312468b17391d7219f6505833eb9cdaa47d`) sprzed begin document, oryginalnej palety i stylów TG oraz drukowego atlasref z mastera pozostałości GW (`839646c62e6f01536c896bb6cb9bbc0aaf17d45e`); ustawiono numer rozdziału 12. Zachowano oryginalne rysunki bez zmian. Preambuła pomocnicza nie jest nowym masterem TD4: na etapie produkcyjnym trzeba włączyć zgodne definicje kolorów TG oraz sprawdzić właściwy routing.

Pierwsze próby zatrzymały się na niekompletnej lokalnej bazie plików TeX i braku mapy fontu Euler eufm10. Naprawiono środowisko lokalne (TEXMF obejmuje /usr/share/texmf oraz /usr/share/texlive/texmf-dist; lokalny format, pdftex.map z dopisanym dostarczonym przez TeX Live euler.map). Nie zmieniano preambuł repozytorium i nie wyłączano bramek. Po stabilizacji odsyłaczy latexmk zakończył kodem 0.

Jeden lokalny wynik REVIEW w skanerze (wiersz 1171, „Włożenie”) rozstrzygnięto w kontekście injektywnego homomorfizmu grup. Zamiast nieprecyzyjnego „Włożenie ... ma indeks 49” zapisano „Obraz homomorfizmu ... ma indeks 49”. To dokładnie ta sama podgrupa i indeks w ciągu Mayera–Vietorisa; jedna rewalidacja delty potwierdza zachowanie R3/S3, dowodu, E3/DG-01, wszystkich hipotez, etykiet, odsyłaczy i rysunków. Nie aktualizowano produkcyjnego rejestru akceptacji: kandydat jest nieaktywny.

## Wynik końcowy

| Kontrola | Wynik |
|---|---|
| latexmk -pdf -halt-on-error -interaction=nonstopmode -file-line-error | kod 0 |
| PDF pomocniczy | 21 stron A4, 490149 B |
| Błędy, Overfull, niezdefiniowane odsyłacze lokalne, brakujące znaki i ostrzeżenia LaTeX | 0 |
| Underfull hbox | 2 (826–836, 1454–1471); nieblokujące |
| Oględziny 21/21 stron | PASS, miniatury wszystkich stron; szczegółowo 2, 3, 8, 9, 17, 20 |
| 6 rysunków | PASS, wszystkie etykiety, strzałki i skrzyżowania czytelne, bez kolizji; 6/6 bloków identycznych |
| Etykiety źródłowe/AUX | 39/39 unikatowych, zbiory identyczne |
| Odsyłacze lokalne | 38/38 |
| Odsyłacze kwalifikowane | 29/29 w źródłach, 23 cele, 10/10 przypiętych źródeł |
| Skanery terminologii i mapy | 0 naruszeń |
| Skaner standardów matematycznych | self-test PASS, końcowy zakres kandydata 0 nierozstrzygniętych/0 kandydatów |
| Kod/listingi | 2/2 użyte mastera, `sync_code_listings.py --check`, 0 nieaktualnych |
| Ekstraktor jednostek | self-test 21/21, leksykalne scan 163 segmenty bez luk (funkcja scan, nie produkcyjny extract, wymagający aktywnego właściciela) |
| Diagnostyki leksykalne | 16 expansion_not_resolved, wyłącznie warunki i definicje TikZ; rozstrzygnięte rzeczywistym składem i oględzinami |

Odciski SHA-256 lokalnych artefaktów:
- PDF: `3d974c5eb81c4b345aa9c40e49b6697e57be2552ab2c468d82ebb162797b6d30`
- LOG: `78384c80e1d2ae98f554cebcd5d819e686029c71eb8cbf397a9dca606751171a`
- AUX: `05ea3e5d30cf62dc7cc85a3aad42085f078e2be8a99e440166e6b29755183fdd`
- Wrapper: `105d7cd5f442bb9856475441a4b6c4a3ecd61d8165b325295b9149a5cf83ad8d`
- Konkatenacja sześciu bloków TikZ: `bb5567f192fde263f826e6b1f7a06c69250b161562a68b47663a98c4c1bc5a59`.

## Przypięte źródła

- `a7183f14aaf435700d835aa52e72806ca9bb0ac8` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-09-kandydat-kontrakcja-wymierna.tex`
- `0e1f04245adae361606ef9a4cb028b642ec8a955` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-10-kandydat-chirurgia-wezel.tex`
- `b797b54508854d00dcf1bba552c8ebacca8103f3` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-kandydat-scalony-z-GW65.tex`
- `2a4939b59f684ddbd6b18f90050e39ed9a4ee4e5` — `chapters/pl/knot_theory/01-wezly-sploty-i-izotopie.tex`
- `91efe0a9e6b0b9ba73db1c4c9dac9e1040ffd214` — `chapters/pl/knot_theory/03-liczba-splecenia.tex`
- `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2` — `chapters/pl/topological_graph_theory/16-grafy-wazone-plumbing-i-operacje.tex`
- `069a0e35e2c75f99edd4d32c875f38e3f08ed3c3` — `chapters/pl/graph_and_knot_theory/25-rachunek-kirby-ego-operacje-na-ramowanych-splotach-i-grafach.tex`
- `b3526526cf642ec40a86e81898cfd0966fd1a12b` — `chapters/pl/graph_and_knot_theory/28-wprowadzenie-do-teorii-seiberga-wittena-i-zastosowan-w-wymiarz.tex`
- `31534468274cc60be2f0c715ff39b1aabeb3dd4f` — `chapters/pl/graph_and_knot_theory/29-analityczne-podstawy-teorii-seiberga-wittena-przestrzenie-modu.tex`
- `cf99ede6069f6c6278a2dbe05e86bcbbd0b77fdc` — `chapters/pl/graph_and_knot_theory/30-analiza-seiberga-wittena-od-lokalnego-przekroju-do-niezmiennik.tex`

## Decyzja

Izolowany odbiór techniczny TD4-12 PASS. PDF pomocniczy służy wyłącznie kontroli, nie jest publikowany. Awaryjny atlasref w składzie drukowym nie jest dowodem działania produkcyjnego resolvera. Nie nadano formalnych statusów ani nie wycofano GW-31/32. TD4-12 pozostaje kandydatem oczekującym centralnego odbioru po rozliczeniu brakujących rzeczywistych właścicieli, zwłaszcza GW-28–30 → DG4 oraz transytywnego GW-25 → TD4-03. Następny krok: rozliczenie jednostek GW-28–30 do DG4-01/09–14 i TD4 z mapy, bez powtarzania odebranego materiału, aby umożliwić routing TD4-09/10/12. Dopiero po przygotowaniu właścicieli wspólna aktywacja, resolver i formalne CI/PDF na przypiętym kandydacie.
