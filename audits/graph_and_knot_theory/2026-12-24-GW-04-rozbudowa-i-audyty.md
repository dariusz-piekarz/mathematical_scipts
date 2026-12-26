# GW-04 — Spójność, twierdzenie Mengera, dwuspójne bloki

Pełny ponowny audyt dotychczasowych ośmiu dowodów i czterech
przykładów oraz nowa sekcja o blokach (siedem dowodów,
dwa przykłady, jeden statyczny rysunek).
Doprecyzowano dziedziny przepływu i zmienne/indeksy sum,
pustą rodzinę dróg, skończoność minimum separatorów,
konwencję drogi prostej. Inne rozdziały niezmienione.

## M1 — 15 dowodów, pełna kontrola

Dotychczasowe:
1. Minimalny przekrój krawędziowy: usuwanie przekroju
   rozspaja, dowolny separator zawiera cały przekrój
   pewnej składowej; minimalny stopień jako przekrój.
2. Bilans przepływu: suma po S, eliminacja łuków
   wewnętrznych, nieujemność i warunek dokładnej równości
   przez nasycenie/zerowanie łuków.
3. Maksymalny przepływ przy pojemnościach całkowitych:
   przebieg resztowy o różnych wierzchołkach nie wykorzystuje
   dwóch przeciwnych przejść tego samego oryginalnego łuku,
   zachowanie bilansów, wzrost o co najmniej 1, ograniczenie
   przekrojem; minimum z osiągalnego zbioru resztowego.
4. Krawędziowa wersja Mengera: cięcie każdej niezależnej
   drogi, zastąpienie krawędzi łukami przeciwnymi o pojemności
   1, kasowanie obu kierunków, usuwanie cykli, rozkład
   jednostkowy w nośniku acyklicznym; brak powtórzenia
   nieskierowanej krawędzi.
5. Globalna wersja krawędziowa: minimalizacja wartości
   lokalnej po różnych końcach daje spójność krawędziową.
6. Wierzchołkowa wersja Mengera: niesąsiadujące końce,
   rozcięcie każdego wierzchołka wewnętrznego, M>|V|-2,
   identyfikacja obu nierówności separator–przekrój,
   jednostkowy podział i prawidłowe rzutowanie dróg.
7. Globalna wersja wierzchołkowa: osobno para sąsiadująca
   (usunięcie st, dodanie drogi długości 1, przypadki
   w∈składowej s i poza), para niesąsiadująca i graf pełny.
8. Nierówności Whitneya: minimalny stopień, przekrój
   o k krawędziach, |S|>k lub |S|≤k; końcowa rachunkowa
   nierówność (r−1)(r−k)≤0.

Nowa sekcja:
9. Dwuspójność: równoważność braku artykulacji, κ≥2,
   globalna wersja Mengera (n≥3).
10. Lemat o unii przy co najmniej dwóch wspólnych
    wierzchołkach: po usunięciu dowolnego wierzchołka
    pozostaje wspólny punkt, oba podgrafy niepuste
    i spójne, indukowana unia zachowuje spójność.
11. Rozkład na bloki: maksymalność, rozłączność
    krawędzi, istnienie dla każdej krawędzi/wierzchołka,
    izolowany singleton, K2 dokładnie dla mostu,
    każdy cykl prosty w bloku; dla bloku większego
    druga droga między końcami krawędzi wyklucza most.
12. Artykulacja iff wspólny wierzchołek różnych bloków:
    sąsiedzi w różnych składowych po usunięciu;
    odwrotnie najkrótsza droga poza wspólnym v
    ma wnętrze poza blokami, unia z drogą bez
    artykulacji sprzeczna z maksymalnością.
13. Drzewo bloków: spójność z projekcji drogi krawędzi
    na bloki i wspólne punkty, brak cyklu przez
    unię bloków w pierścieniu. Usunięcie wierzchołka
    rozrywa co najwyżej jedno z gwarantowanych łączeń
    i zachowuje spójność każdego bloku po usunięciu.
    Dla grafu niespójnego osobne drzewa, dla pustego las.
14. Separator q przez jedyną drogę drzewa bloków:
    spacer G-q indukuje spacer drzewa bez q;
    droga drzewa bez q podniesiona przez
    spójne podgrafy B-q.
15. Wspólny blok iff brak separatora jednowierzchołkowego
    różnego od obu końców. W odwrotnej implikacji
    dwudzielna droga w drzewie nie ma wewnętrznych
    punktów artykulacji, więc zawiera dokładnie jeden blok.

## M2 i DG-01/1, DG-01/2

Ponownie prześledzono wszystkie 15 dowodów i ich założenia.
Zachowano rozróżnienie spójności G oraz nośnika; κ(K1)=0,
κ(Kn)=n−1, κ(K2)=1, dwuspójność tylko n≥3.
W definicji punktu artykulacji porównujemy liczbę
składowych, nie samą niespójność grafu po usunięciu;
definicja działa też dla niespójnego i zerowego.
Podczas sklejania bloków przecięcie dwóch różnych
bloków ma najwyżej jeden wierzchołek; w lematach
usuwania pozostaje niepusty podgraf (K2 minus jeden
to K1). W dowodzie 12 przypadki usunięcia wspólnego
v, końca drogi, jej wnętrza i wierzchołka poza są
jawnie rozdzielone, wszystkie pozostałe fragmenty
łączą się z co najmniej jednym blokiem. W dowodzie
drzewa dla k=2 rozważone dwa rozłączne punkty
artykulacji i co najmniej jeden zachowany łącznik;
k≥3 analogicznie. Reprezentanci mają rozłączne
typy (0,B),(1,q), rozstrzygnięte r(u)=r(v).
Dla sąsiadujących końców nie definiujemy κ_G(u,v)
jako minimum z pustej rodziny separatorów.
Kwantyfikatory i sumy przepływu explicit A, v∈V,
c:A→R_≥0, całkowity przypadek tylko w odpowiednim
twierdzeniu, nie przy ogólnej definicji. Nie ma całek.
Sprawdzenie zależności: GW02 charakteryzacja mostu,
GW03 acykliczność skierowanego nośnika z opisem
skierowanej drogi, GW40 zapowiedziane rozszerzenie
na rzeczywiste przepustowości; dowód tutaj samodzielny.

Niezależne modele Python:
- 1280 grafów prostych (pełna enumeracja n≤5 i 180
  większych), porównanie maksymalnych indukowanych
  podgrafów bez artykulacji z niezależnym grupowaniem
  krawędzi przez wszystkie cykle proste; przecięcia
  bloków, jedyność, izolowane wierzchołki, mosty.
- 12690 par wierzchołków w składowych, 43497 zapytań
  o pojedyncze separatory: prosty model drzewa bloków
  kontra bezpośrednia enumeracja składowych G-q,
  również wszystkie przypadki wspólnego bloku.
- 771 grafów, 7521 par, 4294 przypadki wersji
  wierzchołkowej i 3 skrajne przypadki niezależnego
  historycznego modelu twierdzenia Mengera — PASS.
Wszystkie modele PASS. Nie zastępują dowodów.

## E3/R3/S3

6/6 przykładów: sieć 2 jednostek względem przekroju,
trzy drogi przez a,b,c z separatorem rzędu 3,
cykle/drzewa/grafy pełne; ostre nierówności Whitneya
(1<2<3, 1<2=2, 1=1<3); bloki dwóch trójkątów
z mostem i drzewem B1−c−B2−d−B3; separatory c,d
w drzewie. Wyniki sprawdzone rachunkowo.
R3/S3: definicje rozłączności i spójności, indeksy sum,
odsyłacze, język polski, pełne nazwy twierdzeń,
brak nieuzasadnionych ręcznych numerów. Nowy rysunek
bloków i drzewa przy odpowiednim przykładzie,
dotychczasowe ilustracje bez duplikatów. Nowy
dedykowany workflow GW04 jedynie testy modeli,
jawne wejście routingu bez kompilacji pozostałych książek.

Reader: 44 dokumenty, 887 etykiet, 707/707 odsyłaczy,
zero braków, duplikatów i ostrzeżeń. Strict strukturalny
PASS. Lokalny skład końcowy tylko GW po dwóch przebiegach:
462 strony, 3303222 bajty, zero ostrzeżeń i przepełnień.
Odbiór wizualny fizycznych 82–93, w tym nowy diagram
na stronie 92: czytelny układ, brak kolizji.

Odbiór zdalny e1c9ab90d9a078201059172982c4fd6f0e475029: GW04 51629739570 models 159585829208 PASS; canonical 51629739682, notation 51629739737, language 51629739552, scope contract 51629739629 and scoped routers 2/3 51629739777, 3/3 51629739703 PASS.
Dedykowany job wykonał oba kroki testów, nie były pominięte.
Formalne zakończenie GW04.
