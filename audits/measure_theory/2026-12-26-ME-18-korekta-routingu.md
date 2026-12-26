# ME-18 — korekta routingu testów

Produkcja 599696b7f9e91e8f9a5b8b93a75924e2f2f79db7:
global ME 51950707273 zablokowany przed kompilacją
(scope 160621743395): unresolved input ownership/impact:
tools/tests/test_measure_theory_ch18.py.
Canonical 51950707216, notation 51950707175 i odrębna
stabilizacja ME-18 51950707251 SUCCESS.

Przyczyną nie jest błąd matematyczny ani test rozdziału,
lecz brak rejestracji istniejącego wejścia testowego,
uruchamianego przez globalną regresję ME. W routerze
zarejestrowano dokładnie istniejące testy ME-16,17,18,19,22
(20/21 zachowują wcześniejsze przypisanie do migracji Haara).
Testy są od teraz klasyfikowane jako wejścia regresji ME,
nie samodzielna zależność TeX. Testy routingu potwierdzają
własność ME i brak zbędnego wyboru innych PDF; nieznany
test ch99 nadal powoduje blokadę. 22/22 testów kontraktu
PDF i 313/313 regresji ME PASS. Wspólny lokalny preflight
ME-19 0 błędów. Blob ME-18 bez zmian:
1678c525e57949ee01d9e31acced014c3567fc34.
Odbiór produkcyjny ME-18 ponawiamy razem z ME-19.
