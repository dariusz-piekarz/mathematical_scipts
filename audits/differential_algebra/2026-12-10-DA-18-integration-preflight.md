# DA-18 — preflight integracyjny

10.12.2026, DA-owner. Podstawa odczytu `a65cb31a865675aba41e2d816c3335d768da1d44`, zapis na `1692260837ee13f793e383cf28f4812d5d9a9b85`. Szkic po odbiorze 2+1 `6e124365dc4f0917d23cbe658505fd36fd2f3c58`. Nowy blob `748fac8a3ff41602fe87a4a4f156d3a160b6773b`: wyłącznie kwalifikacja 8 wystąpień atlasref (7 różnych celów). Odwrócenie kwalifikacji daje bajtowo poprzedni plik. Zachowano wszystkie 20 etykiet, 15 dowodów, tekst drukowany, tezy i argumentację; nie ponawiano odbioru.

## Cele i routing
- MOD-30: thm:mod-type-elementary-extension (2 wystąpienia).
- MOD-32: def:mod-qe, def:mod-qe-qftype, thm:mod-qe-forth, cor:mod-qe-consequences.
- MOD-34: cor:mod-prime-uniqueness.
- MOD-35: def:mod-kappa-stability.
- Wszystkie 7 etykiet odczytano w odpowiednich aktywnych źródłach, zgodnych z poprzednimi blobami. Funkcja module_id w application/backend/latex_parser.py wyznacza ID z dwucyfrowego prefiksu nazwy pliku, nie z display_order (odpowiednio 11,13,15,16). Formalny odbiór MOD pozostaje niepotwierdzony w inwentarzu. Zachowano lokalny fallback atlasref, jak w DA-17: PDF drukuje drugi argument, Atlas zachowuje kwalifikowany cel. Brak nowego importu aux model_theory i brak zmiany workflow; nie twierdzimy, że PDF ma odsyłacz hiperłącza do MOD.

## Własność
- Odczytano wszystkie 17 aktywnych rozdziałów DA w dwóch partiach, zgodność 17/17 blobów z drzewem. Brak kolizji 20 etykiet DA-18 w DA. DA-16 właściciel ogólnego warunku dla wielu derywacji; DA-10/11/12 właściciele stosowanych wyników redukcji, skończonego generowania i geometrii Kolchina; DA-17 korzysta z zewnętrznego DCF, nie jest właścicielem jego aksjomatyzacji. MOD-30/32/34/35 właściciele ogólnych wyników modelowych.
- Pełne drzewo zawiera 1007 ścieżek TeX. Celowany skan treści trzech archiwów: sources/pl/teoria modeli(1).tex, sources/pl/geometria_algebraiczna(1).tex, sources/pl/differential_geometry_and_topology/05-algebra-abstrakcyjna(2).tex — brak dopasowań kontrolowanych terminów DCF, aksjomatów Bluma, domknięcia różniczkowego i Morleya–Shelaha. Tarskiego–Seidenberga w MOD-32 nie jest różniczkowym twierdzeniem o zerach. Szeroka próba odczytu przekroczyła limit konektora, a skan pełnej treści wszystkich archiwów i wszystkich aktywnych skryptów pozostaje otwarty. Nie deklarujemy globalnej unikatowości ani pełnego resolvera.

## Zakres integracji i CI
- Master books/pl/differential_algebra.tex ma 17 inputów i okładkę 17 rozdziałów; aktywacja wymaga dopisania DA-18 na końcu oraz zmiany licznika. catalog/books.json, catalog/differential_algebra_manifest.json, catalog/audit_registry.json, catalog/global_detail_audit.json, catalog/example_detail_audit.json, catalog/global_library_inventory.json — zgodnie z dotychczasową integracją DA-17. Formalne statusy DA-18 dopiero po technicznym odbiorze. Zachować historyczne odbiory DA-01–17 oraz szkic.
- Istniejący .github/workflows/differential-algebra-validation.yml: niezależny odbiór DA, manifest, kompilacja CAT/AA/TG/DA/TR do stabilizacji aux/toc, bramka logów i artefakt PDF. Nie ma izolowanego DA-18. Najmniejszy bezpieczny zakres obejmuje całe DA; użyć osobnego znacznika CI zgodnie z docs/pl/CI_ZADANIA_ODBIORU.md albo ręcznego dispatch. Nie modyfikować wspólnej infrastruktury. Nie uruchomiono CI w tej partii.
- AGENTS, standardy, plan, katalog, rejestry i manifest odczytane. Nie aktywowano rozdziału. Następnie atomowa aktywacja z wyliczeniem SHA-256 manifestu, kontrola drzewa i CI/PDF. Pełne archiwa, resolver i formalne statusy pozostają otwarte.
