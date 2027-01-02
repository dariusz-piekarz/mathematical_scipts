# AL-09–12 — odbiór techniczny i formalny, 06.12.2026

Odbiór matematyczny 2+1 udokumentowany w [raporcie AL-09–10](2026-12-06-AL-09-10-skeptical-AL-11-local-stabilization-01-AL-12-stabilization-01.md) i [lokalnym sceptycznym odbiorze AL-11–12](2026-12-06-AL-11-12-scoped-skeptical-closure.md); wcześniejsze odczyty zachowane, nie powtarzano ich.

| Rozdział | Blob | Dowody | Przykłady | Fizyczne strony PDF |
|---|---|---:|---:|---|
| AL-09 | 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3 | 14 | 7 | 92–103 |
| AL-10 | 91f14ea934623c83a80989c2553ced96b55fa759 | 20 | 5 | 104–115 |
| AL-11 | ce18ca718b03e5169c2f6720b5026a0aec1012af | 19 | 6 | 116–129 |
| AL-12 | 171edf2ced4448e5c4c00f9c111edaaa930e51bc | 13 | 7 | 130–140 |

66 dowodów, 25 bloków przykładów oraz uwagi, kontrprzykłady tekstowe i rysunki według raportów merytorycznych.

- CI 47694652464 (commit a936ce0c0fd52edbde9cb209c87a669d2d910704, job 146224775072): wszystkie testy AL/TS, kompilacja do stabilizacji aux i kontrola odsyłaczy PASS, jedyna usterka: nieaktualny manifest AL.
- Manifest na 819d5991b65e087c1929bd338e61fcf7b283e6d1: odtworzono algorytm generatora z SHA-256 i długością UTF-8 dla AL-11/12; 23 pozostałe bloby identyczne względem 5b638ffd1a1fb58be40415db7e263b31995687cc. Weryfikacja kanonicznym generatorem w nowym CI PASS.
- Run 47695281445, job 146226736082, commit 819d5991b65e087c1929bd338e61fcf7b283e6d1: SUCCESS — wszystkie bramki AL/TS, testy matematyczne, stabilizacja aux, kontrola artefaktów i logów, manifesty i eksport.
- Globalne standardy 47695281475 SUCCESS. Synchronizacja listingów 47689654645 SUCCESS na 9e4129f128fc5e9b095d897b80e115082a7a3963; porównano ostatnie zmiany książek, preambuł, kanonicznego stylu, generatora, fixture i workflow — od tego commitu niezmienione.
- PDF: artefakt 16006482228 z poprzedniego CI, 263 strony. Zweryfikowano bloby AL-09–12 i prefiksy wszystkich 25 źródeł. Wyrenderowano i obejrzano wszystkie fizyczne strony 92–140 w czterech partiach; kontrola składu, wzorów, schematów na s. 101, 106, 122 i 126. Nie stwierdzono widocznych kolizji, pustych stron ani ucięć; przegląd wizualny, nie ponowny odczyt matematyczny. Artefakt końcowy 16006701803: 25 źródeł i plik główny identyczne bajtowo, 49/49 stron renderowanych w PyMuPDF identycznych pikselowo z obejrzanymi stronami poprzedniego PDF.
- Porównanie wejść technicznych między zatwierdzonym CI a aktualnym HEAD przed zapisem: bez zmian w AL/TS, preambułach, manifestach, generatorze i bramkach; równoległe wpisy audytowe zachowano.

Formalne E3 i DG-01 dla AL-09–12. E3/DG-01 12/25. Nie zmieniano TeX, testów, rysunków ani przykładów. Przydział AL-09–12 zwolniono; następny AL-13–16. Globalny odbiór spójności pozostaje osobny.
