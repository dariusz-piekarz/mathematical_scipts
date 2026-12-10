# AZ1-25 — odbiór techniczny CI/PDF

11.12.2026, gałąź az1-integration-2026-12-08, commit c6a56ae84e00772b9b4b7026565b5bf2cea0f468, aktywny blob 8e0d4ffef53e6a087cfc66c2c046a9a17f108344. Odczyt AGENTS, dokumentów §1, planu i rejestrów; źródło zgodne z odbiorem 2+1. Nie ponawiano matematyki.

## CI
- GitHub Actions 48674141353, push, dokładny commit aktywacji; oba zadania az1-ch01 i shared-listings success. Wszystkie 19 kroków testów rozdziałowych success, w tym parser i resolver zakresowy AZ1-25, kolejność i ID. Potwierdzenie checkoutu, walidacja żądania, instalacja TeX, trzy przebiegi pdflatex, stabilność AUX/TOC, kontrola logu i wysłanie artefaktu success. Globalny standard listingów success.
- Chart terminology — mapa, 48674141305, success na tym samym SHA.

## Dowód PDF
Artefakt 16468302371 az1-nineteen-chapters-pdf-and-logs, 1487986 B, ZIP SHA256 3b8def68b2781591c19e433518d5aff93c4537578925a4e9e5216cb2fba7ac07 zgodny z metadanymi GitHub. Pobrano i rozpakowano 10 plików. PDF 1463773 B, SHA256 e018b754f115f99dcbd3f803ff6a976bf644056a79868ba4a36870d9250aeb67, 205 stron. Sumy kontrolne AUX/TOC przebiegów 2 i 3 identyczne. AUX: az1:ch:conformal-maps numer 19, strona drukowana 188. Log końcowy: brak dopasowań Overfull, Underfull, LaTeX Warning, Package Warning, undefined. Spis treści i zakładki PDF potwierdzają kolejność i wszystkie cztery sekcje nowego rozdziału.
Wyrenderowano i obejrzano wszystkie 13 stron AZ1-25 (PDF 193–205, druk 188–200) na trzech arkuszach (6+6+1). Brak zauważonych kolizji, ucięć, pustych stron i nieczytelnych wzorów. Oględziny obejmują nowy rozdział, nie ponowny pełny audyt wizualny 192 wcześniejszych stron.

Lokalny odbiór techniczny PASS na zapisanym SHA. Stan aktywacji i dowody zaktualizowano w istniejącym kandydacie. Centralne rejestry i formalne E3/DG-01/DK-01 do uzgodnienia, produkcyjny resolver, manifest i pełne archiwa otwarte. Bez zmian źródła, workflow, ITER6, nowych przykładów i ponawiania dowodów. Następnie AZ1-26: przegląd materiałowy, właściciele i zależności — automorfizmy dysku, lemat Schwarza, twierdzenie Schwarza–Picka; wykorzystać odebrane wzory AZ1-04 i wyniki AZ1-25.
