# TG3-04 — etap 110: izolowany odbiór techniczny i przekazanie centralne (01.01.2027)

- Migawka wejściowa ITER6: `8c850138df9d6f5edd119b5210274a2d267445a3`. Kandydat `TG3-04-kandydat-rozwloknienia-seiferta-i-geometria-baz.tex`: `d07131871fd55ba3ed697263bb6fb75e9e7cf746`, zgodny z etapem 109 (commit 6a1c15e). Podstawa zapisu po rozłącznym commicie ANI4-46: `5b59daafc6208de715c6a2402ee2e2b6f0bba4b8`; porównanie drzew wykazało wyłącznie cztery nowe pliki ANI4-46, bez zmian wejść i plików zapisu. Nie zmieniano źródła, przykładów, dowodów, rysunków ani etykiet; E3/DG-01 (etap 108) i S3/R3 (35/35 osobno, etap 109) zachowują swoje zakresowe dowody.
- Użyto preambuły historycznego `books/pl/graph_and_knot_theory.tex` (`839646c62e6f01536c896bb6cb9bbc0aaf17d45e`), zgodnej z etapem 91, ustawiając licznik rozdziałów na 3 i wczytując wyłącznie dokładny kandydat. Preambuła DG (`032f7312468b17391d7219f6505833eb9cdaa47d`) i listingi (`272631f441b09f5b53048026970490ebcef0d39d`) także zgodne. Wszystkie cztery lokalne pliki źródłowe (w tym TG3-03 sprawdzony jako zależność) i kandydat sprawdzone przez git hash-object.
- TeX Live 2025/dev Debian. Pierwsza próba ujawniła wyłącznie lokalny brak polish.ldf; zastosowano w wrapperze opcję babel `provide=*`, stosowaną już w kanonicznym DG, oraz jawne TEXMF/TEXFORMATS/TEXFONTMAPS z dostępnym formatem i mapą fontów. Bez zmian infrastruktury repozytorium i bez zmiany matematyki. Lokalny skład nie jest dowodem produkcyjnego składu językowego.

## Dowód techniczny

| Kontrola | Wynik |
|---|---|
| `latexmk -pdf -g -interaction=nonstopmode -halt-on-error -file-line-error candidate.tex` | PASS, kod 0, 2 przebiegi stabilizujące |
| PDF | 14 stron A4, 385565 bajtów |
| Końcowy log | 0 błędów, ostrzeżeń, overfull/underfull i niezdefiniowanych odsyłaczy |
| AUX | 18/18 etykiet, 0 duplikatów, 10/10 lokalnych wystąpień odsyłaczy |
| PDF automatycznie | 14/14 niepustych, 0 bloków tekstu poza stroną, 0 podwójnych znaków zapytania |
| Odczyt wzrokowy | 14/14 stron (cztery arkusze), 2/2 rysunki w powiększeniu 1,7× (str. 2 i 5); brak obcięć, nachodzenia treści i kolizji podpisów. Tabela geometrii czytelna na str. 10. |
| Odsyłacze kwalifikowane | 12/12 fizycznych wystąpień, 6/6 blobów zależności zgodnych z DK-01. |

SHA-256 lokalnych artefaktów (nie publikowanych jako produkcyjny PDF):
- wrapper `bc0a0dcce3cfd0f9e18068c684e200872b4034f4fba39e9a00f8e53d57ede724`
- PDF `50aed0158e56f255e6a86964065331da665349e7e6e2cff2a1de11e2964f840d`
- AUX `694a4731a6aa4634bf78bbd31ad28b3e46a2ef1b37bcefed9b737aba2d0eba3f`

Skanery matematyczne, terminologii i map z etapu 109: dowody zachowane na identycznym blobie, bez ponawiania zgodnych audytów. Makro atlasref historycznej preambuły wyświetla drugi argument, zatem poniższa kontrola to sprawdzenie fizycznych celów, nie test produkcyjnego resolvera.

| Cel kwalifikowany | Aktualny blob źródła | Liczba fizycznych etykiet w źródle |
|---|---|---:|
| `TGRF-13::sec:tg-seifert-stars` | `8771700dc439faa2b4e41ef07d3c399bb74f6892` | 1 |
| `TG3-03::def:thur-dop-dehn-fill` | `aa1704981cfb8b88bdcee960e967270590c9e68a` | 1 |
| `TG3-03::prop:thur-dop-dehn-pi1` | `aa1704981cfb8b88bdcee960e967270590c9e68a` | 1 |
| `AT-06::thm:hurewicz-h1` | `39c91f05c6c841b0e85e7709ea35c574ad8b629c` | 1 |
| `AA-17::aa:tw:smith-normal-form` | `23424638c09ec72769121d685ce96903039d85da` | 1 |
| `TGRF-13::ex:tg-seifert-E8` | `8771700dc439faa2b4e41ef07d3c399bb74f6892` | 1 |
| `TGRF-16::st:tg-E8-poincare` | `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2` | 1 |
| `TGRF-13::st:tg-star-definiteness` | `8771700dc439faa2b4e41ef07d3c399bb74f6892` | 1 |
| `TGRF-13::ex:tg-jsj-sol-torus-bundle` | `8771700dc439faa2b4e41ef07d3c399bb74f6892` | 1 |
| `DG-14::eq:gb-dalpha` | `3273de577f24aadcc87866a52cd897c5c8ceb80f` | 1 |
| `DG-14::thm:chern-gauss-bonnet` | `3273de577f24aadcc87866a52cd897c5c8ceb80f` | 1 |
| `DG-14::sec:gauss-bonnet` | `3273de577f24aadcc87866a52cd897c5c8ceb80f` | 1 |

## Przekazanie centralne

Brak kandydata i tomu TG3 w `catalog/books.json` (`9bcb2e6d7f3508bcdca5320744b6082bee9162ba`); również inwentaryzacja aktywna nie zawiera TG3-04. Historyczny GW24 workflow (`19a121b82f7a57a6c9a24365d1cafa408ed0037c`) sprawdza dawny plik GW-24 i jego test; workflow globalny GW (`7e68a5d0a43e7cb90fbdffdcfa8298c3c3bd6a`) składa dawny master. Brak bramki TG3 w sprawdzonym wykazie workflow. Ich uruchomienie nie byłoby dowodem odbioru niniejszego kandydata.

Trzy fizyczne odsyłacze do DG-14 (eq:gb-dalpha, thm:chern-gauss-bonnet, sec:gauss-bonnet) zachować z rozliczeniem na DG-09 po migracji właściciela; pozostałe cele bez zmiany. Centralny bloker: aktywacja docelowego tomu, jego rzeczywiste wejścia do resolvera, bramka regresji, docelowy CI/PDF i dopiero formalne statusy E3/DG-01/DK-01; właściciel centralnej integracji. Mapa etapu 98 i rejestry produkcyjne bez zmian. TG3-04 merytorycznie zakończony, izolowana technika PASS, zamrożony do centralnego odbioru — bez ponawiania zgodnych audytów.

Następnie: etap 111 — DG4-05 (operator Diraca i teoria indeksu), jeden audyt naprawczy aktualnego kandydata, w szczególności zakres lokalnego wzoru indeksowego, skręcenia i sygnatury oraz zależności archiwalne; potem DG4-07/08 indywidualnie zgodnie z kolejką.
