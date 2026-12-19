# DT-08 — audyt szczegółowości i kontrolny

- Blob zweryfikowany: c92fb0411d44089510be665052d4ceeb2f0da56e; commit 8e9ed464fa1cac7dbd61232aab7b293fa36e0041.
- Zakres: 9 dowodów, 6 przykładów, 17 etykiet, 30 odsyłaczy zwykłych, 1 kwalifikowany.
- Zmiany: 8d8dd45, 6754289, 8e9ed46. Skok strumienia, laplasjan profilu na brzegu kuli z niezależnym wyprowadzeniem, przesunięte regularyzacje iloczynu H i delty, brak osobno ciągłego rozszerzenia mnożenia, zgodność śladów i skok gradientu normalnego oraz dokładny rząd pochodnej normalnej ważonej miary. Ujednolicono oznaczenia miar w całkach i poprawiono odsyłacz PDE-07.
- Kompilacja w kontekście DT-01–07 i AF oraz diagnostyka: PASS [46320597678](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46320597678); artefakt 15334120715.
- Kontrola wizualna: render 1,7 px/pt, oględziny wszystkich dziewięciu stron DT-08 (69–77 z 77) na trzech arkuszach kontaktowych; brak widocznych kolizji lub obcięcia wzorów.
- Integracja DT/HA: PASS [46320597683](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46320597683). Wspólny workflow po audycie II [46320195828](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46320195828): kompilacje i diagnostyka PASS, etap regresji FAIL. Dziennik wskazuje inwentarz AF i liczbę odsyłaczy AF-13 (17 zamiast 15); wcześniejsza rozbieżność notacji seminorm Schwartza już nie wystąpiła. Nie oznaczamy globalnego CI jako zaliczonego.
