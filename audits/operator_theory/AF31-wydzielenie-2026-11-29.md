# AF31 — wydzielenie z AF

Stan: active_pending_validation. Rewizja bazowa: 3bf7e75b057dbede7c0506ac3fcc6958b9ab6c85.

- Oryginalny blob 59d3d68e2df12d1dca10f266df37b121f5422c16 pozostaje w archiwum sources/pl/operator_theory_migration_archive/31-algebry-banacha-widmo-i-holomorficzny-rachunek-funkcyjny.tex (identyczna treść).
- 19 aliasów kwalifikowanych, w tym trzy cele AM2-07 z historycznymi kolizjami surowych etykiet. Pozostałe cele: OP09, OP10, OP12, OP13.
- Usunięcie aktywnego źródła, wpisu katalogowego i inputu AF w jednym commicie; 23 aktywne jednostki AF.
- Historyczne regresje AF31 pozostają; aktualne testy migracji, pokrycia odsyłaczy, inwentaryzacji i spisu treści mają sprawdzać stan po wydzieleniu.
- Dowód zespolonego Stone’a–Weierstrassa korzysta w OP13 z AM2-38 (nie duplikować); pełny niezależny audyt pokrycia dowodów, nowe CI AF/OP/Atlasu oraz kontrola PDF nadal wymagane. Nie zalicza się automatycznie stabilizacji.
