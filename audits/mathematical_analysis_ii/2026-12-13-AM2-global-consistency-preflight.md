# AM2 — globalna spójność S: etap 1 (13.12.2026)

Właściciel etapu: AM2-S-2026-12-13. Polecenie: rozliczyć S przed RTPC, bez powtarzania odebranej matematyki. Migawka źródłowa: `6b3fb408056e8bf164fba1b1618fe6f969e5b57b` (ITER6). Status S: in_progress, nie PASS.

## Dowody zachowane i kontrola bieżąca

- Historyczny odbiór: 2026-11-30-restrukturyzacja-calek-spojnosc.md, blob 66037346314d443467db014ab4916d2cf9a52f66; dotyczył 39 rozdziałów, nie jest samodzielnym dowodem S obecnych 40.
- Odczyt wszystkich 40 bieżących plików źródłowych na przypiętej migawce: 40/40 blobów zgodnych z inwentaryzacją oraz M/E/CI/PDF/R; kolejność 40 rozdziałów zgodna z books.json i plikiem książki.
- Bloby rejestrów na migawce: audit_registry.json 5bdf55dea8f6c6b0931089090f7878e7b694e944; global_detail_audit.json 5949c7311edc162dcbf452ea4152b786069d9c87; example_detail_audit.json 9b2bff28c9a7e714f2647e72d11735fe6da8e9d1; global_library_inventory.json d9b608392e1947a22ab96f250d5a5d1d516fda5f; books.json 3cb17c429c8be71e8243ceb51f8b7a9ec79a1362; books/pl/mathematical_analysis_ii.tex da351714d6497245d3fa47931dd1e325fc7fc525.
- Pomocniczy skan źródeł: 860 wystąpień etykiet, 1349 wystąpień odsyłaczy (heurystyczna ekstrakcja z pominięciem komentarzy/listingów). Dla AM2-11–40 nie wykryto powtórzeń etykiet wewnątrz pliku. To nie jest nowy pełny resolver ani dowód braku kolizji między plikami.
- Zachowane dowody techniczne: 2026-12-12-AM2-final-consolidation-technical.md, 2026-12-13-AM2-local-technical-acceptance.md, 2026-12-13-AM2-interactive-final-acceptance.md; M/E 40/40, R3/S3 1377/1377, CI 49035032389 PASS, PDF 488 stron, resolver 49034802525 oraz 49036429904 PASS, TikZ 82/82, interaktywne 44/44 w dwóch przebiegach. Pełny odbiór aplikacyjny poza AM2 nie jest PASS. Nie uruchamiano ponownie tych kontroli.
- Porównanie kandydata CI ef68d062dff2e0abb498386a7e70afb8fabadc03 z migawką: 148 commitów, 76 plików, bez zmian źródeł AM2; zmiany poza AM2 obejmują m.in. AA/ALG/AP, RTPC-01 oraz katalog i aliasy. Wpływ zmian aliasów i zależności pośrednich wymaga osobnego rozliczenia.

## Zależności i migracje

Z historycznych map dowodów E i wpisów uzgodnień wydobyto 81 odrębnych ścieżek. Porównanie z migawką inwentaryzacji: 27 z co najmniej jednym zgodnym historycznym blobem, 46 ze zmienionym blobem (34 wewnętrzne, 12 zewnętrznych), 8 ścieżek nieobecnych po renumeracji AM1. To diagnostyka inwentaryzacji, nie aktualna walidacja wszystkich blobów zależności; sprawdzane niżej cele odczytano bezpośrednio.

Mapowanie 8 ścieżek z catalog/am1_function_series_insertion.json: AM1-18 (elementarne) → 19, 20 (pochodna) → 21, 22 (pochodne wyższe) → 23, 25 (wypukłość) → 26, 29 (Riemann) → 30, 30 (metody całkowania) → 31, 33 (zastosowania) → 34, 35 (Lebesgue) → 36. Nie utożsamiać nowych numerów ze starymi tytułami.

Porównano 41 jednostek oznaczonych etykietami na dawnych i bieżących blobach AM1, w grupach AM1-06/07/09/14/15/16 i AM1-19/21/22/23/26. Sformułowania zachowują zasadnicze tezy; zmiany obejmują jawne typy, metryki, kwantyfikatory, dziedziny i notację. W szczególności sprawdzono kryteria granic i ciągłości, Heinego–Cantora, kryteria szeregów, funkcje elementarne, pochodne, Rolle'a/Lagrange'a oraz kryteria wypukłości. Do sprawdzenia konkretnych zastosowań pozostają jawne założenie wyboru przeliczalnego w ma1:lem:closed-sequential oraz kontekst I=[-1,1] w ma2:thm:bounded-differentiable-banach. Nie nadawać automatycznego PASS na podstawie podobieństwa treści.

Odczyt rzeczywistych celów RTPC-17/18/19, DG-01/10 oraz GMT-03/05: bloby zgodne z historycznymi dowodami, nie stwierdzono bezpośrednich odsyłaczy wstecz do AM2; RTPC-19 posiada własne przeniesione etykiety ma2 i odsyłacze lokalne. RTPC-03 (8e17a40b15e2d5a461a8f089388c51553dfbc8e2) wymaga uzgodnienia z historycznym blobem. Brak bezpośredniego odsyłacza nie dowodzi globalnej acykliczności.

AT-09 (192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a): istotne użycia AM2-30 (zamiana zmiennych i Fubini, w. 1776, 2037), AM2-38 (orientacja, w. 2418), AM2-39 (całki i strumień, w. 2429–2430, 2466, 2533), AM2-40 (Stokes dla naroży, w. 3495). Odesłania AM2-39 do DG-10 i AT-09 po samodzielnym dowodzie (w. 1530–1535, 1589–1590) oraz AM2-40 do ogólnych wersji Stokesa DG-10/TOP-09 po zakończonym dowodzie (w. 402–403) mają charakter tematyczny. Nie tworzą same w sobie cyklu dowodowego z powyższymi zastosowaniami. W AM2-39 odsyłacz do TOP-04 (w. 1456) wymaga odrębnego rozliczenia jako odsyłacz definicyjny/porównawczy.

## Warunki zamknięcia

1. Dokończyć porównania AM1-30/31/32/33/34/36, AL-08/10/11, RTPC-03 i zmienionych zależności AT; rozliczyć konteksty użycia dwóch wskazanych jednostek AM1.
2. Uzgodnić aktualne bloby 34 wewnętrznych zależności z istniejącymi odbiorami R3/S3 oraz mapy zewnętrzne z rzeczywistymi celami po migracjach; nie powtarzać poprawnych dowodów.
3. Dokończyć globalny skan etykiet, odsyłaczy i aliasów, kolejności definicji, grafu zależności dowodowych/definicyjnych i kontroli właścicieli powielanych wyników. Zachować rozróżnienie cykli tematycznych i logicznych.
4. Uruchomić celowane regresje spójności i walidację kanonicznego rejestru; wykorzystać wcześniejsze CI/PDF przy niezmienionych wejściach. Dopiero po rozliczeniu luk nadać S PASS. Bez przejścia do RTPC przed domknięciem AM2-S.

Nie wykazano na tym etapie nowej sprzeczności matematycznej, ale brak pełnego dowodu odbiorowego S. Nie zmieniano źródeł matematycznych ani statusów już odebranych kryteriów.
