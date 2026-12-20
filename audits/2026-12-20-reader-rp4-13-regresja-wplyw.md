# RP4-13 — wpływ pojedynczej obserwacji w regresji

Zakres zatwierdzony: jeden wykres Reader, bez edycji LaTeX-u, renumeracji ani nowego przykładu w skrypcie. Baza prac: 854656ec0561b7d332e78bc057c697efa9d850fb; blob rozdziału: 6cadff2430a9a32c6883caf71bfcd8031acc02e9. Zasób `rp4_13_regression_influence.html` jest osadzony po stwierdzeniu „Dlaczego obserwacje skrajne mogą mieć małe reszty?”. Punkty odpowiadają ośmiu obserwacjom z istniejącego laboratorium tego rozdziału.

**Odczyt matematyczny ilustracji:** dwie proste MNK z wyrazem wolnym są dopasowane przed i po dodaniu punktu. Dla czasu t nowego punktu suwak odchylenia e₀ określa y = ŷ₀(t) + e₀. Reszta e₁ = y − ŷ₁(t) i dźwignia h dotyczą dopasowania z dziewięcioma obserwacjami. Wzór na przekątną rzutowania wynika z ortogonalności kolumn 1 oraz tᵢ − średnia(t): h = 1/9 + (t − średnia(t))² / Σᵢ(tᵢ − średnia(t))², ze średnią i sumą dla wszystkich dziewięciu punktów. Kolumny mają pełny rząd dla każdego położenia, ponieważ osiem punktów ze stałej próby ma różne czasy. Dla danych z dodanym punktem o y = ŷ₀(t) wektor starego dopasowania nadal spełnia równania normalne i jest jedynym rozwiązaniem. Zmiana y o e₀ zmienia włączoną wartość dopasowaną o h e₀, więc e₁ = (1−h)e₀.

- t = 4,5 i e₀ = 4: h = 1/9, reszta po dopasowaniu ≈ 3,556, nachylenie bez zmiany, przesunięcie prostej o 4/9.
- t = 14 i e₀ = 0: h ≈ 0,695, obie proste pokrywają się.
- t = 14 i e₀ = 4: ta sama dźwignia, reszta po dopasowaniu ≈ 1,222, nachylenie rośnie z 0,58333 do 0,85970. Przeciwny znak e₀ odwraca kierunek zmiany nachylenia.

**Odbiór zakresowy:** 1 089 stanów suwaków porównanych z niezależnym rozwiązaniem równań normalnych i przekątną macierzy H. Sprawdzono niezmienność próby bazowej, ustalone granice osi, pomiar reszt, dźwigni i zmiany współczynników. Testy RP IV i rejestracji zasobów zaliczone. Chromium 320/412/1024 px: położenie po właściwym bloku, osadzenie w ramce, sześć stanów kontrolek i domknięcie karty; sprawdzono również tytuł, podpisy osi i legendę. Nie zmieniano formalnych statusów matematycznych rozdziału ani nie uruchamiano kompilacji PDF.
