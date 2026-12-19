# AT — przygotowanie integracji: adaptacja bramek zakresowych (02)

08.12.2026. Kandydat 32 pozostaje na blobie d3af05b8e25ae7e2b247713717daf9050738f673, bez zmian TeX. Zmiany kodu odizolowano na gałęzi at-rational-homotopy-integration-staging, baza e73839dbaecf3ff1a38b59617d1135e6d00eda79, commit b08082caefa692fc3209bf376b335c65527e6037. Nie scalano ani nie nadpisywano równoległej konsolidacji. Porównanie commitów potwierdza dokładnie pięć zmienionych plików.

## Zakres zmian
- tools/audit_algebraic_topology_global.py: wspólna kontrola numeracji od TOP-00, minimum 32 historyczne rozdziały, unikalność ścieżek, poprawny katalog i nazwy plików, dokładna zgodność listy z plikami na dysku; nadal porównanie kolejności z wejściem książki, etykiety, odsyłacze i środowiska. Obsługa pustego katalogu bez indeksowania pierwszego elementu; raport wskazuje bieżący zakres.
- tools/audit_algebraic_topology_renumbering.py: zachowano historyczne new_chapter_count=32 i odrębny tryb przed migracją (31), a po migracji walidację pełnego aktualnego katalogu (także >32). Zachowano wszystkie warunki dotyczące 201 etykiet, 402 aliasów, braku starych plików i zgodności rejestrów; kontrola kwalifikowanych celów TOP od 18 obejmuje również nowe numery i odrzuca brakujący cel.
- application/scripts/audit_topology_resolver.py: oczekiwane identyfikatory TOP wynikają z kanonicznego katalogu, po sprawdzeniu jego numeracji i zgodności z dyskiem; dokładne porównanie identyfikatorów indeksu pozostaje, bez osłabienia sprawdzania właścicieli odsyłaczy.
- tools/tests/test_at_catalogue_scope.py: pięć testów jednostkowych, w tym podprzypadki 32–37 rozdziałów i przypadki negatywne (31, pominięty plik, duplikat, zmieniona kolejność, brak pliku, luka numeracji, zła ścieżka).
- .github/workflows/algebraic-topology-renumbering-preflight.yml: dodano celowane testy oraz wyzwalacz na gałęzi przygotowawczej i dla zmienionych wejść. Historyczny workflow staging-check migracji AT-17 pozostawiono na jego dotychczasowej gałęzi; nie wykorzystuje się go jako walidatora kolejnych rozszerzeń.

## CI
Uruchomienie 48080344460, dokładny head b08082caefa692fc3209bf376b335c65527e6037. Stan kroków przy zapisie:
```json
[
  {
    "name": "inventory",
    "status": "completed",
    "conclusion": "success",
    "steps": [
      {
        "name": "Set up job",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Run actions/checkout@v4",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Run actions/setup-python@v5",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Regression tests for expandable AT catalogue",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Inventory sources without changing checkout",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Run actions/upload-artifact@v4",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Post Run actions/setup-python@v5",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Post Run actions/checkout@v4",
        "status": "completed",
        "conclusion": "success"
      },
      {
        "name": "Complete job",
        "status": "completed",
        "conclusion": "success"
      }
    ]
  }
]
```
Nie przypisuje się PASS krokom niezakończonym. Pełny resolver i kompilacja nowego zakresu pozostają do wykonania po integracji. Nie wykonano migracji kandydata, nie zmieniono aktywnych rejestrów ani źródeł. Nie nadano E3/DG-01 kandydatowi. Testy syntetyczne kontrolują regułę zakresu, nie zastępują CI na rzeczywistym 33-rozdziałowym katalogu.

Następnie: odbiór wyniku 48080344460, porównanie zmian gałęzi przygotowawczej z aktualnym ITER6 i uzgodnienie bezpiecznego scalenia; pełna kontrola właścicieli aktywnych/archiwalnych oraz pozostałych twardych oczekiwań przed aktywacją. Nie powtarzać audytów 2+1 i 1+1 niezmienionego kandydata.
