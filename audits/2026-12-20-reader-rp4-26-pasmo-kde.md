# RP4-26 — szerokość pasma w estymacji jądrowej

Baza prac: b4d06aaff5e00bad486609c3634e54970b6e4632; blob rozdziału: 984112e2c4c68ddd593ee98b47c7e961dd2d6d41. Jeden wykres po uwadze „KDE przy granicy nośnika”, w której ostatnie zdanie mówi o zbyt małym i zbyt dużym paśmie. Ilustracja nie dotyczy korekty brzegowej: rozkład mieszaniny ma nośnik ℝ. Nie zmieniano LaTeX-u, numeracji i dotychczasowych rysunków.

Symulacja to jedna ustalona próba 64 wartości z równomiernie ważonej mieszaniny N(−1,6; 0,52²) i N(1,6; 0,52²), odtworzona z ziarna 2026. Znaczniki próbki i prawdziwa gęstość modelu są stałe. Suwak h zmienia wyłącznie wariancję jąder wokół obserwacji: każda ze składowych średniej jest gęstością N(Xᵢ,h²), a współczynnik normalizujący wynosi 1/(n h √(2π)). Pole na całej ℝ jest równe 1; na skończonym oknie może brakować masy ogonów i nie stosuje się ponownej normalizacji.

Na wyświetlanej siatce ta próba daje osiem lokalnych maksimów przy h = 0,10, dwa przy h = 0,45 i jedno przy h = 2,50. Nie oznacza to optymalności h = 0,45 ani że liczba maksimów dla dowolnej próby musi zmieniać się tak samo. Osie są stałe, aby porównać wysokości i stopień wygładzenia.

Odbiór zakresowy: wszystkie 49 stanów i 32 389 wartości estymaty sprawdzone niezależną sumą w Pythonie, pole na widocznym oknie porównano z różnicą dystrybuant Gaussa. Sprawdzono zgodność próby, gęstości odniesienia, nieujemność i trzy kontrastowe przykłady. Chromium 320/412/1024 px: właściwa kotwica, osadzenie w ramce Reader, skrajne i domyślne wartości suwaka, stałe osie i domknięcie karty. Zakresowe testy RP IV i rejestracji zasobów zaliczone. Bez ponawiania PDF i globalnego audytu matematycznego.
