# AA-47 — audyt przykładów i kontrprzykładów (29.11.2026)

Zakres: wyłącznie przykłady i obliczenia pełniące ich funkcję. Przeczytano całe źródło rozdziału i rozbudowano wszystkie 7 jawnych przykładów. Zachowano etykiety, zakres rozdziału i istniejące twierdzenia. 

- Źródło przed poprawką: `1890492adea6acec062972a621b75b00636a6916`.
- Źródło po poprawce: `67ee361c06be965c8241e670b9c52a4262668144`.
- Commit poprawek: `fb5f52fdae3911bfe552278d28328b01d2d66d5e`.

| Przykład | Zakres poprawki |
|---|---|
| hermite-example | Wyznaczenie współczynnika części głównej, różniczkowanie, residuum, dziedzina logarytmu. |
| rt-example | Hipotezy, wyznacznik Sylvestera, oba NWD, odtworzenie ułamków, powtórzone residuum. |
| risch-e-success | Porównanie współczynników, jedyność części wielomianowej, weryfikacja funkcji pierwotnej, negatywny przypadek bieguna prostego. |
| risch-gauss-decision | Hipotezy kryterium, wykluczenie biegunów, porównanie stopni, przypadek zerowy. |
| kovacic-polynomial-success | Obie możliwości omega i n, układ na P, bezpośrednia weryfikacja dwóch rozwiązań. |
| kovacic-quadratic-example | Odrębny argument przy nieskończoności dla niewielomianowego q, stopień algebraiczny, pełny rachunek Riccatiego i wybór gałęzi. |
| kovacic-airy | Rozdzielenie testu wymiernego i silniejszego wcześniejszego twierdzenia. |

Kontrola po zapisie: 7/7 środowisk przykładów, bilans środowisk LaTeX poprawny, etykiety zachowane. Osiem niezależnych testów symbolicznych SymPy przeszło: redukcja Hermite'a, dwie wypadkowe Rothsteina–Tragera, odtworzenie ułamków, przykład Rischa, dwa rozwiązania Kovacica oraz kwadratowy przypadek Riccatiego.

Nie wykonano kompilacji całej książki, inspekcji PDF ani nie potwierdzono CI dla poprawionego źródła. Nie wykonano jeszcze pełnego niezależnego audytu redakcyjno-matematycznego wszystkich przykładów. Status pozostaje E1 (pierwsza rozbudowa wykonana, odbiór otwarty); nie oznacza, że wszystkie pierwotne braki są nadal obecne. Kolejny krok: kontrola końcowa i PDF/CI. Nie zmieniano ogólnego statusu audytu rozdziału.
