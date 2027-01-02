# RP3-02 — lewostronne sumy Itô w czytniku

Wykres przy lemacie o lewostronnej aproksymacji, w istniejącym przykładzie funkcyjnym \(H_t=W_t^2\), w związku z tożsamością (2.15). Kotwica: lem:step-approx-ito. Źródło LaTeX bez zmian, blob 7630091d11d50ac27097945eaf7cd776f1b91963. Baza f065917512f1e179485e0ceb2e45b24114d88570.

- **Rachunek:** każda waga pochodzi z lewego końca przedziału. Dla czasu pośredniego sumę uzupełnia przyrost do bieżącego czasu, nie do prawego końca przedziału. Zmiana podziału wykorzystuje tę samą realizację i tę samą siatkę bazową. Krzywa odniesienia to \(W_t^3/3-\int_0^t W_s\,ds\) z metodą trapezów na stałej siatce bazowej; jest podpisana jako liczona numerycznie. Końcowa różnica jest błędem względem tej krzywej, nie ścisłym oszacowaniem błędu ani obserwacją monotoniczności.
- **Testy:** jawne sumowanie przyrostów na pełnej siatce bazowej dla 11 podziałów, prawa strona tożsamości (2.15), wartości schodków z lewych końców. Testy RP3-02/03, zasobów i kontraktu przeglądarkowego zaliczone. Chromium 1024 i 412 px: dokładna kotwica, brak duplikatu, wszystkie opcje, niezmienny integrand i odniesienie, aktualizacja sumy oraz zamknięcie ramki.
- Bez ponawiania PDF, audytu rozdziału i pełnego CI aplikacji; treść LaTeX nie zmieniła się. Po zmianie 359 wpisów w rejestrach wykresów czytnika.
