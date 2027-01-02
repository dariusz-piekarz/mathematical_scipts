# GW-39 — minimalne lasy rozpinające: rozbudowa i pełny audyt

Data 2026-12-24. Zakres: cały rozdział 39, a nie tylko delta; 16 bloków dowodowych, 6 przykładów, 2 rysunki statyczne.

## M1 — ponowna kontrola dowodów

- Istnienie MSF: wybór minimum w każdej skończonej rodzinie drzew, liczność n-c również dla grafu pustego. Rozróżnienie grafu i zbioru krawędzi doprecyzowane.
- Własność przekroju: wymiana na jedynym cyklu, usuwana krawędź nie należy do zachowywanego lasu. Ścisłe minimum należy do każdego MSF. Własność cyklu: usunięcie cięższej krawędzi i ponowne połączenie dwóch rozdzielonych części.
- Certyfikat: konieczność przez wymianę; dostateczność przez wybór MSF z maksymalną liczbą wspólnych krawędzi. Wybór f z T\S wymusza na drodze w S krawędź e z S\T; droga T dla e zawiera f i wymiana zwiększa część wspólną. Ścisłe nierówności i przypadek równości dają odpowiednio jednoznaczność i drugi MSF.
- Maksimum na drodze: nowy dowód rekurencji podnoszenia binarnego, osobne gałęzie do LCA; pusta gałąź daje -∞, co ma znaczenie przy ujemnych wagach. O(n log(n+1)) przygotowania, O(log(n+1)) zapytania. Weryfikacja wszystkich krawędzi i lasu O((n+m)log(n+1)).
- Luka optymalności: każde niezależne zaburzenie może zmniejszyć lukę o co najwyżej 2ε. Na granicy wybór e i f o minimalnej luce daje remis; wszystkie pozostałe nierówności nadal nieostre. Przy przekroczeniu granicy zamiana daje mniejszy koszt.
- Różne wagi: najmniejsza krawędź różnicy symetrycznej; cykl zawiera krawędź spoza drugiego drzewa, stąd ścisła poprawa. Odwrotność fałszywa dla drzewa o równych wagach.
- Algorytm Kruskala: indukcja zachowania rozszerzalności lasu, każda wcześniejsza lżejsza krawędź obecnego przekroju musiałaby zostać przyjęta. DSU: las rodziców, poprawne rozmiary korzeni, podwojenia przy zwiększaniu głębokości, kompresja nie zwiększa głębokości. Granica logarytmiczna w zupełności wystarcza do dowodu kosztu; silny wynik amortyzowany jest oznaczony jako zewnętrzny i nie jest używany.
- Algorytm Prima: początek indukcji, nieaktualne wpisy, wszystkie krawędzie przekroju w kopcu, brak wychodzących krawędzi kończy właściwą składową. Każda krawędź najwyżej raz wpisana i raz pobrana.
- Algorytm Borůvki: nowy lemat wspólnego porządku, wybór leksykograficznie najmniejszego MSF, wymiana poprawiająca koszt albo porządek; wszystkie wybrane naraz krawędzie należą do jednego kanonicznego MSF. Poprawność i brak cyklu, zakończenie, liczność. W każdej nierozpiętej składowej pomocniczy graf wyborów nie ma izolowanych wierzchołków, więc liczba części maleje co najmniej dwukrotnie. Koszt fazy O(n+m), także dla rozłącznych składowych.

## M2 — próba obalenia i odrębna kontrola

Osobno zbadano graf pusty, izolowane wierzchołki, graf niespójny, wagi ujemne, remisy i przypadek gdy G jest lasem. Jednoczesny wybór dowolnej najlżejszej krawędzi nie jest poprawny przy niespójnych remisach (trójkąt); wspólny porządek i kanoniczny MSF rozwiązują problem. W dowodzie certyfikatu oba końce e muszą należeć do tej samej składowej T, co wynika z założenia rozpinania. Ścisłość warunku jednoznaczności nie może być zastąpiona nieostrym. Złożoność Borůvki nie zakłada dowodu amortyzacji DSU i nie twierdzi przyspieszenia równoległego bez modelu obliczeń.

Niezależna enumeracja wszystkich rozpinających lasów (DFS zamiast DSU): 4166 małych grafów z wagami -1, 0, 2 lub brakiem krawędzi; porównano wagę i dokładny kanoniczny zbiór krawędzi. Kolejne 1000 grafów losowanych z ujemnymi/zerowymi wagami, porównanie z algorytmem Kruskala oraz liczba składowych i granica faz. 48114 zapytań o maksimum drogi: podnoszenie binarne kontra jawne DFS. Wszystkie PASS. Historyczny test: 4166 małych i 490 większych grafów, 128 testów wysokości DSU, 57 pudełek zaburzeń/255 wierzchołków, certyfikat, przekroje, cykle PASS.

## DG-01, przejścia 1 i 2; E3/R3/S3

Pierwsze przejście: pełne dziedziny wag, zbiór krawędzi vs podgraf, niepusta droga dla maksymalizacji, przypadki puste; poprawiono zapis liczby krawędzi i rozciągnięto P_T na dowolną parę w jednej składowej. Drugie: indukcja w obu metodach zachłannych, precyzyjne porównywanie przy remisach, znacznik -∞ i korzenie, zakres indeksów skoków, warunek n≥1 dla logarytmów, koszt inicjalizacji i końcowej fazy. Założenie grafu prostego nieskierowanego z wagami rzeczywistymi obowiązuje w całym rozdziale. Brak całek.

E3: sześć jawnych przykładów — granica perturbacji (koszty 9/2, 9/2, 7), równy trójkąt Borůvki (2), dwie fazy (6), pięć wierzchołków (8), trzy równoważne MST trójkąta oraz drzewo z remisami; rozłączny graf z ujemną wagą (-2). R3: odsyłacz do GW44, zachowane etykiety, brak zdublowanych; S3: język i konsekwentne pojęcia. Dotychczasowe interaktywne ilustracje Prima i Kruskala zachowane przy odpowiednich twierdzeniach. Nowy schemat statyczny pokazuje dwie fazy Borůvki z wagami 1,2,3,5; jeden rysunek, bez dublowania treści interaktywnej.

Lokale: reader 45 źródeł, 947 etykiet, 773/773 odsyłaczy, bez braków i niejednoznaczności; strict PASS i kontrola kontekstu matematycznego bez trafień. Router kompilacji obejmuje wyłącznie GW; kontrola referencji odrębna. Dedykowany workflow GW39 obejmuje oba modele i strict; odbiór zdalny do odnotowania po wykonaniu.

Końcowy lokalny skład: 490 stron, 3464598 B, bez ostrzeżeń ani overfull/underfull; sprawdzono fizyczne strony 145–154, w tym obydwa rysunki (153–154). PDF kontrolny do kolejnego pięciorozdziałowego punktu odbioru.

## Odbiór techniczny na ITER6
Źródło: commit 0d045f6553e2099c57c1585eb943565690843786, blob 3315c1fb69d5c72afb24d4412ebc9af874e41676. Dedykowany CI 51637827739 (job 159612809180): wszystkie trzy kroki modeli i strict wykonano z wynikiem PASS. Canonical 51637827731, notacja 51637827812, język 51637827744, contract 51637827758 i routery 51637828623/51637828546 PASS.
