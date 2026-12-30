# TG3-03 — etap 91: lokalny odbiór techniczny (30.12.2026)

- Podstawa zapisu: `58ebfbf6209a9fb3546c686b7361a6bde23f7f24`.
- Kandydat: `sources/pl/dg_td_split_2026_12_16/tg3_appendices/TG3-03-kandydat-wypelnienia-dehna-i-forma-splecenia.tex`, blob przed `57de69ea7d87b6d3c4888f00fe9bbf0c542e4353`, po `aa1704981cfb8b88bdcee960e967270590c9e68a`.
- Dowód merytoryczny: etap 90 (14/14 S3, 14/14 R3, DK-01 lokalnie PASS); etap 89 E3/DG-01. Nie powtarzano odbiorów niezmienionych jednostek.
- Dwie równoważne korekty terminologiczne: „Włączając T w N” zastąpiono naturalnym zanurzeniem T ↪ N i zmianą punktu bazowego; „rozmaitość projektowa” zastąpiono „zespolona płaszczyzna rzutowa” w zdaniu o CP². Bez zmian matematycznych, etykiet, przykładów i rysunków. Ponowiono wyłącznie dotknięte skanery i kompilację.

## Wynik

| Kontrola | Wynik |
|---|---|
| Izolowany latexmk/pdfLaTeX | PASS, kod 0, 9 stron, 253133 bajtów |
| Log po stabilizacji | 0 błędów, ostrzeżeń, overfull/underfull, niezdefiniowanych odsyłaczy |
| AUX | 6/6 etykiet, 1/1 odsyłacz lokalny |
| Odsyłacze kwalifikowane | 31 wystąpień, 22 cele, każdy dokładnie jeden w odpowiednim źródle; 12/12 blobów zgodnych z etapem 90 |
| Układ | wizualna kontrola 9/9 stron, bez obcięć i nachodzenia treści |
| Terminologia / chart / kontekst matematyczny | lokalnie 0 / 0 / 0 naruszeń |
| Ekstraktor | 21 węzłów, 43 segmenty, 0 diagnostyk, 0 nieznanych jednostek, 21 autotestów |
| Listingi | 2 preambuły historyczne, 0 nieaktualnych |
| TikZ | 0, bez zmian |

Preambuły historyczne: `032f7312468b17391d7219f6505833eb9cdaa47d`, `839646c62e6f01536c896bb6cb9bbc0aaf17d45e`. Lokalny wrapper ustawia numer rozdziału 3; makro atlasref wyświetla tekst odsyłacza, nie uruchamia produkcyjnego resolvera. Naprawiono brak lokalnego formatu pdfLaTeX w środowisku testowym, bez zmiany infrastruktury repozytorium. PDF testowy pozostaje wynikiem lokalnym, nie jest publikowany.

SHA-256:
- wrapper: `f38fbfe5224e0afc8343b61719139b78fb6c606ddc8aa546d8e19e2eb0e07953`
- PDF: `381ef069155708dfd67903ec203a2e59c5684d956ff76ad97edc34bf457887c1`
- AUX: `637d08930a77819b9918ab2e88cb84a93e4f4ecbad3258950a0de5417ae078fb`

Skanery i listingi: te same bloby co w etapie 86 (check_terminology.py 12e51cec5a3c92ce2e97c7751606dbd6dde02162; check_chart_terminology.py 01add403cf2cdfbd85a7cd8e2ff2c37638a65fef; check_math_standards.py c5ad8265c6a759780b7f42447ea257a9c890bf1f; audit_unit_extract.mjs 5c582c0b7b16ba2f94eb6df56d98e00b826c9b13; sync_code_listings.py a0fab30a63c06e500fb1336f0d22554b12dd4444; listingi 272631f441b09f5b53048026970490ebcef0d39d).

## Przekazanie

Lokalny odbiór techniczny PASS, bez formalnego CI/PDF produkcyjnego, globalnego resolvera, aktywacji kandydata ani zmiany routingu. Otwarte bramki wspólne do centralnego odbioru na docelowym kandydacie. GW-20 i R30b zachowane jako źródła historyczne. Bilans migracji bez zmiany: 11/16 źródeł, 191/254 etykiet, 20/27 TikZ. Kolejny etap 92: GW-22 → TD4-02/03, następnie GW-25.
