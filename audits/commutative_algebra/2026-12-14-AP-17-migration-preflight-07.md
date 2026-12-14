# AP-17 — mapa migracji i pakiet przygotowawczy 07

Migawka 0adc1f4d25e9452c23d8d5e71347684c2fd9a7c0, gałąź ap-17-inactive-draft-2026-12-14. AP-17 blob c60d76b445b6ad3a4b8a89c4a4307237311e01c7, ALG-15 0ce1623aa33a7bb63e9488e29d46da0f2e236118, ALG-21 a662663f7a7bdba2b60d75cf179a439001e70709. Matematyka: R3/S3 7/7, stabilizacje 2/2 + 2/2 + 2/2; nie ponawiać. PR #54 otwarty i mergeable=false przy odczycie.

## Mapa

| Klucz historyczny | Cel | Wiersze ALG-15 |
|---|---|---|
| ALG-15::ga:thm:normal-intersection-height-one | AP-17::ga:thm:normal-intersection-height-one | 1063–1151 |
| ALG-15::ga:lem:fractional-module-double-dual | AP-17::ga:lem:fractional-module-double-dual | 2087–2193 |

Zachować etykietę sekcji ga:sec:normal-intersection-height-one, wszystkie twierdzenia geometryczne, ich argumentację, definicję snopa refleksyjnego, grupy klas i przykłady. Zastąpić dwa przenoszone bloki wraz z dowodami krótką nawigacją do pełnego wyniku AP-17.

## Importerzy

Odczyt 41/41 aktywnych źródeł z zakresu ALG-00–24 i AP-01–16. ALG-15: 13 lokalnych ref do obu etykiet, w tym 1 w migrowanym lemacie zachowany w AP-17. Pozostałe 12 (6+6) zamienić na kwalifikowane odsyłacze AP-17. ALG-21 wiersze 4885 i 5112: 2 kwalifikowane odsyłacze do historycznego twierdzenia, pozostawić bez zmian i obsłużyć bezpośrednim aliasem. Pozostałe 39 źródeł bez trafień. Wyszukiwanie konektora na domyślnej gałęzi nie zwróciło trafień — nie traktować jako dowodu globalnego braku importerów. Globalny skan i produkcyjny resolver/provenance otwarte.

## Podgląd w pamięci, bez zapisu aktywnych źródeł

66 etykiet ALG-15 = 64 zachowane + 2 przeniesione, 25 dowodów = 23 zachowane + 2 przeniesione. AP-17 ma 5 etykiet i 4 dowody. 16/16 bloków przykładów zachowanych: 14 bajtowo identycznych, dwa zmienione wyłącznie w 4 odsyłaczach (ga:ex:quadric-cone-non-cartier — 1; ga:ex:reflexive-quadric-cone — 3); po odwróceniu tych przekierowań 16/16 dokładnie identycznych, bez zmian rachunków. Zbilansowane środowiska; brak nierozwiązanych lokalnych ref w podglądzie. Dwa nowe odsyłacze nawigacyjne i 12 przekierowanych. application/config/ALIASY_PO_SCALENIACH.json blob 663e2ccd699cbb7344b165e9e1b6fa99dd0ac71c: 4009 kwalifikowanych aliasów, 0 kolizji z oboma celami; projekt dwóch bezpośrednich aliasów, po aktywacji 4011. Nie zapisano konfiguracji.

## Atomowy kandydat

1. Uzgodnić ograniczony przydział wyłącznie do dwóch bloków ALG-15, 12 odsyłaczy i nawigacji. ALG-21 i pozostałe przydziały bez zmian. Przypiąć ponownie bazę i sprawdzić aktualne bloby.
2. Dokładne archiwum ALG-15 w archive/pl/algebraic_geometry/pre-ap-17, aktywacja identycznego szkicu AP-17, master AP (krótki nagłówek i licznik 17), katalog books.json, dwa manifesty commutative_algebra i algebraic_geometry_volume_ii, cztery rejestry audit_registry, example_detail_audit, global_detail_audit, global_library_inventory. Nie nadawać formalnych statusów przed bramkami.
3. Dwa aliasy, testy application/tests/{test_ap_migration.py,test_algebraic_geometry_graph.py,canonical_migration_fixture.py}, dokładny graf na kandydacie, importerzy, manifesty, CI/PDF AP i ALG-II, lokalny odbiór oraz centralny resolver i provenance. Nie kompilować niezwiązanych tomów; nie omijać wymaganych bramek. Zachować dotychczasowe dowody.
4. Osobna gałąź zależna od AP-16 i PR #54, bez scalenia do ITER6 i zmian centralnego PR. Formalizacja E3/DG-01 po bramkach. Bez ponawiania matematyki.

Pakiet gotowy do ograniczonego przekazania i atomowej aktywacji na osobnym kandydacie; testy i globalny skan jeszcze niewykonane.
