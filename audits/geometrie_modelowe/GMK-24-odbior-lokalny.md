# GMK-24 — odbiór lokalny
Baza: aeddaa49765954cc23ee3e5824a1c3ddc6532439, draft/geometrie-modelowe.
Zakres: nowy rozdział 24, master 01–24, plan. Źródła 01–23 pozostają identyczne bajtowo.
SHA256 GMK-24: e38b3e6918cfa7b2cc590c8b629019719e6346441f5656733a44d9fb317486de.

## Audyt naprawczy, E3/DG-01 i R3/S3
Dwa niezależne odczyty: matematyka oraz kompletność hipotez, semantyka i koherencja. Główne twierdzenia bez błędów; uzupełniono definicje, typy argumentów, dziedziny funkcji, warunki przecięcia, dodatniość, niepustość hipercykli i prostopadłość rzutu; poprawiono etykiety, skalę i zakres geodezyjnej na rysunku przesunięcia.
- Definicje i przestrzeń styczna: R3 PASS (wykres, pełna charakterystyka styczności i dodatniość formy); S3 PASS (forma, sygnatura, wektory, przestrzeń otaczająca, metryka oraz kąty).
- Izometria do dysku i pozostałe dwa przejścia: R3 PASS (jawne odwrotności, różniczka i skrócenie wyrazów, zachowanie długości i odległości, dokładne znaki Cayleya); S3 PASS (dziedziny, współrzędne, tensor, dwa rzuty pomocnicze).
- Odległość: R3 PASS (przeliczenie z dysku, równość wtedy i tylko wtedy gdy punkty tożsame); S3 PASS (forma i odległość właściwego modelu). Przykład E3: X=(1,0,0), Y=(5/3,4/3,0), d=log3; obrazy 0 i 1/2 w Poincaré, 0 i 4/5 w Kleinie.
- Geodezyjne i płaszczyzny: R3 PASS (norma i znak, parametryzacja metryczna, pełne przecięcie, jedyność, warunek ujemnego kwadratu); S3 PASS (rozróżnienie krzywej i jej obrazu, przestrzeń styczna, funkcje odwrotne).
- Kąty i grupa zachowująca formę: R3 PASS (jednostkowe wektory, iloczyn skalarny, zachowanie górnej składowej, odwracalność, przechodniość, przesunięcie parametru); S3 PASS (miara kąta, operacja grupowa, typy odwzorowań).
- Okrąg, horocykl i hipercykl jako przekroje: R3 PASS (warunki poziomic, rzut na prostą, znak pierwszej współrzędnej, minimum jedyne, prostopadłość i niepustość poziomów); S3 PASS (parametry, dziedziny, strona geodezyjnej, odsyłacz do GMK-23).
- Sześć diagramów: obiekty na powierzchni oraz pomocnicze rzuty i przestrzeń styczna, prosta i krzywe o równaniach liniowych; poprawiono położenie etykiet i punktu A_{2t}E. 
E3: 12000 konfiguracji sprawdzających normy, odwrotności, wzór odległości, geodezyjne, różniczkę izometrii, rzut na prostą oraz wzór Cayleya. PASS. Testy liczbowe nie zastępują dowodów.

## Odbiór techniczny
Reader: 24 dokumenty, 1163 jednostki, 384 etykiety, 324/324 odsyłacze, zero ostrzeżeń, duplikatów i brakujących celów.
PDF: 230 stron, GMK-24 od s. 224; 483 prawidłowe linki wewnętrzne, zero widocznych komend LaTeX, brak ostrzeżeń odsyłaczy i Overfull. Ogląd wszystkich nowych stron. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-25 — trójkąty, przystawanie i trygonometria hiperboliczna.
