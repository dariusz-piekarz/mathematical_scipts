# AZ1-26 — odbiór techniczny CI/PDF

11.12.2026, gałąź az1-integration-2026-12-08, commit f66f556576a679854c40eebb205db0002decc7b6, aktywny blob 39f3eac7553a2c262bbd8e58e89503203e320c42. AGENTS i plan odczytane; źródło zgodne z odbiorem 2+1. Nie ponawiano matematyki.

## CI
- GitHub Actions 48768539710, push na dokładnym commicie aktywacji; oba zadania az1-ch01 i shared-listings success. Wszystkie 20 kroków testów rozdziałowych success, w tym parser i resolver zakresowy AZ1-26, stabilny ID i kolejność. Checkout, walidacja żądania, instalacja TeX, trzy przebiegi pdflatex, stabilność AUX/TOC, kontrola logu i wysłanie artefaktu success. Globalny standard listingów success.
- Chart terminology — mapa, 48768539705, success na tym samym commicie.

## Dowód PDF
Artefakt 16513584414 az1-twenty-chapters-pdf-and-logs, 1554285 B, ZIP SHA256 03c44fb8929b11ded4c859ba3985419d1cab6cd7666a0a57497f3c5973e69c1d zgodny z metadanymi GitHub. Pobrano i rozpakowano 10 plików. PDF 1529433 B, SHA256 0a1d2b497dd5416f725e258438fe2c5b90b5bdba4074cc6f96523e4fc1af18b0, 217 stron. Sumy AUX/TOC przebiegów 2 i 3 identyczne i zgodne z rozpakowanymi plikami. AUX: az1:ch:schwarz-disk numer 20, strona drukowana 201. W logu brak dopasowań Overfull, Underfull, LaTeX Warning, Package Warning, undefined, multiply defined. Spis treści i zakładki PDF potwierdzają kolejność oraz wszystkie pięć sekcji nowego rozdziału, w tym przypomnienie geometrii różniczkowej w 20.4.1.
Wyrenderowano i obejrzano wszystkie 12 stron AZ1-26 (PDF 206–217, druk 201–212) na trzech arkuszach po cztery strony. Brak zauważonych kolizji, ucięć, pustych stron i nieczytelnych wzorów. Nie ponawiano oględzin wcześniejszych 205 stron.

Lokalny odbiór techniczny PASS na zapisanym SHA. Stan aktywacji i dowody zaktualizowano w istniejącym kandydacie. Centralne rejestry i formalne E3/DG-01/DK-01 do uzgodnienia, produkcyjny resolver, polityka manifestu i pełne archiwa otwarte. Bez zmian źródła, workflow, ITER6, nowych przykładów i ponawiania dowodów. Następnie przegląd kolejnego uzgodnionego rozdziału AZ I według planu.
