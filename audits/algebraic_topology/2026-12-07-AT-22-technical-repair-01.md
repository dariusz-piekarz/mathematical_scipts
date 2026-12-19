# AT-22 — naprawa bramki technicznej (2026-12-07)

Poprzednie źródło: 98577173395ca0b5fba95e0446eeabc497496173; nowe: 3c55da6df36a944563cca8e8e77038bf7100930b. Poprzedni odbiór: audits/algebraic_topology/2026-12-06-AT-22-skeptical-repair-confirmation-01.md. Jedyna zmiana TeX to Włożenie -> Zanurzenie w dowodzie de Rhama, bez zmiany matematyki, etykiet, przykładów ani listingów. Dokładne odwrócenie zamiany daje identyczne źródło. Zachowano stabilizację 2+1.

CI 47712262302 dla poprzedniego źródła: trzy przebiegi TeX PASS, sync_code_listings --check: 95 preambuł, 0 nieaktualnych; regresje 16 testów, 7 nieaktualnych asercji. Zaktualizowano je do rzeczywistych hipotez, wzorów incydencji, znaków transportu, odwzorowania łączącego, lematu pięciu i zgodności przejść. Statycznie zweryfikowano obecność nowych fragmentów. Dodano do istniejącego workflow wykonanie faktycznego listingu AT-22 z IntSlider i porównanie wszystkich zorientowanych krawędzi brzegu dla n=1..8. Nie usunięto żadnej bramki. CI 47713568215 wskazuje terminologię AT-22:399, poprawioną powyżej. Globalny audyt AT i cross-volume mają również odrębne błędy poza tą lokalną naprawą; nie zamknięto ich ani nie zmieniano ich testów.

Nowych testów i kompilacji jeszcze nie wykonano; PDF nie obejrzano. Formalne E3 i DG-01 pozostają otwarte. Ponowny odbiór na nowym blobie wymagany.
