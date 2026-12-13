# AZ1-04 — odbiór techniczny CI/PDF

10.12.2026, gałąź az1-integration-2026-12-08, sprawdzony commit ccecc5551710c85980c6f9dbf559edcedac6c900, aktywny blob 059e3ade09bfe6f1c89a98e166491d271a61fd65. Odczyt AGENTS i dokumentów §1 oraz rejestrów powtórzono; identyczne źródło z odbiorem 2+1. Nie ponawiano matematyki.

## CI
- GitHub Actions 48601713882, push, dokładny commit aktywacji; oba zadania az1-ch01 i shared-listings zakończone success. Wszystkie 18 kroków testów rozdziałowych success, w tym parser i resolver zakresowy AZ1-04, kolejność i ID. Potwierdzenie checkoutu, walidacja żądania, instalacja TeX, trzy przebiegi pdflatex, stabilność AUX/TOC, kontrola logu i wysłanie artefaktu success. Globalny standard listingów success.
- Chart terminology — mapa, 48601713869, success na tym samym SHA.

## Dowód PDF
Artefakt 16432321519 az1-eighteen-chapters-pdf-and-logs, 1416779 B, ZIP SHA256 26c901c3a4c0e0bc84b904ae485b65db50f8d6fd90983eeded6ca0e230cb8dda zgodny z metadanymi GitHub. Pobrano i rozpakowano 10 plików. PDF 1393514 B, SHA256 6cf8ad12e487b0cc907165107294dc0e7c66b9466a8954979c71040db9712e9f, 191 stron A4. Porównanie plików sum kontrolnych przebiegów 2 i 3: identyczne. AUX: az1:ch:mobius numer 18, strona drukowana 172. Log końcowy: brak dopasowań Overfull, Underfull, LaTeX Warning, Package Warning, undefined references i multiply defined. Spis treści i zakładki PDF potwierdzają kolejność oraz wszystkie pięć sekcji nowego rozdziału.
Wyrenderowano i obejrzano wszystkie 16 stron AZ1-04 (PDF 176–191, druk 172–187) na czterech arkuszach po cztery strony. Brak zauważonych kolizji, ucięć, pustych stron, nieczytelnych wzorów i brakujących znaków; ekstrakcja tekstu bez U+FFFD na wszystkich 16 stronach. Oględziny dotyczą nowego rozdziału, nie ponownego pełnego wizualnego audytu 175 wcześniejszych stron.

Lokalny odbiór techniczny PASS na zapisanym SHA. Stan aktywacji i dowody zaktualizowano w istniejącym kandydacie; centralne rejestry i formalne E3/DG-01/DK-01 pozostają do uzgodnienia, produkcyjny resolver, manifest i pełne archiwa otwarte. Bez zmian źródła, workflow, ITER6, nowych przykładów i ponawiania dowodów. Następna pozycja drukowana 19, AZ1-25 — Odwzorowania konforemne: przegląd materiałowy, właściciele i zależności (04,09–10,15), bez powtarzania odebranych twierdzeń o lokalnej odwrotności.
