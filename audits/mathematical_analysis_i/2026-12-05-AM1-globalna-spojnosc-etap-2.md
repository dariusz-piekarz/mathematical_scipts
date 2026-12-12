# AM1 — globalny audyt spójności, etap 2

05.12.2026. Odczyt 37 aktywnych źródeł na migawce f2e02ce9dd516850d041d5d5ddb4f79e8017b987, w czterech partiach 01–09, 10–19, 20–29, 30–37. Przed zapisem potwierdzono brak zmian źródeł i testów AM1 oraz zachowanych testów migracji.

## Skan źródłowy

800 deklaracji label, 959 wywołań odsyłaczy (nie liczba celów), 453 jawne środowiska proof. Pominięto komentarze i typowe środowiska kodu. Brak powtórzeń deklaracji wewnątrz każdej partii; pełne porównanie między partiami pozostaje otwarte.

- AM1-06 → AM1-26: informacja o nierówności Bernoulliego; nie jest przesłanką skanowanych dowodów AM1-06.
- AM1-09 → AM1-19: zapowiedź postaci logarytmicznej kryterium Bertranda.
- AM1-18 → AM1-21/22/30: zapowiedzi zastosowań; odsyłacze w proof AM1-18 nie prowadzą do tych późniejszych wyników. AM1-19 wykorzystuje wcześniejszą teorię szeregów, bez użycia późniejszych twierdzeń o pochodnych.
- AM1-23 → AM1-30: rzeczywiste wyprzedzenie w dowodzie izomorfizmu C^k; AM1-30 nie potrzebuje tego izomorfizmu.
- AM1-30 → AM1-36: zapowiedź. AM1-33 korzysta z kanonicznego twierdzenia o granicy jednostajnej w AM1-30, AM1-35 z AM1-22/30/31/32/33. Rozpoznane jawne międzyrozdziałowe cele w proof wewnątrz ostatniej partii są wcześniejsze. Zewnętrzne powiązania AM1-36 z ME/GMT/RTPC pozostają do pełnego sprawdzenia.
- AM1-36: przykład szeregu geometrycznego używa późniejszej zgodności całek, przykład poziomic późniejszego twierdzenia o całkach niewłaściwych. Wyprzedzenia w przykładach, nie wykryto cyklu na tej podstawie.

## Testy po migracjach

Usunięto sześć identycznych bajtowo kopii; zachowano oryginały uruchamiane przez integration_theory.yml:
- `tests/mathematical/mathematical_analysis_i/chapter-38/test_it_migrated_denjoy_acgstar.py` → `tests/mathematical/integration_theory/chapter-08/test_denjoy_acgstar.py`
- `tests/mathematical/mathematical_analysis_i/chapter-39/test_it_migrated_perron.py` → `tests/mathematical/integration_theory/chapter-05/test_perron.py`
- `tests/mathematical/mathematical_analysis_i/chapter-40/test_it_migrated_riemann_stieltjes.py` → `tests/mathematical/integration_theory/chapter-03/test_riemann_stieltjes.py`
- `tests/mathematical/mathematical_analysis_i/chapter-41/test_it_migrated_denjoy_broad.py` → `tests/mathematical/integration_theory/chapter-09/test_denjoy_broad.py`
- `tests/mathematical/mathematical_analysis_i/chapter-42/test_it_migrated_ks.py` → `tests/mathematical/integration_theory/chapter-06/test_ks.py`
- `tests/mathematical/mathematical_analysis_i/chapter-43/test_it_migrated_hk_comparisons.py` → `tests/mathematical/integration_theory/chapter-11/test_hk_comparisons.py`

Dodano siedem regresji aktualnego AM1-36 (przybliżenia proste, koncentracja, szeregi, poziomice, całka niewłaściwa warunkowo zbieżna, moment Laplace'a, etykiety i odsyłacze). Testy skończonych przykładów nie zastępują dowodów. Zachowano test Riemanna w AM1-30. Historyczne tools/tests/test_am1_36_* pozostają w oddzielnym workflow. Nowe CI oczekuje. Nie zmieniano TeX ani E3/DG-01.

Globalny status S pozostaje otwarty: unikatowość etykiet między partiami, cele zewnętrzne, zależności niejawne i duplikaty semantyczne, uzgodnienie PDF w centralnym rejestrze.
