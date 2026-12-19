# DA-14 — sceptyczny odbiór zmienionej teorii i pokrycie DK-01

Data 2026-12-09, DA-owner. Migawka 4225942d9b9732fc38b682357471579c98a89882, blob wejściowy d7c10288a5bda04f1e1a708a8e45858a44b5111d, historyczny blob 91ce6f379ea10f60b679b69cd49bfe84805edc3e. Pierwszy odczyt: 2026-12-09-DA-14-local-revalidation-dependencies-01.md (1975cb034c62e1602e170b005384a595d0e3d0c4). Drugi: 2026-12-09-DA-14-targeted-stabilization-02.md (e381383c095bee85f87270c824fcdf49b0d4d2ca). Historyczne odczyty niezmienionych dowodów i rachunków zachowane; nie powtarzano testów JS ani pełnych audytów.

## Sceptyczny odczyt — 13 zmienionych grup

| Jednostka | Próba podważenia kompletności | R3 | S3 |
|---|---|---|---|
| da:def:partial-differential-field | Derywacje identyczne na K mogą różnić się na E; przedłużenia są indeksowane, nie wymaga się liniowej niezależności. Złożenie z zerowym wielowskaźnikiem jest identycznością na właściwym ciele. | PASS | PASS |
| da:thm:partial-polynomial-universal | Dla powtarzających się derywacji na K nie narzuca się równości formalnych generatorów R. Ewaluacja może je identyfikować, ale nadal istnieje i jest jedyna; dowód wykorzystuje komutowanie na E. | PASS | PASS |
| da:lem:partial-dickson | B może być pusty albo mieć kilka minimalnych elementów; lokalna minimalność poniżej beta implikuje globalną minimalność, ponieważ nu<=lambda<=beta. Brak założenia skończoności B nie szkodzi. | PASS | PASS |
| da:def:partial-reduced | Dla A stopnia 1 redukcja zakazuje nawet samego lidera. Dla A wyższego stopnia redukcja dopuszcza niższe potęgi lidera; definicja charakterystyczności nie myli tego z brakiem wszystkich liderów. | PASS | PASS |
| da:thm:partial-characteristic-existence | Ideał zwykły, niekoniecznie różniczkowy: algorytm wyboru używa tylko redukcji, nie różniczkowania elementów ideału. Zakończenie wynika z antyłańcucha, nie samego rosnącego porządku. Dla ideału zerowego wybór pusty jest poprawny. | PASS | PASS |
| da:lem:partial-separant | Niepierwszy ideał nie daje odwracalności I_A,S_A; teza mówi wyłącznie o nieprzynależności. Wzór dla dowolnego A nie opiera się na hipotezie charakterystyczności; niezerowość separantu zapewnia char 0. | PASS | PASS |
| da:thm:partial-parametric-jets | Przy r mniejszym od rzędów pewnych liderów ich stożki nie wpływają na filtrację; indukcja używa tylko wcześniejszych zmiennych w rankingu według całkowitego rzędu. Przy wielokrotnej reprezentacji właściwej pochodnej wystarcza dowolne A; mianownik jest niezerowy po ewaluacji. | PASS | PASS |
| da:thm:partial-kolchin-polynomial | Dla a=0 wielomian może być zerowy, a lider z indeksem 0 usuwa całą rodzinę. Wielomianowa postać dwumianu jest stosowana dopiero powyżej skończonego progu. Puste H i puste L_i mają odrębne właściwe znaczenie. | PASS | PASS |
| da:thm:partial-differential-dimension | Dla k różnego od m definicja h_b działa bez zmiany R dla a; k=0 nie wymaga nierówności, d>=0. Dowód ogranicza każdą skończoną podrodzinę niezależną, więc także liczebność dowolnej rodziny. Nie wnioskuje o niezmienniczości niższych współczynników. | PASS | PASS |
| Tekst ciągły: ideał różniczkowy | S pusty daje ideał zerowy, S zawierający 1 daje R; jądro ewaluacji unitalnej do ciała nie jest R. Zamknięcie na D_j wynika z przesuwania wielowskaźnika. | PASS | PASS |
| Tekst ciągły: porządek i ranga | Porządek zachowany po przesunięciu, także dla różnych rodzin i równych rzędów; nie zależy od liczby występujących zmiennych w konkretnym wielomianie. Ranga dotyczy A spoza K. | PASS | PASS |
| Tekst ciągły: filtracja | E może być większe niż generowane ciało; p i h_a zależą od a i K, nie od wyboru większego E. Dodatkowe E=K<a> występuje dopiero w tezie wymiarowej. | PASS | PASS |
| Tekst ciągły: granice zakresu | W formule dla s=1 symbol d był lokalnie wprowadzony w poprzednim twierdzeniu, a nie w ogólnych ustaleniach filtracji. Po przykładach należy przywrócić jego definicję. Formuła matematyczna bez zmiany. | PASS | defekt → PASS po doprecyzowaniu |

Dodatkowa poprawka S3: w ostatniej sekcji jawnie związano d jako liczność indeksów i z pustym L_i; odsyłacz do da:thm:partial-differential-dimension. Commit c8d4d489f479470dffe020e038f9fb800369d8a0, blob 3dfae85912a1897c2369879d1706028ee4ec437d. Odczyt po zapisie: d jest określone z danych filtracji także gdy E jest większe od K<a>; w s=1 każda pusta rodzina daje T+1, a niepusta e_i; zsumowanie daje dokładnie przytoczony wzór. Definicja nie zmienia hipotez, wyników, dowodów ani rachunków. Cały tekst przed ostatnią sekcją identyczny bajtowo, lista 13 etykiet niezmieniona. Lokalny odczyt doprecyzowania PASS. Nie otwierano żadnej innej jednostki z powodu tej zmiany.

## Rozliczenie pokrycia R3/S3 aktualnego szkicu

Zakresy wierszy w blobie 3dfae85912a1897c2369879d1706028ee4ec437d; nagłówki, odstępy i komentarz statusowy nie są jednostkami matematycznymi. Wstęp 5–9 stanowi zapowiedź zakresu; ograniczenie wzrostu przy jednej derywacji wynika z DA-13, nie jest nowym twierdzeniem (R3 PASS, S3 PASS).

| Jednostka | Zakres | R3 | S3 | Dowód pokrycia |
|---|---|---|---|---|
| da:def:partial-differential-field | 13–38 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:thm:partial-polynomial-universal | 40–85 | PASS | PASS | odczyty 1,2,sceptyczny |
| Ideał różniczkowy i generowanie | 87–102 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:lem:partial-dickson | 106–136 | PASS | PASS | odczyty 1,2,sceptyczny |
| Porządek i ranga | 138–155 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:def:partial-reduced | 157–175 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:thm:partial-characteristic-existence | 177–217 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:lem:partial-separant | 219–266 | PASS | PASS | odczyty 1,2,sceptyczny |
| Filtracja i L_i | 270–288 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:thm:partial-parametric-jets | 290–334 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:thm:partial-kolchin-polynomial | 336–383 | PASS | PASS | odczyty 1,2,sceptyczny |
| da:thm:partial-differential-dimension | 385–447 | PASS | PASS | odczyty 1,2,sceptyczny, jawne h_b |
| da:ex:partial-one-equation | 451–482 | PASS | PASS | 1+1 zmienionego opisu, historyczny rachunek |
| da:ex:partial-two-cones | 484–513 | PASS | PASS | 1+1 zmienionego opisu, historyczny rachunek |
| da:ex:partial-incompatible-equations | 515–531 | PASS | PASS | 1+1 zmienionego opisu, historyczny rachunek |
| Granice zakresu | 535–552 | PASS | PASS | odczyty 1,2,sceptyczny z lokalną poprawką i odczytem po zapisie |

Łącznie pokrycie merytoryczne DK-01: 16/16 grup (9 teorii, 3 przykłady, 4 tekst ciągły) oraz wstęp. Nie przypisuje się nowej wersji sztucznych odczytów niezmienionego materiału; wcześniejsze odczyty zachowano z uwagi na identyczność zakresu. Sceptyczny odbiór teorii: 12 grup bez uwag, ostatnia grupa po jawnej korekcie notacyjnej. Jeżeli przy formalnym odbiorze szkicu wymagane jest oddzielne domknięcie faz po tej ostatniej korekcie, obejmie wyłącznie ostatnie trzy zmienione wiersze, nie pozostałą teorię ani rachunki. Formalnego statusu DK-01/E3/DG-01 w rejestrach nie nadano.

Zależności na migawce wejściowej zgodne z wcześniejszym uzgodnieniem: DA-01 dfeac4c82e94cd144174d2f59a5c6f4cdd378ff0, DA-02 d6e54d234be6b40d971b64cdc09662ce69fe6ed6, DA-10 8dd3d9ad536941c2a633e160271c5019ab6e0885, DA-13 2b960ffc91f2c8053b036f096ecc952dd4e25b9f. Nowy odsyłacz jest lokalny do zachowanej etykiety, nie zmienia zewnętrznych zależności.

Tryb ręczny, bez checkoutu i wykonawczego resolvera. Nie wykonano dodatkowego CI ani PDF, nie aktywowano szkicu, nie zmieniono manifestów/rejestrów formalnych. Kanoniczny właściciel Dicksona pozostaje otwarty (pełny skan źródeł i archiwów), a techniczne bramki DA wymagają odrębnego rozliczenia. Następnie zamknięcie ostatniej lokalnej korekty w razie wymaganej fazy formalnej, kontrola własności Dicksona i przygotowanie formalnego odbioru DA-14.
