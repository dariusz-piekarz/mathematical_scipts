# GW-38 — Najkrótsze drogi ważone

Pełny ponowny audyt trzynastu dotychczasowych dowodów
i sześciu przykładów, nie tylko delty. Nowe: BFS 0–1,
ważone DAG z dowolnymi rzeczywistymi wagami oraz
klasyfikacja wszystkich par o odległości −∞ w Floydzie–
Warshallu. Razem 16 dowodów, 9 przykładów.
Istniejące algorytmy i cztery interaktywne ilustracje
zachowane; nie powielano Dijkstry/A*.

## M1 — przejście po wszystkich 16 dowodach

1. Realizacja odległości: usuwanie najkrótszych
   zamkniętych fragmentów w spacerze z s do t
   zachowuje końce i nie zwiększa kosztu, jeżeli
   brak osiągalnego cyklu ujemnego na tej trasie;
   skończona rodzina dróg prostych daje minimum.
2. Niezmiennik relaksacji: każda skończona etykieta
   ma świadectwo w spacerze, inicjalizacja 0
   dla s odpowiada drodze pustej.
3. Dijkstra: minimum aktualnych etykiet, optymalny
   prefiks pierwszej nieustalonej pozycji na
   najkrótszej drodze, nieujemny dalszy koszt.
   Dopisano niezmiennik aktualnego wpisu każdego
   skończonego nieustalonego wierzchołka oraz
   argument wyczerpania osiągalnych przy pustej kolejce.
4. Koszt Dijkstry: jeden ustalony wierzchołek,
   każdy łuk najwyżej raz, O(n+m) wpisów leniwego
   kopca lub n w kopcu ze zmniejszaniem klucza.
5. BFS 0–1: kolejka dwukierunkowa zawiera niemalejące
   zapisane klucze z dwóch sąsiednich poziomów;
   usunięcie pierwszej pary k, nowa etykieta k
   dopisywana z przodu, k+1 z tyłu, także przy
   starych wpisach. Tak samo wybieramy minimum
   jak w Dijkstrze; ≤m+1 wstawień, liniowy koszt.
6. Ważone DAG: porządek topologiczny, wszystkie
   poprzedniki wcześniej, najkrótsza droga z ostatnim
   łukiem, etykiety wcześniej ukończone; dowolne
   rzeczywiste wagi bez ujemnego cyklu, źródło może
   leżeć w środku listy, nieosiągalne +∞.
7. Bellman–Ford: po k przebiegach d nie większe
   niż koszt każdej drogi z ≤k łukami, również
   w wariancie in place; przy braku ujemnych
   cykli osiągalnych wystarczy n−1. W przeciwnym
   razie sumowanie nierówności wzdłuż cyklu
   wymusza dalszą poprawę.
8. Bellman–Ford −∞: Z z zamrożonych etykiet po
   n−1 przebiegach, poprawa oznacza istnienie
   ujemnego cyklu na spacerze (droga prosta
   nie może mieć niższej wagi niż d).
   Każdy osiągalny cykl ujemny ma poprawialny łuk,
   więc domknięcie osiągalne R(Z) jest dokładnie
   zbiorem odległości −∞. Pozostałe wartości
   skończone lub +∞ poprawne.
9. Floyd–Warshall: dopuszczalne wierzchołki
   wewnętrzne, obie nierówności rekurencji
   przez rozcięcie najkrótszej drogi w k
   lub składanie świadków, base k=0, i=j.
   Wagi spacerów dają detekcję ujemnej
   przekątnej w obu kierunkach, również
   niezależnie od ujemnych cykli.
10. Floyd −∞ dla wszystkich par: skończone
    i→k, ujemna przekątna k,k, skończone
    k→j tworzą ujemny zamknięty spacer
    w trasie; odwrotnie lemat realizacji
    i każdy ujemny cykl prosty daje ujemną
    przekątną w swoim wierzchołku, osiągalność
    staje się skończoną etykietą. Pozostała
    macierz dokładna. Zamrażamy macierz przed
    oznaczaniem −∞; O(n³), O(n²).
11. A* spójne: w_h=w+h(v)−h(u)≥0,
    teleskopowa zmiana kosztu, klucze
    d_h=g+h−h(s), równoważne relaksacje,
    poprawny moment zakończenia.
12. A* ponowne otwieranie: pierwszy nieprzetworzony
    z optymalnym g wierzchołek optymalnej drogi
    ma aktualną etykietę i wpis, f≤δ(s,t);
    zbyt drogi cel nie może być minimum.
    Terminacja: świadectwa każdej ścisłej poprawy
    to drogi proste, powtórzenie przy nieujemnych
    wagach nie może dać ścisłej poprawy, finite
    liczba świadków.
13. Johnson: dodatkowe źródło zero bez łuków
    do niego, p skończone; nierówności trójkąta
    dla p i w_p≥0, teleskop, powrót znaków
    -p(s)+p(t), +∞ zachowane, złożoność.
14. Dijkstra dwukierunkowo: µ jest minimum
    sum bieżących etykiet (górne ograniczenie
    z rzeczywistych spacerów). Pierwszy nieustalony
    od s i ostatni nieustalony od t; i≤j
    daje k_F+k_B≤δ, inaczej łuk między
    ustalonymi lub wspólny ustalony
    wierzchołek wymusza µ≤δ. Uwzględniono
    brak ścisłej poprawy i wyczerpanie kolejki.
15. Hierarchie kontrakcji — zachowanie odległości:
    każda przechodząca przez usuwany wierzchołek
    droga prosta ma dwóch różnych sąsiadów,
    skrót lub tańsza krawędź, odwrotnie
    rozwinięcie skrótów z zachowaniem kosztu.
16. Dokładne zapytanie CH: rozwinięcie dwóch
    dróg rosnących ku wspólnemu szczytowi
    daje górne ograniczenie; usuwanie kolejnych
    lokalnych minimów rang w rosnącej kolejności,
    aktywny reprezentant krawędzi może być
    zastąpiony tańszym, końcowa droga ma
    rangi rosnące i następnie malejące;
    koszt nie zwiększa się. Nieosiągalność
    i wspólny koniec także objęte.

## M2/DG-01/1, DG-01/2

Drugie pełne przejście wszystkich 16 dowodów.
Jawne wagi w:A→R, suma po indeksach k≥0,
s,t∈V, pusty spacer koszt 0, arytmetyka
+∞+c, etykiety przed oznaczeniem −∞.
Dijkstra: bieżący aktualny wpis, nie
pierwsze odkrycie celu, wagi zerowe
i wcześniejszy moment ustalenia rodzica
zamiast niepoprawnego argumentu ściśle
malejących etykiet. BFS 0–1 zachowuje
niezmiennik również po pominięciu starych
wpisów i przy chwilowo pustej kolejce.
W DAG źródło nie musi być pierwsze;
twierdzenie o porządku topologicznym
GW37 użyte z właściwym grafem.
Bellman: dodatkowa detekcja sprawdzana
na zamrożonych etykietach, nie każdy
wierzchołek jest dotknięty cyklem ujemnym.
Floyd: bez pętli i łuków równoległych
jak przyjęto na początku; i=j spacer
pusty, negatywna klasyfikacja oparta
na istnieniu świadectw, nie podmienia
macierzy w trakcie klasyfikacji.
A*: rozróżnienie dopuszczalność/spójność,
oba warianty i ponowne przetwarzanie
z aktualną etykietą; ściśle malejące
wartości i skończoność świadków prostych.
Johnson: znaki potencjału w obu
kierunkach, n≥2 dla asymptotycznego
oszacowania, nie ma cykli przez q.
Dijkstra dwukierunkowy: aktualizacja
µ również wtedy, gdy żadna ścisła
poprawa nie nastąpi (suma była już
nie większa niż kandydat); k_F, k_B
dotyczą aktualnych nieustalonych
wpisów. CH dodatnie wagi, różni
aktywni sąsiedzi, oryginalne
identyfikatory rekordów i tańszy
aktywny reprezentant zamiast
twierdzenia, że stary rekord
zawsze pozostaje aktywny.
W każdym dowodzie typy, indeksy i
hipotezy jawne; brak całek.

Niezależne modele:
- 2487 przypadków źródła dla 0–1 BFS,
  kontrola uporządkowania kolejki i dwóch
  poziomów także ze starymi wpisami,
  brute force wszystkich dróg prostych;
- 16624 przypadki źródła w ważonych DAG
  (pełna enumeracja małych grafów i
  240 większych z losową kolejnością);
- 4366 grafów klasyfikacji all-pairs −∞,
  niezależna enumeracja prostych cykli i
  prostych dróg oraz osiągalność — PASS.
- historyczne modele: 4113 grafów nieujemnych,
  1750 ważonych z ujemnymi wagami, 4113 detekcji
  ujemnych przekątnych, 1190 A* z heurystykami,
  4113 grafów i 174097 zapytań A* z zerami,
  760 CH porządków rang. Wszystkie PASS.
- 36 etapów Dijkstry, 366 niezależnych
  A*/Dijkstra (198 osiągalnych, 168
  nieosiągalnych), kontrprzykłady z ujemną
  wagą i niespójną heurystyką — PASS.
Modele są dodatkowym świadectwem, nie
zamiennikiem ogólnych dowodów.

## E3/R3/S3

9/9 przykładów odtworzonych: koszt 5 vs 7;
0–1 BFS odległości 0,0,1; ważony DAG z
odległością 1 i izolowanym z; ujemny cykl
a↔b i c z −∞, t=5, s=0; Dijkstra 4 vs
prawidłowe 3; all-pairs Floyd s→t=−∞,
t→s=+∞, diagonale t,z zero; A* 14 vs 13
z ponownym otwieraniem; heurystyka
euklidesowa i przeliczenie prędkości;
Johnson p=(0,−2,−1), w_p=(0,6,0,5),
δ(s,b)=−1. Aktywne ilustracje GW38
zachowane i sprawdzone w preview:
gw_dijkstra (sec:tg-weighted-dijkstra),
gw_astar (sec:tg-weighted-astar),
gw_38_bellman_ford (thm:tg-weighted-bellman),
gw_38_floyd_warshall (sec:tg-weighted-floyd).
R3/S3 pełne nazwy, spójność oznaczeń,
brak niejawnych hipotez. Dedicated CI
modele i browser Dijkstra/A*, bez
kompilowania innych skryptów.

Reader 45 dokumentów, 941 etykiet,
763/763 odsyłaczy rozstrzygnięte, zero braków,
duplikatów i ostrzeżeń. Strict strukturalny PASS.
Lokalny skład tylko GW: dwa przebiegi,
487 str., 3444947 bajtów, zero ostrzeżeń
i przepełnień. Odbiór wizualny 132–144;
zachowane rysunki, czytelne wzory. 

## Odbiór techniczny na ITER6

Źródło: commit `ad0c6e6e6a600fc7911e50f1936ebe158fb38356`, blob `3c52aad25c6141a4e4efba72acb687d79832c467`.
Dedykowany CI 51636264352: models 159607613605 i browser 159607613963 PASS; wszystkie wymienione kroki faktycznie wykonane. Canonical 51636264419, notacja 51636264530, język 51636264383, scope contract 51636264469 oraz routery 51636264759 i 51636264754 PASS. Routery nie uruchamiały innych książek.
Kontrolny kumulatywny PDF po dziesięciu opracowanych rozdziałach: 487 stron, lokalny skład bez ostrzeżeń; wersja 2 przekazana użytkownikowi. SHA256: 6231c2d46d68cf086678f1a7c82fbe03bc70e4cfe44ae81b52f70c3f0a96228e. Odbiór produkcyjny całego rozszerzenia odrębnie.
