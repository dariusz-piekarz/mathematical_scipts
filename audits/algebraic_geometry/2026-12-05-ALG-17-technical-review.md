# ALG-17 — częściowy odbiór techniczny

05.12.2026. Kanoniczny blob 99497485480622f6a5ba2af3eb9146d916bb6eb6. Dedykowane CI 47508476978 oraz 47509316013 (job 145640693487) zakończone PASS; globalny audyt ALG po korekcie monolitu ALG-04 47508574909 PASS.

Pobrano ZIP artefaktu 15928121328 i otwarto PDF tomu II (199 stron). Sprawdzono wizualnie układ 40/40 stron rozdziału 17 (strony pliku 160–199, numeracja drukowana 156–195), wszystkie 17 sekcji obecne w zakładkach PDF. Nie zauważono istotnych defektów układu. Log ma jedno ostrzeżenie overfull 0,54266 pt w ALG-16; brak ostrzeżeń o nierozwiązanych etykietach i brakujących znakach w logu. Odbiór PDF dotyczy tego artefaktu; źródło ALG-17 nie było zmieniane w korekcie grafu d7a0a6d1abe6a07bd899c4167dd0d8254df8cc4b.

CI aplikacji 47508477036 ujawnił 9 błędów (1388 testów, 12 SKIP) w grafie ALG-17. Zweryfikowano rzeczywiste etykiety, dodano 5 aliasów CAT→KAT i poprawiono 4 oczekiwania testu dla aktualnego AA-23, bez zmiany matematycznej treści ALG-17. Ponowny przebieg 47509315982 anulowany przez kolejkę współbieżności, brak potwierdzenia regresji. Formalne E3 i DG-01 pozostają otwarte; nie zaliczać testu grafu na podstawie samego CI LaTeX.
