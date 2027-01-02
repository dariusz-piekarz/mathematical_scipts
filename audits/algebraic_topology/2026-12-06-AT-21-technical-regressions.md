# AT-21 — potwierdzenie regresji technicznych (2026-12-06)

Źródło bb002b19ebc2e7ad12bf5e410555a754394c85e4 oraz wszystkie sześć zależności merytorycznych bez zmian względem raportu sceptycznego. Poprzedni raport: 2026-12-06-AT-21-technical-partial.md.

- CI aplikacji 47704421899 na commit d6f09dc11eed616114587c2697c44b5a76a4ad49: logi zadań 146255566402 (Linux) i 146255566670 (Windows) potwierdzają przejście obu modułów testów AT-21–22 i AT-21/DG-17, w tym dwóch naprawionych testów lematu i wygładzenia. W obu pełnych suitach 1419 testów, 30 niepowodzeń zamiast 40; pozostałe niepowodzenia nie należą do tych dwóch modułów. Pełne CI nadal nie jest PASS.
- Ponowna kompilacja AT-21–22 47704421965: PASS, artefakt 16010182314. Bramka notacji i terminologii 47704421944: PASS. Globalny audyt techniczny 47704421948: FAIL.
- Lokalna próba instalacji ipywidgets nie powiodła się (brak dostępnego pakietu). W commit 6a95f83364371533f90dffa03f79408a0b09c7c2 dodano do istniejącego workflow AT-21–22 osobne zadanie z python tools/sync_code_listings.py --check, ukierunkowanymi regresjami i wykonaniem oryginalnego listingu z rzeczywistym FloatSlider i matplotlib w trybie Agg. Test sprawdza aktualizację wszystkich 31 wartości, składowe pola i normalnych, okrąg zer oraz skalę. Wynik nowego zadania niepotwierdzony; nie jest to test przeglądarkowy.
- Nie zmieniono TeX, przykładów ani rysunków. Nie powtarzano stabilizacji merytorycznej.

Formalnie E2 i DG-01 in_progress do potwierdzenia pozostałych wymaganych kontroli. Zachować wcześniejszy odbiór PDF, po potwierdzeniu zgodności wejść kompilacji. Globalne blokady rozdzielić według ich właścicieli, nie zmieniać cudzych źródeł.
