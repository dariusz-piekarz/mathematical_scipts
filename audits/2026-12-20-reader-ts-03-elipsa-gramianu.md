# TS-03 — elipsa osiągalności przy budżecie energii 1

Baza prac: 9e07b476de99bb7ac36f924bcf4a46f1933f7f2d; blob rozdziału: 3e1bde35f7407ad001423fde5c6a577b338cd573. Jeden wykres osadzony po przykładzie „Gramian ciągły w wymiarze dwa” (prz:lin25-gramian). Bez zmian treści LaTeX-u, etykiet i dotychczasowych rysunków.

Dla rzeczywistej wersji przykładu ze stanem początkowym 0 niech M będzie liniowym odwzorowaniem z przestrzeni wejść L²(0,T) do stanu końcowego w ℝ². Wtedy MM* = W_T. Wejście M* W_T⁻¹ x daje stan x i jest prostopadłe do ker M, więc jest rozwiązaniem o najmniejszej normie kwadratowej, równej xᵀW_T⁻¹x. W konsekwencji dla budżetu 1 zbiór osiągalny jest obrazem zamkniętego dysku jednostkowego przez czynnik L spełniający LLᵀ = W_T. Na wykresie zastosowano dolnotrójkątny czynnik o współczynnikach T√T/√3, √(3T)/2 i √T/2. Pole elipsy to πT²/√12.

Przyjęty stan odniesienia (1/2, 0) ma minimalną energię 3/T³. Dla T = 1 wymaga energii 3 i leży poza elipsą; dla T = 2 wystarcza energia 3/8. Graniczny czas przy budżecie 1 to pierwiastek sześcienny z 3. Wykres nie symuluje trajektorii i nie wymaga dodatkowego suwaka energii; stała skala osi zachowuje geometrię.

Odbiór zakresowy: wszystkie 31 położeń suwaka oraz przypadki dokładnie przy granicy sprawdzono względem niezależnie odwróconej macierzy W_T. Punkty brzegu spełniają formę kwadratową równą 1, numeryczne pole zgadza się z π√det W_T. Chromium przy 320, 412 i 1024 px: poprawna kotwica, osadzenie w ramce Reader, pięć nastaw T, brak przycięć i jednakowa skala osi w pikselach, domknięcie karty. Testy rejestracji zasobów, jakości wykresów i HTTP nowego pliku JS zaliczone. Bez ponawiania PDF i globalnego audytu matematycznego.
