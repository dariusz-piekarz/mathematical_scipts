# AF29–33 — walidacja po korekcie OP13, 04.12.2026

Kontynuacja audytu 26d08c376c60ca00e44d138a57cf684ea7ba97b5. Poprawka oczekiwanej etykiety parsera 339d5581d467690fbdd23a63719c04e11fc83dcc zachowana, blob testu 6cf0ab0ff25c82ef1e82178ddd5183f4b49cd016.

Globalny przebieg aplikacji 47311374669 dla poprawki anulowano przed uruchomieniem jobów. Przebieg 47311250104 (bac42f9d19e989d756d5ad2a02f4cfcedd2d2db9) miał stary blob testu 75553e8213766c1452f1ef8e7a4f2a2240e0bb, więc jego FAIL OP13 nie dotyczy poprawionej wersji; ponownie potwierdzono pozytywne testy inwentaryzacji wszystkich migracji i grafu OP w tym logu.

Rozszerzono istniejący workflow .github/workflows/functional-analysis-ch31.yml o izolowany test ParserTests.test_operator_theory_thirteenth_chapter_references oraz wyzwalacze dla parsera, pliku testu i AM2-12, commit 6ab68ac896c4efc571daaf01050d3549a0601867. Nie zmieniono asercji po poprawce ani źródeł matematycznych. Workflow 47311852058 job 144968928454: Historical AF31 regressions success, Verify migration inventory and references success, Verify OP13 parser regression success; kompilacja OP in_progress podczas kontroli. Globalna bramka standardów 47311852132 success; AF book 47311852069 in_progress. Porównanie drzewa 685b341888ea38c324e897fd90b6047aa65a3164 z f68b72f potwierdziło brak zmian źródeł OP, archiwów, rejestrów migracji, konfiguracji aliasów, AM2-07 i plików głównych AF/OP.

Regresja OP13 potwierdzona jako naprawiona. Nie zmieniano statusów active_pending_validation AF31–33 przed pełnym zakończeniem nowego przebiegu. Globalny odbiór aplikacji i CA/SCV pozostają otwarte. Nie ma potrzeby wstrzymywania merytorycznego audytu OP16 przez oczekiwanie na CI. Nie wykonano lokalnego przebiegu testów.
