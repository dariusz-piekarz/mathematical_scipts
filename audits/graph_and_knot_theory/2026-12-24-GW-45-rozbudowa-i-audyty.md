# GW-45 — Grafy skierowane, kondensacja i turnieje

Nowy rozdział za GW-03, przed GW-04, w zatwierdzonej kolejności.
17 dowodów, 9 przykładów, 6 sekcji, 6 definicji, trzy rysunki
statyczne i jedna interaktywna ilustracja konstrukcji Hamiltona.
GW-03 zmieniony wyłącznie przez odsyłacz do nowego rozdziału.

## M1 — przejście matematyczne po wszystkich 17 dowodach

1. Relacja wzajemnej osiągalności: równoważność oraz
   pozostawanie wszystkich wewnętrznych wierzchołków
   spacerów w klasie; maksymalność i rozłączność.
2. Osiągalność klas: podniesienie spaceru w kondensacji
   za pomocą reprezentantów łuków i wewnętrznej spójności;
   projekcja spaceru z usuwaniem kolejnych powtórzeń klasy.
3. Kondensacja bez cykli: wzajemna osiągalność dwóch różnych
   klas przeczyłaby ich odrębności.
4. Słaba spójność kondensacji równoważna słabej spójności
   wyjściowego grafu, również konwencja grafu zerowego.
5. Porządek składowych: zwrotność, przechodniość, antysymetria.
6. Istnienie źródła i ujścia: skończoność i powtórzenie przy
   chodzeniu wzdłuż poprzedników/odwróconych kierunków.
7. DAG i porządek topologiczny: wzrost indeksów, indukcja
   przez usunięcie źródła, przypadek pusty.
8. Jedyność listy topologicznej i konieczność łuków między
   sąsiednimi wierzchołkami (zamiana miejscami).
9. Relacja osiągalności jako porządek częściowy: antysymetria
   i brak pętli; oba kierunki i eksplikacja liniowego rozszerzenia.
10. Redukcja przechodnia: łuki pokryć wymuszone w każdym
    podgrafie o tej samej osiągalności; indukcja po rozmiarze
    otwartego przedziału; jedyność tylko w prostym DAG.
11. Liczba łuków/stopnie turnieju: każda para dokładnie raz.
12. Przechodniość turnieju: brak trójkąta skierowanego,
    acykliczność i jedyny liniowy porządek.
13. Kondensacja turnieju: każda para składowych posiada łuk,
    przeciwne kierunki przeczyłyby acykliczności.
14. Twierdzenie Rédeia: wstawianie nowego wierzchołka przed
    pierwszym przegrywającym z nim lub na koniec.
15. Twierdzenie Camiona: maksymalny cykl, wstawianie
    pojedynczego wierzchołka o mieszanych kierunkach lub
    dwóch z rozłącznych klas U,W wzdłuż łuku U→W.
16. Twierdzenie Landaua: konieczność sum częściowych,
    rozkład przy równości, odjęcie k od drugiej grupy,
    całkowitość ostrych nierówności i modyfikacja skrajnych
    stopni, skończoność przez sumę kwadratów, odwrócenie
    kroku przez łuk lub ścieżkę długości dwa.
17. Liczba cyklicznych trójek: każda niecykliczna trójka
    posiada dokładnie jedno źródło, wybór dwóch wyjść.

## M2 — sceptyczny odbiór i niezmienniki

Powtórne przejście: graf zerowy (brak SCC, pusty porządek,
słaba spójność fałszywa), pojedynczy wierzchołek bez pętli
i z pętlą (osiągalność antysymetryczna w obu, ale
acykliczność wyłącznie w pierwszym), przeciwne łuki,
zachowanie krotności w definicji grafu nieskierowanego.
Przestrzeń składowych nie jest dowolnym ilorazem:
przykład drogi a→b→c z utożsamieniem a,c daje cykl.
W kondensacji nie ma pętli z definicji; projekcja i
podnoszenie spacerów jawnie realizowane w obie strony.
W źródle dla DAG musi być niepusty zbiór wierzchołków.
Jedyność porządku topologicznego nie wynika z jedyności
źródła/ujścia. Redukcja przechodnia nie jest jednoznaczna
co do identyfikatora przy łukach równoległych.
W turnieju z ≤2 wierzchołkami Camion nie ma zastosowania;
dla n≥3 silna spójność daje niepusty zamknięty spacer,
więc cykl istnieje. U i W niepuste: w przeciwnym
razie jednokierunkowy przekrój; pierwszy łuk wychodzący
z U na drodze do W nie może prowadzić do cyklu.
Landau: gdy k=n−1, warunek sumy daje s_n≤n−1;
ostrość daje s_n≤n−2 i s_1≥1. Kolejne modyfikacje
nie łamią uporządkowania ani całkowitości, suma kwadratów
rośnie, a wszystkie elementy nadal są ograniczone.
Przy odwracaniu modyfikacji większy stopień y niż x
wymusza łuk y→x lub z=y-sąsiadem z→x; odwrócenie
dwóch łuków nie zmienia stopnia z. Warunek konieczny
obejmuje wszystkie właściwe sumy i całkowitą równość.
Sprawdzono rzeczywiste domeny i kwantyfikatory, bez
nieuzasadnionych zastosowań późniejszych twierdzeń.

Niezależne modele Python:
- 4627 grafów skierowanych (włącznie z pętlami dla n≤3),
  70210 par osiągalności; BFS kontra domknięcie Floyda,
  graf kondensacji, relacja osiągalności składowych,
  słaba spójność i indukowana silna spójność;
- 573 DAG, niezależna enumeracja permutacji,
  208 jednoznacznych porządków, 573 redukcji
  z kontrolą zachowania osiągalności i konieczności pokryć;
- 1099 wszystkich turniejów dla 1≤n≤5, 500 turniejów
  deterministycznie losowanych dla 6≤n≤10.
  Niezależna enumeracja cykli Hamiltona dla n≤5,
  konstrukcje Rédeia i Camiona, przechodniość,
  3-cykle, kierunki składowych;
- 175 niemalejących ciągów wyników dla 1≤n≤5
  porównano z rzeczywistymi turniejami, 98 dopuszczalnych
  ciągów do n=7 odtworzono konstruktywnie niezależnym
  modelem Landaua, dodatkowe 500 losowych realizacji.
- 800 stanów silnika JS ilustracji (wszystkie 32 orientacje
  losowania i rozmiary 3..7; bez powtórzeń, każda para
  dokładnie raz, wszystkie łuki drogi poprawne) PASS.
Całość PASS, z wyraźnym odróżnieniem modeli od dowodów.

## DG-01/1, DG-01/2, E3/R3/S3

DG-01/1: definicje i typy D,V,A, klas, grafu prostego
skierowanego, osiągalności, ilorazu, cyklu (pętla,
przeciwne łuki), porządku topologicznego i pokrycia.
Wszystkie odwołania do GW-03 i własnych etykiet dostępne.
DG-01/2: 17/17 bloków proof, argumenty zewnętrzne nie
są przyjmowane bez dowodu; n=0/1/2 rozpatrzone tam,
gdzie trzeba; dokładne indeksy sum Landaua, przynależność
U,W do V poza V(C) i minimalność redukcji, jawna
jednoznaczność reprezentantów w prostym DAG.
Wzory bez całek, indeksy sum określone.
E3: 9/9 przykładów: składowe {a,b},{c,d},{e};
dwa porządki topologiczne rombu; redukcja łańcucha;
cykliczna i przechodnia trójka; ranking 3 grup;
wstawianie x między a i b; rozbudowa cyklu o u,w;
ciąg (1,1,2,2) i niemożliwy (0,0,3,3);
dwie rzeczywiste cykliczne trójki {1,2,4},{1,3,4}.
R3/S3: pełne nazwy twierdzeń, polskie słownictwo
(graf, wierzchołek, łuk, porządek częściowy),
brak niezdefiniowanych symboli i niejawnych
zależności od algorytmów SCC, które będą w GW-37.
Rysunki: kondensacja, dwa porządki topologiczne,
wstawianie nowego wierzchołka. Interaktywny
GW45 przy sec:gw-tournament-hamilton, nie dubluje
rysunku topologicznego GW-37; model JS PASS,
rzeczywisty desktop/mobile w dedykowanym workflow.

## Integracja i odbiór lokalny

Katalog i master: 44 źródła, nowy ID 45 po 03,
zachowane wcześniejsze etykiety, GW03 jawny link
do nowego GW45. Reader: 44 dokumenty, 874 etykiety,
697/697 rozstrzygniętych odsyłaczy, zero ostrzeżeń,
duplikatów i braków. Strict strukturalny PASS.
Dopasowano historyczną bramkę algorytmicznego PDF:
dawne twarde 42 źródła i indeksy [-8] itd. zastąpiono
rzeczywistą zgodnością katalog/master oraz sprawdzonym
porządkiem ID 37–43,06. Lokalny test jej dokładnego
skryptu dał referencyjnie domknięty prefiks 26 jednostek.
Router: dokładne wejścia dedykowanego GW45 workflow
i ilustracji, wspólny Preview jako Reader, nie wspólny
TeX; symulacja wszystkich zmienionych ścieżek
scope_resolved=true, compile_books wyłącznie GW.
Lokalny końcowy samodzielny GW 458 stron, 3276885 bajtów;
po korekcie szerokości wzoru U,W zero ostrzeżeń
i przepełnień. Odbiór wizualny fizycznych stron 72–81:
rysunki i wzory czytelne. GW03 link rewalidowany
bez powtarzania jego niezmienionych dowodów.

Odbiór zdalny 149619341464ba8cf22a97db1bd75d5f8eacb84f:
dedykowany GW45 51628233152 PASS (159580783544 models,
159580782926 browser z 18 konfiguracjami desktop/mobile),
GW03 51628233217 PASS, canonical 51628233190 PASS,
notation 51628233095 PASS, język 51628233740 PASS,
scope contract 51628233008 PASS. Historyczna bramka
algorytmiczna 51628232914: scope i chapter-pdf PASS,
finite-models zatrzymał się na przestarzałej asercji
inputs[6] == REL i len(inputs)==42 (159581120848).
Zidentyfikowano ten sam kontrakt stale w 7 historycznych
testach integracji GW-37–43; zastąpiono indeksy i liczbę
źródeł przez zachowaną zgodność katalog/master, unikalność
ID, obecność konkretnego rozdziału i kolejność względną
05,37,38,39,40,41,42,43,06. Wszystkie 7 funkcji integracji
na 44 źródłach PASS lokalnie. Modele matematyczne
niezmienione; ponowienie CI automatyczne.
PDF kontrolny po pięciu opracowanych rozdziałach wysłany
24 XII 17:50 CET: 458 stron, wersja Library 1;
lokalny SHA256 45725e4c3427e395818a2012375578b04f842fbbb95e7aa92357fb167050dbe4.
Historyczna bramka po usunięciu sztywnych pozycji:
51628970744 PASS, scope 159583243907 PASS,
finite-models 159583651108 PASS (wszystkie 31 kroków);
chapter-pdf celowo pominięty w delcie testów. Formalnie
zamykamy GW45 i jedynie odsyłacz GW03. Wszystkie
niezmienione dowody GW03 zachowują poprzedni odbiór.
