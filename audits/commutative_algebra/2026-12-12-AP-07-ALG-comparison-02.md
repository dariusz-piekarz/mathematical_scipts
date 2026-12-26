# AP-07 — porównanie ALG-01/03/04/15 i konsolidacja szkicu (partia 02)

AP-owner; wyłącznie nieaktywny szkic. Porównano następujące źródła i istotne jednostki:

| Źródło | Blob | Decyzja |
|---|---|---|
| ALG-01 | da7675e758248f007579117ca24aac2ca5d0e860 | w. 856–929: trzy lematy o skończoności i całkowitości, włączone przez mocniejszy rdzeń AA-24 i osobny lemat o podpierścieniu ciała |
| ALG-03 | 0c592cd50458d9d4b24101e242012de536a46bf3 | w. 411–513: definicja normalności odpowiada AP-07; normalizacja ostrza i węzła pozostaje geometrycznym zastosowaniem, algebraiczny przykład ostrza z AA-24 i ALG-04 do AP-09 |
| ALG-04 | 9e933296573b0d0bba354304302295250625f8bf | w. 553–694, 931–1056: ogólniejsze kryterium AA-24 zachowuje także pierścienie z dzielnikami zera, przypadek pierścienia zerowego, rachunek lokalizacji i ilorazu; nie dublować dowodów |
| ALG-15 | 5a42d552294d3f1057a226698d576a5c1132b152 | w. 637–759, 1142–1167: lokalny charakter normalności, UFD i przecięcie lokalizacji wysokości jeden rozpatrzyć w AP-17; geometria schematów i dywizory zostają w ALG-15 |

## Projekt przekierowań (nieaktywny)

| Historyczny cel | Przyszły cel |
|---|---|
| ALG-01::lem:integral-finite | AP-07::aa:tw:integral-finite-type-finite-module |
| ALG-01::lem:determinant-integral | AP-07::aa:tw:integral-finite-type-finite-module |
| ALG-01::lem:field-integral | AP-07::lem:field-integral |
| ALG-04::tw:integrality-module | AP-07::aa:lem:integrality-determinant |
| ALG-04::lem:integral-field | AP-07::lem:field-integral |
| ALG-04::tw:lying-over | AP-07::aa:tw:integral-lying-over |
| ALG-04::tw:incomparability | AP-07::aa:tw:integral-incomparability |
| ALG-04::tw:going-up | AP-07::aa:tw:integral-going-up |

Osiem celów historycznych, sześć różnych celów docelowych. Wszelkie odsyłacze do historycznych sekcji mieszanych (sec:integral, subsec:going-up) pozostają do rozliczenia przy migracji: nie przekierowywać automatycznie całej sekcji zawierającej inne wyniki. Wniosek wn:dim-integral i prz:normalizacja-ostrza należą do przyszłego AP-09. Nie zmieniano aktywnych aliasów ani importerów.

## Zmiana szkicu

Commit 6813658569efc4b3c9d4ac1342c9398d67f61e21, blob adeef151af9d2e28504ff6c4284dda7093ba17f9 (poprzedni ef811d456241789cbb2737ca9a2dd042b9b2983f).
- Zachowano wszystkie 18 etykiet rdzenia AA-24; dodano historyczną lem:field-integral z ALG-01, doprecyzowano wspólną jedynkę, indeksy i przypadek stopnia 1.
- W lemacie o maksymalności pierwszą implikację zastąpiono jawnym zastosowaniem wydzielonego lematu; druga implikacja bez zmian. Uzupełniono definicję macierzy dołączonej i uzasadnienie tożsamości adj(D)D=det(D)I w historycznym argumencie wyznacznikowym.
- W definicji domknięcia całkowitego doprecyzowano oznaczenie ciała ułamków i równoważny termin normalna.
- 637 wierszy, 19 etykiet, 9 dowodów, 7 historycznych przykładów, 13/13 lokalnych ref; stos środowisk zbilansowany; odczyt po zapisie identyczny. Dotychczasowy kwalifikowany cel AP-02 pozostaje bez zmian.
- Brak nowych przykładów i modyfikacji aktywnych AA/ALG/AP. Nie jest to formalny audyt DK-01, E3/DG-01 ani wykonawczy resolver. Nie nadawano statusów. Odbiory historyczne trzeba przyporządkować do aktualnych jednostek oraz rozliczyć zmienione fragmenty, a nie powtarzać niezmienione dowody.

Następnie AP-07: domknąć mapę pokrycia (w tym nieetykietowane przypomnienia, odsyłacz do tensora z AA-18, historyczne bloby i ewentualny brak twierdzenia going-down); nowy materiał poza uzgodnioną migracją pozostaje propozycją. Wykonać lokalny audyt naprawczy zmienionych jednostek oraz przygotować mapę importerów przed aktywacją. Bez zmiany aktywnego AA/ALG przed przekazaniem zakresu.
