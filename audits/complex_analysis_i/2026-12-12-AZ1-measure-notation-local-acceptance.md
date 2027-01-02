# AZ I — lokalna rewalidacja notacji miar, 12.12.2026

Przypięty commit 0f82fa8bc9bd5ed07b2af71f07cf7524dc466e47. Zakres: wyłącznie zmienione fragmenty AZ1-12, 19, 20, 21 oraz ich bezpośrednie styki. Nie powtarzano pełnych audytów.

| Rozdział | Aktualny blob | Lokalny wynik |
|---|---|---|
| AZ1-12 | b36432428a832c79b121b0cf027ebef1f5b462b7 | R3/S3 PASS w zakresie zmiany: odtworzenie całego pliku przez dokładnie dwie zamiany różniczek. Fubini stosowany dla miar Lebesgue'a; ciągłość funkcji na przedziałach zapewnia zgodność z całkami Riemanna używanymi przy brzegu. |
| AZ1-19 | d08edb23eb4ac9f8a8e2568b3850f6473bad39bf | R3/S3 PASS w zakresie zmiany: miara obrazowa ma masę 1, długość łuku ma czynnik 2πr; pominięty punkt końcowy ma miarę zero. Przejście biegunowe zachowuje jakobian s, dwie całki względem λ₁ i jawny powrót do całki Riemanna przed różniczkowaniem. |
| AZ1-20 | 1393eb8b87ef2386463e5034baa3a3abf2ec9288 | R3/S3 PASS w zakresie zmiany: miara jednostkowa jest szczególnym przypadkiem AZ1-19; po bloku definicji cały tekst identyczny z poprzednim po odwracalnej zamianie m/dm na μ_T/dμ_T; współczynniki i hipotezy zachowane. Test 29 kwalifikowanych wystąpień, 24 różne cele, 16 lokalnych. |
| AZ1-21 | fdd488a28427a8e59b5ec84d3beeecf999b7c864 | Lokalny odczyt notacji PASS: miara okręgowa zdefiniowana przed użyciem; funkcja półciągła z góry na zwartym okręgu jest mierzalna i ograniczona z góry, całka rozszerzona istnieje; transformacja przez miarę obrazową poprawna, usunięcie końca przedziału nie zmienia całki. Rozdział nadal szkicem, nie oznacza odbioru całej teorii. |

Wszystkie etykiety zachowane; odsyłacze kwalifikowane odpowiednio 33→33, 30→30, 28→29, 6→7. Kopie robocze 12/19/20 zgodne z aktywnymi. Wcześniejsze audyty matematyczne zachowane w niezmienionym zakresie; brak formalnych awansów.

CI 48957477212: oba zadania success, wszystkie 24 zestawy zakresowe, kompilacja i listingi. Artefakt 16609971048 pobrany. PDF 263 strony, SHA256 0cde4677ba09361efb9398737103c7ff3ad1423827503c3cd8d554c14caf4b4a. Pliki AUX i TOC identyczne po przebiegach 2 i 3. W logu ostatniej kompilacji brak dopasowań Overfull, LaTeX Warning, Undefined control sequence i undefined references. Porównanie tekstu stron z odebranym PDF artefaktu 16608203710: 18 zmienionych stron (5, 109, 248–263). Obejrzano miniatury 18/18 i pełniejsze rendery stron 109, 248, 249, 251. Brak zauważonych defektów składu. Nie przeprowadzano ponownego pełnego audytu wizualnego 263 stron; AZ1-21 nie jest drukowany.

Odbiór lokalnej korekty zakończony. Globalne rejestry, archiwa historyczne, produkcyjny resolver i odrębna globalna bramka kontekstowa poza zakresem. Następnie domknięcie sekcji 2 AZ1-21: funkcje wypukłe i obwiednia supremum; sekcja 3: monotoniczność średnich i regularizacja.
