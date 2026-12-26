# RTPC-22 — pierwsza stabilizacja i korekty resztkowe (13.12.2026)

Przydział RTPC-DK01-22-2026-12-13, kontynuacja po 939140b5e354b8e1e7a0c1303e4d554b04ea8583. AGENTS i standardy odczytane, raporty pięciu partii odzyskane. Odczyt wszystkich trzech sekcji na blobie d5049bedfd8e475a0c206650f3f6d1d4a6ae5fbf, wraz z tekstem ciągłym. Wszystkie 13 blobów zależności zgodne; 66 wystąpień odsyłaczy (39 różnych celów), 25 etykiet, brak nierozwiązanych w kontroli źródłowej; nie zastępuje produkcyjnego resolvera. Wykorzystano wcześniejsze dowody rachunków przykładów na zgodnej treści.

| Jednostka | R3 | S3 | Pierwszy odczyt |
|---|---|---|---|
| def:vector-simple15b | PASS | PASS | czysty; rozdrobnienie, puste przecięcia, typy |
| def:measurability15b | PASS | PASS | czysty; dowolna miara i jawny zbiór zerowy |
| def:weak-measurable15b | PASS | PASS | czysty; skalarne funkcjonały i sigma-algebry |
| def:essential-separable-range15b | PASS | PASS | czysty; domknięta podprzestrzeń i zbiór wyjątkowy |
| thm:pettis-meas15b | PASS | PASS | czysty; zupełność, normująca rodzina, Y=0, ogony i Borel–Cantelli |
| rtpc:rem:pettis-arbitrary-measure | PASS | PASS | czysty; skończony mierzalny wybór, bez sigma-skończoności |
| rtpc:lem:strong-measurable-limit | PASS | PASS | czysty; wspólna ośrodkowa podprzestrzeń i zupełność miary |
| lem:strong-norm-measurable15b | PASS | PASS | czysty; modyfikacja na zbiorze zerowym, różnice prostych |
| def:bochner-simple-integral15b | PASS | PASS | czysty; skończona miara i wspólne rozdrobnienie |
| def:bochner15b | PASS | PASS | czysty; aproksymacja w całce normy i limit w X |
| def:bochner-l1-space15b | PASS | PASS | czysty; klasy, działania, dodatnia określoność |
| thm:bochner-criterion15b | PASS | PASS | czysty; dwie aproksymacje, DCT z majorantą, przypadek f(s)=0, operator T |
| ex:bochner-continuous-functions15b | PASS | PASS | czysty 1/1; zgodny rachunek, aproksymacje, końce, funkcjonał wartościujący |
| thm:bochner-dct15b | PASS | PASS | czysty; wspólny zbiór wyjątkowy, majoranta 2g |
| def:bochner-lp15b | PASS | PASS | czysty; klasy, kres istotny także przy zerowej mierze |
| thm:bochner-lp-complete15b | PASS | PASS | czysty; Minkowski, wybór podciągu, p skończone i nieskończone, ogony |
| cor:bochner-l1-complete15b | PASS | PASS | czysty; identyfikacja p=1, oszacowanie podciągu |
| thm:bochner-fubini15b | naprawione | naprawione | nieczysty: zbiór wyjątkowy pierwotnej zbieżności może należeć tylko do uzupełnienia produktu; wybrać produktowo mierzalny zerowy nadzbiór. Dalsza konstrukcja reprezentanta, klasa monotoniczna, Tonelli i MCT, całki przekrojów zachowane |
| prop:riemann-bochner15b | PASS | PASS | czysty; sumy Riemanna i aproksymacje, punkt końcowy, przypadek X=0 |
| rtpc:ex:riemann-not-bochner-nonseparable | PASS | PASS | czysty 1/1; struktura Hilberta, oszacowanie znaczników, nośniki, Riesz; rachunek z partii 3 zachowany |
| rtpc:def:bochner-arbitrary-measure | naprawione | naprawione | nieczysty: zbiory progowe normy dla mierzalnego reprezentanta, a nie dowolnej funkcji przy niezupełnej mierze |
| rtpc:thm:bochner-arbitrary-measure | naprawione | naprawione | nieczysty: całkowalność normy granicy dopiero po wykazaniu mierzalności; jawna mierzalność różnic reprezentantów przez przybliżenia, oszacowanie ogona i kolejność argumentów |
| rtpc:cor:bochner-arbitrary-variation | PASS | naprawione | nieczysty: jawny wybór mierzalnego reprezentanta przed punktowym DCT; rachunek wariacji bez zmian |

Korekta 7 reguł zamian, commit a8230182ba4cda50c4715d7cfaa7abf2ec9878dd, blob abae741bd98819c52b65116c024aacadcc3ec179. Ponowny odczyt potwierdza zmianę wyłącznie czterech wyżej wskazanych jednostek, 19 pozostałych jednostek identycznych, wszystkie odsyłacze bez zmian, bilans środowisk i 25 etykiet PASS. Nie zalicza się czystej stabilizacji dla czterech zmienionych jednostek. 17/21 teorii czysty odczyt 1, 2/2 przykładów czysty odczyt 1; dowody czyste 9/12 (Fubini, dowód dowolnej miary, dowód wariacji do ponownego odczytu). Audyt naprawczy i DK-01 23/23, bez formalizacji E3/DG-01. 

Zgodne zależności (SHA): ME-01 9bf638e425995a6a6863dfc5656dd1c419e670ae; ME-02 7eb4751ce38e55a5cbc8f2c796fe4ca0b1b20e7c; ME-04 5909ede35bd1d0a5aede12c5c994003fd69d88a2; ME-06 7cc4bf6e9b3bdbd04c8ec25a93e9d764ac52a696; ME-07 f839edb8fcc6d3e4d21e2cd300b8e635a50d99c6; ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b; ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f; ME-14 c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5; FA-06 4979dd42f42c84bc97491a79baff40933fc080a5; FA-12 1054d3936c5cb3977bf7075087c242ea97add9e7; FA-13 a929412e3ed8784163d6fd3101c468d518a836a3; RTPC-21 912d8a0c984a5cd26ad2ff247aed9d5e6096880c; RTPC-27 26038f358a3986106ad07d8e01cd93aa7a4ea137. 

Następnie czysty odczyt czterech zmienionych jednostek na aktualnym blobie, bez ponawiania 19 już rozliczonych jednostek w tej rundzie; następnie druga stabilizacja wymaganej teorii i sceptyczny odbiór. CI/PDF, wspólne rejestry i formalny odbiór pozostają otwarte. RTPC-21 bez zmian.
