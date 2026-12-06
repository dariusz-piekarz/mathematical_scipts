# OP10 — pierwsza stabilizacja aktualnego bloba, 04.12.2026

Względem raportu e392edb źródło zmieniło się w 8e0f2c7315e0dc9dff1b96c78f355a0b706027a5. Porównano wszystkie 469 wierszy: jedyna różnica to wiersz 356, gdzie przy odwracalności przesunięcia poza domkniętym dyskiem przywrócono jawny odsyłacz do lem:op09-neumann. Stary blob 456ea6db78f2995f70f5a845abab61d52669d71c, aktualny 9544b6be77b65cd4072dd9bb5d57aca3f82c59bd.

Kontrola matematyczna: nowy odsyłacz jest poprawny, ponieważ S jest izometrią i dla |lambda|>1 norma S/lambda jest mniejsza od jedności; faktoryzacja T-lambda I przez niezerowy skalar i I-S/lambda pozwala użyć szeregu Neumanna. Ponownie przejrzano rozkład widm, kryterium gęstości obrazu, minimalny moduł i dowód brzegu widma z OP09, rozwinięcia iloczynów operatora normalnego, algebrę ilorazową i normę jednostki, oba kierunki kryterium Weyla (w tym domkniętość sumy z podprzestrzenią skończenie wymiarową). Sprawdzono przykłady: przesunięcie (indeks -1 w dysku i reszta 2/n w normie kwadratowej na okręgu), mnożenie przez t (dodatnie miary także na końcach), diagonalny Te_n=e_n/n (dokładny obraz e_k^perp, indeks zero, ciąg Weyla dla zera). Żadna wypowiedź, hipoteza ani rachunek nie zmieniły się względem poprzedniej kontroli. Nie wykryto nowej usterki matematycznej.

Kontrola statyczna aktualnego źródła: 12 unikalnych etykiet, 16 wystąpień ref, wszystkie cele istnieją w OP04/05/09/10, bilans środowisk poprawny. Alias AF31 ex:unilateral-shift31 wskazuje istniejącą etykietę ex:op10-unilateral-shift. Materiał archiwalny sprawdzony wcześniej, zmiana go nie narusza.

CI na rewizji 8e0f2c7:
- książka OP 46369646943 success,
- migracja AF31 46369647028 success,
- terminologia 46369646940 success,
- aplikacja 46369646976 success.
AM1/AM2 pominięte. Artefakt książki 15353533440 dostępny, ale nie wykonano jeszcze kontroli wizualnej tej rewizji.

Zgodnie z wymogiem dwóch czystych przebiegów na identycznym blobie aktualny licznik 1/2. Następnie drugi przebieg i wizualna kontrola PDF. Zależność pośrednia od CA przez OP09 pozostaje otwarta w planie 30f67f9. Nie zmieniano źródeł LaTeX ani nie uruchamiano nowej kompilacji.
