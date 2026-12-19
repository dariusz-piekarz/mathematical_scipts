# AL-02–04 — odczyt 2026-12-06

## AL-02 — druga stabilizacja
Blob `1c73ece0e8677c04b029b49effb15c2ee9608454`, 1185 linii. Pełny odczyt: 16 dowodów, 8 przykładów. Sprawdzono lemat kardynalny, twierdzenie o równoliczności baz, wymiar sumy, sumy proste i ilorazy, dopełnienia oraz przypadki zerowe. Nie znaleziono nowych koniecznych poprawek. Stabilizacja 2/2; sceptyczny odbiór i CI/PDF otwarte. W LST-27–28 nie znaleziono bezpośrednio nazwanego odpowiednika ogólnego lematu o iloczynie nieskończonej liczby kardynalnej i omega; ewentualne przeniesienie dowodu wymaga osobnego sprawdzenia właściciela, nie wykonano migracji.

## AL-03 — pierwsza stabilizacja
Blob `640ffe69fe40434bd0fac40e3cd0bf5200ca20ac`, 1064 linie, 17 dowodów, 8 przykładów. Pełny odczyt: liniowość, rozszerzenie z bazy, jądro i obraz, rząd, izomorfizmy, przestrzeń Hom, składanie, projekcje i przypadki zerowe. Brak koniecznych poprawek. Stabilizacja 1/2; drugi i sceptyczny odczyt, CI/PDF otwarte.

## AL-04 — pełny odczyt naprawczy
Przed: `fb0ed0ff3289ea5f789f2893a9345be9cd05b845`; po: `0e8bcc5e1b14b6ae634712ddcbf88cc57e99b3c7`, commit `9240ffcdef1481bd46ee5c13cb8aaa2d5a937897`. Odczyt wszystkich sekcji: macierze, działania, odwzorowania i współrzędne, składanie, rząd, odwracalność, zmiana bazy, transpozycja i układy liniowe. Naprawiono niepoprawne indeksy definicji transpozycji macierzy prostokątnej, rozróżniono zerowe wymiary, dopisano rachunek prawego elementu neutralnego, usunięto kolizję oznaczeń skalarów i wyrazów macierzy, uzupełniono uzasadnienie bazy, rachunki podobieństwa i transpozycji oraz izomorfizmy jąder i obrazów. Zachowano 49 etykiet, 15 dowodów, 10 przykładów. Stabilizacja 0/2 po naprawie.

## Kontrole
Aktualne AL-01–04: 199 etykiet, 72 dowody, 47 przykładów, 96 zwykłych wystąpień ref/eqref/pageref, wszystkie cele znalezione w AL-01–04; zagnieżdżenie środowisk PASS. AL-01 po naprawie ma blob `8a6f013ac7452532378293eb6fc01029806e424b`, zmienione fragmenty wymagają ponownego 2+1; przywołane twierdzenia nie zmieniły się.
Sprawdzono niezmienność blobów AA-16 `c0ccd6903a604d28fa98c2e536dae5643c2561ef`, LST-26 `a67f45006dcf0a40cdb5d8b7b6f7b7d2947fa4d2`, LST-27 `6e84cc1c9e350373c0b075616688e892433ae3d4`, LST-28 `5df4256e45e73006a5e9f47b78e6a26138d1ad79` względem poprzedniego odczytu. Nie uruchamiano kompilacji, CI ani odbioru PDF. Bez formalnego nadania E3/DG-01.