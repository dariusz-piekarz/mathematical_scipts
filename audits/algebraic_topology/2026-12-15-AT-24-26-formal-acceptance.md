# AT-24–26 — formalizacja odbioru po scaleniu (15.12.2026)

Przypięta baza odczytu acc4cf03b08f2b1161863052f83b975a556aa201; rodzic zapisu a144c9d25ff696568bac8c0cc3e05dfa594a3ef2. Dwa kolejne commity wprowadzają wyłącznie raporty RTPC-28, poza zakresem. PR #64 scalony, merge eda081524b3c2e5f2345677a2951de081ccf5ef7. Porównanie merge z bazą odczytu: 91 zmienionych ścieżek, bez zmian źródeł AT, shared/, latex/, książki AT ani workflow AT. Nie powtarzano matematyki, E3/DG-01, resolvera, kompilacji i oględzin PDF.

| Rozdział | Aktualny blob | Sekcje | Dowody | Przykłady | Zależności | Historyczny odbiór fizycznych stron PDF |
|---|---|---:|---:|---:|---:|---|
| AT-24 | 6a35302fc167b7342d3546f751cb4a540ea063f1 | 12/12 | 11/11 | 11/11 | 11/11 | 594–622 (29/29) |
| AT-25 | 467e2b6d050c3d1eb1ce73702e177f67fc17f0b7 | 13/13 | 10/10 | 9/9 | 6/6 | 623–648 (26/26) |
| AT-26 | d7059bf199e2bb5bced28e132ea949f5a1e2d832 | 12/12 | 13/13 | 9/9 | 10/10 | 649–671 (23/23) |

Bezpośredni odczyt SHA 19 różnych plików (3 źródła i zapisane cele, 27 relacji): wszystkie zgodne z aktualnymi mapami DK-01 i CI/PDF. AT-24 → AT-23, KAT-29, AT-28 oraz AT-25 → AT-24, AT-28 rozliczone w raporcie 2026-12-14-AT-21-31-central-final-technical-reconciliation.md; AT-26 → AT-27 pozostaje zależnością kontekstową, nie twierdzimy, że istnieje jawny odsyłacz. Zachowano lokalne bloby DK-01, poprzednie mapy i rozliczone delty typograficzne/terminologiczne AT-24/26. Nie deklarujemy kompletności grafu niejawnego.

Zachowano istniejący odbiór CI 49400451999 (221/221 regresji, 9/9 audytora, trzy kompilacje), resolver oraz historyczny odbiór 78/78 stron artefaktu 16812924156 według raportu centralnego. Nie wykonywano nowych oględzin PDF. W czterech rejestrach zaktualizowano metadane integracji i powiązania raportów; M/E linked, E3, verified, statusy CI/PDF i historyczne dowody bez zmian. W kanonicznym rejestrze dodano zapisane mapy zależności do CI/PDF. Migawkowy blob oraz S/R/J/O bez zmian. Globalna spójność, pełny graf niejawny, archiwa, ręczna przeglądarka i aktualny PDF PR #67 odrębnie. Nie nadawano globalnego PASS.
