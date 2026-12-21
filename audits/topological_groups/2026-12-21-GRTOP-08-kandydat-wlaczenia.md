# GRTOP-08 — kandydat włączenia

Baza przygotowania: `e62610e205eab33ddd44c8b3cf6af123ae92c785`; zależność GRTOP 01–07: head PR #83 `5b33c655e5046f76eb1853d6c8f3f6c1d702c99c` (PR otwarty). Kandydat pozostał na gałęzi rozdziału 08. Przeniesiono bez zmian blob `84db5f2c8907cb6be62118e6bfc70eee5e0dc585` do `chapters/pl/topological_groups/08-rozszerzenia-i-iloczyny-polproste.tex`, dodano pojedyncze włączenie przed dotychczasowym indeksem Haara oraz wpisy w catalog/books.json i w manifeście GRTOP. Nie zmieniono indeksu Haara, reguł CI, PR #83, rozdziałów 01–07 ani manifestu ME.

Zakresowe kontrole lokalne: zgodność manifestów ME i GRTOP przez generator repozytorium, 30 testów źródeł i 3 testy aplikacji z istniejącej bramki GRTOP/ME. Master i katalog wskazują te same 8 rozdziałów i 1 dodatek. Produkcyjny parser zastosowany do tej listy w tymczasowej bazie rozwiązał 10/10 odsyłaczy rozdziału. Kanoniczny master na kandydacie złożył PDF 65 stron; końcowy log bez ostrzeżeń o nierozwiązanych/powielonych etykietach i przepełnięciach. Nie kompilowano AM, ME ani innych tomów na tym etapie.

GitHub Actions to oddzielne potwierdzenie: push na tej gałęzi nie uruchamia centralnej bramki Haara, która dla PR wymaga bazy ITER6. Nie wykazano jeszcze PASS z Actions ani nie nadano formalnych statusów. Następnie ustalić bazę po przyjęciu GRTOP 01–07 i skierować samą deltę 08 do zakresowego CI.
