# AL/TS — techniczna rewalidacja po integracji (07.12.2026)

CI 47834198570 na commicie integracji 4ad6f6d97173606e80facff40e334cd468bc95d3: FAIL na asercji liczby dowodów (oczekiwano 408, znaleziono 424), przed testami i kompilacją. Bramka notacji 47834198679 i terminologii 47834198853: PASS. Artefakt 16065728963 z nieudanego CI nie jest potwierdzeniem PDF.

Niezależne przeliczenie na migawce dc57c7bbed8efae0185c9ac1e456304d412a200a:
- AL-01–13: 213 dowodów, 545 etykiet, 332 wystąpienia ref/eqref, bez duplikatów etykiet wewnątrz partii.
- AL-14–27: 140 dowodów, 399 etykiet, 410 wystąpień ref/eqref, bez duplikatów etykiet wewnątrz partii.
- TS-01–07: 71 dowodów.
- Razem AL 353 + TS 71 = 424, czyli wcześniejsze 408 + 16 odebranych dowodów.

Workflow obejmuje obie książki. Na migawce bdbec05867f6a64175dece06eb14db8818ccc2f9 zmieniono wyłącznie oczekiwany licznik na 424, bez osłabiania asercji. TeX i manifest bez zmian. Pełny resolver i kontrola duplikatów między partiami/książkami pozostają do potwierdzenia w workflow, podobnie rewalidacja zależności AL-24, CI, PDF i E3/DG-01.