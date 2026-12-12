# ALG-00–10 — uzgodnienie historycznego pokrycia (07.12.2026)

Nie powtarzano pełnych audytów. Porównano aktualne źródła z raportami historycznymi. Poniższe rozliczenie nie zastępuje brakujących bramek technicznych.

| ALG | Aktualny blob | Dowody historyczne | Decyzja |
|---|---|---|---|
| 00 | 6922325774887d7945841f089514de65c8b215b1 | 2026-11-22-ALG-00-iteration-15.md; 2026-11-23-ALG-00-regression-control-07.md | Dawny odbiór zachowany; porównanie z ef3bb9cec13784d3bef6ae47de69d3a5bfd09d8b: 59/61 bloków proof/przyklad identycznych; zmiana terminologii sumy zbiorów i rozwinięcie argumentu UFD poprawne. Makro atlasref i dwa odsyłacze tematyczne do AA-09/11. Aktualne CI/PDF i formalne odbiory otwarte. |
| 01 | 686bffdb8beaa1ced08cef374189c581b526ac1c | 2026-12-04-ALG-01-E3-DG01-review.md | Blob zgodny, DG-01 verified; 27 przykładów, historyczny CI/PDF PASS. |
| 02 | 53508493c65c74c959ca3f40cacbbc91b28c7d09 | 2026-12-04-ALG-02-E3-DG01-review.md | Blob zgodny, DG-01 verified; 12 przykładów, historyczny CI/PDF PASS. |
| 03 | 0c592cd50458d9d4b24101e242012de536a46bf3 | 2026-12-04-ALG-03-E3-DG01-review.md | Blob zgodny, DG-01 verified; 11 przykładów, historyczny CI/PDF PASS. |
| 04 | f41dfeca18ed712e032b1c87d5374f7d71e3a789 | 2026-12-04-ALG-04-05-DG01-E3-focused-acceptance.md | 70 dowodów, 48 przykładów; porównanie z be582b8847f23a6e6437fe4a190ad61b133ddf24: 117/118 bloków identycznych, jedyna zmiana opisuje naturalne zanurzenie snopów zamiast włączenia warunków biegunów. Bez zmiany argumentu. CI/PDF otwarte. |
| 05 | 31c01e9178116a826a6de1d2e0eb320848a69197 | 2026-12-04-ALG-04-05-DG01-E3-focused-acceptance.md | Blob zgodny; 18 dowodów, 17 przykładów; CI/PDF otwarte. |
| 06 | 4e0abcf9bc487a7950e2aba5bd21159e9efaa84e | 2026-12-04-ALG-06-DG01-E3-focused-acceptance.md | Blob zgodny; 13 dowodów, 12 przykładów; CI/PDF otwarte. |
| 07 | b9c46cf3fd26b9af5194869b6267a743efe25988 | 2026-12-04-ALG-07-DG01-E3-focused-acceptance.md | Blob zgodny; 14 dowodów, 15 przykładów; CI/PDF otwarte. |
| 08 | 0295e02a85901ab794920528a314e859e4fa3216 | 2026-12-04-ALG-08-DG01-E3-focused-acceptance.md | Blob zgodny; 12 dowodów, 11 przykładów; CI/PDF otwarte. |
| 09 | 22af6db45e40f72c067de7dd5e5d0f335253c3a6 | 2026-12-04-ALG-09-10-DG01-E3-focused-acceptance.md | Blob zgodny; 14 dowodów, 12 przykładów; obie korekty przykładów odebrane; CI/PDF otwarte. |
| 10 | 07ee012474e7bd7b0e30ef85736abfd7f6b13e67 | 2026-12-04-ALG-09-10-DG01-E3-focused-acceptance.md | Blob zgodny; 16 dowodów, 11 przykładów; CI/PDF otwarte. |

Pokrycie historyczne 11/11; nie utożsamiać z formalnym E3/DG-01. Nie zmieniano TeX, nie nadawano fikcyjnych czystych odczytów ani nowych wyników CI/PDF. ALG-01–03: zachować dotychczasowe DG-01 i odnotować udokumentowane odbiory techniczne oraz zakres przykładów; przy formalnym E3 uwzględnić warunek niezależnego odbioru przykładów. Pozostałe rozdziały: zapisać pokrycie historyczne, techniczne bramki rozliczyć oddzielnie. Globalna kontrola zależności pozostaje odrębna.
