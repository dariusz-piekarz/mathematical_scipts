# GMK-07–08 — przegląd i odbiór lokalny

Baza: `fa0ab5d6dbea2ecf1576b2217b5b5d31d8065ff9`. Zmiany tylko w nowym zakresie, ze sprawdzeniem potrzebnych odsyłaczy do GMK-03, GMK-05 i GMK-06.

## GMK-07
- Odczyt naprawczy: rozpisano trzy położenia spodka, z odjęciem pól zamiast użycia ujemnej wysokości. Dowód twierdzenia sinusów obejmuje średnicę jako bok, pokrywanie się wierzchołka z przeciwległym końcem średnicy i kąty uzupełniające się do 180°. Rysunek pola okręgu dopisanego pokazuje oba podziały tego samego czworokąta.
- E3/DG-01: każdy wzór ma wskazaną podstawę i wysokość, wspólne oznaczenia wprowadzono na początku, sinus i cosinus zdefiniowano przed użyciem. Przykłady 13–14–15 oraz 5–8 i 120° sprawdzono wprost.
- R3/S3: dodatniość boków, pól i mianowników wynika z niewspółliniowości oraz ostrych nierówności. Pole prostokąta jest jawnie założeniem normalizującym. Wersja współrzędnościowa wymaga osi prostopadłych o tej samej jednostce.

## GMK-08
- Odczyt naprawczy: Ceva wewnętrzna — dwa kierunki i jednoznaczność punktu podziału; Menelaos — osobno znaki i wykluczenie równoległej do AB; Ceva skierowana — jawne rozróżnienie sumy współczynników 0 i 1. Poprawiono konfigurację rysunku Menelaosa, tak by F faktycznie leżał na przedłużeniu AB.
- E3/DG-01: stosunek kwadratów dla symediany wynika z dwóch wyrażeń na stosunek pól; punkt Lemoine’a wynika z dodatniej wersji twierdzenia Cevy. Rysunki odpowiadają wskazanym krokom, a przypadek równoległy ma jawny przykład.
- R3/S3: D,E,F nie są końcami odpowiednich boków; długości skierowane mają określony kierunek. W konfiguracji Eulera zaznaczono możliwy zbieg środków; przy okręgu dziewięciu punktów — pokrywanie się punktów, w szczególności spodka i końca średnicy.

## Odbiór techniczny
- Niezależny rachunek numeryczny na 337 niewspółliniowych trójkątach: wzór Herona, odległości ekscentrum od trzech prostych boków, prosta Eulera i wszystkie dziewięć punktów.
- Indeks lokalny: 64/64 odsyłaczy, 0 duplikatów etykiet, 0 ostrzeżeń parsera.
- Podgląd: 68 stron, początki GMK-07 i GMK-08 odpowiednio na s. 59 i 64, trzy przebiegi pdflatex, bez ostrzeżeń i przepełnień. Obejrzano nowe strony i rysunki. Bez uruchamiania CI niezwiązanych skryptów i bez odbioru produkcyjnego.
