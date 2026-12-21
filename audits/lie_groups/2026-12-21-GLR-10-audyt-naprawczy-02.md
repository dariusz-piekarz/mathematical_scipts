# GLR-10 — drugi, sceptyczny audyt naprawczy

Wejście: 837cb9f1bc091907ab2daec67ddd0e61395eaa72, blob 7fbf68ab0b3808f631739ebd5ebc91e2cbf756aa.

- Bez odwracalności macierzy dodatni czynnik polarny może mieć zero w widmie i nie ma logarytmu tego typu. Dla A=diag(1,0) wybór ortogonalnego czynnika nie jest jednoznaczny. Tezy ograniczono poprawnie do grupy macierzy odwracalnych.
- Wielokrotne wartości własne same nie pozwalają wybierać gładkiej bazy własnej, ale wzór z rezolwentą nie korzysta z takiego wyboru. Dodatnia granica dolna widma jest lokalna, więc nie wymaga jednolitego ograniczenia na całym stożku.
- W KAK przekątna jest jednoznaczna nawet przy wielokrotnych wartościach osobliwych, ale czynniki w K wtedy wyraźnie nie są. Zbiór A₊ jest komorą uporządkowanych przekątnych, nie grupą (dla n>1 odwrotność nieuporządkowanej już kolejności nie zachowuje). Doprecyzowano to w tekście.
- W O(p,q) warunek det = 1 nie opisuje automatycznie całej składowej jedynki, a w O(p,q) i U(p,q) argument jest dla pełnej grupy zachowującej formę. Nie przenosimy bez dowodu KAK na węższe składowe. SVD stosuje się też przy p≠q i zerowych wartościach osobliwych; doprecyzowano, że parametry bloku mogą być zerowe.
- W KAN sortowanie przekątnej jest niedozwolone w ramach żądanej jednoznaczności. Test: diag(1/2,2) ma w QR część A=diag(1/2,2), która nie należy do A₊. Nie przeszkadza to rozkładowi KAK, którego przekątną można uporządkować. Dla n=1 wszystkie grupy w KAN są trywialne.
- Przykład SL(2,ℝ) sprawdzono dwoma sposobami: mnożenie trzech macierzy daje zadaną macierz, a dodatnie wartości własne z wielomianu t²−3t+1 są różne od wartości wyprodukowanych przez QR.

Nie wykryto błędnej tezy ani brakującej istotnej hipotezy. Kontrprzykłady pozostają w raporcie. Następny etap: E3/DG-01.

Źródło po doprecyzowaniu: 555917fe7777d71f3cf294224157ec8843d36453.
