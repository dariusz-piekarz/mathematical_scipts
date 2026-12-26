# AGRF-03 — odbiór kandydata: drzewa BST

Kandydat nieaktywny. Źródło końcowe: `6e7678b1dfbe07d1d0296bd2af8354b2e8f4b497`.
GW-02 historyczny `ae23508283ebbb2214c7e2bb64bddcf4824cc68d`;
fragment BST `af006461bc3902efbc12e7f4a1c76bf3fecaf5a3`.
Zachowano wszystkie historyczne dowody (6), przykład,
dwa rysunki TikZ oraz etykiety, przekształcono trzy podsekcje
w rozdział z sekcjami. Dodano dwie sekcje, dwa dowody,
wykonywalny listing, jeden odsyłacz do ukorzenionych drzew.
Razem 8 dowodów, 17 etykiet. Interaktywny gw_bst.html
(kotwica sec:tg-bst) pozostaje do migracji rejestru.

Historyczna podstawa M/DG01/E3/R3/S3:
`2026-12-24-GW-02-ponowny-pelny-audyt.md`.
M1 delty: ścisły porządek, brak zmiany przy duplikacie,
wyszukiwanie i zwracany korzeń, indukcja dla poddrzew:
przypadek pusty, nierówność, równość, zastąpienie dzieckiem,
następnik z prawego poddrzewa. Zmiana korzenia propaguje się
do pola rodzica lub zmiennej z korzeniem całego drzewa.
Koszt uwzględnia dwa przebiegi ścieżki do następnika.
Ograniczenia wysokości: liczba wierzchołków na każdym
poziomie, suma geometryczna, najdłuższa ścieżka; osiągalność
dla wszystkich n przez przypisanie kluczy w inorder.

M2 delty: brak klucza i puste drzewo, bezpośredni następnik,
następnik z prawym dzieckiem, usunięcie korzenia,
zachowanie wartości kluczy i rozróżnienie klucza od
identyczności wierzchołka. Wstawienie duplikatu nie
zmienia wartości. Nie zakładamy stałoczasowego kopiowania
arbitralnie dużych obiektów. Ograniczenia wysokości przy n=1;
łańcuch i wypełnianie poziomów. Testy wykonują dosłowny listing.

DG-01 dwa przejścia: dziedzina kluczy, ścisły porządek,
None, wynik procedur wskazujący korzeń (może być None),
założenia porównania/referencji, wysokość, zakres i pamięć
oraz praktyczne ograniczenie głębokości rekurencji.
E3/R3/S3: sprawdzono przykład usunięć i diagramy rotacji,
spójność historycznych dowodów i etykiet oraz nowe odsyłacze,
zapis klucz--wartość, polski język matematyczny. Rozdział
bez całek. Nie zmieniano aktywnego GW.

Test `test_agrf03_bst.py`: 5039 pojedynczych usunięć po
wszystkich kolejnościach wstawiania do 6 kluczy, 618 par
pełnych kolejności wstawiania/usuwania do 4 kluczy,
5000 mieszanych operacji (dane klucz--wartość, brak klucza,
duplikat, własność BST, sprawdzenie acykliczności i wyniku
z niezależnym słownikiem); zachowanie dowodów/rysunków/etykiet
PASS. Odrębny test istniejącego HTML z dokładnego bloba
`f1126f3b077c49f57f1d37ab6873813b9107ca30`: 150 porównań
silnika interaktywnego BST ze zbiorem wzorcowym PASS.

Podgląd 27 stron kumulacyjnie; SHA256
`15b9949a9d7e2e29725f89f4879351f6bb8554f530b15a13aa8206e5f5fe1589`.
Nowe strony, spis, rysunki i listing przejrzane wizualnie,
końcowy log bez ostrzeżeń. Lokalna mapa fontu latxfont
dodana wyłącznie w tymczasowej konfiguracji kompilacji.
Rejestracja i CI produkcyjne po pełnym podziale.
