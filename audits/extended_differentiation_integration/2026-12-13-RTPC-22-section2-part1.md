# RTPC-22 — sekcja 2, partia 1 (13.12.2026)

Kontynuacja przydziału RTPC-DK01-22-2026-12-13 po fa461fd1f3a3e392cf786c8e5300458450773f1f. AGENTS i standardy odczytane. Blob wejściowy f033ce23a395438d873e8498e0cf1ce9611e6f6a zgodny. Porównanie pięciu jednostek z AF-15B 3ce034449f7298dd37e0e328a8e2b7a5749bf3d3 oraz migawką migracji ff37a5af61387f14f348b5300dbb49a2a80a991b: lemat mierzalności normy, definicja całki prostej i jej dowód, definicja L1 zgodne po pominięciu prefiksów B i białych znaków. Definicja Bochnera różni się zapisem; twierdzenie o kryterium całkowalności ma zachowaną tezę, dowód z późniejszymi rozwinięciami. Wykorzystano wcześniejsze odbiory, nie zastąpiono metody dowodu.

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| lem:strong-norm-measurable15b | PASS | naprawione | Jawna zupełność miary (dowolna miara dodatnia), typ funkcji skalarnych, wspólne rozdrobnienie i mierzalne zbiory wyjątkowe. Nie twierdzi się mierzalności dowolnego reprezentanta przy niezupełnej mierze. |
| def:bochner-simple-integral15b | PASS po uzupełnieniu | naprawione | Skończoność miary przed sumą, typy, indeksy, dopełnienie podziału, niezależność od przedstawienia i uzasadnienie liniowości przez wspólne rozdrobnienie. |
| def:bochner15b | PASS | naprawione | Ciąg mierzalnych funkcji prostych, granica w X, wskazany wynik istnienia i niezależności. |
| def:bochner-l1-space15b | PASS po uzupełnieniu | naprawione | Iloraz przez równość prawie wszędzie, działania na klasach, niezmienniczość normy i całkowalności, dodatnia określoność przez zbiory progowe; domknięcie na kombinacje wynika z następnego twierdzenia. |
| thm:bochner-criterion15b | PASS po uzupełnieniu | naprawione | Liniowość i oszacowanie dla prostych, podwójna granica przy niezależnych aproksymacjach, niezmienniczość całki na klasach, skończoność całki normy prostych, mierzalność obcięcia i błędu, majoranta 3||f|| i DCT, typ operatora T i przemienność przez granicę. |

Zależności: ME-07 f839edb8fcc6d3e4d21e2cd300b8e635a50d99c6, thm:ae-integral-invariance; ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b, thm:dct. Potwierdzone cele w źródłach, nie produkcyjny resolver. Zastosowanie DCT do mierzalnych nieujemnych norm błędów, zbieżnych prawie wszędzie do zera, z całkowalną majorantą. Zachowano odrębną sekcję 3 dla niezupełnych i nieskończonych miar. 

Commit 15f4a2c4e30f518ad4ee2a39aad7f2f5b03d9f80, blob 60e26d77bda210bf814e721caf2b9099a7c2231f. 18 reguł zamian, 25/25 etykiet w tej samej kolejności, bilans środowisk PASS. Ponowny odczyt potwierdza identyczność prefiksu przed sekcją 2 oraz całego tekstu od podsekcji przykładu do końca. Łącznie 12/23 jednostek i 5/12 dowodów naprawczo rozliczonych. Brak czystej stabilizacji, formalnego E3/DG-01 oraz CI/PDF; wspólne rejestry bez zmian. RTPC-21 nie otwierano.

Następnie sekcja 2, partia 2: przykład w przestrzeni funkcji ciągłych, zbieżność zmajoryzowana Bochnera, definicja Lp, zupełność Lp i wniosek L1 (5 jednostek). Wykorzystać porównanie historyczne, bez powtórnego liczenia zgodnego przykładu. Następna partia: Fubini, Riemann–Bochner i kontrprzykład nieośrodkowy.
