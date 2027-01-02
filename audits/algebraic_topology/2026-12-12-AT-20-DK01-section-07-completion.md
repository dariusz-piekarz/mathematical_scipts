# AT-20 — DK-01 sekcja 7, domknięcie merytoryczne (12.12.2026)

Właściciel AT, przydział 7ef1dbf. Blob 18a0a51e86db264a073cc04f150ba42eced03960 -> 07811ccb0552af09a0a839111aca77074c4247d0, commit źródłowy 5ba45b425496a00fc4ef44e0f7ef75dc68d5dd86. Jednorazowy lokalny odczyt napraw kompletności zgodnie z AGENTS.md §5.1; historyczne E3/DG-01 oraz dowody sekcji 1–6 zachowane.

| Jednostka (sekcja 7) | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Morse i charakterystyka Eulera | PASS | PASS | Zwarta gładka rozmaitość bez brzegu, n>=0, para Morse'a–Smale'a, skończony Crit, indeks i krotności, liczby m_k i b_k, zakres sum; zastosowanie AT-19 i grupowanie według indeksu, bez utożsamiania rang kompleksu z liczbami Bettiego. |
| Liczba Lefschetza identyczności | PASS | PASS | Typ identyczności, homologia nad Q, skończone wymiary, ślady równe b_k. |
| Poincaré–Hopf | PASS | PASS | Dodatkowa orientacja zgodnie z kanonicznym twierdzeniem AT-11, gładkie pole jako przekrój, izolowane zera (także brak), domknięty dyskretny zbiór zwarty skończony; definicja indeksu i zakres sumy. |
| Indeks gradientu | PASS | PASS | Dodatnio określona metryka, gradient znika dokładnie przy df=0; różniczkowanie współrzędnościowego wzoru w zerze, zanik wyrazów od pochodnej metryki, hesjan nieosobliwy, znak wyznacznika i wymiar zero. To lokalne uzupełnienie związku już omawianych indeksów, nie nowy samodzielny wynik ani przykład. |
| Ograniczenia formuły indeksowej | PASS | PASS | Identyczność w dodatnim wymiarze nie ma izolowanych punktów stałych; rozróżnienie znaku zaburzenia i redukcji zer osobliwych w AT-22; osobno wymiar zero i zbiór pusty. |

Odczyt po zapisie: prefiks sekcji 1–6 i końcowy komentarz źródłowy znakowo identyczne z aa8791e6ee1244d1c0ac701bf7d3cf0616f2ad9f. Zachowano 7 etykiet, 7 sekcji, 6 dowodów i 5 przykładów; w sekcji 7 klamry 27/27. Nowe cele odsyłaczy sprawdzone źródłowo: AT-11 def:at-vector-zero-index, thm:poincare-hopf-16; AT-22 lem:field-fixed-v11, cor:PH-closed-v11. AT-19 thm:morse-inequalities-v10 zachowany. Są to odsyłacze tematyczne do AT-22, nie zależność dowodu Lefschetza od Poincarégo–Hopfa.

Potwierdzono zgodność wszystkich dziewięciu zapisanych blobów zależności z raportem sekcji 6 (AT-03/04/05/06/08/11/19, AA-17, DG-03); dodatkowy AT-22 14986c49843663792c43813c09a119144b354e4e. Pokrycie 2068/2068 wierszy (w konwencji split z końcowym pustym wierszem), 7/7 sekcji, 6/6 dowodów, 5/5 przykładów, jeden opis interaktywny i dwa rysunki (źródłowo). Globalny lokalny DK-01 AT 21/37 merytorycznie na podstawie poprzedniego 20/37. Nie powtarzano stabilizacji ani obliczeń przykładów. Ręczna rewalidacja i statyczna kontrola, nie wykonane CLI. CI/PDF, archiwa, wykonawcze walidatory, resolver i przeglądarka otwarte. Formalne statusy historyczne zachowane, nie przypisano wcześniejszych PASS nowemu blobowi.

Następnie: AT-20 — preflight i odbiór techniczny właściwego zakresu i zależności, wykorzystanie zgodnych przebiegów, bez ponawiania audytów matematycznych; następnie przekazanie do centralnego odbioru i zwolnienie przydziału. Wspólne bramki rozlicza koordynator centralny według AGENTS §2.1–2.2.
