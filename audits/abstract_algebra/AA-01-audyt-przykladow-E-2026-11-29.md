# AA-01 — rozbudowa przykładów (29.11.2026)

Zakres wyłącznie przykładowy, nie pełny audyt dowodów. Źródło przed: 0e731cc5ef69286f613babc46920cf615f9fef65. Po zmianach: e3f3cd04ab63aab737e75716fa319b049e235c28. Commity: 25271f42237172603dc4c0d00e8d226976dfa232 i ef904354b3e97e15db00e2277d506e8a0b582dbc.

Przeczytano i uzupełniono 8/8 przykładów: monoidy (aksjomaty i przypadek jednoelementowy), grupy liczbowe (domknięcie, łączność, neutralny, odwrotności, przemienność), S3 (tabela złożeń i kompletność listy), A4 (jawne osiem 3-cykli i parzystość), GL/SL (domknięcie, kryterium podgrupy, charakterystyka 2 i n=1), D4 (reguła iloczynu postaci normalnych i nieprzemienność), suma i iloczyn podgrup (dwa kontrprzykłady domknięcia), Z/12Z (poprawność działania na klasach, tabela wszystkich podgrup, rzędy i generatory). W uwadze o A4 dodano jawny odsyłacz do istniejącego dowodu w AA-02, etykieta aa:prz:a4-bez-szostki, potwierdzona odczytem źródła.

Testy wykonane w Python/SymPy: 11/11 PASS (S3 złożenia i liczność, A4 liczność i kompletność listy, GL iloczyny i przypadek F2, D4 osiem elementów i reguła 64 iloczynów, HK brak domknięcia, Z12 podgrupy oraz rzędy i generatory). Pierwsza próba skryptu testowego miała błąd typu w pomocniczym generatorze cykli; poprawiono go i ponownie uruchomiono całość. Wynik końcowy 11/11. Zachowano etykiety, ponowny odczyt potwierdził liczbę przykładów i poprawne zagnieżdżenie środowisk.

Do odbioru pozostaje drugi przegląd redakcyjno-matematyczny, PDF i CI. Lokalny git ls-remote nadal nie działa (Could not resolve host: github.com). Nie przyznano E3; E2, pierwsza rozbudowa wykonana. Nie zmieniano ogólnego audytu rozdziału.
