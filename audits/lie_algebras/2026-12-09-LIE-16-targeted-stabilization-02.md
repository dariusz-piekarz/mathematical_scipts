# LIE-16 — domknięcie pierwszej i części drugiej stabilizacji (09.12.2026)

Migawka 9700001d85a61dccd4623f89f94bc17ce0e7be02. Źródło 9793ceb246e39d2fc84d3871cc2bfc6ab328acb6. Odczyt AGENTS.md i aktualnych standardów, planu, M/E i inwentaryzacji: przydział LIE-owner zgodny. Wszystkie 9 zależności z raportu naprawczego zgodne, skrypt DIM-01/02 057e6c737afe0a63f24ba63f3c7808dedcba0192 bez zmian. Porównanie z e4befd1029e980fda8e9ebdaf2c4c0afa1e43ee0: różnice wyłącznie w wierszach 7, 11, 138, 150, 160, cztery bloki proof i przykład A1/A2 identyczne. 25/25 jawnych celów ref odnaleziono dokładnie raz w sprawdzonych źródłach, 9 etykiet. Nie jest to globalna walidacja resolvera.

## Pierwszy czysty odczyt zmienionych jednostek

| Wiersze | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| 5–11 | PASS | PASS | Obraz Z w K wskazany przed nierównościami, charakterystyka zero daje jednoznaczną identyfikację. Waga najwyższa związana przy definicji charakteru; E i P nie utożsamiają całego h* z przestrzenią rzeczywistą. Forma na kracie i jej rozszerzenie z LIE-15 zgodne; alternant i grupa Weyla określone przed użyciem. |
| 136–156 B2 | PASS | PASS | Lokalna algebra i maksymalna toralna, baza krótkiego i długiego korzenia ustalona; oznaczenia wag odziedziczone z kontekstu. Tabela zawiera kwadraty długości; wyprowadzenie wzoru h_beta przed przeskalowaniem i skracanie wspólnej skali uzasadniają zastosowanie przy dowolnym rank-two. Czynniki licznika i mianownika jawne, a,b nieujemne całkowite. Najwyższy korzeń i identyfikacja dołączonej korzystają z prostoty i klasyfikacji; DIM-02 zachowane. |
| 158–181 G2 | PASS | PASS | Analogiczny lokalny kontekst określony bez odwołania do algebry B2. Wzór na h_beta rzeczywiście obejmuje G2; model korzeni z LIE-01 ma tę samą kolejność krótkiego i długiego. Tabela i przejście do iloczynu wyjaśnione, identyfikacja dołączonej przez najwyższy korzeń i prostotę poprawna; DIM-02 zachowane. |

Pierwsza stabilizacja teorii 12/12, przykładów 3/3. Nie jest to drugi odczyt powyższych trzech jednostek.

## Druga stabilizacja wcześniej czysto odczytanej teorii (11/12)

| Wiersze | R3 | S3 | Kontrola |
|---|---|---|---|
| 15–21 | PASS | PASS | Rozszerzenie na bazie formalnej jednoznaczne także dla F=0 i v=0. Parametry v,t niezależne, N skończone. |
| 22–26 | PASS | PASS | Liniowość i zgodność na monomach dają homomorfizm z jedynką; charakter ma skończony nośnik, wymiar jako liczba całkowita; analityczność w całej R. |
| 28–40 | PASS | PASS | Brak zbędnej hipotezy regularności; obie strony mają sens dla wszystkich wag i t=0. rho w P. |
| 41–52 | PASS | PASS | Inwersja skończonej grupy daje zmianę indeksu bijektywną, znak wyznacznika i symetria formy zachowane. Tożsamość mianownika użyta w pierścieniu grupowym, a nie w ciele ułamków. |
| 54–67 | PASS | PASS | Ścisła dominacja jest konieczna w tym sformułowaniu; indeks k całkowity, potęga zerowa określona. |
| 68–80 | PASS | PASS | Dodatniość b_alpha z dodatnich kombinacji prostych; skończona liczba czynników ma proste zera, czynnik wykładniczy nie znika. Przedłużenie ilorazu analityczne i niezerowe w 0; porównanie współczynników z sumy skończonej daje momenty z czynnikiem N!. |
| 84–94 | PASS | PASS | Każda waga dominująca całkowita, w tym 0 i wagi na ścianach; rho ściśle dominująca, mianowniki niezerowe. |
| 95–108 | PASS | PASS | Najpierw specjalizacja tożsamości w Z[P], potem dzielenie dla t różnego od zera. Granice obu znormalizowanych alternantów istnieją, mianownik dodatni; wymierność parowań i zgodność na bazie wymiernej uzasadniają drugą postać bez rozszerzenia K do R. |
| 110–119 | PASS | PASS | Wielomian formalny odróżniony od wartości, stopień z niezerowych współczynników liniowych; stopień 0 gdy lambda=0. |
| 120–122 | PASS | PASS | m nieujemne całkowite gwarantuje m lambda w P_+; dodatnie mianowniki, brak anulowania wyrazów wiodących, stałe czynniki równe 1; wymierność z LIE-15. |
| 183 | PASS | PASS | Równe wymiary dwóch nieizomorficznych modułów A2 wynikają z uprzednio ustalonych wartości i jednoznaczności klasyfikacji, nie z nieuzasadnionej identyfikacji wag. |

Druga stabilizacja 11/12 teorii (4/4 dowodów). Pozostaje drugi odczyt kontekstu 5–11 i sceptyczny odbiór teorii. Pokrycie R3/S3 15/15 po pierwszym czystym odczycie, ostateczna DK-01 otwarta do odbioru. Nie zmieniono TeX, nie powtórzono regresji DIM-01/02, bez wykonawczego P2, CI/PDF, manifestu i formalnego awansu. Sceptyczny odczyt A1/A2 dokumentowany osobno.
