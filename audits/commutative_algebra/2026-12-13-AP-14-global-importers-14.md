# AP-14 — odbiór globalnego skanu i projekt testów, partia 14

AP-owner; AGENTS.md odczytany. Izolowany skan feee0f3efff00fcc632f1c55c5b97bff0134d730: run 49170628029 i job 151260355388 SUCCESS. Artefakt 16699549074, ZIP SHA256 b6ae1d0e1d130215c032fedfec7dcdb2f1afdedd80c4ea10652bbceca595ae1d zweryfikowany z metadanymi. Odczytano oba wykazy śledzonych plików, wszystkie 16 etykiet i oba pełne wyniki grep; przypięte rewizje potwierdzone.

| Zakres | Baza cd66d35 | Kandydat 04c7029 |
|---|---:|---:|
| Pliki śledzone w drzewie (przed wykluczeniami) | 8774 | 8786 |
| Trafienia w skanowanym zakresie | 38 | 38 |
| ALG-17 | 22 | 22 |
| ALG-18 | 7 | 7 |
| application/tests/test_algebraic_geometry_graph.py | 2 | 2 |
| sources/pl/commutative_algebra_migration_archive/ALG-18-before-AP-06-974c9e0.tex | 7 | 7 |

Wykluczenia: archive/**, audits/**, drafts/**, ap14-migration-preview/**. Brak innych trafień w aktywnych źródłach w obu przypiętych drzewach. Siedem trafień w archiwalnym źródle ALG-18 pozostawić, ścieżka nie występuje w katalogu books.json. Dwa trafienia w teście grafu to ALG-18 → ALG-17 local-rees i local-associated-graded, które po migracji wskazują AP-14. Nie jest to produkcyjny resolver po aktywacji; odświeżyć wyłącznie delta źródeł na przyszłej uzgodnionej bazie.

## Nieaktywne projekty testów
- ap14-migration-preview/test_algebraic_geometry_graph.py.txt, commit 7c4d2e98d1711e30ddf7349f8abb5a6e0dba0ead, źródło 244bf1cd4cba669da54aa167c453a2a86a494095: zastąpiono dwie stare krawędzie, wpisano 18 różnych trójek źródło/cel/etykieta dla 28 rzeczywistych wystąpień w preview ALG-17/18, z dokładną krotnością z TeX.
- ap14-migration-preview/canonical_migration_fixture.py.txt, commit 87bbf31dd2b2a3fa696300031745c13c24744f87, źródło 259200722adb00890ebe90e5710898085dd700b4: 16 nowych mapowań celu i dwa przekwalifikowane literały.
- ap14-migration-preview/test_ap_migration.py.txt, commit 40f3db8afddf1a2eafb8dd4fc2dbace6088f07f3, źródło 50ea932c0f7bf3be0a12221ce885394f0b0dfddb: 16 aliasów, fizyczni właściciele i liczby etykiet ALG-17=94, ALG-18=59, AP-14=18.

Projekty nie są aktywnymi testami i nie były jeszcze uruchomione. Matematyka i oba preview TeX bez zmian. Brak zmian w produkcji, archiwach i konfiguracji. PR #46 nadal merged=false, mergeable=true; nie potwierdzono zaliczenia wymaganych bramek. Pakiet ograniczonego przekazania obejmuje 16 jednostek, 2 źródła ALG, trzy testy/fixture, archiwa, 16 aliasów, master/katalog, dwa manifesty i cztery rejestry. Pozostałe skrypty i przydziały zachować. Następnie uzgodnienie bazy z AP-13, wykonanie atomowego kandydata i odbiór wyłącznie techniczny. Bez ponawiania matematyki.
