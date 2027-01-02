# AP-16 — odbiór kontekstu i rzeczywista regresja nieaktywnego preview 08

AP-owner, wyłącznie przygotowanie, bez przejęcia aktywnego ALG-owner. Odczyt AGENTS.md i standardów, planów AP/ALG, inwentaryzacji i rejestrów. Użytkownik polecił kontynuację prac AP, zapowiadając osobne zlecenie napraw RTPC/routingu. Nie uznano tego za nowe, nieograniczone przekazanie ALG.

## Odbiór lokalny kontekstu
Preview ALG-17 9faccdd0ea66fe7e6cbc1324567d94e6c1ba3bc2 → 5fcd2d5a9e12bd4c097b42ed1f5f1e3559408ec6, commit 525acf6ef40d064c28e4205766e4198419722f32. Uzupełniono typ R i modułu U, dziedzinę i przeciwdziedzinę H_M, charakterystykę P_M i układu parametrów (także d=0), sprecyzowano opis przykładu. Odczyt zmienionej nawigacji i zastosowań: R3/S3 zgodne w tym zakresie; nie otwierano całego ALG-17. Po normalizacji dziewięciu przekierowanych ref wszystkie 45 pozostających proof są identyczne z donorem c4b9716fd0896836f5bb5c9699d6e0cd0444fd1d, 85/85 pozostałych etykiet. Sekcja ga:sec:local-hilbert-samuel zachowana dla AA-16. AP-09 preview 1e772149278f860ec871f929ed1ea161499ab87a: odsyłacz do kanonicznego twierdzenia, brak zależności dowodowej wstecznej; wszystkie 15 dowodów i 29 etykiet zachowane. AP-16 eab702623bbbccf8cfc44bb1176edddf3ad44682 bez zmian.

## Regresja
Przygotowano test_ap_migration.py.txt (blob e2db06252bb740e01d445e082aa7f96820f3216f, commit d020a84315cf4c8aaee2566ecc74a38b6b424748): oczekiwanie 16 rozdziałów, aktualny właściciel wysokości, 85 etykiet ALG-17, 9 unikatowych aliasów i celów, dokładny hash archiwum, zachowanie sekcji i odsyłacza AA-16, brak starych ref. Wcześniejsze testy zachowane z uzgodnieniem trzech historycznych asercji.

Izolowana gałąź ap-16-importer-scan-2026-12-14, wrapper 035b8bd6e9c2a21b75d1bc69d1668753d529b7c7; Actions 49286813070, job 151643543173 SUCCESS. Checkout dokładnie d020a84315cf4c8aaee2566ecc74a38b6b424748, tymczasowe podstawienie podglądów, aktywnego pliku AP-16, kopii archiwalnej, rekordu katalogu oraz aliasów wyłącznie w worktree runnera, bez zapisu do gałęzi. Uruchomiono python -m unittest discover -s application/tests -p test_ap_migration.py -v. Log: Ran 14 tests in 0.334s, OK. To wykonawcza regresja preview, NIE kompilacja AP/ALG, pełna regresja Atlasu, produkcyjny resolver, manifest ani formalny odbiór aktywacji. Wrappera nie scalać.

## Baza i przekazanie
Przy odczycie PR #54 draft open mergeable=false, head 3cc7f2d5df04e26ea39c7f5e7f32678168aa9c7b; issue #58 (nie PR) open; ITER6 d3e64f2a6bb536211ec0e6d254c50292984d9789, plan ALG na ITER6 81f4042cb8e264b80b7f283b1304d7f48a9bc7f7 nie zawiera nowego przydziału AP-16. Wymaga ograniczonego przekazania dokładnie dziewięciu jednostek z pakietu 07, przekierowań i nawigacji, zachowania pozostałych przydziałów. Bez zmian aktywnych źródeł i PR #54, bez formalnych awansów.

Następnie uzgodnić przekazanie, przygotować atomowy kandydat na zgodnej bazie po centralnym odbiorze AP-13–15; wykorzystać wynik 14/14, rozliczyć manifesty, rzeczywiste wejścia, CI/PDF i resolver. Bez ponawiania matematyki.
