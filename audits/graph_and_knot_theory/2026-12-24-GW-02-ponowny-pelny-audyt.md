# GW-02 — pełny ponowny audyt w kolejności planu 65

Podstawa nowego przebiegu: wcześniejsza rozbudowa GW-02 była
przyjęta w commicie 80ab288781737cbb50123724ffdbccf7c949baa8
oraz raporcie 2026-12-24-GW-02-audyt.md. Użytkownik następnie
polecił pełne ponowne audyty każdego rozdziału w kolejności
poszerzonego skryptu. W nowym przebiegu odczytano CAŁOŚĆ źródła
GW-02 po rozbudowie GW-01, nie tylko fragmenty BST.
Rozdział ma 29 dowodów, 11 jawnych przykładów, 39 etykiet,
7 sekcji i 9 podsekcji. Nie zmieniano identyfikatorów ani
ilustracji; drzewa AVL/B/B+ mają własną planowaną jednostkę GW-44.

## M1 — kolejno według treści rozdziału

- §1: charakterystyki drzew, dwa liście, liczba krawędzi i
  krawędzi lasu, minimalna spójność i maksymalna acykliczność;
  w obie strony bijekcja Prüfera, liczba wystąpień etykiety, n=2
  i odtworzenie drzewa w odwrotnym porządku.
- §2: minimalny spójny podgraf, las rozpinający, skrajny
  przypadek grafu zerowego i niezależność składowych.
- §3: jedyność rodzica, różnica poziomów, niezmienniki kolejki BFS
  i etykiet, porządek środkowy, wyszukiwanie/wstawienie,
  następnik/minimum/maksimum, trzy przypadki usuwania, koszt,
  rotacja w obie strony i zachowanie ścisłego porządku.
  Czarne wysokości RB, indukcja na liczbie wierzchołków,
  wszystkie przypadki insercji i delecji (wraz z lustrzanymi),
  rodzic/stryj i prawidłowe traktowanie NIL.
- §4–7: most i składowe, przekroje, rozkład parzystego zbioru
  krawędzi, charakteryzacja przestrzeni cykli, baza fundamentalna,
  dualność krawędzi drzewa i krawędzi spoza drzewa, parzystość,
  liczba cyklomatyczna i dokładny izomorfizm współrzędnych.

## M2 — kontrola sceptyczna i odkryte doprecyzowania

Odtworzono niezależnie od poprzedniego czytania przypadki
brzegowe i niezmienniki; sprawdzono, że graf zerowy jest lasem,
a nie drzewem, że dwa proste szlaki dają cykl i że usuwanie
liścia nie psuje drzewości, oraz że rozpoznanie liścia z kodu
Prüfera wymaga dokładnego rachunku stopni w pozostałym drzewie.
Ponownie prześledzono dowody indukcyjne, kierunki implikacji,
w tym niepusty las o parzystych stopniach, oraz konstrukcję
bazy przez anulowanie krawędzi spoza T.

W BST zauważono, że warunek o kluczu powinien obejmować
każdy rzeczywisty wierzchołek, w tym liść, a definicja BST
powinna wyraźnie dopuszczać drzewo puste. Poprawiono te
hipotezy. W usuwaniu liścia odróżniono puste zastępujące
poddrzewo od niepustego; koszt przejścia pustego drzewa
jest stały. W rotacji zapisano osobno k(x)<k(y), niezależnie
od tego, czy środkowe poddrzewo B jest puste.

W RB doprecyzowano przypadek duplikatu i nieistniejącego klucza,
legalność oznaczeń rodzica i dziadka dopiero po odpowiednich
testach, przypadek n=0 i koszt, kolejność propagacji
deficytu przed rotacjami. Rachunki czarnych wysokości
w przypadkach 1–3 insercji i 1–4 delecji (i symetrycznych)
odtworzono, w tym dowód w≠NIL w przypadku deficytu,
zachowanie porządku i liczbę rotacji. Nie znaleziono błędu
w samym algorytmie naprawy. Zmienione sformułowania domykają
zakresy jego definicji, nie zastępują algorytmu.

## DG-01 (dwa przejścia), E3/R3/S3

Pierwsze: wszystkie hipotezy o grafie prostym, skończonym,
ukorzenionym; typ zbioru krawędzi i wektorów F2; typy BST i NIL,
porządek kluczy, dziedziny funkcji i przypadki puste.
Drugie: wszystkie warunki działań, poziomy i rodzice,
poddrzewa i zmiana koloru, zakresy sum wektorów, przynależność
krawędzi do E(C_e) zamiast bezpośrednio do cyklu C_e,
jawne terminy rozpoznania końców operacji. Uporządkowano
polskie nazwy i gramatykę („etykieta” w kodzie Prüfera,
wierzchołek zamiast pozycji, jawny typ przestrzeni cykli).
Żadnych całek do kontroli.
Wszystkie 11 przykładów ponownie przeliczono i przejrzano:
szkielet na 5 wierzchołkach, las 6/4/3, kwadrat BFS,
trzy usuwania BST, wstawianie RB 30/10/20, usunięcie
czarnego liścia 10 w drzewie 20/10/30, most,
dwa przykłady cykli modulo 2, przekrój fundamentalny
i liczba cyklomatyczna.

## Technika

Ponowne modele: 5434 RB, 150 BST, 395 Prüfer PASS.
Dodatkowy model GW02: 1100 grafów, 40399 lasów,
8962 lasów rozpinających, 93986 współrzędnych i
99636 przypadków dualności; BFS: 772 spójne grafy,
3807 źródeł, 7614 przebiegów, 37698 odległości,
42610 kontroli krawędzi — PASS. Testy są niezależnymi
modelami, nie liczbą nowych dowodów.
Reader: 42 rozdziały, 801 etykiet, 664/664 odsyłaczy,
0 duplikatów, błędów i ostrzeżeń parsowania.
Strict strukturalny PASS. Produkcyjny odbiór całego
skryptu dopiero na końcu planu. Dedykowany workflow
drzew odpalany na zmianę źródła; istniejące ilustracje
nie są duplikowane.

Lokalna kompilacja wyłącznie GW, dwa kolejne przebiegi:
431 stron, 3127961 bajtów; zero ostrzeżeń i przepełnień.
Odbiór wizualny stron 33, 35–37, 40–41: poprawny układ,
rysunki przy właściwych fragmentach, bez nakładania treści.

Odbiór zdalny źródła 7c9432ecd8361f2b508629ed674ebe453227e347: GW02 51621716971 PASS (tree-models 159558943447, browser 159558943891); canonical 51621716866, notacja 51621716808, język 51621716943 PASS.
Oba zadania dedykowanego workflow wykonały rzeczywiste kroki
testów modelu i przeglądarki. Zakończenie GW02.
