# AZ1-33 — końcowy odbiór zakresowy (14.12.2026)

Kandydat 6f615c7b21a69cb2f2405e4235353e1977c42bff, baza 6bd7520e19e2de26df2698073993af030cae1767, aktywny blob 6ae05d109a1cc8a1c19b9f329b676438d25e307e. Raport aktywacji i preintegration-01/02 zachowują 18/18 R3/S3, 14/14 dowodów 2+1, 5/5 sekcji i tekst ciągły, 8/8 zgodnych blobów zależności; brak samodzielnych przykładów. Bez ponawiania matematyki. AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c.

- 49374610320 PASS (AZ1-01–33, stabilne AUX/TOC, shared-listings); manifest 49374610112 PASS.
- 49374610124 PASS: Scoped PR, books=1, full=False, terminology blockers=0; kontrola indeksów i regresji odsyłaczy PASS. Log job 151956361368, artefakt 16800757946.
- 476 stron, artefakt 16798969972; wizualny odbiór 15/15 stron AZ1-33 (PDF 462–476, druk 455–469), bez zauważonych usterek; log bez overfull i niezdefiniowanych odsyłaczy.
- Wszystkie 6/6 workflow PR success. Push 49374592583 (BASE=0, globalny skan 1065 plików) wykazał jeden istniejący defekt AT-35, sources/pl/algebraic_topology_candidate/35-ekwiwariantna-topologia-algebraiczna.tex:2305, poza zmianami PR; odpowiednia zakresowa bramka PR PASS. Bez modyfikacji AT.

Formalny E3 (pusty zakres samodzielnych przykładów) i DG-01 oraz R/CI/PDF PASS na powyższym blobie. Integracja PR #63 pozostaje uwarunkowana aktualnymi wymaganymi bramkami GitHub. Nie nadawano statusów innym rozdziałom. Zapis wyłącznie dowodów, bez zmian wejść kompilacji/resolvera.
