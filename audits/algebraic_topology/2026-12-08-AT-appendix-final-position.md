# AT — położenie dodatku A

Baza: 8dcf503c7e64853c56552f5ec71809f820698bae.

AT-31 zachowuje identyfikator, ścieżkę, etykiety i treść. Kolejność prezentacji: AT-00–30, AT-32 i kolejne, AT-31. Numeracja LaTeX rozdziałów głównych jest ciągła; dodatek A jest ostatni. Polecenia `\\appendix` i `\\chaptermark` przeniesiono z końca AT-30 do pliku głównego; treść matematyczna AT-30 niezmieniona, jednak zmiana blobu wymaga technicznego uzgodnienia dowodów odbioru. Rejestry historyczne nie są przestawiane ani nadpisywane; kontrola ich pokrycia jest oparta na ścieżkach. Audyt globalny nadal używa identyfikatora źródła, nie pozycji prezentacji. Testy CI, PDF, aplikacja i scalenie pozostają otwarte. Przy kolejnych rozszerzeniach nowe rozdziały wstawiać przed AT-31.

## Adaptacja aplikacji

Uzgodniono równoległy commit 1871e0a794a108d0e58bd43587cfac95c1312bab (wyłącznie nowy raport wdrożenia). API zachowuje TOP-31 jako identyfikator, udostępnia kolejność z katalogu i oznaczenie Dodatek A; frontend sortuje lokalnie w grupach TOP oraz AM2. Dodano regresję API oraz dedykowany ograniczony workflow techniczny na gałęzi staging. Nie nadano PASS przed wykonaniem CI.

## Odbiór techniczny i uzgodnienie dowodów

CI 48104942583 (commit 29d64f23519b5c9c6a9e14ab801d0e3831de615b): structure, app, pdf — 3/3 success. Artefakt struktury 16187578467, PDF 16187294709, 530 stron. Wizualnie sprawdzono fizyczne strony PDF 7, 475, 486, 487, 505, 525, 526, 527, 530: spis treści, przejścia 30→31→32→A oraz wybrane strony dodatku. Numeracja i nagłówki zgodne; kontrola celowana, nie pełny ponowny odbiór całego tomu. Porównanie całych źródeł AT-30 87a149cdf47a1419372371f3a40776e5b8670c42 → fa5687580c57b9aeb441a4726af1d9f115dc777a: jedynie usunięto dwie komendy przeniesione do pliku głównego, reszta identyczna. Zachowano E3, DG-01 i historyczne dowody techniczne, bez ponawiania audytów. Uzgodniono kolejność we wszystkich czterech rejestrach z katalogiem, w inwentaryzacji zaktualizowano display_order i source_blob. Baza integracji ITER6 978721f9134f4cf88c96f08421c3e8f894a9e179; równoległe zmiany LIE/DA zachowano z tej bazy. Pełny odbiór aplikacji i test przeglądarkowy pozostają odrębne. Kolejne rozdziały AT wstawiać przed dodatkiem, bez zmiany jego stabilnego identyfikatora.
