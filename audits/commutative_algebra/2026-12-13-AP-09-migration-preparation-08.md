# AP-09 — przygotowanie atomowej migracji, partia 08

Przypięta baza ITER6 b0fa084b89bc8ac6ce253d1a2506376da3c15915. Gałąź ap-09-atomic-migration-2026-12-13. Szkic a847a44ab9910c24b241e67ec9a9db5634cd5c11 (commit 20892cd2b807b5e64122b5d4c7483a2f1f8ab303) identyczny z odebranym w partii 07. Zachowano R3 36/36, S3 36/36, 7/7 2+1, 15 dowodów, 9 przykładów i 29 etykiet. Nie ponawiano odczytów matematycznych.

## Wejścia i przydział

4/4 źródła macierzyste zgodne z pakietem 07. Porównanie c4fb6959d2b2b27e32c604882845435591f08a6e -> b0fa084b89bc8ac6ce253d1a2506376da3c15915: 2 commity, wyłącznie raport AM2 i plan AM2; bez zmiany wejść AP-09, skanu 59 plików i aliasów. Trzy plany zaktualizowano na gałęzi migracyjnej: AP a49c1e3, AA 666e66a, ALG 30276e9. Ograniczony przydział AA-23/24, ALG-04/17 według raportów 05–07; nie rozszerzać na pozostałe zakresy. Przydział zapisany na gałęzi kandydata, nie na ITER6.

Archiwa utworzone i ponownie odczytane (4/4 zgodne blobami):
- AA-23 d3e5481c2d059a98050ce6865a054faabd25100a, a03eda6;
- AA-24 d9f26b95f60a0a8e125294b6eb556af98bb65d2d, 1388443;
- ALG-04 2accb34ffbb834f8f90eef03e2d175fbd770ed77, 06fa419;
- ALG-17 9e568749c68127c0e39826ea2139b253609eec09, f11a99d.

## Importerzy i aliasy

Wykorzystano wcześniejszy fizyczny skan AA/ALG/AP 59/59 z raportu 06; 14 zachowywanych wystąpień (10 kwalifikowanych, 4 lokalne). Na aktualnym blobie konfiguracji 1f77d03121767fbfce632c5b9c8893a3620fcb1a sprawdzono 3904 istniejących qualified_label_aliases: 29 nowych kluczy, 0 kolizji; oba stare rekordy do przepięcia znalezione dokładnie raz; wszystkie 31 celów występują dokładnie raz w odebranym szkicu. Projekt nieaktywny zapisany na gałęzi kandydata (a781d7e), nie zmieniono produkcyjnej konfiguracji.

Pełny globalny skan pozostałych 698 z 757 plików TeX nie został wykonany. Produkcyjny resolver/provenance uruchomić na pełnym atomowym kandydacie, z niezależnym zatwierdzeniem dokładnych migracji kwalifikowanych na bazie PR zgodnie z catalog/reference_migration_approvals.json. Nie przypisano PASS globalnemu resolverowi. Nie modyfikować innych importerów bez uzgodnienia.

## Następny krok

Próba zbiorczego przygotowania drzewa Git zakończyła się błędem API UNKNOWN; na osobnej gałęzi zapisano przygotowanie sekwencyjnymi commitami, bez aktywacji źródeł. Następnie wykonać właściwą atomową zmianę: aktywować AP-09, wydzielić jednostki z AA-23/24 i ALG-04/17, przepiąć cztery lokalne ref, zachować historyczne aliasy i granice AP-16, uzgodnić AP master/katalog, manifesty AA/AP/ALG I–II, monolity ALG, 4 rejestry i regresje. Dopiero po kompletnym kandydacie wykonać jeden odbiór resolvera/provenance i CI/PDF; formalne E3/DG-01 pozostają otwarte. Nie otwierać PR przed kompletnym kandydatem. ITER6 niezmieniona, AP nadal 8 rozdziałów. Bez ponawiania odebranej matematyki.
