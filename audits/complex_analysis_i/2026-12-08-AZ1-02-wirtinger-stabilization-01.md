# AZ1-02 — pierwsza stabilizacja punktowa kryterium Wirtingera

Wejście 9b0d81794f7dfa0440ba7a79c17f56c2834c8397, źródło 1f18f8213b47507ba248a7efe6deb56025efd2e1. ITER6 b958ceb0fafae465385a3a94e01e952edc4b776f. AGENTS b9180ceb9c8dbc8140749b6c7837749ba1759d59, DK-01 329d00592860053eb14f36216587bfab39434ab5. Odczytano nowy blok, wcześniejszą definicję holomorficzności, charakterystykę przez różniczkę rzeczywistą, definicję Wirtingera, rozkład różniczki oraz kontrprzykład; AM2-15 f9998fe334be269035fc0f8191961516a7693aa9 zgodny.

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| az1:cor:wirtinger-holomorphic | PASS | PASS | U otwarty w C, f:U→C, p∈U. Rzeczywista różniczkowalność Frécheta zapewnia istnienie obu pochodnych Wirtingera. Równoważność punktowa, wzór f'=f_z i kryterium na U zgodne z rozkładem; C¹ wskazano jako wystarczający przypadek, nie wymóg. Dla U pustego warunki globalne są puste i równoważne. |
| Dowód wniosku | PASS | PASS | Wcześniejsze twierdzenie az1:thm:wirtinger-decomposition ma dokładnie wymagane hipotezy; globalna konkluzja jest zastosowaniem punktowym dla każdego z∈U i definicji O(U). Nie użyto późniejszych twierdzeń ani cyklu. |
| Tekst po dowodzie (kontrprzykład) | PASS | PASS | Jawny odsyłacz do az1:ex:cr-not-sufficient; funkcja z przykładu ma zerowe pochodne cząstkowe w 0 i nie ma pochodnej zespolonej. Definicja Wirtingera daje f_bar z(0)=0. Wniosek nie przypisuje tej funkcji różniczkowalności rzeczywistej. Wykorzystano odebrany rachunek, bez ponawiania. |

Pierwszy czysty odczyt 3/3 jednostek. TeX niezmieniony. Brak formalnego DK-01/E3/DG-01; wcześniejsze odbiory bez zmian. CI 48177736896 w toku przy rozpoczęciu. Następnie odrębny drugi odczyt i sceptyczny odbiór punktowy.
