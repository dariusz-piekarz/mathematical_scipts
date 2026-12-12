# AZ1-03 — migracja odsyłaczy i naprawa kompletności, partia 1

Źródło archiwalne 521e6759d66da03ec403c7adf3875abc88ba1a58, commit 0afa4dc6b26b569f2f9a2be8d8b0971279d1eb21; nowy blob a031948431636bf2c2a176f74757a77a2b85853b; ITER6 7b5f3fb68e49e41031f06c6ff2b1b0c9dab0875b. AGENTS b9180ceb9c8dbc8140749b6c7837749ba1759d59, DK-01 329d00592860053eb14f36216587bfab39434ab5, pilotaż fc045636a96bab19d373bd9f4dcde527ef0b19ad. Zakres drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex. Archiwum na ITER6 identyczne z końcowym historycznie odebranym blobem. Zależności: AM1-19 86d78d009448c7fd734a7bd1c85c22112aa5c95a; AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70; AZ1-02 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c. Odczyt ręczny, bez wykonawczego CLI pilotażu.

Usunięto trzy powtórzenia argumentacji: promień wykładniczej (AM1-19), ogólny dowód reguły ilorazu i ogólny dowód reguły łańcuchowej (AZ1-02). Pozostawiono zastosowania tych wyników, nie usunięto żadnej tezy ani etykiety. Trzy dawne lokalne odsyłacze do AM2-11 kwalifikowane; zastąpiono stare numery AM I aktualnymi etykietami. Zmiana odsyłacza nie jest sama w sobie dowodem tożsamości zależności historycznej.

R3/S3 — wykryte niekompletności w pierwszej partii: kontekst exp/log i argumentu, jawne kwantyfikatory równości exp; typy funkcji trygonometrycznych i dziedziny ilorazów; globalny zakres D i Q, definicja gałęzi logarytmu i jej warunek punktowy, typ Arg i Log; kwantyfikatory gałęzi i pochodnych; dziedzina potęgi i zbioru wartości, niezerowe z; znaczenie gałęzi odwrotnej, typy argumentów i logarytmów w tabeli, naturalne dziedziny ilorazów, typy lokalnych i rozszerzonych gałęzi, pasów i arcosh. Doprecyzowano także dziedzinę arcoth. Nie stwierdzono w tej partii błędnej tezy; zmiany są naprawcze, nie stanowią jeszcze pełnego czystego odczytu. Wprowadzono 46 lokalnych zamian tekstu. Nie dodano odrębnych nowych twierdzeń ani przykładów.

## Porównanie formalnych środowisk

| Nr | Rodzaj | Etykieta (jeżeli występuje) | Bajtowo identyczne? |
|---:|---|---|---|
| 1 | twierdzenie | ma2:thm:complex-exp | nie |
| 2 | proof | — | nie |
| 3 | definicja | ma2:def:complex-trig | nie |
| 4 | twierdzenie | ma2:thm:complex-trig-identities | tak |
| 5 | proof | — | nie |
| 6 | twierdzenie | ma2:thm:complex-trig-zeros | tak |
| 7 | proof | — | nie |
| 8 | przyklad | — | tak |
| 9 | definicja | ma2:def:log-branch | nie |
| 10 | twierdzenie | ma2:thm:principal-log | nie |
| 11 | proof | — | nie |
| 12 | twierdzenie | ma2:thm:log-derivative | nie |
| 13 | proof | — | nie |
| 14 | twierdzenie | ma2:thm:log-branches | nie |
| 15 | proof | — | tak |
| 16 | przyklad | — | tak |
| 17 | wniosek | ma2:cor:log-strip | tak |
| 18 | proof | — | nie |
| 19 | figure | ma2:fig:log-strip | tak |
| 20 | definicja | ma2:def:complex-power | nie |
| 21 | twierdzenie | ma2:thm:complex-power | nie |
| 22 | proof | — | nie |
| 23 | przyklad | — | nie |
| 24 | uwaga | — | tak |
| 25 | wniosek | ma2:cor:power-values | nie |
| 26 | proof | — | tak |
| 27 | twierdzenie | ma2:thm:no-global-root | tak |
| 28 | proof | — | nie |
| 29 | twierdzenie | ma2:thm:complex-inverse-solutions | nie |
| 30 | proof | — | nie |
| 31 | twierdzenie | ma2:thm:complex-inverse-ratios | nie |
| 32 | proof | — | tak |
| 33 | twierdzenie | ma2:thm:local-inverse-branches | nie |
| 34 | proof | — | tak |
| 35 | uwaga | — | tak |
| 36 | twierdzenie | ma2:thm:standard-inverse-branches | nie |
| 37 | proof | — | tak |
| 38 | figure | ma2:fig:inverse-cuts | tak |
| 39 | twierdzenie | ma2:thm:principal-arcosh | nie |
| 40 | proof | — | nie |
| 41 | uwaga | — | nie |

15/41 środowisk identycznych bajtowo, 26 zmienionych; sama identyczność nie przesądza o zachowaniu dowodu przy zmienionym kontekście. Historyczne 2/2 i CI/PDF pozostają dowodami na dawnych wejściach. Nie awansowano nowych statusów ani nie powtarzano rachunków. Następny etap: pełny jednostkowy odczyt R3/S3 (z uwagami, kontekstem i rysunkami), kontrola prawdziwości założeń po migracji, rozliczenie zachowanych jednostek i ewentualne dalsze naprawy. Oddzielić odsyłacze techniczne od zmienionych dowodów. Przed aktywacją rozliczyć historyczne aliasy i cele odsyłaczy z zewnątrz.

Statyka: 21/21 etykiet zachowanych, 18/18 lokalnych i 29/29 kwalifikowanych wystąpień z rozpoznanymi celami na przypiętych źródłach (17 różnych celów kwalifikowanych), środowiska zbilansowane. Brak dawnych numerów AM I 18 w odsyłaczach. Nie wykonano pełnego resolvera, CI/PDF, pełnej kontroli archiwów ani formalnego DK-01/E3/DG-01. Aktywny katalog, AZ1-01/02, rejestry i ITER6 bez zmian.
