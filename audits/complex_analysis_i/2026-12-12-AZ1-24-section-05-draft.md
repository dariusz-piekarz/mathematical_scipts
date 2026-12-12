# AZ1-24 — szkic sekcji 5: średnica transfinitywna

12.12.2026. Wejście ea04eb7f07e64fa900c6f1460e99238b38602cf7, źródło f7dc3556d4602bc556e653d9bd75de629fa72213. Commit źródła 844c84540302ba0b9f2d5d90d3f77d14fb441490, nowy blob f1cc58e34ecb254b952917ec7c8a0c822e5cf948. Git wykazuje 301 dodanych wierszy i 0 usuniętych, sekcje 1–4 zachowane. Przydział właściciela AZ I bez zmian; szkic nieaktywny na az1-integration-2026-12-08. Odczyt AGENTS obu gałęzi, planu lokalnego, raportu sekcji 4 i właściwych standardów; przegląd pełnej historii archiwalnej pozostaje otwarty.

## Zakres utworzonego materiału
- az1:def:fekete-configuration: maksimum iloczynu odległości na niepustym zwartym K^n, wykładnik 2/(n(n−1)), istnienie i warunek dodatniości; przypadki skończonych K i powtórzonych współrzędnych.
- az1:thm:fekete-diameter-monotone: pomijanie kolejno jednej współrzędnej, każdy czynnik pojawia się n−1 razy, nierówność bez dzielenia przez iloczyny; obejmuje zerową średnicę.
- az1:def:transfinite-diameter: istnienie granicy z monotoniczności, konwencja dla zbioru pustego.
- az1:thm:transfinite-diameter-capacity: pierwsza nierówność z całkowania średniej energii par względem produktu miary równowagi, druga z wąskiej granicy miar empirycznych i obcięcia L_m. Osobne przypadki cap=0, d∞=0 i K pustego. Przekątna w energii obciętej daje dokładnie m/n; nie stosowano półciągłości nieobciętej energii do atomowych miar. Podciąg wybrany niezależnie od m, kolejność granic n_j→∞, następnie m→∞. Znaki zgodne z definicją energii w sekcji 1.

Dwie definicje, dwa twierdzenia, dwa dowody. Brak nowych przykładów. Odczyt tworzeniowy, nie odrębny audyt naprawczy ani czysta stabilizacja R3/S3.

## Zależności i technika
Nowe wystąpienia atlasref: 4/4 cele istnieją w źródłach, odczytano ich hipotezy:
- ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f: thm:product-measure-12, thm:tonelli-12 (miary skończone, nieujemna funkcja po przesunięciu).
- ME-22 cc46a9d4b50bf67e0ebc5fe7581157a88255287f: lem:compact-prob-22 (K zwarte metryczne).
- ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b: thm:mct (L_m+c_K nieujemne i niemalejące).
Statyka całego szkicu: 36 różnych etykiet, 46/46 lokalnych ref, 43 wystąpienia atlasref (23 różne cele, nie przeprowadzano ponownego pełnego resolvera); bilans nawiasów i stos środowisk poprawne. Nie uruchomiono kompilacji, CI, PDF ani produkcyjnego resolvera. Brak checkoutu wykonawczego: kontrole tekstowe przez API; formalne E3/DG-01 i DK-01 niezaliczone. Bez zmian ITER6 i centralnych rejestrów.

Następnie: audyt naprawczy R3/S3/DG-01 sekcji 5 (2 dowody, 4 jednostki i tekst ciągły), potem kolejna planowana część dotycząca kryterium Wienera przy właściwych hipotezach.
