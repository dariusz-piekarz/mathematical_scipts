# AL-13–16 — odbiór techniczny i formalny, 06.12.2026

Merytoryczne 2+1 udokumentowane w 2026-12-06-AL-13-16-mathematical-closure.md oraz raportach poniżej. Nie powtarzano zaliczonych odczytów.

| Rozdział | Blob | Dowody | Przykłady | Fizyczne strony PDF |
|---|---|---:|---:|---|
| AL-13 | 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2 | 15 | 6 | 141–153 |
| AL-14 | bee81195df7b4f31eac0b4a1c75628bf0e68d3d7 | 17 | 10 | 154–168 |
| AL-15 | 55a2b5051fed1a4153523e5d5654a546fde466e1 | 13 | 7 | 169–185 |
| AL-16 | f69eea630279c7d78d4b85dea9e5fe9293f66d22 | 12 | 5 | 186–194 |

57 dowodów, 28 bloków przykładów, argumentacja w tekście, rysunki i pięć listingów według raportów merytorycznych.

## Uzgodnienie dowodów merytorycznych
- AL-13 i AL-16: pierwsza i druga lokalna stabilizacja po ostatnich istotnych poprawkach (2026-12-06-AL-13-15-16-scoped-stabilization-01-AL-14-dependencies.md; 2026-12-06-AL-13-16-scoped-stabilization-02-AL-14-skeptical-AL-15-root-repair.md), następnie sceptyczny odczyt (2026-12-06-AL-13-16-local-skeptical-AL-15-root-uniqueness-repair.md). Zachowano wcześniejszy zakres.
- AL-14: wcześniejsze dwa czyste odczyty na aktualnym blobie (2026-12-06-AL-13-local-stabilization-02-AL-14-local-stabilization-01-AL-15-repair.md; 2026-12-06-AL-13-skeptical-AL-14-stabilization-02-AL-15-local-repair-AL-16-repair.md). Rewalidacja zależności AL-13 z bloba 48253fcdc3dfc896d2279d3746019ad9760b7327 na 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2 udokumentowana w 2026-12-06-AL-13-15-16-scoped-stabilization-01-AL-14-dependencies.md (dwie lokalne korekty, twierdzenia używane przez AL-14 niezmienione). Sceptyczny odczyt 2026-12-06-AL-13-16-scoped-stabilization-02-AL-14-skeptical-AL-15-root-repair.md. Zachować historyczne dowody z poprzednimi blobami zależności.
- AL-15: 2026-12-06-AL-15-root-polar-local-stabilization-01.md, 2026-12-06-AL-15-root-polar-local-stabilization-02.md, 2026-12-06-AL-13-16-mathematical-closure.md. Dwa lokalne odczyty ostatniej naprawy, wcześniejszy zakres 2/2 zachowany, sceptyczny odczyt całego rozdziału.
- Przed odbiorem ponownie pobrano AL-06, AL-09, AL-12–16, AF-13, OP-03 i OP-14; wszystkie bloby zgodne z raportami.

## Technika
- Manifest AL odtworzony w a3930498346d600f76b6d67c567bbfba8a7f6371 według algorytmu generatora; 4 zmienione źródła, pozostałe 21 źródeł niezmienione względem zaakceptowanego manifestu.
- CI AL/TS 47702001564, job 146247920661, commit a3930498346d600f76b6d67c567bbfba8a7f6371: SUCCESS. Testy matematyczne, walidacja źródeł i odsyłaczy, instalacja TeX, kompilacja AL/TS do stabilizacji aux, sprawdzenie artefaktu, manifesty, eksport i publikacja PASS. Opcjonalny osobny eksport zmienionego AL-14 pominięty przez workflow; pełny PDF obejmuje AL-14.
- Globalne standardy 47702001584 SUCCESS; algebra 47702001567 SUCCESS. Synchronizacja listingów 47689654645 SUCCESS na 9e4129f128fc5e9b095d897b80e115082a7a3963; porównanie do bieżącego źródła nie wykazało zmian książek, preambuł, kanonicznych plików latex ani narzędzi/workflow listingów.
- Artefakt 16009925705 z dokładnie tego przebiegu, PDF AL 265 stron. Obliczono git blob SHA-1 oraz SHA-256 dla czterech źródeł w archiwum: wszystkie zgodne z tabelą i manifestem. Plik al-ts-references.log pusty. Wyświetlono 54 fizyczne strony 141–194 (6 plansz po 9 stron, PyMuPDF). Sprawdzono rozmieszczenie wzorów, ciągłość stron, rysunek s. 146, listingi s. 144–145, 162, 175, 177–178 oraz rozkład biegunowy s. 183–184. Nie zauważono widocznych ucięć, nakładania ani pustych stron; to przegląd składu, nie powtórny odczyt matematyczny.
- Dodatkowo uruchomiono pięć niezmienionych listingów Python z artefaktu w oddzielnych katalogach tymczasowych: alg_13_projection.html, alg_13_gram_schmidt.html, alg_14_eigenvectors.html, alg_15_qr.html, alg_15_svd.html. Wszystkie procesy zakończyły się kodem 0 i wytworzyły niepuste HTML. Nie wykonywano odrębnego testu interakcji w przeglądarce ani aplikacji Atlas.
- Przed zapisem odświeżono rejestry i plan. Nie zmieniono źródeł TeX, testów ani listingów.

Wynik: formalne E3 i DG-01 AL-13–16, po uzgodnieniu rejestrów 16/25. Następna partia AL-17–20; globalna spójność pozostaje osobna.
