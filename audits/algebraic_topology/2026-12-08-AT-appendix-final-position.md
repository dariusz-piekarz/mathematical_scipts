# AT — położenie dodatku A

Baza: 8dcf503c7e64853c56552f5ec71809f820698bae.

AT-31 zachowuje identyfikator, ścieżkę, etykiety i treść. Kolejność prezentacji: AT-00–30, AT-32 i kolejne, AT-31. Numeracja LaTeX rozdziałów głównych jest ciągła; dodatek A jest ostatni. Polecenia `\\appendix` i `\\chaptermark` przeniesiono z końca AT-30 do pliku głównego; treść matematyczna AT-30 niezmieniona, jednak zmiana blobu wymaga technicznego uzgodnienia dowodów odbioru. Rejestry historyczne nie są przestawiane ani nadpisywane; kontrola ich pokrycia jest oparta na ścieżkach. Audyt globalny nadal używa identyfikatora źródła, nie pozycji prezentacji. Testy CI, PDF, aplikacja i scalenie pozostają otwarte. Przy kolejnych rozszerzeniach nowe rozdziały wstawiać przed AT-31.

## Adaptacja aplikacji

Uzgodniono równoległy commit 1871e0a794a108d0e58bd43587cfac95c1312bab (wyłącznie nowy raport wdrożenia). API zachowuje TOP-31 jako identyfikator, udostępnia kolejność z katalogu i oznaczenie Dodatek A; frontend sortuje lokalnie w grupach TOP oraz AM2. Dodano regresję API oraz dedykowany ograniczony workflow techniczny na gałęzi staging. Nie nadano PASS przed wykonaniem CI.
