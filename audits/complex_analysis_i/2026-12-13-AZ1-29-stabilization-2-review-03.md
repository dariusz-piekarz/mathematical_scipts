# AZ1-29 — druga stabilizacja, partia 3: sekcja 3, część 2

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Przypięty commit 6542a0528dc752939c09ffcce91e9fd25faa47c2, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob 81efe0826139ec9f8112a9b6bcc4b476bf02b4e8. Odrębny drugi odczyt wierszy 1284–1569: 6 jednostek, 4 dowody i tekst ciągły. Zakres bajtowo identyczny z pierwszym odczytem na 8ad5422567767af4f18c87409fa114ef0704fee6. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan i zgodne bloby wcześniej odczytanych standardów i rejestrów.

| Jednostka | R3 | S3 | Wynik drugiego odczytu |
|---|---|---|---|
| az1:def:prime-end-impression | PASS | PASS | Ustalony punkt bazowy, reprezentant, przecięcie domknięć w płaszczyźnie, uzasadnienie niezależności w kolejnym lemacie. |
| az1:lem:prime-end-impression | PASS | PASS | Obie inkluzje wynikają ze współkońcowości odciętych obszarów. Niepustość i zwartość przecięcia przez zstępowanie, spójność przez rozłączne otoczenia zwartych części oraz własność skończonych przecięć. Wykluczenie punktów wnętrza przez opuszczanie zwartych podzbiorów. |
| az1:def:prime-end-topology | PASS | PASS | Suma rozłączna, przekroje omijające a, warunek istnienia reprezentanta i indeksu, jawna rodzina bazowa. |
| az1:lem:prime-end-neighborhoods | PASS | PASS | Współkońcowość zapewnia niezależność reprezentanta; monotoniczność rozszerzeń V^P, pokrycie i aksjomat przecięcia zarówno w punktach wewnętrznych, jak i w końcach pierwszych (maksimum dwóch indeksów). Topologia indukowana i zstępująca baza otoczeń, obie implikacje kryterium ciągowego. |
| az1:thm:prime-end-impression-sequences | PASS | PASS | Dobór punktu z każdego V_n w odległości <1/n od p daje jednocześnie obie granice; odwrotnie ostateczna przynależność do każdego V_m daje p w każdym domknięciu. |
| az1:lem:prime-end-basepoint | PASS | PASS | Zwarty spójny zbiór L z wcześniejszego dowodu zawiera a,b i dla późnych indeksów omija przekroje; oba punkty pozostają w tej samej składowej. Zgodność odciętych obszarów, zachowanie warunków łańcucha, niezależność od ogona oraz reprezentanta przez zwiększanie indeksów, odwrotność po zamianie punktów bazowych. Dokładna równość obrazów bazowych otoczeń dla dowolnego Q dzięki jego własnemu dopuszczalnemu ogonowi; ciągłość w obu kierunkach; przecięcie zstępujących domknięć nie zależy od skończonego początku. |

Bez nowych defektów i bez zmian źródła.

## Zależności i kontrola statyczna
Brak wystąpień atlasref w tej partii. Osiem lokalnych ref do czterech celów: prime-chain-escapes, prime-end-topology, prime-end-neighborhoods, prime-chain-equivalence. Wszystkie cele istnieją; wcześniejsze zależności odebrane w drugiej stabilizacji na tym samym blobie. Cały rozdział: 50 unikatowych etykiet, stos środowisk bez błędów, wszystkie lokalne ref/eqref mają cele. Odczyt ręczny API, bez checkoutu i produkcyjnego resolvera. CI/PDF nie uruchamiano. Kwerenda właściciela twierdzenia Jordana–Schoenfliesa i archiwów nadal otwarta.

## Punkt wznowienia
Pierwsza stabilizacja 44/44 jednostek, 35/35 dowodów. Druga stabilizacja 25/44 jednostek, 19/35 dowodów, 2/5 pełnych sekcji i dwie partie sekcji 3. Następnie druga stabilizacja sekcji 3, część 3 (od az1:lem:prime-chain-existence do końca sekcji 3, 5 jednostek, 5 dowodów). Sceptyczny odbiór, kwerenda archiwalna, formalne DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
