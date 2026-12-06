# AM1-05–08 — odbiór E3 i DG-01

04.12.2026. CI 47424226379 PASS, commit 95266d1e068c59f601dd69d28c1cff76efc27137. Na migawce fe9aa2c4a0d6e3629128764fbefe943e4c931cab potwierdzono zgodność dziewięciu blobów źródłowych i zależności (w tym AM1-25). Porównanie z walidowanym commitem nie wykazuje zmian w źródłach książki, jej workflow ani źródłach AF/ME/RTPC; zmiana application/config/preambles/AM1.tex pozostaje poza zakresem walidacji PDF książki.

| Rozdział | Blob | Dowody | Przykłady | Strony fizyczne PDF |
|---|---|---:|---:|---|
| 05 | 8c2905ea778667102e05d6b495d4121963db1c7a | 9 | 4 | 46–51 |
| 06 | f4719cef06416ff93dc5240b54610ffa682e562d | 12 | 12 | 52–58 |
| 07 | f9e23f4fff1c6f56e3aab607902115f3438ddfa3 | 22 | 5 | 59–69 |
| 08 | 1af2ecf738f6386d1f96cf56479f3bae98cd3f0c | 10 | 5 | 70–75 |

Wykorzystano raporty 2026-12-04-AM1-05-08-stabilizacja.md oraz 2026-12-04-AM1-08-12-stabilizacja.md: dwa czyste odczyty i kontrola sceptyczna tego samego audytora (nie niezależny człowiek); 53 dowody, 26 jawnych przykładów. Nie powtarzano pełnego audytu.

PDF: oryginał z artefaktu ZIP 15890197560, SHA256 ZIP 9403a76bb90d08f075b72532393d6c3e7ce7d9621de7bd7ea1ab193a4eaf4e91 zgodny z metadanymi CI; 288 stron. Na podstawie zakładek ustalono strony 46–75 (drukowane 40–69). Wszystkie 30 stron wyrenderowano i obejrzano w trzech arkuszach kontaktowych po 400 px szerokości na stronę; sprawdzono układ, wzory i cztery rysunki (5.1, 5.2, 6.1, 8.1). Ekstrakcja tekstu: brak ciągów ?? i bloków poza marginesem 20 pt poziomo i 10 pt pionowo. Nie jest to ponowna kontrola każdego znaku w dużym powiększeniu. CI pełnego AM1 i kontrola wizualna tej partii PASS. Globalny audyt spójności pozostaje osobny. Bez zmian TeX.
