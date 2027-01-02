# GMK-27 — odbiór lokalny
Baza: a2552fe0d42f1110ad3ba0c47a972c96cfcc6407, draft/geometrie-modelowe.
Zakres: nowy rozdział 27, master 01–27, plan. Źródła 01–26 bez zmian. Zachowana terminologia „niezdegenerowany”. Zgodnie z ostatnią decyzją pozostaje dotychczasowy plan 47 rozdziałów, wraz z częścią afiniczną, rzutową i programem Kleina.
SHA256 GMK-27: fc281de605a83802da321a6dc662b5b2464b2e56967fd3b96d52f5a954fb51f0.

## Audyt naprawczy, E3/DG-01 oraz R3/S3
Dwa niezależne odczyty (matematyka oraz semantyka, hipotezy i rysunki) potwierdziły wszystkie główne tezy, w tym obie wersje Cevy, Menelaosa, przypadki wysokości i kontrprzykłady. Uzupełniono oznaczenia, rozróżnienie środka geometrycznego od środka masy, skierowanych współrzędnych i punktów idealnych, wypukłe wagi w Kleinie i przypadki graniczne.
- Środek odcinka i środkowe: R3 PASS (parametryzacja, istnienie, jedyność, wnętrze, prawidłowy stosunek sinusów hiperbolicznych i granica euklidesowa); S3 PASS (punkty i wagi, definicja środka ciężkości). Przykład stosunku różnego od 2:1 sprawdzony.
- Stosunki skierowane: R3 PASS (pełna dziedzina, znaki, zakresy ujemne, reprezentacja wektorowa), S3 PASS (orientacja prostych, parametry i dziedzina).
- Ceva wewnętrzna i skierowana: R3 PASS (obie implikacje, jedyność, przypadki kwadratu ujemnego, zerowego, dodatniego, w tym W_0=0); S3 PASS (współczynniki, reprezentacja rzutowa, koniec idealny).
- Postać kątowa i symediany: R3 PASS (dowód proporcji z twierdzenia sinusów, odbicie kierunku, iloczyn cykliczny oraz jawny punkt Lemoine'a); S3 PASS (miary kątów, półprosta i odcinek).
- Menelaos: R3 PASS (wyznacznik i obie implikacje, niezależność dwóch różnych punktów hiperboloidy); S3 PASS (stosunki, orientacja, zapis wierszami). W przykładzie stosunki 1,3,-1/3.
- Wysokości: R3 PASS (rzut, równania i klasyfikacja przecięcia, jedyność skończonego ortocentrum, wspólny koniec idealny albo ultrarównoległość); S3 PASS (normalne, geodezyjna prosta i skończony odcinek, położenie stóp). Przykłady w Kleinie dają współrzędne 2/3,1,4/3.
- Prosta Eulera i okrąg dziewięciu punktów: R3 PASS (jawny wyznacznik -7/720 oraz sprzeczna wartość (4√3−3)/√17), S3 PASS (wszystkie wierzchołki i środki, rozróżnienie właściwości euklidesowych i hiperbolicznych).
- Siedem diagramów: środkowe, skierowany stosunek, Ceva, symediany, Menelaos, klasyfikacja wysokości, powiększenie kontrprzykładu Eulera.
E3: 12000 trójkątów: współrzędne i stosunek podziału środkowych, symediana i współpękowość, klasyfikacja wysokości. PASS. Testy liczbowe nie zastępują dowodów.

## Odbiór techniczny
Reader: 27 dokumentów, 1296 jednostek, 435 etykiet, 377/377 odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i brakujących celów.
PDF: 257 stron, GMK-27 od s. 249; 559 prawidłowych linków wewnętrznych, zero widocznych komend LaTeX i niepożądanej terminologii, brak ostrzeżeń odsyłaczy i Overfull; jedno wcześniejsze Underfull w GMK-07. Ogląd wszystkich nowych stron i powiększenia figury Eulera; ostatni przebieg identyczny wizualnie. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-28 — pole i niedomiar kątowy.
