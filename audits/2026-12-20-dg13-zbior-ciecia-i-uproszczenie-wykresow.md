# DG-13/14: zbiór cięcia płaskiego torusa i uproszczenie wykresów

Punkt wyjścia ITER6: `0304acc37b1da57c20316ae82018887b7975c768`.
Zmiana ograniczona do ilustracji w czytniku. Bloby TeX pozostają bez zmian:
DG-13 `f5709468c5d9b0cf15dd436f8feacd606f147a33`,
DG-14 `9c37b778ec2f2723b6fee36def1ee5a7afc9af15`.

- DG-13, `prz:ciecie-torus`: dla boków 4 i 3 pokazujemy wszystkie
  reprezentanty najbliższe zeru w domkniętym prostokącie i odcinki od zera.
  Minimalizację kwadratu odległości można wykonać osobno w obu
  współrzędnych: poza końcami przedziału jest jedno minimum, na jego
  końcach dwa. Narożniki dają 2 × 2 = 4 odcinki do reprezentantów
  tej samej klasy. Statyczny rysunek i osobny torus obrotowy pozostają.
- DG-13: porównanie łuku i odcinka euklidesowego przeniesiono do widoku
  czterech modeli hiperbolicznych. Na sferze kierunek wielkiego koła
  można zmieniać tylko dla antypod, a przycisk antypody przesuwa suwak
  długości do wartości π.
- DG-14: usunięto drugi wykres nadmiaru i deficytu kątowego
  (wielokąty foremne); pozostało porównanie trójkątów w trzech geometriach.
  Porównanie FLRW zachowuje wszystkie trzy modele, oba panele i normalizację,
  ale nie ma suwaka odczytującego wartości z gotowych krzywych.

Odbiór lokalny: niezależna minimalizacja na kracie dla 4941 położeń i
kontrola utożsamianych brzegów; 9 testów DG i 4 testy zasobów czytnika.
Chromium: kotwica przykładu, przypadki 1/2/4, zakresy klawiaturą i zachowanie
stanu po powiększeniu; osadzenie statycznego FLRW; szerokości 320, 412
i 1024 px. Zweryfikowano też oba sterowania sferą i obecność porównania
z odcinkiem w dysku Poincarégo. Bez kompilacji PDF i bez zmiany statusów
audytu rozdziałów.
