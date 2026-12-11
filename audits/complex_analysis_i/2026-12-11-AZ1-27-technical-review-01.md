# AZ1-27 — odbiór techniczny CI/PDF

11.12.2026, gałąź az1-integration-2026-12-08, commit 015d80a35d2ba26f498136dabf7a0174507159ab, aktywny blob 36f80c73dc9607692892084528bd825f78ac022e. AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656, plan i kandydat odczytane. Źródło zgodne z odbiorem 2+1; nie ponawiano matematyki. Naprawa obu preambuł po nieudanym CI 48803285735 opisana w technical-repair-01.

## CI
GitHub Actions 48803846689 na dokładnym commicie naprawczym: az1-ch01 i shared-listings success; 21/21 kroków testów rozdziałowych success (w tym AZ1-27 parser, resolver zakresowy, etykiety, stabilny ID i kolejność). Potwierdzenie checkoutu, walidacja żądania CI, instalacja TeX, trzy przebiegi pdflatex, stabilność AUX/TOC, kontrola logu i wysłanie artefaktu success. Chart terminology — mapa 48803846574 success na tym samym SHA.

## PDF
Artefakt 16534530359 az1-twenty-one-chapters-pdf-and-logs, 1653078 B, SHA256 50f6d64235be029564853bd20102f80b718210fadd46bcbbcfe54c41bad8b4ab zgodny z metadanymi. Rozpakowano 10 plików. PDF 1627848 B, 232 strony A4, SHA256 b1f14486b79d177b6d6f37391e48ea8e9d67455486e01085e9beb59a2028c410. Sumy AUX/TOC przebiegów 2 i 3 identyczne i zgodne z rozpakowanymi plikami (AUX eed33c76a9f52e88ba37302aadff66ad09aea3e7635912e2f9e067a88142149d, TOC b102dce1da629456500367f44e37605c1b131386e2259d324435f7987c296871). AUX: az1:ch:normal-families numer 21, strona drukowana 213. W końcowym logu brak dopasowań Overfull, Underfull, LaTeX Warning, Package Warning, undefined, multiply defined. Zakładki PDF potwierdzają wszystkie sześć sekcji: względna zwartość, Montel, Vitali i Baire, rodziny meromorficzne, Marty, Zalcman.
Wyrenderowano i obejrzano wszystkie 15 nowych stron (PDF 218–232, druk 213–227), cztery arkusze po maksymalnie cztery strony. Brak zauważonych kolizji, ucięć, pustych stron i nieczytelnych wzorów. Nie ponawiano oględzin wcześniejszych 217 stron.

Lokalny odbiór techniczny PASS na dokładnym zapisanym SHA. Centralne rejestry i formalne E3/DG-01/DK-01, pełne archiwa, właściciel równoważności zwartości w GT, produkcyjny resolver i polityka manifestu pozostają do uzgodnienia. Nie zmieniano źródła, workflow ani ITER6. Następnie przegląd materiałowy AZ1-28, twierdzenie Riemanna o odwzorowaniu, Bloch i Landau według zatwierdzonego planu.
