# AA-26 — sceptyczny +1 i odbiór techniczny (2026-12-06)

Odrębny pełny sceptyczny odczyt na a5b668b7403a8a4ef8b7baba40be53e3a6caf8ad, blob dd704a1e9f89ad89955ea00130e0502b2b832c25. Dwa wcześniejsze czyste odczyty udokumentowano osobno. Wszystkie 12 zależności zgodne z ich zapisami. Kontrola przez asystenta, nie niezależna recenzja człowieka.

## Próby podważenia 12 dowodów i argumentów poza proof
1. Unitarność: nawet dla H={I} suma dodatnia; skalar zmienia wyznacznik o kwadrat, nie sprzężenie. Nie zakłada się z góry unitarności H.
2. Pełne podniesienia: inwolucja nie może mieć dwóch różnych wartości własnych przy det=1; macierz nietrywialnie jordanowska nie spełnia M²=I. Dla parzystego H Cauchy daje jądro, dla nieparzystego przecięcie z jądrem jest trywialne. Wniosek o cykliczności korzysta tylko z AA-25, nie z dowodzonej klasyfikacji SL2.
3. Dic_n: redukcja słów nie zakłada ich jednoznaczności; ta wynika z 4n różnych macierzy. Dla n=2 iloraz to V4, a nie C4. Wyłączenie n=1 zapobiega powtórzeniu grupy cyklicznej.
4. Przeciwobrazy: generator rzutowy dla n>1 ma dwa różne punkty stałe. Pełny przeciwobraz trywialnej grupy to ±I; dla D2 dowód z AA-25 nadal daje orbitę dwupunktową. Sprzężenie rzutowe podnosi się po normalizacji wyznacznika nad C, nie wymaga wyboru ciągłej gałęzi pierwiastka.
5. Rzędy podniesień: także m=1, m=2 i zmiana znaku kąta. Rząd dzieli 2m i jest wielokrotnością m, więc rozstrzyga m-ta potęga.
6. Charakter obrotów: iniektywność konieczna do zachowania rzędu. Dla 5-cykli rozdzielenie klas nie wymaga klasyfikacji automorfizmów A5; nieparzyste sprzężenie zamienia klasy, ponieważ centralizator jest parzysty. Dwa ślady różne i wyczerpują możliwości.
7. Splatanie: X lub Y może być osobliwe; det(X+tY) jest jednak wielomianem niezerowym. D dodatnia, jej odwrotna potęga komutuje z r1, Q0 rzeczywista i ortogonalna. Zmiana znaku wyznacznika działa właśnie w nieparzystym wymiarze 3.
8. Klasyfikacja: sprzężenie obrazu nie musi zachować oznaczeń elementów K, lecz wystarcza do sprzężenia pełnych przeciwobrazów. Porównanie rodzin o równych rzędach 24/48/120 odbywa się przez rzędy elementów, nie przez samą liczność. Cykliczność rozstrzyga także przypadki małe i nieparzyste.
9. Model kwaternionowy: sprawdzono znak M(k), hermitowskość -iM(x), kolejność współrzędnych (d,c,b), korektę orientacji przez -P oraz znaki w macierzy obrotu. Zgodność z AA-25 i izomorfizmem SU2. Nierozszczepialność: obraz inwolucji pod przekrojem musi być inwolucją spoza jądra, co jest niemożliwe.
10. Prymitywność: grupa trywialna i wszystkie cykliczne są przywiedlne; grupa skończona z prostą niezmienniczą jest diagonalizowalna po unitarności. Para różnych prostych nie musi być zachowywana punktowo; zachowanie jej daje orbitę długości najwyżej 2. Minima orbit 4/6/12 wykluczają imprymitywność pozostałych.
11. Forma orbity: działanie przez h^(-1) zapewnia prawidłową kolejność mnożenia; produkt niezerowy, znak centralnego -I wynika z jednorodności, niezależnie od wyboru skalowania funkcjonałów.
12. Minimalny stopień: wykluczono d=0; przypadek F(z,1)=stała daje prostą y=0, czynniki wielokrotne nie zwiększają liczby różnych prostych ponad d. Zbiór zer zachowany w obie strony, więc zawiera pełną orbitę. Nie utożsamia się półniezmiennika z niezmiennikiem ani nie wyprowadza pełnej kompletności algorytmu Kovacica.

## Cztery przykłady
Q8: weryfikacja kwadratów i antyprzemienności, siedem inwolucji C2^3 kontra jedna. Tabele rzędów: rozróżnienie parzystych i nieparzystych podniesień, zgodność z poprzednią niezależną enumeracją. Generatory kwaternionowe: sprawdzono minimalne dane generujące jądro, obraz i przechodniość; dla dwudziestościanu zachowanie v, pięciu w_i i wektorów przeciwnych, rząd 5 i stabilizator; nie zakłada się rzędu 120 przed kontrolą obrazu. Para osi: xy zmienia znak przez J, więc nie jest niezmiennikiem, kwadrat jest. Brak koniecznych poprawek i nowych przykładów.

Wynik merytoryczny: PASS, procedura 2+1 zakończona. 12 dowodów, 4 przykłady, 18 etykiet, 22 wystąpienia zwykłych odsyłaczy (17 celów) oraz jeden odsyłacz tematyczny atlasref. Cel prz:lin31-spin3 istnieje w AL-24; nawigacja aplikacji przez historyczny identyfikator LA-31 nie była testowana. Nie zalicza się runtime aplikacji w tym raporcie.

## Zależności
- chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex: e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e
- chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex: 2423971275a161e72b43a34fa15c80d47a1af6e7
- chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex: 46d02659ef36db23bcc2cc68f95999673a5ad36a
- chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex: 570163973a744a4221fd8122b90efccaaaa0ec6c
- chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex: 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3
- chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex: 31086ba7943f63da334cfdf746db8b6ef6f23caf
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 667e439d8792bb6b55a2c0ceabb278fa7fe83533
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: 55315dd98593584d2a002ac253c0caf29512d136
- chapters/pl/representation_theory/01-reprezentacje-grup-i-twierdzenie-maschkego.tex: d6dbcf78b50258aa8470a86bf55a42bb3834e55e
- chapters/pl/representation_theory/02-lemat-schura-charaktery-i-ortogonalnosc.tex: 5b9d126cab593842c802073f5c3b501912bbc695
- chapters/pl/linear_algebra/24-grupy-pin-spin-i-spinory.tex: 74651f84d04e3d2df49fa82301aa1faffe265eef
- chapters/pl/differential_algebra/08-trzeci-przypadek-kovacica-i-skonczone-grupy-galois.tex: 68b9b66d9722f2d4904373dd6493146f4c2458ce

## Odbiór techniczny
Run 47584523858, job 145876345801, bramka notacyjna 47584523957: PASS (3724 testy, manifesty, stabilizacja kompilacji, publikacja). Artefakt 15959729379 pobrano; validated-revision.txt wskazuje 96db233aac0fa49ba0186f227e229f75aa295a9e. Porównanie z a5b668b7403a8a4ef8b7baba40be53e3a6caf8ad: 18 commitów, zmiany wyłącznie w rejestrach i raportach, szkicu ALG-20 oraz frontendzie aplikacji i jego teście; bez zmiany wejść kompilacji AA i jego zależności. Nie ponawiano CI mechanicznie.

PDF abstract_algebra.pdf: 215 stron, SHA-256 b07836c57c69329a71d63f494f82fa6927d7b15d1112c2d8b34d59c88dfe3a3d. Wyrenderowano i obejrzano wszystkie 7 stron fizycznych 209–215 (drukowane 201–207). Sprawdzono skład wzorów, obie tabele rzędów, tabelę obrotu, marginesy, zakończenie rozdziału i widoczne odsyłacze: bez zauważonych usterek. Ekstrakcja: brak ?? i znaków zastępczych w sprawdzanych stronach. Końcowy log nie zawiera dopasowań do undefined refs/citations, multiply defined, rerun, missing aux, overfull, missing character, duplicate destination.

Formalny odbiór E3/DG-01 AA-26: PASS na aktualnym blobie. Bez zmian TeX. Globalna spójność całego AA i nawigacja aplikacji pozostają odrębnymi kontrolami.
