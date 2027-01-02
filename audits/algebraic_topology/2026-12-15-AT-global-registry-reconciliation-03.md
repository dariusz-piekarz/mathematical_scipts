# AT — formalizacja techniczna, partia 3 (15.12.2026)

Wejście a9d620e46cdb750a27de30c812fcebe965d03ff4. Porównanie do merge PR #64 eda081524b3c2e5f2345677a2951de081ccf5ef7: 17 commitów, wyłącznie raporty AT/RTPC i cztery rejestry, bez zmiany TeX ani workflow. Zachowane dowody CI 49400451999 i resolvera, obie bramki success. Nie uruchomiono nowych kompilacji, nie ponawiano E3/DG-01.

## Rejestr kanoniczny
PDF AT-00–04: aktualizacja 5 pól na aktualnych blobach według raportu AT-14-map-and-00-04-final-pdf-reception, 56/56 stron w skali przeglądowej. CI AT-05–12: aktualizacja 8 pól na aktualnych blobach na podstawie istniejącego wspólnego przebiegu i zgodności wejść. Zachowano historię pól. PDF AT-05–12 nie awansowany. PDF AT-13/14 już lokalnie PASS na aktualnych źródłach; raporty 15.12 rozliczają jawne zależności, nie pełną mapę niejawną.

## AT-05–12 — inwentaryzacja dowodów
- AT-05 48b0cbe63af983517b750df1fcc5d74f3963be95
- AT-06 39c91f05c6c841b0e85e7709ea35c574ad8b629c
- AT-07 219564f485aa8370427054f4be40b0207358a199
- AT-08 b804bb787655339604ffc691a851e3fb10d7ae54
- AT-09 192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a
- AT-10 a435e431c326dbfb45909d91c86e474ca650fc72
- AT-11 86ce39eb155ae126f3da4c4a03d806e0618a2f0a
- AT-12 95730bb12bdb14b252d32964bdc4dbc3aa5f0923
Odnaleziono raporty końcowe AT-08 (2026-12-10-AT-08-DK01-section-06-final.md), AT-09 (2026-12-11-AT-09-DK01-section-10-part-02.md), AT-10 (2026-12-11-AT-10-DK01-sections-07-08.md), AT-11 i AT-12 (2026-12-11-AT-11/12-DK01-local-close.md). Samo odnalezienie nie oznacza potwierdzenia ich blobów i zależności. AT-05–07 wymagają odtworzenia łańcucha z planu. 

## Ograniczenia
Nie nadano nowych statusów merytorycznych. AT-00–04 i AT-13–14 mają lokalne dowody i aktualny CI, ale reviewed_blob w E/M pozostaje historyczny do osobnego uzgodnienia zależności; brak pełnego grafu i odbioru ręcznej przeglądarki. Nie zmieniano źródeł ani cudzych przydziałów. Następnie uzgodnienie zapisanych zależności oraz aktualnych blobów lokalnych raportów AT-05–12, formalizacja E/M i odbiór brakującego zakresu PDF na istniejącym artefakcie.
