# ALG-18 — kontrola techniczna po integracji

05.12.2026. Commit integracyjny 3901e251ccd75ffb154b052b908d18c742993276. Dedykowane CI 47523332603 PASS (etykiety, zależności, kompilacja tomu II, PDF i log), globalne ALG 47523332391 PASS (regresje, synchronizacja, kanoniczna i historyczna kompilacja).

Artefakt 15934750064 pobrany i rozpakowany. PDF tomu II ma 223 strony; sprawdzono render układu wszystkich 24 stron ALG-18 (strony pliku 200–223, numeracja drukowana 196–219), wszystkie 11 sekcji obecne w zakładkach. Brak widocznych istotnych defektów układu w podglądzie zbiorczym. Log: jedno ostrzeżenie overfull 0,54266 pt (odziedziczone z wcześniejszego tomu według poprzedniego odbioru); brak ostrzeżeń o nierozwiązanych etykietach, brakujących znakach, wielokrotnych etykietach i powielonych celach.

CI aplikacji 47523332582 FAIL; Linux 1390 testów, 4 FAIL, 12 SKIP. Błędy: test_no_duplicates_unbalanced_environments_or_unwanted_terms (AT/DG), test_overlap_metrics_track_unique_content_not_just_name_collisions (Jaccard 0,249 wobec progu 0,4), test_consistent_polish_terminology (AT-11/12), test_spectral_cochain_filtration_and_exact_couple_grading (AT-11/12). Żaden z czterech nie jest nazwanym testem ALG-18; nie oznacza to zaliczenia całej bramki grafu. Windows także FAIL; nie klasyfikowano szczegółowo jego logu. Nie zmieniano testów ani źródeł kanonicznych. Formalne E3/DG-01 pozostają otwarte do potwierdzenia bramki aplikacyjnej; nie ponawiać merytorycznego 2+1 bez zmian treści.

Następny etap: niezależny szkic ALG-19, bez integracji do czasu stabilizacji i audytów.
