# OP10 — pierwsza czysta stabilizacja po rozbudowie, 30.11.2026

Źródło 456ea6db78f2995f70f5a845abab61d52669d71c, niezmienione od commitu 8234f0a7a6f42ff966f3e5524400f6ea6fe01059. Bez zmian źródła.

Kontrola matematyczna: przy przyjętej rozłącznej konwencji widm punktowego, ciągłego i resztowego ich suma jest całym widmem z twierdzenia o odwzorowaniu otwartym. Konstrukcja funkcjonału na Y+Cu w dowodzie gęstości obrazu jest dobrze określona, ograniczona przez 1/dist(u,Y) i przedłuża się przez Hahna–Banacha; odpowiednik Hilbertowski wynika z dopełnienia ortogonalnego. Charakterystyka przybliżonego widma punktowego korzysta z zupełności obrazu i przestrzeni X; funkcja minimalnego modułu jest 1-lipschitzowska. W dowodzie brzegu widma nowy wniosek OP09 daje właściwy kierunek oszacowania, a normalizacja wektorów rezolwenty prowadzi do reszty co najwyżej 3|lambda_n-lambda|. Dla normalnego T oba rozwinięcia iloczynów B*B i BB* są zgodne z konwencją sprzężenia, a równość jąder wyklucza widmo resztowe. Algebra ilorazowa przez ideał zwartych ma niezerową jednostkę normy jeden w nieskończonym wymiarze, co pozwala stosować OP09; przypadek skończonego wymiaru odrębny. Kryterium Weyla: w kierunku Fredholma rzut na skończenie wymiarowe jądro znika w granicy z Bessela; w kierunku odwrotnym albo jądro ma nieskończony wymiar, albo obraz jest niedomknięty. Dolne oszacowanie na dopełnieniu skończenie wymiarowej podprzestrzeni prowadziłoby do domknięcia obrazu poprzez sumę z podprzestrzenią skończenie wymiarową, sprzeczność. Indukcyjny wybór ortonormalnych wektorów jest uzasadniony.

Przykłady: dla przesunięcia w prawo brak wartości własnych, jądro sprzężonego ma wymiar jeden w otwartym dysku, indeks -1, a na brzegu dwa niezerowe wyrazy reszty dają normę kwadratową 2/n. Dla mnożenia przez t na L²[0,1] zbiory A_n mają dodatnią miarę także na końcach przedziału, a brak wartości własnych i normalność dają widmo ciągłe i istotne [0,1]. Dla operatora diagonalnego Te_n=e_n/n sprawdzono ograniczoność, samosprzężoność, odwrotność poza K, jednowymiarowość jąder, dodatniość delta_k (ogon n>=2k oraz skończona pozostała część), dokładny obraz e_k^perp, indeks zero oraz ciąg Weyla dla zera. Brak nowych usterek matematycznych.

Porównanie z archiwum AF31 59d3d68e2df12d1dca10f266df37b121f5422c16: odtworzono wszystkie rachunki przykładu ex:unilateral-shift31, w tym brak wartości własnych i niegęsty obraz w otwartym dysku; OP10 dodatkowo wyznacza wszystkie rodzaje widma i indeks. Alias FA-31::ex:unilateral-shift31 -> OP-10::ex:op10-unilateral-shift zachowany. Kontrola 15 odsyłaczy i 12 etykiet z poprzedniego przebiegu dotyczy identycznego bloba. Pełny odbiór AF31 wymaga OP12 i OP13.

CI dla commitu źródłowego:
- Mathematical analysis II validation 46368524150: completed/skipped
- Mathematical analysis I validation 46368524163: completed/skipped
- Polish mathematical terminology 46368515289: completed/success
- Operator theory book 46368515266: completed/success
- Mathematical library application checks 46368515203: completed/cancelled
- Operator theory - AF31 migration audit 46368515213: completed/success

Licznik czystych stabilizacji matematycznych 1/2. Nie wykonano kontroli wizualnej PDF ani lokalnej kompilacji; globalny odbiór aplikacji niepotwierdzony. Następnie drugi przebieg i kontrola PDF.
