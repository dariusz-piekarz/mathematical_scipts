# GW-46 — Zaawansowana teoria skojarzeń

Nowy rozdział po GW05, przed GW37, zgodnie z zaakceptowanym
planem. 16 dowodów, 6 przykładów, 4 sekcje merytoryczne
i literatura źródłowa. Trzy statyczne ilustracje
(przeszkoda Tutte'a, faza Hopcrofta–Karpa, kontrakcja
kwiatu) i jedna interaktywna (kontrakcja, ścieżka,
rozwiniecie, powiększenie, tożsamość krawędzi).
GW05 zmieniony wyłącznie przez odsyłacz do GW46 i
dostosowanie zdania o kolejności bloków.

## M1 — przejście matematyczne po wszystkich 16 dowodach

1. Przeszkoda parzystościowa dla dowolnego skojarzenia:
   każda nieparzysta składowa G−S bez połączenia
   skojarzonego z S wymaga wolnego wierzchołka;
   co najwyżej |S| składowych korzysta z takich
   połączeń; liczba wolnych n−2|M|.
2. Twierdzenie Tutte'a: konieczność, parzystość n,
   własność nieparzystych składowych przy dodaniu
   krawędzi; maksymalny nadgraf bez PM. Składowe
   poza wierzchołkami uniwersalnymi muszą być pełne:
   indukowana droga x−y−z, brak yw, dwa skojarzenia
   doskonałe w nadgrafach po jednej dodanej krawędzi.
   Jeśli xz i yw w różnych cyklach różnicy symetrycznej,
   odwrócenie jednego usuwa xz bez dodania yw.
   W jednym cyklu usuwamy obie krawędzie, powstają
   dwie drogi parzyste; dobór końców wolnych i
   krawędzi yx/yz daje PM w H. Z warunku Tutte'a
   dla U dobieramy wierzchołki nieparzystych klik
   do różnych uniwersalnych, a resztę parujemy
   w klikach i w U (parzysta liczba pozostałych).
3. Wzór Tutte'a–Berge'a: deficyt d z maksimum
   osiągalny, d≥0, zgodność parzystości z n;
   dołączamy d nowych uniwersalnych wierzchołków,
   warunek Tutte'a dla zbiorów zawierających
   wszystkie lub nie wszystkie nowe wierzchołki.
   Doskonałe skojarzenie rozszerzonego grafu
   po usunięciu najwyżej d krawędzi daje odwrotne
   oszacowanie.
4. HK: równoważność drogi skierowanej A0→B0 i
   ścieżki powiększającej, parzystość orientacji.
5. Najkrótsza augmentacja jest dokładnie drogą
   warstwową; krótszy prefiks dawałby krótszy
   spacer i drogę z A0 do B0.
6. Faza: wieloźródłowe BFS, DFS w DAG warstw,
   trwałe oznaczenia martwe, wskaźniki i usuwanie
   całych dróg; maksymalność rodziny rozłącznych
   ścieżek (nie wymagamy największej rodziny);
   odwrócenia rozłącznych ścieżek poprawne.
7. Wzrost najkrótszej długości: stare odległości
   nadal spełniają d(v)≤d(u)+1, nowe odwrócone
   łuki zmniejszają starą odległość. Nowa droga
   tej samej lub mniejszej długości musiałaby
   przebiegać wyłącznie ze wzrostem o jeden.
   Nie odwiedzi żadnego użytego wierzchołka,
   bo został on skojarzony przez odwróconą
   krawędź, konieczną przy wejściu do lewej
   lub wyjściu z prawej części. Sprzeczność
   z maksymalnością rodziny, więc nowa
   najkrótsza długość rośnie.
8. Liczba faz HK: różnica symetryczna z
   największym skojarzeniem daje co najmniej
   |M*|−|M| rozłącznych ścieżek powiększających,
   każda ≥ℓ+1 wierzchołków. Po h=ceil√n fazach
   krótkich pozostaje <√n faz długich; czas
   O((m+n)√n), pamięć O(m+n).
9. Parzysta droga od podstawy do x w kwiecie:
   dwie długości sumują się do nieparzystej,
   dokładnie jedna parzysta, pierwszy łuk
   nieskojarzony, ostatni skojarzony.
10. Rozwinięcie drogi: poza β bez zmian;
    β jako wolny koniec — droga parzysta od
    podstawy do oryginalnego końca pierwszej
    krawędzi; β wewnętrzny — skojarzona
    krawędź przecina granicę wyłącznie przez
    podstawę, za nią parzysta droga i
    nieskojarzona krawędź wyjściowa (ew. odwrócona
    orientacja zapisu). Rozłączność C i reszty
    drogi zapewnia prostotę; tożsamości krawędzi.
11. Równoważność istnienia augmentacji po kontrakcji:
    przy wolnej podstawie żadna krawędź skojarzona
    nie przecina C, więc pierwszy kontakt z C
    od wolnego końca poza C daje augmentację z β.
    Gdy podstawa jest skojarzona, odwracamy
    parzystą łodygę bez zmiany liczności, co
    przenosi wolność z korzenia na podstawę.
    Kwiat ma niezmienione krawędzie wewnętrzne,
    w kontrakcji |Mbar|=|M|−k. Twierdzenie
    Berge'a dwa razy przenosi istnienie
    augmentacji pomiędzy równolicznymi
    skojarzeniami (nie zakładamy maksymalności).
12. Rozszerzenie lasu od O do nieodkrytego:
    y musi być skojarzony, partner z też
    nieodkryty dzięki zamknięciu lasu na
    partnerów; dołączenie nieskojarzonej i
    skojarzonej krawędzi zachowuje las.
13. Krawędź O–O: różne drzewa dają drogi do
    dwóch wolnych korzeni; wspólne drzewo
    daje LCA o parzystej głębokości, bo
    I ma dokładnie jedno dziecko, dwie
    rozłączne drogi parzyste i nieparzysty
    cykl z łodygą. Skrajny przypadek
    gdy LCA jest jednym z końców obsłużony.
14. Brak augmentacji przy wyczerpaniu lasu:
    wszystkie wolne O, nieskojarzona O→I,
    skojarzona I→O, więc koniec parzystości
    nieparzystej byłby I, niemożliwy dla
    wolnego końca.
15. Procedura rekurencyjna Edmondsa: wszystkie
    trzy przypadki nieskojarzonej krawędzi,
    poprawność przez indukcję po n, kontrakcja
    usuwa ≥2 wierzchołki i nie zwiększa liczby
    krawędzi, zapis tożsamości równoległych.
    Każde wywołanie ma co najwyżej jedno
    wywołanie potomne, odtworzenie i budowa
    lasu O(n+m), w sumie O(n(n+m)).
16. Maksymalne skojarzenie: ≤floor(n/2)
    skutecznych augmentacji, końcowa nieudana
    i twierdzenie Berge'a. Dla tej prostej
    wersji czas O(n²(n+m)), pamięć O(n(n+m));
    nie przypisujemy jej szybszych
    implementacji Edmondsa.

## M2 — sceptyczny odbiór i niezmienniki

Druga kontrola 16 dowodów, ze szczególną uwagą
na nieparzyste składowe, pusty graf, równość
w Tutte-Berge, końce różnych dróg i tożsamość
krawędzi przy kontrakcji. W dowodzie Tutte'a
$w$ jest różny od x,z,y, bo y sąsiaduje z x,z
i wybrano w niesąsiadujący. Dwie usunięte
krawędzie należą do przeciwnych skojarzeń,
co wymusza parzyste drogi o końcach z różnych
par, a krawędź M1 poza cyklem ma oba końce
poza cyklem. Dodano jawne zdanie o tym fakcie.
W Tutte-Berge przypadku d=0 oraz T=∅ nie
trzeba wybierać nowego wierzchołka — rozpatrywany
oddzielnie przez D⊆T. W HK odległość nieskończona
nie jest używana w nierównościach arytmetycznych:
dla nowych łuków końce są skończone, dla starych
skończony początek wymusza skończony koniec.
Własność poprawności fazy nie zakłada maksimum
rodziny rozłącznych dróg. Domknięcie drogi
w warstwach korzysta z możliwości skrócenia
spaceru. W Edmondsie świadomie rozszerzono
twierdzenie Berge'a na multigrafy bez pętli
z cyklami dwukrawędziowymi, gdyż kontrakcja
może tworzyć równoległe krawędzie. Rozróżniono
kontrakcję zachowującą istnienie augmentacji
od bezpośredniego obrazu konkretnej drogi,
który może powtarzać pseudowierzchołek.
Nie dopuszczamy kontrakcji nieparzystego
cyklu bez wymaganej łodygi (osobny rzeczywisty
kontrprzykład). Lifting rozpatruje oba
możliwe kierunki drogi, β jako koniec lub
wewnętrzny punkt, x=b i x≠b, identyfikatory
oryginalnych krawędzi, brak powtórzeń.
Przy odwróceniu łodygi podstawy wolnej
używamy równoliczności i twierdzenia Berge'a,
nie twierdzimy, że nowa ścieżka dla zmienionego
skojarzenia sama jest augmentacją dla starego.
W lesie I ma dokładnie jedno skojarzone
dziecko; przypadek rozchodzenia się dróg na
I jest wykluczony, a przypadek gdy LCA jest
końcem krawędzi jest dopuszczony. Ostateczne
niepowodzenie dowodzi braku augmentacji
po wszystkich kontrakcjach.
Literatura pierwotna i formalna w rozdziale:
Tutte 1947 DOI 10.1112/jlms/s1-22.2.107;
Hopcroft–Karp 1973 DOI 10.1137/0202019;
Edmonds 1965 DOI 10.4153/CJM-1965-045-4;
Abdulaziz–Mehlhorn 2026 DOI 10.1007/s10817-026-09747-y.
Bibliografia zweryfikowana w publikacjach
źródłowych. Dowody w skrypcie przedstawiono
samodzielnie, nie deklarujemy formalizacji
w asystencie twierdzeń.

## Niezależne modele

Python bez bibliotek zewnętrznych:
- 1600 grafów ogólnych (wszystkie n≤5 plus 500
  większych), w tym krawędzie równoległe.
  Oracle maksymalnej liczności przez DP na podzbiorach
  wierzchołków; 1400 przypadków wzoru Tutte'a–Berge'a
  z niezależnym maksimum po wszystkich S.
- 329 dodatkowych wszystkich początkowych skojarzeń
  dla n≤4; kontrola ścieżki powiększającej od
  dowolnego M względem dokładnej wartości optimum.
- 1293 kontrakcje, 438 zagnieżdżonych, 292 rozwinięcia,
  1234 wolne podstawy i 59 skojarzonych podstaw;
  sprawdzenie równoważności augmentacji przez
  niezależne oracle na G oraz G/C na każdym
  kontraktowanym przykładzie, zachowanie identyfikatorów,
  alternacji, prostoty i końców wolnych.
- Osobny kontrprzykład niepoprawnej kontrakcji
  bez łodygi: optimum G=3, skojarzenie M=2,
  skurczony graf ma optimum 1, czyli brak augmentacji.
- 4982 grafy dwudzielne (pełna enumeracja mniejszych
  rozmiarów i 300 większych), 5799 faz; dokładny
  oracle największego skojarzenia, ścisły wzrost
  długości w kolejnych fazach, sprawdzenie wszystkich
  dróg i rozłączności.
- JS rzeczywiste 5 klatek interaktywnego przykładu
  z kwiatem: skojarzenie, tożsamość krawędzi,
  naprzemienność przed/po rozwinięciu, końcowy
  zbiór {rp,bu,vt} PASS.
Modele PASS. Nie są zastępczym dowodem matematycznym.

## DG-01/1, DG-01/2, E3/R3/S3

Dwa pełne przejścia przez wszystkie bloki proof.
Definicje: o(H) dla grafu zerowego, maksimum po
podzbiorach, typy A,B,V,E,M, d_M:V→N∪{∞},
warstwa L_M, zbiór źródeł i celów; identyfikator
krawędzi multigrafu, cykl C z podstawą i łodygą,
nowy β∉V, pierwotne końce zachowane, Mbar
dokładnie obrazy zewnętrznych krawędzi M,
trzy własności lasu i statusy O/I/nieodkryty,
zakresy n,m,k,l. Wszystkie sumy jawnie
indeksowane; całki nie występują.
E3: 6/6 przykładów sprawdzonych:
K1,3 przeszkoda 3>1; deficyt K1,3=2 i C5=1;
dwie równoległe augmentacje długości 3 dla HK;
długości 1→3 w dwóch fazach; niedozwolona
kontrakcja bez łodygi i właściwa kontrakcja
z parzystym fragmentem b−u−v, dająca
skojarzenie {rp,bu,vt}. R3/S3: pełne nazwy
twierdzeń/algorytmów, język polski, źródła
przywołane bibliograficznie, zachowane etykiety,
termin ścieżka jako droga prosta, brak
niejawnych zależności od późniejszych rozdziałów.

## Integracja i odbiór lokalny

Katalog i master 45 źródeł, GW46 po GW05.
Historyczny skrypt algorytmiczny wybiera
referencyjnie domknięty prefiks 27 źródeł,
bez twardego założenia liczby plików i indeksów.
Symulacja routingu: wszystkie nowe ścieżki
zaklasyfikowane, compile_books tylko GW.
Reader 45 dokumentów, 923 etykiety,
738/738 rozstrzygniętych odsyłaczy,
zero braków, duplikatów i ostrzeżeń.
Strict strukturalny PASS.
Skład lokalny 477 stron, 3388426 bajtów,
trzy przebiegi aż do ustabilizowania odwołań,
zero ostrzeżeń i przepełnień w ostatnim przebiegu.
Wizualny odbiór fizycznych 103–115 PASS;
diagramy blisko tekstu, wyraźne, bez kolizji.
Interaktywny rysunek przy sec:gw-blossom-contraction,
desktop/mobile zdalnie w dedykowanym workflow.

Odbiór zdalny 83eb6419cc4e0ad6fa8a6b45170326c887a27d3e:
dedykowany GW46 51633022484 PASS (models 159596771061,
browser 159596770481, rzeczywiste kroki desktop/mobile),
GW05 51633022453 PASS, canonical 51633022533 PASS,
notation 51633022596, language 51633022518,
scope contract 51633022439 PASS.
Router 3/3 51633022896: scope PASS, full-book-pdf job
success; structural-audit zatrzymał się na przestarzałej
asercji len(bk["chapters"])==42 w historical advanced
foundations. Przejrzano wszystkie 27 plików testów
globalnego workflow, znaleziono cztery takie asercje
w rozdziałach 04–06, 07–09, 10–12 i Kuratowskiego.
Zastąpiono je dokładnym porównaniem aktualnej listy
katalogu i master, unikalnością i istnieniem źródeł.
Cztery funkcje integracji PASS przy 45 rozdziałach.
Pozostałe modele i ich asercje matematyczne bez zmian.
Automatyczny odbiór historyczny korekty w toku.
Formalny odbiór rozdziału GW46 na podstawie dedykowanego
CI/models/browser, canonical, R/J i lokalnego pełnego składu:
PASS. Rewalidacja pojedynczego odsyłacza GW05 PASS.
Historyczny globalny workflow 51634042394 na korekcie
fda2b843 nadal trwa w momencie niniejszego odbioru;
nie przypisujemy mu PASS. Odbiór całego skryptu oddzielnie.

Uzupełnienie 18:35 CET: historyczny globalny workflow
51634042394 po naprawie czterech integracyjnych asercji
zakończony PASS. Scope 159600182490 PASS, structural-audit
159600697309 PASS (33 kroki), full-book-pdf celowo
pominięty. Nie jest to produkcyjny odbiór całego 65-rozdziałowego
skryptu; potwierdza rewalidację historycznych modeli.
