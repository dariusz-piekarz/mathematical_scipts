# AM1-09/19 — uruchomienie oryginalnych testów rachunkowych Python

Migawka 7aecbe273c5285fd8d6d71a29dc0f3564987cf84. AM1-09 448446410d5cd31bcf3dd46ed52cbad84ad88065, AM1-19 534c410685e87f8f3a1c62c7853ab2c3217ded56.

Pobrano treść trzech plików przez konektor i odtworzono je w tymczasowym katalogu kontenera. git hash-object potwierdził dokładną zgodność:
- chapter-09/test_extended_series_criteria.py 2227ec674190b91ac451eb2a767a80ee883838d2;
- chapter-09/test_numerical_series.py fc272577039f4e9b5cfa3c0cce2314d6ad50df41;
- chapter-19/test_elementary_functions.py 6a9751af2151e3d0613e557fdfe81e0e582ebe09.

Python unittest: AM1-09 14 testów rachunkowych PASS (0 FAIL), AM1-19 13 PASS (0 FAIL). Łącznie 27/27 uruchomionych. Jeden test źródłowy test_canonical_labels wyłączono z lokalnego przebiegu, gdyż nie było pełnego checkoutu; równoważne sprawdzenie przeprowadzono bezpośrednio na pełnym źródle AM1-09 pobranym przez konektor: każda z 10 wymaganych etykiet występuje dokładnie raz. Nie zalicza się tego jako wykonania unittest. Raport uzupełnia poprzednią kontrolę 1769 asercji.

Sześć najnowszych przebiegów AM1 wśród ostatnich 30 uruchomień gałęzi: 47507962023, 47507925757, 47507891580, 47507843723, 47507803755, 47507775189 — pull_request, SKIPPED. Nie znaleziono nowego pełnego przebiegu. git ls-remote w kontenerze faktycznie zakończył się błędem DNS (Could not resolve host: github.com). pdflatex dostępny, gh niedostępne, brak checkoutu. Konektor nie udostępnia workflow_dispatch. Nie zmieniano źródeł matematycznych ani workflow. Pełne CI i PDF nadal konieczne; nie nadawać formalnych statusów ani nie powtarzać audytów merytorycznych bez zmiany wejść. Ręczne polecenie: gh workflow run mathematical_analysis_i.yml --ref biblioteka-matematyczna-iteracja-6.
