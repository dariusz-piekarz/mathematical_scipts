# GW-47 — matroidy i algorytmy zachłanne

Nowy rozdział według planu pomiędzy GW39 i GW40. 16 dowodów, 8 przykładów, 5 sekcji, 1 rysunek statyczny. Dotychczasowy GW39 zmieniony wyłącznie przez odsyłacz do GW47. Wszystkie konstrukcje skończone.

## M1: kontrola twierdzeń w kolejności

1. Rozszerzenie niezależnego do maksymalnego: skończoność; aksjomat powiększania daje wspólną liczność.
2. Charakterystyka baz: (I3) na B1 bez x i B2. W odwrotnym kierunku baza B1 zawierająca I maksymalizuje przecięcie z bazą B2 zawierającą J. Brak powiększenia wymusza B1∩J=I∩J; nierówność liczności pozwala wybrać x poza I, wymiana zwiększa przecięcie z B2.
3. Submodularność: rozszerzenia bazy A∩B do bazy A i bazy A∪B. Dodatkowe elementy leżą w B\A, wraz z pierwszą bazą są niezależne.
4. Odwrotna charakterystyka rzędu: przyrost co najwyżej jeden dzięki rzędom jednoelementowych zbiorów, całkowitość. Brak powiększenia oznacza zerowy przyrost, który submodularność propaguje na większe zbiory. Monotoniczność przeczy |I|<|J|. Rozszerzenie do bazy A i ten sam argument dają dokładnie zadany rząd.
5. Domknięcie: monotoniczność przez submodularność, rząd nie zmienia się przy skończonym dodawaniu elementów domknięcia, idempotencja.
6. Eliminacja obwodów: ich przecięcie jest niezależne, submodularność daje rząd sumy ≤ liczność minus dwa. Jedyność obwodu fundamentalnego przez eliminację nowego elementu; wymiana wyłącznie na jego pozostałych elementach.
7. Matroid grafowy: argument liczności składowych, nowa krawędź między nimi nie tworzy cyklu, rząd |V|-c. Bazy i obwody opisane bez dodatkowych założeń o spójności.
8. Matroid liniowy: wymiar rozpiętości i niezależność; reprezentacja grafowa przez dowolną orientację. Cykl daje relację ze współczynnikami ±1 także w charakterystyce 2; dla lasu eliminujemy liście.
9. Dualność: wymiana poprzez unikalny obwód fundamentalny niezawarty w drugiej bazie; dopełnienia dają rodzinę baz. Rząd dualny przez maksymalne przecięcia baz z E\A. Dwukrotna dualizacja.
10. Matroid kografowy: niezależność D oznacza istnienie lasu rozpinającego w E\D, równoważne zachowaniu liczby składowych. Minimalna zależność = minimalne rozspojenie. Pętle i elementy obligatoryjne: rozszerzenie do bazy, dopełnienie, spadek rzędu o jeden; mosty grafowe.
11. Usunięcie dziedziczy aksjomaty. Kontrakcja wyznaczona przez bazę D, powiększenie odziedziczone, rząd przez rozszerzenie bazy D w A∪D; niezależność od wyboru bazy D.
12. Algorytm zachłanny: każdy prefiks wybiera bazę prefiksu, bo odrzuconych elementów nie można dodać później. Nierówności dla każdego prefiksu i sumowanie teleskopowe, wspólna liczność baz pozwala na dowolne rzeczywiste wagi. Kruskal jest dokładnie przypadkiem matroidu grafowego. Odwrotność: brak powiększenia I przez J, wagi 1+ε na I, 1 na J\I, 0 poza, 0<ε<1/|I|, wynik gorszy od J. Dla niezależnych zbiorów nieujemność wag potrzebna w argumencie rozszerzania.

## M2: niezależna weryfikacja i przypadki graniczne

Sprawdzono alternatywnie bazowanie przez zawieranie, rzędy podzbiorów, kontrakcję przy różnych bazach D, dualność na pustym zbiorze i rządzie 0, obwody jednoelementowe (pętle), grafy niespójne/izolowane, charakterystykę 2, wagi ujemne dla baz i nieujemne dla dowolnych zbiorów niezależnych. Kontrprzykład skojarzeń na drodze czterech wierzchołków pokazuje, że dziedziczność nie wystarcza do zachłanności. Brak zależności dowodów od przyszłych rozdziałów GW06/12; ich odsyłacze są informacyjne.

Niezależna enumeracja wszystkich niepustych rodzin dziedzicznych na zbiorach 0–4-elementowych: 194 rodziny, 92 matroidy i 102 niematrody z rzeczywistymi kontrprzykładami algorytmu zachłannego. W każdej rodzinie matroidowej sprawdzono niezależność, bazy, rzędy i submodularność, obwody i wymianę, idempotencję domknięcia, dualność/rząd dualny, kontrakcję względem wszystkich baz podzbioru oraz optimum bazy dla wszystkich wag z {-2,0,1}. 1650 grafów: rząd kolumn incydencji nad F2 porównany z |V|-c. PASS.

## DG-01 × 2, E3/R3/S3

DG1: kompletne typy E, I, funkcji rzędu, wag i rodziny wektorów, skończoność, niepustość rodzin baz i przypadek n=0, dziedziny wszystkich działań. DG2: każdy krok wymiany i argument cardinalności, warunek całkowitości w charakterystyce rzędu, brak używania nieudowodnionej teorii matroidów, rozróżnienie maksimum po bazach i po podzbiorach. Całki nie występują. R3: wszystkie etykiety, właściwa kolejność, nowy odsyłacz GW39→GW47 bez zmiany dowodów GW39. S3: polskie nazwy i konsekwentny rząd, obwód, niezależność, baza, brak nieokreślonych skrótów.

E3: U_{k,n} i matroid partycyjny, trójkąt z mostem (rząd 3, 3 bazy, fundamentalny trójkąt), reprezentacja trzech wektorów (U_{2,3}), dualność trójkąta U_{1,3}, kontrakcja i usunięcie U_{2,4}, baza partycyjna o wadze 12, skojarzenie zachłanne 3/2 wobec optimum 2. Wszystkie z uzasadnieniami. Ilustracja statyczna pokazuje obwód fundamentalny na właściwym przykładzie.

Reader: 46 źródeł, 972 etykiety, 788/788 odsyłaczy, brak konfliktów i braków. Strict PASS; context_scan GW39/GW47 bez trafień. Lokalny skład 497 stron 3508048 B, zero ostrzeżeń; wizualnie fizyczne strony 155–161, w tym rysunek na 158. Dedykowany CI oczekuje po commicie. Globalny odbiór produkcyjny oddzielnie.

## Odbiór techniczny na ITER6
Źródło cbb55f21cb05fedc1accb322bf677a43a410ba0c, GW47 blob d6e44394a15b8fde322b453f180437e771ae4b8f, GW39 delta odsyłacza 88f49c35e00ffeaa9151e691cc5d5b5e2e949f51 (bez zmian twierdzeń ani dowodów).
Dedicated GW47 51638847751 job 159616209266 PASS; GW39 51638847633 job 159616209030 PASS; canonical 51638847731 job 159616209705 PASS, language 51638847639, notation 51638847675, scope 51638847576 PASS. Router 2/3 51638848050: graph-algorithms 159616824039 (31 wykonanych kroków), chapter-pdf 159616824264 PASS (instalacja TeX, trzykrotny skład, rzeczywisty artefakt). Router 3/3 51638848328: graph-global structural 159616829781 (33 kroki), full-book-pdf 159616829827 PASS (pełny skład trzykrotny, standalone renderer i upload). Wykonano książkę GW, inne podręczniki pominięto w routerze. W niezależnych workflow manifestowych stwierdzono stare manifesty AA, ALG, AL (51638847618/51638847658/51638847606); generator czyta z katalogu tylko wpis właściwego skryptu i hashuje jego pliki, a delta catalog/books.json jest wyłącznie dodaniem jednego wiersza GW47. Nie jest to błąd matematyczny ani integracyjny GW i nie należy aktualizować równoległych prac innych książek.
