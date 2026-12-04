# AM1-01–04 — odbiór E3 i DG-01

04.12.2026. CI 47424226379 PASS, commit 95266d1e068c59f601dd69d28c1cff76efc27137. Na migawce f5f24a41b9300a0d0c519374530821c99adad13c potwierdzono zgodność czterech blobów źródłowych i czterech zewnętrznych zależności z rejestrami. Porównanie z walidowanym commitem nie wykazuje zmian w źródłach książki, jej workflow ani źródłach AF/ME/RTPC; odnotowano zmianę application/config/preambles/AM1.tex, poza zakresem walidacji PDF książki.

| Rozdział | Blob | Dowody | Przykłady | Strony fizyczne PDF |
|---|---|---:|---:|---|
| 01 | 75488e7e0ab4f72fe260628ad1c234bcd0c36f78 | 16 | 2 | 7–15 |
| 02 | 9af44491b9065eed4ae3ff6aef11358419137612 | 11 | 2 | 16–22 |
| 03 | 605063206c9afbd7f28583d7be827f38d2f81607 | 27 | 6 | 23–38 |
| 04 | 9fed548c5b8f443b86c6ae9d5bab40488e719c80 | 11 | 8 | 39–45 |

Wykorzystano raport 2026-12-04-AM1-01-04-drugi-odczyt.md: dwa czyste odczyty i kontrola sceptyczna tego samego audytora (nie niezależny człowiek); 65 dowodów, 18 jawnych przykładów, przykłady śródtekstowe oraz jeden rysunek. Nie powtarzano pełnego audytu.

PDF: oryginał wyodrębniony z artefaktu ZIP 15890197560, SHA256 ZIP 9403a76bb90d08f075b72532393d6c3e7ce7d9621de7bd7ea1ab193a4eaf4e91 zgodny z metadanymi CI; 288 stron. Na podstawie zakładek ustalono strony 7–45 (drukowane 1–39). Wszystkie 39 stron wyrenderowano i obejrzano w arkuszach kontaktowych po 400 px szerokości na stronę; sprawdzono układ, wzory, rysunek 3.1 i tabelę końcową. Ekstrakcja tekstu: brak ciągów ?? i bloków poza marginesem 20 pt poziomo i 10 pt pionowo. Nie jest to ponowna kontrola każdego znaku w dużym powiększeniu. CI pełnego AM1 i kontrola wizualna tej partii PASS. Globalny audyt spójności pozostaje osobny. Bez zmian TeX.
