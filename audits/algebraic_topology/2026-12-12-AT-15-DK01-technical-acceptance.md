# AT-15 — odbiór techniczny DK-01

12.12.2026. Lokalny odbiór: 0df281e6f123ea0a54c3219c4a769d4933cc1c91, blob d2bca73c5cf9b4baad4a88e0bb2e97e7edffb312, 1576/1576 wierszy, 7/7 sekcji, 8/8 dowodów, 7/7 przykładów, 12/12 etykiet. Historyczne E3/DG-01 zachowano bez ponawiania.

## Wyniki wykonawcze

- Resolver [48962981652](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48962981652), job 150596241918: SUCCESS, 37 rozdziałów, 1772 odsyłacze wychodzące, 64 przychodzące, errors=[], external_unqualified_review=0. Indeks content-only 48962981568 SUCCESS (nie pełny odbiór aplikacyjny); AT–DG–AG 48962981547 SUCCESS.
- Pełny kontekst kompilacyjny AT z uwagi na późniejsze cele odsyłaczy (AT-10→AT-30). Znacznik CI df525f637539d30c7f7337c01b52ace8193b372a, jedyny rodzic 0df281e6f123ea0a54c3219c4a769d4933cc1c91. Przebieg [48963029483](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48963029483), job 150596396811: SUCCESS. Audyt strukturalny 0 błędów, 1 ostrzeżenie; testy audytora 7/7, regresja 219/219, potrójna kompilacja PASS, publikacja artefaktu PASS.
- Terminologia: przebieg 48963029334 FAIL, 133/298. Dwa zgłoszenia AT-15 (w.1180, 1221) to kanoniczne inkluzje par przestrzeni, odpowiednio dla restrykcji klas oraz równoważności homotopijnej par nad przedziałem. Oceniono osobno, zachowano termin włączenie zgodnie z kontekstem, zapisano dwie decyzje PASS w 1522c90f63a1721467c71a128bfcc799b3b37e8b bez zmiany TeX ani cudzych rozstrzygnięć. Ponowny przebieg 48963187444 FAIL globalnie, 131/298, brak zgłoszeń AT-15, self-tests PASS. Bramek nie wyłączano.

## PDF

Artefakt [16611009666](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48963029483/artifacts/16611009666), 741 stron, PDF SHA256 7ef11927104cd4bd3a8e8db2b0eeddd78ed7c46f7ec3792c7dea240a1af3b06d. Fizyczne strony 386–400 (drukowane 385–399): wszystkie 15 stron AT-15 wyrenderowane i obejrzane na trzech arkuszach po pięć stron, brak zauważonych kolizji, uciętych wzorów i błędów układu. Log trzeciego przebiegu nie zawiera ostrzeżeń o nierozwiązanych odsyłaczach, overfull hbox lub niestabilnych etykietach. Oględziny dotyczą AT-15, nie całej książki.

## Aktualność i decyzja

Na HEAD 15340fbfe6cd294350f175fe47797ef6a06dde54 źródło AT-15 jest identyczne. Porównanie z commitem CI wykazało jedynie: audits/mathematical_analysis_ii/2026-12-12-AM2-21-24-R3-S3-repair-part2.md, catalog/math_standards_reviews.json, chapters/pl/mathematical_analysis_ii/22-twierdzenie-o-funkcji-uwiklanej.tex, docs/pl/plan_analizy_matematycznej_ii.md. Brak zmian wejść kompilacji AT; zmiany AM2 nie zmieniają etykiet według dostępnego diffu. Resolver poświadcza swój commit, a nie cały późniejszy stan biblioteki. Lokalny i techniczny odbiór AT-15 zakończony. Globalna terminologia, formalne uzgodnienie rejestrów i archiwów oraz pełny odbiór aplikacyjny pozostają otwarte. Globalny lokalny DK-01 16/37. Zwolniono przydział AT-15; następny zakres AT-16.
