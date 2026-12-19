# AZ1-29 — sekcja 4: zbieżność jąder Carathéodory'ego

13.12.2026. Przydział czatu AZ I i gałąź az1-29-boundary-2026-12-13 bez zmian. Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, commit ae7f812a771949a6e77f5c400ebe109aa877cb16, blob e0c1b1ad819d19aa28e3750d6546cc0f8cafde97; poprzedni blob 93001800b73dc81596347cbabbf4613f64dfd3d6. Odczytano AGENTS.md i wymagane standardy, plan globalny i lokalny, inwentaryzację i rejestry na gałęzi. Bez zmian ITER6.

## Zakres szkicu
Sekcja 4 od wiersza 1776, 7 jednostek, 5 dowodów:
- az1:def:caratheodory-kernel — jądro, przypadek zdegenerowany, warunek wszystkich podciągów.
- az1:lem:kernel-compact-characterization — maksymalność obszaru, którego zwarte podzbiory należą od pewnego indeksu do dziedzin.
- az1:def:kernel-normalized-maps — normalizacja Riemanna i odwrotności.
- az1:lem:kernel-normality-omitted — normalność przy ograniczonym ciągu wartości pomijanych: Zalcman, wykluczenie biegunów przez Hurwitza, różnowartościowość granicy całkowitej, sprzeczność z Casoratim–Weierstrassem i Liouville'em.
- az1:lem:kernel-limit-image — granica stała lub różnowartościowa, inkluzje obrazu i jądra przez Rouchégo oraz Montela dla odwrotności na rosnących zbiorach.
- az1:thm:caratheodory-kernel-convergence — wszystkie trzy przypadki (obszar właściwy, singleton, cała płaszczyzna), konieczność i dostateczność, jednoznaczność granic, pochodne.
- az1:cor:kernel-inverse-convergence — lokalnie jednostajna zbieżność odwrotności do odwrotności granicy albo zera.

Łącznie szkic 37 jednostek, 29 dowodów, bez nowych przykładów. Statycznie zgodne środowiska, unikatowość etykiet, wszystkie lokalne ref mają cel w szkicu. Sekcja 4: 17 wystąpień atlasref do 15 celów.

## Zależności i ograniczenia
Przegląd materiałowy AZ1-10/11/14/17/25/26/27/28, wykorzystane istniejące etykiety, w szczególności pełne kontrakty Zalcmana i Montela (AZ1-27, 36f80c73dc9607692892084528bd825f78ac022e), Hurwitza i Weierstrassa (AZ1-11, d65646d3192f9a5a5396e7f7d8767c84af357ffe), Casoratiego–Weierstrassa (AZ1-14, 83e42709cd35b5bf7ae58f3d12383da12ad61dbe), Rouchégo (AZ1-17, aa153a8726c57a1bdf4af6525a0ca5960f13293b), Schwarza (AZ1-26, 39f3eac7553a2c262bbd8e58e89503203e320c42), Riemanna (AZ1-28, cc4de72fad9ec9defb980e93293668c87c721271). Lokalny plan przypisuje Koebego i twierdzenie o polu do AZ1-31, dlatego nie użyto ich ani nie powielono. Nie ustalono pełnej kwerendy archiwalnej; nie nadano formalnego PASS. Przy odczycie naprawczym sprawdzić w szczególności: lokalność i przekątną w dowodzie normalności, zbieżność w obu metrykach, typy zmiennych i definicję odległości, dokładne hipotezy AZ1-25 i AZ1-10, rozróżnienie jądra od zbieżności jąder. Produkcyjny resolver, R3/S3, 2+1, E3/DG-01/DK-01, CI/PDF i aktywacja pozostają otwarte. Następnie sekcja 5 — Schwarz–Christoffel, potem audyt naprawczy nowego materiału. Bez ponawiania AZ1-01–28.
