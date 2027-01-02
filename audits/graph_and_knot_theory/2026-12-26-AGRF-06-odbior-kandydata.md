# AGRF-06 — odbiór kandydata: kopce, LCA, drzewa przedziałowe

Kandydat nieaktywny, źródło `5ba7caee9aaa5e18d7f808106d26ed500fe9f8e1`.
Fragment GW-44 `649c7b8016d7b729ac544613038f428810d7df63`
zachowany dosłownie (LCA, odległość, agregacja, przedziały,
podsumowanie), 4 dawne dowody i 9 etykiet. Historyczny odbiór
`2026-12-24-GW-44-rozbudowa-i-audyty.md`. Nowe trzy sekcje
z 5 dowodami, przykładem i definicją kopca. Razem 9 dowodów,
5 przykładów, 19 etykiet. Nie dublujemy BST.

M1: kształt kompletnego drzewa, porządek rodzic--dziecko,
indeksy i wysokość. Minimum w korzeniu, lokalne niezmienniki
przesiewania w obu kierunkach, operacje insert/pop/update/delete,
odrębny identyfikator i powtarzalne priorytety. Dowód liniowej
budowy: węzły o wysokości co najmniej j charakteryzuje
nierówność 2^j(i+1)<=n; suma długości ograniczona sumą
geometryczną. Podwajanie pojemności: całkowity koszt alokacji,
kopiowania i dopisań liniowy.

M2: kontrola pustego kopca, n=1, rodzic korzenia niezdefiniowany,
brak drugiego dziecka, remisy, wstawienie jako ostatni liść,
usunięcie ostatniego/środkowego/korzenia, zmiana priorytetu
w obu kierunkach. Przy lokalnym przesiewaniu w dół oba
poddrzewa dzieci są już kopcami; nie rościmy wniosku
o zewnętrznej krawędzi do rodzica. Doprecyzowano niezmiennik
przesiewania w górę po kolejnych zamianach. Koszt tablicy
pozycji M przy identyfikatorach 0..M-1, jawne odróżnienie
porównań/zamian od realokacji, pamięć zależy od maksymalnego
rozmiaru przy braku zmniejszania pojemności.

DG-01 dwa przejścia: dziedziny priorytetów i identyfikatorów,
puste i niepuste kopce, założenia RAM, zakres indeksów,
jednoznaczność pozycji, zakres sum, wysokość, q=1.
E3: przykład zmniejszenia priorytetu (7→1), dwie zamiany.
R3/S3: wszystkie 4 historyczne cele lokalne sprawdzone,
brak kolizji etykiet, polskie nazwy i korekty techniczne.
Nie ma całek. Wszystkie historyczne bloki zachowane.

Test `test_agrf06_heap.py`: 5914 permutacji do 7 elementów,
budowa liniowa, kontrola liczby porównań/zamian i całkowite
opróżnianie; 5000 mieszanych operacji i powtarzanych
priorytetów z niezależnym słownikiem, walidacja tablicy
pozycji; 10000 kosztów podwajania pojemności oraz identyczność
historycznego fragmentu — PASS. Ponownie test balanced.py:
6300 niezależnych kontroli LCA i odległości, 3000 porównań
agregacji i przecinania przedziałów oraz testy AGRF-05 PASS.

Podgląd 54 stron kumulacyjnie; SHA256
`078d3b0c03de138dd2cac8a74ab2c25eb681f93bf13d6e4ba1060a45eada7133`.
Nowe strony i spis wizualnie sprawdzone. Bez przepełnień
lub niezdefiniowanych odsyłaczy; dwa odziedziczone łagodne
underfull w AGRF-05. Produkcyjne CI i rejestracja po podziale.
