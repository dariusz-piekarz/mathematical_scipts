# AP-06 — projekt przedintegracyjny i skan importerów, partia 9

AP-owner, wyłącznie szkic i dokumentacja. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan 335dda7ddb63dce691475893987d55ee3ccc3174, źródło a11cc8e9980e8f3ed2e63b0873dfb8f77647e850 — bez zmian matematycznych. Odbiór 2+1 i cztery odbiory historyczne zachowane.

## Baza i warunki

ITER6 cbc098e60405dd88b1c5cb19740672f973e67a3a nie zawiera AP (brak aktywnych rozdziałów, mastera i manifestu). Kandydat AP-01–04 e385eb49148013ee58d797021e7ddf6482a86f36: 48 ahead / 63 behind względem ITER6, wspólny przodek 0488dfc410ec22359097394554426cca38ae5539. AP-05 22ccbfe19ac5ced77f126af1d059c008b5de1a92: odebrany matematycznie szkic, izolowany test łaty poprzednio PASS, brak aktywacji; zależność AP-06 na blobie 9b05af4047daade14e3c5a890155e852d4085e8a. Nie integrowano rozbieżnych gałęzi na siłę.

## Zakres migracji

Projekt JSON: 2026-12-12-AP-06-preintegration-proposal-09.json, blob 4a5b73120173f16a749c178e2a646c93d3909579. Pięć bezpośrednich kwalifikowanych aliasów do AP-06 z zachowaniem etykiet: ALG-04::tw:lokalizacja-plaska oraz ALG-18::ga:thm:family-pid-flat, ga:lem:family-flat-complex, ga:thm:family-dual-flat, ga:thm:family-higher-flat. Nie usuwać etykiet sekcji ani geometrycznych wyników. ALG-04 kandydat be9292f020830905dbe1733eb1735faa3c497120 (blok w.525–572), ITER6 ae439f8c70f08db07b339bf94118b71202a7ca52 — niezgodność wynika z wcześniejszego zakresu migracji, wymaga uzgodnienia na bazie końcowej. ALG-18 974c9e0b9f9134f498789319f0b907cd36e4335d: bloki w.51–116, 338–390, 1369–1438, 2114–2174. Pozostawić wszystkie przykłady, zastosowania geometryczne i pozostałe dowody. ALG-12 4c9b9f130002c6e953c67ecc10573cfe143dc91c: zachować ga:lem:affine-flat, zastąpić powtórzoną część algebraiczną zastosowaniem AP-06::ap:thm:flat-local-ring-map, zachować identyfikację homomorfizmów na źdźbłach. ALG-22 pozostaje właścicielem lematu o podniesieniu; odsyłacz AP-06 do ALG-22 to proweniencja, nie przesłanka dowodu. AA-18 pozostaje właścicielem ogólnej definicji płaskości i twierdzenia o modułach wolnych i rzutowych. Usunięcie powtórzonej nieetykietowanej definicji w ALG-04, zmiany odsyłaczy i skrócenie ALG-12 dopiero po przekazaniu zakresu. Nie przenosić automatycznie przykładów bez rozliczenia ich statusów.

## Skan wykonawczy

Workflow .github/workflows/ap06-importer-scan.yml, commit c645c889230b997a824cb3953d236fb2797124b5, run 49003571733, job 150725766364, wszystkie kroki success. Dwa checkouty dokładnych SHA, git ls-files, git grep -n -I -F na wszystkich śledzonych plikach tekstowych; status grep 0/1 i dekodowanie UTF-8 strict; sprawdzono obecność wszystkich aktywnych ścieżek katalogu. Pięć przenoszonych etykiet i cztery pozostające (affine-flat, cotangent-lift-flat, flat-module, projective-flat).

| Licznik pięciu przenoszonych kluczy | ITER6 | Kandydat |
|---|---:|---:|
| śledzone pliki | 7849 | 7845 |
| aktywne rozdziały | 735 | 739 |
| aktywne deklaracje | 5 | 5 |
| aktywne odsyłacze | 13 | 13 |
| testy (wiersze) | 2 | 2 |
| archiwa (wiersze) | 1 | 2 |
| szkice (wiersze) | 15 | 15 |
| pozostałe historyczne trafienia | 41 | 41 |

13 importerów: ALG-18 10 surowych ref (w.130,442,473,539,548,753,1455,1542,2287,2371), AA-18 w.521 i ALG-17 w.135 (ALG-04 kwalifikowane), ALG-23 w.946 (ALG-18 kwalifikowany). Dziesięć surowych ref wymaga zmiany niezależnie od aliasów Atlasu. Dwa testy grafu: application/tests/test_algebraic_geometry_graph.py:61 (ALG-17->ALG-04), application/tests/test_graph_coverage.py:363 (AA-18->ALG-04), oczekiwany nowy cel AP-06. Nie ma trafień w aktywnym pliku aliasów ani rejestrach dla pięciu kluczy na tych migawkach. Wiersze historycznych raportów, szkiców i archiwów zachować jako dowody; nie są aktywnymi właścicielami. 23 wiersze z pozostającymi kluczami w aktywnych rozdziałach na obu migawkach, nie podlegają przeniesieniu.

Projekt obejmuje dodanie 6. rozdziału w katalogu/masterze, manifesty ALG/AP (oraz AA tylko jeśli zmieni się importer AA-18), test unikatowości 5 nowych aliasów osobno od 93/82 AP-01–04 i dwóch AP-05, archiwizację exact blobów ALG-04/12/18, uzgodnienie czterech rejestrów i aktualnego routingu CI. Należy odrębnie sprawdzić LaTeX i resolver, a przy zmianie grafu zależności wykluczyć koło dowodowe (AA-18 definicja używana w AP-06, odsyłacz AA-18 do płaskości lokalizacji ma inny zakres). Workflow skanu wykluczyć z produkcyjnego scalenia.

Ograniczenia: pełny skan literalny pięciu kluczy na dwóch przypiętych rewizjach, nie pełne rozpoznanie wszystkich nieetykietowanych matematycznych duplikatów ani skan binarny; brak produkcyjnego resolvera, CI/PDF i aktywacji. Brak nowego formalnego statusu, żadnej zmiany aktywnego źródła. Następnie ograniczone przekazanie wskazanych jednostek ALG-04/12/18 i koniecznych zmian importerów, przygotowanie izolowanej łaty rdzenia z dokładnymi archiwami i testami na zgodnej bazie, przyrostowa rewalidacja importerów po integracji AP-01–05. Bez ponawiania 2+1.
