# AM1-21–24 — odbiór E3 i DG-01

04.12.2026. CI 47424226379 PASS, commit 95266d1e068c59f601dd69d28c1cff76efc27137. Na migawce 41cfcc68d7bc524996c4da023317aef1a75792a4 porównano katalog 36 źródeł AM1 z rejestrem E: 36/36 zgodne. Porównanie commitów nie wykazało zmian w źródłach książki, jej workflow ani źródłach AF/ME/RTPC; preambuła aplikacji pozostaje poza zakresem walidacji PDF książki. Potwierdzono aktualność książki AM1 (fa34a6ec12b36090d7d79351bc6ddacef6b6cbe1), RTPC-03 (8e17a40b15e2d5a461a8f089388c51553dfbc8e2) i istnienie celów odsyłaczy AM1-22: ma1:ch:riemann-integral, ma1:thm:riemann-fundamental w AM1-29 (f19a65822a1afaf68b2cb40dfa955afd4cb06c30), rtpc:thm:ac-lebesgue w RTPC-03 oraz ma2:sec:differentiable-spaces w AM2-19 (bce44feeb5fff3640a7fc6fd72257a80d284d540). Nie audytowano ponownie zewnętrznych rozdziałów.

| Rozdział | Blob | Dowody | Przykłady jawne | Strony fizyczne PDF |
|---|---|---:|---:|---|
| 21 | 2a5919bcd4239d01d5cfbbe4420aa5283688aba5 | 11 | 5 | 158–163 |
| 22 | f67fc5dd73e08ad93f7495a3b1bd28cb22109c42 | 11 | 3 | 164–173 |
| 23 | 7ae4f70d01a2e03c609d89a2497e64b87093d089 | 5 | 4 | 174–178 |
| 24 | 1aa724c58f092acaaa2faf6072277a0c7d68c119 | 4 | 5 | 179–184 |

Wykorzystano raporty 2026-12-04-AM1-19-21-pelny-audyt-02-sceptyczny.md, 2026-12-04-AM1-22-24-pelny-audyt-02-sceptyczny.md i 2026-12-04-AM1-22-25-27-audyt.md. Dwa czyste odczyty i kontrola sceptyczna tego samego audytora (nie niezależny człowiek); 31 dowodów, 17 jawnych przykładów. AM1-22 drugi pełny odczyt potwierdzony w ostatnim z wymienionych raportów. Bez ponawiania pełnych audytów.

PDF: oryginał z ZIP artefaktu 15890197560, SHA256 9403a76bb90d08f075b72532393d6c3e7ce7d9621de7bd7ea1ab193a4eaf4e91 zweryfikowany; 288 stron. Zakładki: strony 158–184 (drukowane 152–178). Wszystkie 27 stron wyrenderowano i obejrzano w trzech arkuszach kontaktowych po 420 px szerokości na stronę; sprawdzono układ, wzory i sześć rysunków, w tym ilustracje Rolle'a, Lagrange'a, Taylora oraz przebieg zmienności. Ekstrakcja: brak ciągów ?? oraz bloków poza marginesem 20 pt poziomo i 10 pt pionowo. Nie jest to ponowna kontrola każdego znaku w dużym powiększeniu. CI i wizualna kontrola PASS.

Wynik: E3 i DG-01 dla 21–24. Globalny audyt spójności odrębny. Bez zmian TeX.
