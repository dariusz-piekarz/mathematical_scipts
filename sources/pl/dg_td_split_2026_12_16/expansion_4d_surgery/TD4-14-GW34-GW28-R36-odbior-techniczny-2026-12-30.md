# Etap 86 — TD4-14: izolowany odbiór techniczny (30.12.2026)

Zakres: kandydat TD4-14 (GW-34, delta GW-28, kotwica R36), na migawce `323b84f5370426926867507d3e089cb7d06b949b`. Właściciel: kontynuacja DG/TD. Nie aktywowano skryptu ani nie uruchomiono produkcyjnego CI/PDF. Zachowano dowody etapów 84a–c i 85 bez ponawiania matematyki.

- Przed: `570dd22f6c03a6c73f175c1b8ddd0721964459c1`; po: `529a55784424c65e6836b9ee7b091cc0658e98ff`.
- Jedna korekta typograficzna w wierszu 539: „W hipotezach twierdzenia” → „W sytuacji twierdzenia”. Odsyłacz do thm:tg-syn-rational i zwrot „załóżmy dodatkowo” pozostają; sytuacja oznacza te same hipotezy. Hipotezy, konkluzja, dowód, przykłady, 21 etykiet, wszystkie 14 odsyłaczy lokalnych, 68 kwalifikowanych, 11 dowodów i wszystkie 3 bloki TikZ niezmienione. Lokalna kontrola równoważności: PASS. Początkowa kompilacja wykazała jeden overfull 3,46782 pt; po korekcie zero.

## Kompilacja i kontrola układu
Wrapper izolowany: historyczna preambuła DG `032f7312468b17391d7219f6505833eb9cdaa47d` do begin document, palety i style GW `839646c62e6f01536c896bb6cb9bbc0aaf17d45e` do begin document, rozdział 14. SHA256 wrappera `769d6f1f19cd25705f0166b632e59581e310235ae6362dde6a7614f1dfb2637a`. Wydruk atlasref używa tekstu drugiego argumentu, dlatego odsyłacze kwalifikowane rozliczono niezależnie źródłowo. W środowisku testowym brakowało formatu pdfLaTeX i systemowej mapy fontów; odtworzono lokalne fmtutil oraz pdftex.map (LM, AMS, Euler) z dostępnych plików TeX Live, bez ingerencji w repozytorium lub preambuły.

`latexmk -pdf -halt-on-error -interaction=nonstopmode -file-line-error test.tex`: kod 0, cele aktualne. pdfTeX 1.40.26. 14 stron A4, 424259 bajtów. W logu końcowym: 0 błędów, 0 ostrzeżeń, 0 overfull, 0 underfull, 0 nierozwiązanych lokalnych odsyłaczy; AUX 21/21 unikatowych etykiet, wszystkie 14/14 lokalnych odsyłaczy mają cel; brak znaków ?? w ekstrakcji. SHA256 PDF `871230d19515bf05a08d934c49ba29ab2453fc7583fa76802ecf352e064de04d`; AUX `692308f1947c3ed235dbc28dd07d7390edb6aaff7f5d430f0dc93666d8897a4d`.

Kontrola wszystkich 14 stron w montażu i stron z ilustracjami/tabelą przy 140 dpi: str. 4 — schemat operacji wymiany, str. 11 — graf–kontrakcja–SW, str. 13 — tabela (5 wierszy danych, 3 kolumny) i porównanie Park/K3. Czytelne podpisy, pełne pola, brak obcięcia lub kolizji; tabela mieści się na jednej stronie. Rysunki i układ tabeli bez zmian względem materiału. Nagłówek historycznego DG wynika z izolowanego wrappera; nie stanowi docelowego nagłówka TD4. PDF pomocniczy nie jest publikowany.

## Źródłowa kontrola odsyłaczy
68/68 wystąpień, 55/55 różnych celów, każdy cel dokładnie jedna etykieta w przypiętym źródle właściciela. Wszystkie 10 blobów niezmienione wobec etapu 85.

| Właściciel | Blob | Różne cele | Brakujące |
|---|---|---:|---:|
| DG4-04 | `cdd650cc49491876114c22e086c9ba656504ceb3` | 1 | 0 |
| DG4-09 | `94829937057465759f998d753013bb620b185da8` | 2 | 0 |
| DG4-10 | `ba09dd2f436c38c5400f23e6a1538578de6d8ddc` | 1 | 0 |
| DG4-11 | `fc6672ad8cd336c29ddeea5c22d334d095239b1e` | 6 | 0 |
| DG4-12 | `88c755a34c03ff8ee94b9753ead2ac052d7fe5be` | 1 | 0 |
| DG4-14 | `0d55ad11ef651f4c10be2d1d272e956c313c1528` | 1 | 0 |
| TD4-09 | `a7183f14aaf435700d835aa52e72806ca9bb0ac8` | 6 | 0 |
| TD4-10 | `0e1f04245adae361606ef9a4cb028b642ec8a955` | 10 | 0 |
| TD4-12 | `5eda9c6ff80081c57ac907264b216a9b190476b9` | 16 | 0 |
| TGRF-16 | `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2` | 11 | 0 |

## Lokalne skanery
- check_terminology.py: oryginalnie skąd sources/pl pomijany przez filtr, dlatego identyczne bajty w tymczasowej ścieżce chapters/pl/isolated; 1 plik, 0 naruszeń.
- check_chart_terminology.py: właściwa ścieżka źródłowa, 1 plik, 0 naruszeń.
- check_math_standards.py: bezpośrednio context_scan właściwej ścieżki, 0 trafień. Nie jest to globalna bramka.
- audit_unit_extract.mjs: 21 autotestów, 44 jednostki leksykalne, 89 segmentów, 103 polecenia, 0 nieznanych jednostek, 1 diagnostyka nierozwiniętego renewcommand (lokalna zmiana arraystretch tabeli), rozliczona wizualnie i kompilacją; skaner nie potwierdza semantyki.
- sync_code_listings.py --check: dwie użyte historyczne preambuły, 0 nieaktualnych bloków; kanoniczny blob `272631f441b09f5b53048026970490ebcef0d39d`. Nie obejmuje reszty repo.
- Bloby skanerów: `check_terminology.py`: `12e51cec5a3c92ce2e97c7751606dbd6dde02162`; `check_chart_terminology.py`: `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`; `check_math_standards.py`: `c5ad8265c6a759780b7f42447ea257a9c890bf1f`; `audit_unit_extract.mjs`: `5c582c0b7b16ba2f94eb6df56d98e00b826c9b13`; `sync_code_listings.py`: `a0fab30a63c06e500fb1336f0d22554b12dd4444`.

## Wynik i granice
Lokalny izolowany odbiór techniczny PASS, bez formalnego awansu E3/DG-01/CI/PDF, bez aktywacji i produkcyjnego resolvera. Stan migracji nadal 10/16 całych źródeł, 188/254 etykiet i 20/27 TikZ. Otwarte transytywne cele TGRF-16 → GW-20::sec:kt-linking-pairing i GW-25::lem:tg-kirby-slam-dunk; centralny odbiór po uzgodnieniu właścicieli, finalnego kontekstu kompilacji i produkcyjnego routingu. Rewalidacja tylko faktycznie zmienionych wejść.

Następnie: Etap 87 — rozpoznanie i złożenie GW-20 → TG3-03 (forma splecenia, Lickorish–Wallace, rachunek Kirby’ego), z kontrolą istniejących TWZ/TGRF i kotwicy sec:kt-linking-pairing; następnie GW-25 → TD4-03 i właściciele fragmentów. Bez produkcyjnego routingu przed rozliczeniem zależności.
