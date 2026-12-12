# Rozszerzenie pilotażu CI: ALG-00–14

Data: 08.12.2026. Baza pilotażu: f4ccc0f515faffd208b36955bc266facba1dc075. Porównanie gałęzi roboczej 42372560efab5e13b667529324f43c41633339e2 z bazą c7da97988b7fac839322dce8ccdf3c991fbc1cb4: 4 nowe commity, 4 zmienione pliki, brak zmian .github/workflows/.

- 15 kolejnych workflow: zmieniono wyłącznie filtr push; zachowano zadania, testy, artefakty i workflow_dispatch.
- Zachowano wyzwalacze zmian bezpośrednio wskazanych testów, plików shared oraz zewnętrznych rozdziałów CAT/AT w ALG-14. Wcześniejsze CI przy zmianach wspólnych preambuł i pozostałych zależności pozostaje obowiązkowe według AGENTS.md §6; samo usunięcie filtra pliku książki nie stanowi zwolnienia z odbioru.
- W całym ALG przygotowano 27 zmian z 28 workflow; walidacja manifestów bez zmian. ALG-00–10 oraz ALG-12–14 używają odrębnych dokumentów kompilacyjnych; ALG-11 oraz ALG-15–24 nadal kompilują zintegrowane tomy. Odrębny dokument nie dowodzi kompletnego kontekstu odsyłaczy.
- Istniejące workflow nie otrzymały nowych zadań i nie zmieniono kryteriów PASS. Nazwy plików żądań odpowiadają pełnej nazwie pliku workflow bez .yml, łącznie z historycznym -draft.
- Gałąź robocza bez zmian; przed scaleniem wymagane testy wyzwalaczy i rzeczywiste CI. Dostępny interfejs GitHub nie udostępnia workflow_dispatch ani lokalnego checkoutu repozytorium; nie potwierdzono działania wykonawczego. Nie zaliczać pilotażu na podstawie samego diffu.
- Następny krok: wspólny walidowany mechanizm żądania CI, testy routingu i kompletności bramek zmian wspólnych; następnie odbiór i dalsza migracja.
