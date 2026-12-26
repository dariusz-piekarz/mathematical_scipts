# RP2-12 — zatrzymanie ruchu Browna na dwóch barierach

Wykres w czytniku po istniejącym zadaniu „Ruina z dwiema granicami w czasie ciągłym”. Źródło LaTeX bez zmian, blob 924a86cc7c7ef257acf683990e91ebc6bc6d9c3f. Baza 40fb62546d200d2acd9b8d40e2b41cfc727c23c4.

- **Rachunek i zakres:** dla \(a,b>0\) szukamy pierwszego wyjścia łamanej aproksymującej \(W\) z \((-a,b)\). Interpolacja w pierwszym odcinku przekraczającym granicę wyznacza jej trafienie bez przeskoku. Po trafieniu trajektoria zatrzymana ma stałą wartość \(-a\) albo \(b\); bez trafienia na \([0,2]\) pokrywa się z wejściem. Przecięcie łamanej nie daje dokładnego czasu trafienia procesu ciągłego, co wykres oznacza wprost. Zmiana barier nie losuje innej ścieżki.
- **Testy:** 361 par barier, równość wartości przed wyjściem, równanie interpolacji i stała po trafieniu. Chromium 1024 i 412 px: dokładna kotwica zadania, brak duplikatu, oba suwaki, wyjście górą/dołem i brak trafienia, zamknięcie ramki. Testy sąsiednich wykresów RP3-02/03, zasobów i kontraktu przeglądarkowego zaliczone.
- Rozpoznawanie kotwic rozszerzono o środowisko zadania; nie dodano awaryjnego osadzania na końcu. Bez kompilacji PDF i ponawiania odbioru treści matematycznej. Licznik rejestracji po zmianie: 360.
