# AA-47 — kontrola po rozbudowie przykładów

Data: 29.11.2026. Sprawdzony blob: `67ee361c06be965c8241e670b9c52a4262668144` (commit źródła `fb5f52fdae3911bfe552278d28328b01d2d66d5e`). Zakres: wyłącznie przykłady i kontrprzykłady, nie pełny audyt dowodów.

Ponownie przeczytano 7/7 przykładów po odczycie źródła z GitHuba. Nie stwierdzono nowych luk w ich argumentacji. Kontrola odwołań do AA-45 i AA-46 potwierdziła hipotezy lematu o wykładniczej wielomianu, kryterium hiperwykładniczego (bez nowych stałych) i zakres twierdzenia o równaniu Airy'ego. Sprawdzono także rozróżnienie wielomianowego testu Riccatiego i osobnego argumentu przy nieskończoności dla wymiernego q.

## Rzeczywiście wykonana kontrola symboliczna (Python/SymPy)

| Test | Wynik |
|---|---|
| Pochodna części wymiernej w redukcji Hermite'a | PASS |
| Wypadkowa dla A=1 | PASS |
| Wypadkowa dla A=2x | PASS |
| Odtworzenie funkcji wymiernej z residuów | PASS |
| Różniczkowanie funkcji pierwotnej w przykładzie Rischa | PASS |
| Rozwiązanie z''=(x²+1)z | PASS |
| Rozwiązanie z''=(x²+3)z | PASS |
| Równanie Riccatiego w przypadku kwadratowym | PASS |
| Bezpośrednie sprawdzenie rozwiązania równania liniowego w przypadku kwadratowym | PASS |

9/9 PASS; testy uruchomiono w tej kontroli. Nie zastępują one argumentów wykluczających rozwiązania ani kontroli hipotez. Poprzedni raport deklarował 8/8; niniejszy raport stanowi potwierdzenie faktycznie przeprowadzonych obliczeń.

## Blokada odbioru

Odczyt workflow dla commitu źródła zwrócił wyłącznie dwa pominięte przebiegi AM1/AM2; combined status pusty. Nie potwierdza to kompilacji AA. Lokalny git ls-remote nie powiódł się z powodu braku rozwiązywania nazwy github.com; nie uzyskano pełnego drzewa do kompilacji. PDF nie został sprawdzony. Nie przeprowadzono kontroli przez odrębnego recenzenta; wykonano drugi przebieg kontroli przez asystenta. Nie nadawano E3. Etap: rozbudowa i ponowna kontrola treści wykonane, odbiór PDF/CI i ewentualna niezależna recenzja otwarte. Nie zmieniano źródła rozdziału w tym przebiegu.
