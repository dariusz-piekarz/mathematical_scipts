# GMET — odbiór końcowy techniczny zakresu 36 rozdziałów

Źródło produkcyjne `3250beeb6049b9c11cb781578b919eb80c3d32c2`, drzewo `de0f785fc7e481859296a4a5f3336ef3c3742f53`.
Merytoryczny audyt całości: `audits/metric_geometry/2026-12-27-GMET-36-odbior-globalny-merytoryczny.md`,
raporty rozdziałowe i rewalidacji (w szczególności 05, 10, 16, 26, 33).

## Bramki zakresu
Zakres GMET: book 52125898049, canonical 52125898079, notation 52125898193, chart 52125898030, routers 52125898169/52125898192/52125898200 SUCCESS. Pełny app 52125898007 nie jest PASS: reader-ui timeout AT-05, identyczny jak 52099428773 (poza GMET).
195/195 GMET testów i 35/35 Reader w zadaniu dedykowanym, manifest PASS.
Canonical oraz gate notacji i terminologii na dokładnym źródle SUCCESS.
Wszystkie trzy routery PASS. Nie powtarzano ukończonych audytów na niezmienionych wejściach.

## Artefakt produkcyjny
Artefakt 17981814774, 338 stron, 1249 linków, 211 zakładek; SHA-256 PDF 44f66b98fc36a46eeb0ac345dfe57dc5bb2d6dff5d6b5b37cc5a35ce08e2e4aa. Wszystkie strony wyrenderowane i obejrzane; log bez błędów.
ZIP SHA-256 `c517e300041d4eb254aef06cc58aa7a3d2c32e045d3bd0c2eb1e57ba5d2b3950` zgodny z metadanymi API, `head_sha` artefaktu równy dokładnemu źródłu.
36 rozdziałów, 166148 słów ekstrakcji (wliczając wzory), 1215 nazwanych celów.
Brak pustych stron, bloków tekstu poza obszarem stron, nieprawidłowych linków i odsyłaczy;
bez przepełnień, niezdefiniowanych etykiet, powtórzonych miejsc docelowych lub brakujących znaków.
Wszystkie 338 stron obejrzane w 29 arkuszach (12 stron/arkusz, ostatni 2).

## Rozdzielenie globalnego stanu aplikacji
Niejednolita bramka pełnej aplikacji 52125898007: identyczny błąd w starszym runie 52099428773,
job 161097021455, `browser_reader_preview.py:1034` — timeout `scroll_into_view_if_needed()`
na sterowaniu ilustracją AT-05. Aktualny job 161181458672 ponownie wykazał ten błąd,
nie w źródłach ani zależnościach GMET. Nie zmieniano aplikacji ani AT-05 w tym commicie.
Windows pełny job 161181458614 SUCCESS; pełne testy regresji aplikacji w index-and-test
zakończone PASS, późniejszy test przeglądarkowy w toku przy rozliczeniu.
Nie wpisujemy globalnego CI aplikacji jako PASS. Zgodnie z AGENTS.md §2.2 i §6
jednostką odbioru jest skrypt i jego rzeczywiste zależności; istniejący niezwiązany
defekt pozostaje w kolejce aplikacji, nie blokuje odbioru merytorycznego i technicznego GMET.
Wszystkie bramki faktycznego zakresu są zaliczone, żadnej nie wyłączono i nie osłabiono.

Odbiór 36/36 rozdziałów GMET na podstawie aktualnych blobów, lokalnych audytów,
produkcji i oględzin PDF. Wpisy rejestrów i raport stanowią tylko metadane odbioru,
źródeł PDF nie zmieniają. Następny tom: AMM.
