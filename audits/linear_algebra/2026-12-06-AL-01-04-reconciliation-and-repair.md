# AL-01–04 — rozpoczęcie E3 i DG-01, 2026-12-06

## Zakres i dowody historyczne
W katalogu aktywne jest 25 rozdziałów, wszystkie początkowo E0 / DG-01 pending. Plan lokalny zawiera numerację historyczną, nie zastępuje katalogu. Porównano całe źródła pierwszych czterech rozdziałów z blobami wskazanymi w raportach stabilizacyjnych z 22.11:

| Rozdział | Blob historyczny | Blob przed niniejszą korektą | Różnica | Historyczny zakres |
|---|---|---|---|---|
| AL-01 | 374e74dfa46f72597abcb8f5721268fed2245c4a | c1b114895257cf415571a8fe9c0ef62043987686 | makro atlasref i dwa odsyłacze tematyczne | 24 dowody, 21 przykładów |
| AL-02 | 1e59c0d13379ee7851f3a6386172640b02f9fa75 | 192c83ba91a7163a1e2c697c7f3b5720e88c3e2b | makro atlasref i dwa odsyłacze tematyczne | 16 dowodów, 8 bloków przykładów |
| AL-03 | 7ee828f8438e6030cb7f47685433aa3639220ab7 | 375830b9006c0cafae991af092a28a7559ee1473 | makro atlasref, jeden odsyłacz tematyczny, włożenie → zanurzenie | 17 dowodów, 8 bloków przykładów |
| AL-04 | 6bc9a3c2de2d09c5f67e9ba032fac387b3bcb36e | identyczny | brak różnic | 15 dowodów, 10 przykładów |

Dowody historyczne: ch01_stabilization/iteration_03.md, ch02_stabilization_iteration_03.md, ch03_stabilization_iteration_02.md, ch04_stabilization_iteration_03.md. Liczniki dotyczą bloków źródłowych/historycznych raportów, nie nowego pełnego odczytu. Nowe cele tematyczne sprawdzono w AA-16 (c0ccd6903a604d28fa98c2e536dae5643c2561ef: aa:def:modules-direct-sum, aa:tw:modules-first-isomorphism, aa:tw:modules-free-universal) i LST-26 (a67f45006dcf0a40cdb5d8b7b6f7b7d2947fa4d2: thm:choice-hamel-basis). Cele istnieją i mają właściwą treść; nie są używane jako nowe przesłanki dowodów.

## AL-01 — korekta
- Uwaga po definicji przestrzeni wektorowej błędnie twierdziła, że przemienność dodawania nie wynika z pozostałych aksjomatów grupy i mnożenia przez skalary. Poprawiono, podając rachunek (1+1)(u+v) w dwóch postaciach oraz skracanie z lewej i prawej; działa także w charakterystyce dwa.
- Przeniesiono istniejącą definicję podprzestrzeni i kryterium wraz z dowodem przed pierwsze przykłady, gdzie wcześniej pojęcie było używane przed definicją.
- W istniejącym przykładzie ciągów zdefiniowano nośnik przed pierwszym użyciem w argumentacji.
- Zachowano wszystkie 69 etykiet, 24 środowiska proof i 21 bloków przykładów; sprawdzono zagnieżdżenie begin/end. Nie dodano nowych przykładów.
- Commit 3dd82004a3b9a7b9120b2c362ceafc873b29efd7; blob po korekcie eebf7d6e5fe3b788eb59b7948cc9fd69b4cf1979.

## Otwarte
To częściowa kontrola naprawcza AL-01 i uzgodnienie dowodów historycznych AL-02–04, nie pełne nowe E3 ani DG-01. AL-01 wymaga dokończenia odczytu, dwóch czystych odczytów i sceptycznego potwierdzenia zmienionego zakresu; AL-02–04 wymagają uzupełnienia braków pokrycia, kontroli zależności oraz aktualnych dowodów technicznych. CI, check code listings i aktualnego PDF w tej iteracji nie wykonano. Nie nadano formalnych statusów.