# DA — globalny odbiór, partia 33 (11.12.2026)

DA-owner. Natywny read-only walidator rejestrów: run 48774351139, job 149946250331, rewizja 925e87efb5b8d3a9fc9125797a5c162c399af87b. SUCCESS: 9/9 testów, odczyt kompletnego rejestru z Git, brak zmian roboczych. W globalnym podsumowaniu 166 rozbieżności inwentarza poza DA; zgodność 19/19 DA wynika z porównania rzeczywistych blobów w partii 32. Nie awansowano statusów innych skryptów.

## Diagnostyka aplikacji
Run 48773781929 na fa844fa1cb070643d7cf69417bc71f37a9b71f6f zakończył wszystkie jobs. request-identity PASS. Windows 1499 uruchomionych, 21 FAIL, 131 SKIP sklasyfikowanych (0 nieuzgodnionych), 1347 PASS. W tym 1 regresja preambuły DA, 1 test domknięcia ALG-09 (7 odsyłaczy zewnętrznych zamiast oczekiwanych <5), 19 pozostałych błędów w obszarze AT/terminologii (w tym 3 asercje dotyczące 2 wystąpień chart). Linux: index/resolver/graph PASS; dalsze testy zablokowane przez chart. Reader-ui: rzeczywisty pdfLaTeX i indeks PASS; historyczna etykieta DA-04 eq:elliptic-liouville nie mieściła się w domyślnym podglądzie, więc test nie zakończył się pomyślnie. Pozostałe kroki reader-ui SKIP.

## Naprawy
- 3e9bab1d4a83633640b3b6a46808dabb0675c4bd: application/config/preambles/DA.tex zsynchronizowano dokładnie z kanonicznym masterem. Różnice: komentarz 13→19, liczba rozdziałów 13→19, dodany import category_theory. Porównanie strip() identyczne; bez zmian mastera.
- b2721bdd5457889044ec3fb00c70dcf8492b9373: test browser_reader_preview.py korzysta z istniejącej trasy pełnego źródła openModule(code,true) dla DA-03/04. Etykieta fizycznie obecna na pozycji 33027 (indeks od zera), długość źródła 38880 znaków, API domyślnie ogranicza do 32000 znaków. Zachowano wszystkie asercje etykiet, ukrycia bookkeeping i renderowania KaTeX, bez zmiany limitu produkcyjnego i bez usuwania testu. Run 48785210870 został wyzwolony.
- 273bde249d4bf947e7909f6fc2cb00e29a7660b8: atomowa, ograniczona korekta globalnego blokera AT-36 w źródle kanonicznym i kopii candidate (w. 1113 „W karcie, w której” → „W mapie, w której”, zgodnie z konwencjami Atlasu). Historyczne wersje zachowane w Git, bez zmian matematyki, etykiet ani rejestrów AT; lokalna rewalidacja AT pozostaje zadaniem właściciela. Nie ruszano pozostałych rozdziałów AT ani testów ALG/AT.
- 23e5bcc1ef7d6b41113baecba40abe93df8e86bd: marker pełnego ponownego CI, dokładny rodzic 273bde249d4bf947e7909f6fc2cb00e29a7660b8, jedyny zmieniony plik markera.

Odbiór DA merytoryczny, CI/PDF i rejestry zachowane. Naprawy aplikacyjne wymagają wykonawczego potwierdzenia. Pełny odbiór aplikacyjny nadal otwarty, zewnętrzne regresje AT/ALG rozliczyć oddzielnie i nie osłabiać testów. AP jeszcze nie rozpoczęto.
