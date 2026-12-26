# AP-10 — globalni importerzy, manifesty i rejestry (partie 10–12)

Nieaktywny kandydat na gałęzi ap-10-inactive-preflight-2026-12-13. Odbiór matematyczny bez zmian: 003b3c5, blob 4134c78; aktywacyjna kopia 17fcd41 różni się wyłącznie komentarzem. Żadnego ponawiania matematyki.

## Globalny skan — PASS dla przypiętej rewizji

Osobna gałąź diagnostyczna ap-10-importer-scan-2026-12-13, commit workflow 4d95767605850c6764b02544899c020a61511e1a; checkout dokładnie 01a4a8c39d5b0f225b0589403dbe5b88b1a52801. Workflow wyłącznie odczytowy, ograniczony do tej gałęzi, nie przeznaczony do scalenia. Run 49120701367, job 151101124507 zakończony success, artefakt 16678439149, SHA256 ZIP 837e78054bda83fd6a2ff87ed0b0a14816eff61f53c09162ddb172531af6248e. Log potwierdza zakres i wykonanie skanu wszystkich 15 historycznych kluczy:

| Kategoria | Odczytane pliki |
|---|---:|
| chapters/pl | 758 |
| shared/pl | 26 |
| books/pl | 63 |
| latex/pl | 1 |
| sources/pl | 103 |
| konfiguracja, backend/frontend, testy i katalog (wybrane rozszerzenia tekstowe zgodnie z workflow) | 760 |
| razem | 1711 |

Brak błędów odczytu. W chapters/pl jedynie trzej właściciele: AA-13 (3 etykiety), ALG-04 (1), ALG-17 (11 etykiet, 3 wewnętrzne ref, 12 pozostających ref). Nie ma żadnego dodatkowego importera dosłownego klucza spośród wszystkich 758 rozdziałów, 26 shared, 63 masters/suplementów i 1 latex. W sources/pl: pięć plików historycznych w commutative_algebra_migration_archive (AA-13 dwa po 3 wystąpienia; ALG-04 trzy po 1) — zachować bez zmian; aktualny monolit ALG-I 1 etykieta — synchronizacja przygotowana. Jedno wystąpienie poza TeX w tools/tests/test_abstract_algebra_ch13.py — adaptacja przygotowana w partii 08. Potwierdzone także 26/26 blobów shared na gałęzi przez bezpośredni odczyt API. Nie wykryto nowego importera względem mapy partii 06. To skan dosłowny, nie formalny produkcyjny resolver/provenance; musi być rozliczony względem dokładnej bazy i kandydata po AP-09, przy zmianach wejść sprawdzić tylko delta.

## Manifesty, monolit, aliasy

Commit 0e798363d8366a5ec5de50d0ab42961e3999e12c: cztery nieaktywne manifesty, nowa wersja monolitu i konfiguracja aliasów. Hash SHA256 obliczony dla dokładnych bajtów UTF-8, algorytm sprawdzony wektorem abc, 3/3 stare wpisy manifestu zgodne SHA256 i rozmiarem ze źródłami; pozostające wpisy bez zmian. Weryfikacja ponowna 6/6 preview, 6/6 aktywnych wejść nietkniętych. Manifesty: AA 24d18b9, ALG I 8bb7045, ALG II ad6525c, AP 2a51ab8. Monolit 6ca2340 (jedna dokładna zamiana ALG-04), aliasy a1bb28e (3933→3948, wszystkie dotychczasowe rekordy bez zmian). Projekt z pełnymi SHA256, rozmiarami i ścieżkami: 2026-12-13-AP-10-manifest-monolith-proposal-10.json. Nie uruchomiono kompilacji.

## Rejestry

Commit 01a4a8c39d5b0f225b0589403dbe5b88b1a52801. Projekt 2026-12-13-AP-10-registry-proposal-11.json zawiera 4/4 rejestry, każdy trzy kontrolowane zamiany istniejących wierszy i jeden dopisek AP-10: 16 operacji ograniczonych do AA-13, ALG-04, ALG-17 i AP-10. Pełne oczekiwane rekordy i bloby wejściowe jako warunki zapisu; zachowane historyczne dowody, brak aktualnego PASS dla CI/PDF/resolvera, DG-01 w toku formalnego odbioru, E2 dla dwóch przykładów (nie E3). Nie kopiować całych globalnych rejestrów na ruchomą bazę; jeśli po odbiorze AP-09 zmieniono ich rekordy, uzgodnić z nową historią. Inwentaryzacja AP 9→10, catalog_blob rejestru przykładów zgodny z rzeczywistym kandydatem. Produkcyjne rejestry niezmienione.

## Blokada i następny krok

PR #34: merged=false, mergeable=false, head 25bb9d14fcd57847962ab353b0ddb6250dc0123a; ITER6 przy odczycie 5286620e223886eeac556eee2662b81cff97d607; rejestr niezależnych zatwierdzeń 5589a9d4fecc9aa8708d1ccefaf645d52832dfc4 zawiera 0/7 AP-09. Nie nadawano samodzielnie approval; nie ingerowano w kandydata centralnego. AP-10 gotowy do uzgodnienia z bazą, lecz nie aktywowany. Po rozliczeniu AP-09: porównać zmienione wejścia i delta importerów, uzgodnić rejestry i plany AA/ALG, atomowo aktywować AP-10 na osobnej gałęzi, uruchomić obowiązkowe bramki CI/PDF i resolver/provenance na właściwej rewizji. Żadnych kolejnych audytów matematycznych.
