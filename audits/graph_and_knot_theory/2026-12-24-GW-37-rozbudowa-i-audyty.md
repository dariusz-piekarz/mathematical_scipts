# GW-37 — BFS, DFS, SCC i bloki

Pełny ponowny audyt istniejących dwunastu dowodów i pięciu
przykładów; rozbudowa o osiem dowodów i cztery przykłady:
algorytm Kahna, harmonogram DAG, czasy wyjścia składowych,
Kosaraju, Tarjan, budowa kondensacji i kolejność składowych,
algorytm bloków ze stosem krawędzi. Razem 20 dowodów,
9 przykładów. Zachowano wcześniejsze ilustracje.
Definicje strukturalne odsyłają do GW45, definicja
artykulacji do GW04.

## M1 — dowody w istniejących sekcjach

1. Niezmiennik BFS: kolejka niemalejących etykiet
   różniących się o co najwyżej jeden; odkrycie w chwili
   wstawienia do kolejki daje jednorazowe dodanie.
2. Poprawność BFS: rodzice zmniejszają d o jeden,
   indukcja rzeczywistej odległości przez przedostatni
   wierzchołek i wcześniejsze przetwarzanie; acykliczne
   krawędzie rodziców ze sprzecznością dwóch rodziców.
   Skierowane BFS: tylko łuki wychodzące.
3. Złożoność BFS: 2m wpisów list dla nieskierowanego,
   m dla skierowanego, O(n) dodatkowe tablice.
4. Składowe: wielokrotne starty bez reinicjalizacji.
5. Dwudzielność: konflikt parzystości, ostatni wspólny
   przodek i nieparzysty cykl, w drugą stronę podział kolorów.
6. Las DFS: dokładnie jeden rodzic, czasy zagnieżdżone
   a przodek, niedrzewowe krawędzie nieskierowane
   między potomkami i przodkami, osiągalność, las.
7. Złożoność DFS: dwa zdarzenia na wierzchołek,
   jeden odczyt na wpis, głębokość ≤n.
8. Most: low[w]>tin[v] iff brak innej krawędzi
   z poddrzewa do v lub jego przodka, niedrzewowa
   krawędź leży na cyklu.
9. Artykulacja: dla niekorzenia low[w]≥tin[v] oddziela
   T_w, w przeciwnym razie wszystkie poddrzewa dzieci
   mają połączenie z niezniszczonym przodkiem; dla
   korzenia liczba składowych po usunięciu to liczba
   dzieci, z uwzględnieniem izolowanego wierzchołka.
10. Cykl nieskierowany: szara krawędź niewiodąca do
    rodzica i droga drzewowa; odwrotnie las nie
    może zawierać wszystkich krawędzi cyklu.
11. Multigraf bez pętli: wykluczenie tylko identyfikatora
    krawędzi rodzica, pozostałe równoległe wpisy
    aktualizują low, identyczne kryteria mostów/artykulacji.
12. DFS skierowany: łuk do szarego daje cykl (również
    pętla), brak takiego łuku oznacza malejące tout
    na łukach; odwrócenie listy zakończeń bez sortowania.

## M1/M2 — osiem nowych dowodów

13. Kahn: aktualne stopnie wejściowe w indukowanym
    grafie pozostałych, kolejka dokładnie źródeł,
    jedna aktualizacja dla każdego łuku wraz z krotnością;
    pusty wynik niekompletny wyklucza DAG przez lemat
    o istnieniu źródła z GW45.
14. Harmonogram DAG: czasy nieujemne, poprzednicy
    występują wcześniej, indukcja porównania z każdym
    harmonogramem i minimalność końcowego maksimum.
15. Czasy wyjścia SCC: pierwszy odkryty w C∪C';
    gdy w C, dociera w poddrzewie do obu klas, gdy
    w C', brak powrotu do C i wszystkie C' kończą
    przed odkryciem C. f(C)>f(C') dla łuku C→C'.
16. Kosaraju: transpozycja zachowuje SCC, pierwsza
    nieodkryta składowa o największym f nie ma
    wyjścia do innej nieodkrytej klasy w transpozycji;
    DFS odkrywa wewnętrzną klasę, indukcja wszystkich
    drzew. Czas liniowy bez sortowania porównaniowego.
17. Tarjan: stos nieprzypisanych różny od aktywnego
    stosu wywołań. Pierwszy odkryty r_C odkrywa całą C;
    indukcja po powrotach. Dla v≠r_C droga do r_C
    wychodzi z T_v łukiem do wcześniejszego wierzchołka
    C na stosie, więc lowlink(v)<idx(v). Dla v=r_C
    hipotetyczny mniejszy lowlink musiałby pochodzić
    od łuku do w na stosie i wcześniejszym indeksie;
    jego r_Cw nie mógł zakończyć (inaczej wcześniejszy
    pop już by go zdjął), aktywny przodek v; w
    osiągalny z v i osiąga przodka v, więc należy C,
    sprzeczność. Sufiks od v to dokładnie C: żaden
    inny wcześniejszy r_Cz wewnątrz poddrzewa nie
    mógł pozostać po swoim zakończeniu, zaś aktywny
    ścisły przodek v implikowałby tę samą składową
    i przeczył minimalnemu indeksowi v.
18. Kondensacja: listy wierzchołków klas, znacznik
    numeru aktualnej składowej eliminuje duplikaty
    bez zerowania na każdych k, O(n+m).
    Tarjan zwraca składowe według rosnących f,
    a łuk C→C' wymaga f(C)>f(C'), więc odwrotna
    kolejność topologiczna.
19. Drzewo DFS ograniczone do bloku: każda droga
    prosta między końcami w bloku pozostaje w bloku,
    bo dołączenie fragmentu poza blokiem o dwóch
    różnych końcach daje podgraf spójny bez artykulacji
    i sprzeczność z maksymalnością. Earliest b,
    całe B odkryte w poddrzewie b, drogi drzewowe
    nie opuszczają B. Jeden potomek w B, bo dwa
    rozdzieliłyby blok po usunięciu b. low[w]≥tin[b]
    z unikalności bloku zawierającego cykl z bw;
    pozostałe tree edges v≠b mają low[z]<tin[v]
    przez drogę z z do b w B−v.
20. Stos krawędzi: drzewowa przed zejściem, back edge
    raz od potomka, pop przy low[w]≥tin[v].
    Jedyna wyróżniona krawędź bw na blok. Wszystkie
    krawędzie bloku między jej push i powrotem.
    Inny blok z krawędzią dodaną podczas DFS(w)
    ma pierwszy wierzchołek w T_w, bo inaczej
    jego drzewowa droga użyłaby bw sprzecznie
    z jednoznacznością bloku. Pop innego bloku
    wcześniej; indukcja po powrotach daje
    dokładnie sufiks krawędzi B. Izolowane singletony.
    O(n+m) z jednorazowym push/pop i znacznikiem
    numeru bloku dla końców.

## M2/DG-01/1/DG-01/2 i E3/R3/S3

Drugie przejście obejmuje wszystkie 20 dowodów,
także niezmienione 12. Sprawdzono graf pusty,
nieosiągalne wierzchołki oraz d=∞, izolowany
korzeń, różne czasy wejścia/wyjścia, krawędź
do rodzica a identyfikator w multigrafie,
pętlę w skierowanym DFS. Osiągalność SCC
i kondensacja odsyłają do strukturalnego GW45,
artykulacja i bloki do GW04. W SCC dowód
Tarjana nie zakłada równości lowlink
z low z grafu nieskierowanego, zdejmuje
wyłącznie po równości indeksu. Przy
łuku do czarnego wierzchołka na dodatkowym
stosie aktualizacja do idx nadal konieczna
i poprawna. Dla bloku o dwóch wierzchołkach
algorytm zdejmuje most jako jedną krawędź;
brak konfliktu z definicją dwuspójności
n≥3. Odróżniono końce łuku, wyraźne
dziedziny n,m i p, odsyłacze etykiet,
sumy z jawnym V. Brak całek w rozdziale.

E3: 9/9 przykładów, pięć wcześniejszych
(warstwy BFS, artykulacja bez mostu, low
i mosty, dwie równoległe krawędzie,
zależności czynności) oraz cztery nowe
(harmonogram 9, Kosaraju na 3 klasach,
Tarjan indeksy 0..4 i kolejność od ujść,
stos bloków dwóch trójkątów z mostem).
Wszystkie odtworzone. R3/S3: pełne nazwy
algorytmów, rozróżnienie low i lowlink,
nie powielano istniejących rysunków.
Niezależne modele: 5027 digraphów/40695
łuków, transpozycja i Tarjan kontra
niezależna osiągalność, kierunki
kondensacji, Kahn, 1280 grafów i
stos krawędzi kontra enumeracja
maksymalnych indukowanych bloków.
Historyczny model: 1099 prostych
nieskierowanych, 4165 skierowanych,
761 multigrafów bez pętli — PASS.

Reader: 45 dokumentów, 935 etykiet, 754/754 odsyłaczy,
zero braków, duplikatów, ostrzeżeń. Strict strukturalny PASS.
Skład tylko GW, końcowe dwa przebiegi: 483 strony,
3426997 bajtów, zero ostrzeżeń i przepełnień.
Odbiór wizualny fizycznych 116–130, tekst i rysunki
czytelne, bez kolizji. Dedicated GW37 modele i struktura;
jawne wejście scope nie uruchamia obcych PDF.

Odbiór zdalny 6ec8afe0ffcfe34cad17263b931bec1daec9942f:
dedykowany GW37 51634768731 PASS, canonical 51634768694
PASS, język 51634768745 PASS, scope contract 51634768828
PASS. Gate notacji 51634768776 wskazał siedem kontekstów
„wkładać/włożyć” dotyczących stosu, nie zanurzenia.
Zamieniono je na „dopisujemy na stos” / „dopisania” /
„dopisane”, bez modyfikacji dowodów, algorytmu lub
przykładów. Dokładny lokalny context_scan: 0 finding.
Dwa kolejne składy tylko GW: 483 strony,
3427079 bajtów, zero ostrzeżeń. Rewalidacja delty.

Odbiór zdalny b442a5a5a1f990496915aaf42f7c0185c222cf6a: GW37 51635466814 models 159604942322 PASS; canonical 51635466806, notation 51635466576, language 51635466681, scoped routers 2/3 51635467166, 3/3 51635467274 PASS. Po siedmiu korektach leksykalnych delta ponownie przyjęta.
Dedykowany job wykonał wszystkie trzy rzeczywiste kroki testów.
Formalne zakończenie GW37.
