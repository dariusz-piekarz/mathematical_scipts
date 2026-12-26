# OP-10 — statyczne porównanie dwóch widm

Baza 9eb0334f5204b03513a54d3dd73288fe57a2a275. Rozdział OP-10: blob przed zmianą 1c05f84b9dd3da115a1778365c8745cd7b00765c, po zmianie 415de2c5106fb9e10686b157f53c256d4dca3b22. Jeden rysunek TikZ z opisem bezpośrednio po przykładzie ex:op10-diagonal-essential, zestawiony z poprzednim przykładem ex:op10-multiplication-continuous. Bez zmian dowodów, odsyłaczy i liczników.

- Operator mnożenia: pełny odcinek [0,1] z domkniętymi końcami, widmo ciągłe i brak wartości własnych.
- Operator diagonalny: sześć punktów o rzeczywistych współrzędnych 1/n, pozostałe wskazane wielokropkiem, bez połączenia ich odcinkiem. Wyróżnione zero to granica ciągu i punkt widma ciągłego, nie wartość własna. Trzy zdania pod ilustracją zachowują sens niezależnie od kolorów i rozmiaru.

**Odbiór techniczny:** dwukrotny pdfLaTeX dla OP-10 ze wspólną preambułą książki, bez przepełnień; wizualnie zweryfikowano stronę 5 z ilustracją i opisem. W składzie pojedynczego rozdziału niedostępne są wyłącznie odsyłacze do pozostałych rozdziałów. SHA-256 PDF dcc7434038dee935f54593e526e6148d3d7c63465afc12c4f922f039695ad635. Rzeczywisty renderer TikZ przygotował obraz 591 × 301 px (identyfikator rysunku 917b9d2203f173d16920669b83d2ed0250548988bd1b25945fd39c13dd7f9300); w Chromium przy 320, 412 i 1024 px Reader pobrał właściwy obraz i umieścił go między przykładem a opisem. Test renderera i test odsyłaczy między tomami zaliczone. Bez ponawiania globalnego CI i niezmienionych dowodów.
