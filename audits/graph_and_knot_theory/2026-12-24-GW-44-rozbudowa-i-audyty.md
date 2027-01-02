# GW-44 — Zrównoważone drzewa i struktury wyszukiwania

Nowa jednostka, zgodnie z zaakceptowanym planem wstawiona po GW-02,
przed GW-03. ID rozdziału nie zmienia wcześniejszych etykiet. GW-02
dostaje wyłącznie odsyłacz do nowego rozdziału; nie powtarzamy audytu
niezmienionych dowodów GW-02.

## M1 — przejście matematyczne po wszystkich jednostkach

19 bloków dowodowych. AVL: konwencja h(pustego)=-1, minimalne
liczby wierzchołków/Fibonacciego, wszystkie sześć przypadków naprawy
z konkretnymi wysokościami poddrzew, przypadek wstawienia z b(y)=0
niemożliwy przy wzroście, przypadek usuwania z b(y)=0 zatrzymuje
propagację. Rotacje zachowują porządek na mocy GW-02.
B-drzewo: dolna granica liczby kluczy, ścisłe przedziały wyszukiwania,
rozszczepienie wewnętrznego wierzchołka wraz z dziećmi, wstawianie
od korzenia, pożyczanie od obu sąsiadów, scalanie z separatorem,
usuwanie wewnętrznego klucza przez poprzednika/następnika lub
scalenie, redukcja korzenia, model kosztu bloków. B+: osobna
konwencja separatorów jako minimów prawego poddrzewa, dowód
wysokości/wyszukiwania, wstawianie przez rozdzielenie list danych lub
dzieci, usuwanie przez pożyczanie/scalanie, utrzymanie listy liści
i dokładnych minimów, także bez niedoboru, zapytanie zakresowe.
LCA: iteraty rodzica, wyrównanie głębokości, zachłanne skoki
na podstawie D-1, wzór odległości. Drzewo agregacji: monoid
niekoniecznie przemienny, złożoność przez najwyżej dwa częściowo
przecinające przedziały na poziom; drzewo przedziałów przechowujące
maksimum: dowód przycinania oraz aktualizacji augmentacji AVL.

## M2 — niezależne przejście sceptyczne i modele

Ponownie sprawdzono skrajne przypadki i niezmienniki wszystkich
19 dowodów: puste drzewo, pojedynczy klucz, t=2, równość
separatora w B+, pusty liść przejściowy bez próby obliczenia
minimum, korzeń o zerowej lub jednej liczbie dzieci. W B-drzewie
usuwanie poprzednika/następnika odbywa się w tym samym poddrzewie
i nie wymaga ponownego wyszukiwania ekstremum wewnątrz jego
potomków. Doprecyzowano dokładny indeks podniesionego medianowego
klucza podczas rozszczepienia. W AVL uwzględniono c=-1 i
lustrzane przypadki. Dla B+ ponowne przeliczenie separatorów aż do
korzenia niezależnie od niedoboru/przepełnienia. Dla LCA korzeń
samooczywisty, skok na korzeń nie przekracza zakresu, D-1
zmniejsza się dokładnie o wybrane potęgi. Dla agregacji zachowana
kolejność czynników, przykład nieprzemienny, pusty przedział e.
Dla zapytania o przecięcie dowód nie zakłada, że wybrany lewy
przedział z dużym prawym końcem faktycznie przecina zapytanie:
odrębnie wyklucza wtedy całe prawe poddrzewo.

Niezależne modele Python (seed 44/4401/4402; nie są formalnym
dowodem matematycznym):
- AVL: 8640 operacji wszystkich 720 kolejności wstawiania 6 kluczy
  i usuwania ich w odwróconej kolejności.
- AVL/B/B+: 5800 wspólnych stanów, każdorazowo niezależne
  sprawdzenie pełnej struktury, uporządkowanej listy kluczy,
  wysokości, członkostwa i zapytania zakresowego. t=2,3,4,8.
  Pokrycie 10 kombinacji operacja/b(x)/b(y) dla AVL, 8 przypadków
  B-drzewa (w tym oba kierunki pożyczania, usuwanie przez
  poprzednika/następnika, scalanie i skrócenie korzenia),
  9 napraw B+ (oba kierunki pożyczania/scalania liścia i
  wewnętrzne oraz skrócenie korzenia).
- 6300 porównań LCA i odległości z niezależnymi listami przodków.
- 1500 porównań agregacji uporządkowanych słów po aktualizacjach
  i 1500 kontroli zapytań o przecięcie przedziałów z brute force,
  z niezależnym od zapisanych wartości maksimum sprawdzeniem
  augmentacji każdego wierzchołka AVL po aktualizacji.
- 6 przypadków rzeczywistego silnika JavaScript ilustracji AVL:
  porządek kluczy, naruszenie przed i równowaga po naprawie,
  spadek wysokości oprócz b(y)=0 — PASS lokalnie.
  Browser desktop/mobile osobno w dedykowanym workflow;
  lokalny komputer nie ma działającego binarnego Chromium.

## DG-01 (dwa przejścia), E3/R3/S3

DG-01/1: sprawdzono typy danych, dziedziny kluczy, dokładne
ograniczenia t,n,m,j, zdefiniowano wysokość pustego drzewa,
rodzica korzenia, monoid i przedział indeksów, odróżniono
klucze od separatorów. Jawne zastosowania GW-02: zachowanie
porządku przez rotację, algorytmy BST, własności drzewa.
DG-01/2: wszystkie 19 dowodów przejrzane jako jednostki,
szczególnie niezmienniki po zmianie rodzica, redukcja korzenia,
kolejność przeliczania wysokości i minimów oraz skrajne przypadki
granicy zakresu i przejściowo pustego liścia. Drobne dopracowanie
terminologii i indeksu rozszczepienia. Brak całek w rozdziale.

E3: 11/11 przykładów odtworzonych i obliczonych: liczby
0,1,2,4,7,12,20; wstawienie AVL 30,10,20; usunięcie 50
i b(y)=0; B-drzewo wstawienie 40 po 10,20,30; pożyczanie
i scalenie po usuwaniu 10 i 30; separator B+ 4→5 dla t=3;
zakres [3,9] w liściach B+; LCA(6,5)=2 i odległość 3;
sumy przedziałowe 11→18; konkatenacja abc; zapytania o
przecięcie [8,10] oraz [3,4]. Wszystkie wyniki zgodne.
R3/S3: wszystkie hipotezy i odsyłacze, standard nazw
pełnych, dziedziny i granice zakresów, spójność terminologii
wierzchołek/liść/klucz/odwzorowanie i konwencji AVL/B/B+.
7 sekcji. Trzy statyczne ilustracje przy odpowiednich
fragmentach (rotacja AVL, rozszczepienie B-drzewa i liście B+),
jedna interaktywna (sześć napraw AVL), z kotwicą sec:gw-avl-repair.
Reader 43 źródła, 840 etykiet, 683/683 odsyłaczy,
zero błędów/duplikatów/ostrzeżeń parsera. Strict global
strukturalny, kontrola liczby wejść zgodnej z katalogiem
i katalogu z plikami, bez twardej liczby 42 — PASS.
W GW-02 świadomie dodano jeden odsyłacz zapowiadający nowy
rozdział (nie używany w jego dowodach). PDF lokalny: 447 stron
całego skryptu, GW-44 fizyczne strony 49–63, produkcyjny odbiór
całego rozszerzonego GW dopiero na końcu. Przegląd układu
całego GW-44 wykonany; ostatecznie dodana ilustracja B+
sprawdzona po powtórnym składzie.
Końcowy skład po ilustracji B+: 447 stron, 3211684 bajty,
zero ostrzeżeń i przepełnień; rysunek sprawdzony na fizycznej
stronie 57. Odbiór zdalny CI w toku.

Odbiór zdalny źródła fa9172ad897b6229f0018809662faf9c168799d8:
dedykowane GW44 51624224605 PASS (browser 159567354524,
models 159567354868); GW02 trees 51624224566 PASS,
canonical 51624224703 PASS; notacja 51624224595 PASS,
język 51624224610 PASS. Pełny workflow historyczny GW
51624224576 nie wykonał zadań PDF/structural: wspólny router
zablokował się na trzech niezaklasyfikowanych wejściach
(.github/workflows/graph-and-knot-gw44.yml,
application/frontend/plots/gw_44_avl_rotations.html,
application/frontend/preview.js). Nie jest to błąd matematyczny
ani błąd lokalnego składu. Ustalono wąskie właścicielstwo
dedykowanego workflow i ilustracji GW44 oraz współdzielony
charakter JavaScript Reader (kontrole odsyłaczy, nie TeX).
Regresja test_graph_and_knot_scope.py: dokładne ścieżki GW44,
wspólny Reader bez obcej kompilacji, modyfikacja źródła
kompiluje wyłącznie GW, nieznane wejście nadal blokowane — PASS.
Inne manifesty AL/AA/ALG są nieaktualne na niezwiązanych
źródłach; nie zmieniamy ich podczas GW. Odbiór globalny
całego poszerzonego GW pozostaje na końcu planu.
Odbiór korekty routingu 03501be298bea323bc164ffb9839412266d7b933:
CI scope contract 51624717672 PASS (159569031443, wszystkie
standardowe testy kontraktu), GW44 51624717662 PASS (models
159569031311 z nową regresją zakresu, browser 159569031993).
W GW02 odsyłacz jest jedyną deltą, wczesny pełny raport
GW02 zachowuje moc dla niezmienionych dowodów i przykładów.
Formalny odbiór GW44 i rewalidacja odsyłacza GW02 zakończone.
