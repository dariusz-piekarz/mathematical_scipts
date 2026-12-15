# AP-22 — skan ALG i podgląd techniczny 07

Data 2026-12-15. Gałąź ap-22-inactive-draft-2026-12-15. Materiał matematyczny AP-22 bez zmian. Kontynuacja raportu e0079f190d9e9c6da1b0fed8cd65c3430347138a.

## Importerzy
Odczytano wszystkie 25 unikatowych aktywnych rozdziałów ALG-00–24 według katalogu books.json i wyszukano dwa przenoszone klucze w ich tekstach. Trafienia:
- ALG-04: etykieta st:kahler i dwa lokalne ref, przekierowane w istniejącym preview.
- ALG-12: etykieta ga:st:jacobian-lifting.
- ALG-14, blob 5aa20bdc9769ea8718a03cf9e0032174356484ee, wiersz 3854: ALG-04::st:kahler.
- ALG-18, blob c281e57edec82b0eb8324b537df10f13f4f2700c, wiersz 968: ALG-12::ga:st:jacobian-lifting.
- ALG-22, blob eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31, wiersz 322: ALG-04::st:kahler.
- Pozostałe 20 rozdziałów ALG bez trafień obu kluczy.

Trzej importerzy zewnętrzni względem donorów w obrębie ALG mogą zachować literalne kwalifikatory, jeśli produkcyjny resolver potwierdzi dwa bezpośrednie aliasy. Testy projektowane właśnie dla zachowania tych literalnych odwołań. Nie edytowano importerów. Katalog zawiera 795 unikatowych ścieżek rozdziałów; skan 25/25 ALG nie jest skanem pozostałych 770 ścieżek ani metadanych. Globalny skan pozostaje otwarty. Dostępny interfejs odczytu repozytorium ogranicza liczbę wywołań w jednej partii; wyszukiwanie kodu nie zwróciło uprzednio nawet znanych trafień, więc nie jest dowodem kompletności.

## Podgląd techniczny
W katalogu audits/commutative_algebra/ap22-migration-preview/ dodano osiem plików:
- test_ap_migration.py.txt: AP 22/22, ALG-04 83 etykiety, ALG-12 33, AP-22 26, dwa aliasy i unikatowi właściciele, archiwa donorów, niezmienione etykiety geometryczne oraz zgodność rozdziału ze szkicem. Commit a44c0007cdec88eab1f81505b8e6235f60310ded.
- test_algebraic_geometry_graph.py.txt: 15 dodatkowych trójek oczekiwanych (nowy importer ALG-14, osiem krawędzi donorów i sześć zależności AP-22), licznik 3 dla ALG-04→AP-22::st:kahler, usunięcie starej krawędzi ALG-04→KAT-09 dotyczącej różniczek. Commit e761a9c18c6413eeff8229683a2755f3042fabdc.
- canonical_migration_fixture.py.txt: dwa bezpośrednie docelowe właścicielstwa st:kahler i ga:st:jacobian-lifting; zachowanie literalnych kwalifikatorów importerów. Commit c83b54a7e97c50c0487fa761a922cc830d6ce5ff.
- commutative_algebra.tex.txt: master AP-22 i skrócony nagłówek. Commit 88367d49dbb1c7e98afa711d9e3fe6d9c9739dc5.
- books.json.txt: 22 rozdziały AP, wszystkie inne książki identyczne po porównaniu obiektów JSON. Commit 4537a245a33e6e60ee0ff3bc73ed60d85d94e78c.
- commutative_algebra_manifest.json.txt: 22. wpis AP, 38487 bajtów UTF-8, SHA-256 048bc908c8219b2c9bee5eee3b839bfa10cfa42c5083fd63393a54bd633229ff.
- algebraic_geometry_manifest.json.txt: zmiana tylko wpisu ALG-04, 231542 bajty, SHA-256 0e73574b2c853a866c9a69d50443fa33d83d775162826e83906b1ea721bf755a.
- algebraic_geometry_volume_ii_manifest.json.txt: zmiana tylko wpisu ALG-12, 72619 bajtów, SHA-256 24f5edcae947dee046fd37f40f61e761848dcff0bd3f26bd99b06c46a444b662.

SHA-256 obliczono na odczytanym tekście UTF-8; implementacja przeszła test znanego skrótu abc. Oba dotychczasowe wpisy manifestów donorów zgadzają się z rzeczywistymi odczytanymi źródłami co do skrótu i liczby bajtów. Nowe wpisy odpowiadają preview. Nie wykonano kompletnej walidacji wszystkich wpisów manifestów ani testów Python; pliki są podglądami, nie wdrożeniem.

## Świadectwa i bramki
Zachować rozliczenie pięciu identycznych historycznych bloków z raportu 06 i 2+1 na niezmienionym AP-22. Brak podstaw do ponawiania historycznych dowodów. Formalny E3/DG-01 na całym AP-22 oraz odbiór kontekstu zmienionych donorów nie zostały nadane. Nie nadawać PASS rejestrom na podstawie samych podglądów.

Do atomowej aktywacji: zweryfikować pełny skan importerów, aktualną bazę stosu AP-21, rozliczenie zakresowe E3/DG-01, zachować dokładne archiwa donorów, wprowadzić aktywny AP-22 i oba podglądy donorów, dwa aliasy, master, katalog, trzy manifesty, trzy pliki testowe i cztery rejestry jako jeden spójny zestaw. Wykonać techniczny odbiór centralny AP oraz dotkniętych tomów ALG-I/II, uwzględniając importera ALG-22 w tomie III i istniejące przebiegi. Nie uruchamiać dodatkowych kompilacji niezmienionych wejść. Dokładny graf i produkcyjny resolver nadal otwarte.

ITER6, aktywne źródła, aliasy, manifesty, rejestry i testy pozostawiono bez zmian. Nie wykonano CI/PDF, nie otwarto PR ani nie aktywowano AP-22.
