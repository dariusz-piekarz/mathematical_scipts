# Podział GW: teoria grafów, grafy a rozmaitości i teoria węzłów

**Plan zatwierdzony przez Dariusza 25 XII 2026 o 20:04 CET; realizacja po pełnym odbiorze PRMO.** Stan źródłowy: ITER6, commit ce690b6a8790be8476174753161eb9e4a3166c96. Aktywny GW liczy 65 jednostek (00–34 oraz 37–66); globalny odbiór 65/65, PDF 772 strony, 908 dowodów, 381 przykładów, 70 rejestracji ilustracji HTML i 173 odsyłacze Reader rozliczone według rejestru. Nie rozpoczynam migracji, nie zmieniam obecnego GW, nie ponawiam odebranych audytów bez potrzeby.

## 1. Proponowana architektura

Pięć osobnych skryptów (nazwy i skróty robocze, przy migracji sprawdzić kolizje):
1. **Teoria grafów I — kombinatoryczna, algebraiczna i probabilistyczna (GRF).** Własności obiektów grafowych, teoria ekstremalna, spektralna i losowa.
2. **Teoria grafów II — algorytmy i struktury danych (AGRF).** Algorytmy, ich poprawność, złożoność, nie tylko teoria istnienia.
3. **Topologiczna teoria grafów (TGRF).** Graf jako przestrzeń, graf zanurzony, graf dualny, graf kodujący strukturę rozmaitości. Wymiar rozmaitości to oś konstrukcji skryptu, nie kilka rozproszonych zastosowań.
4. **Dyskretna geometria różniczkowa i topologia obliczeniowa (DGR).** Metryczne triangulacje, operatory na kompleksach, krzywizna, dyskretna teoria Morse'a i trwałość.
5. **Teoria węzłów i splotów (TWZ).** Niezmienniki klasyczne, geometryczne, homologie, konkordancja i wprowadzenie do węzłów wyższych wymiarów.

Nie tworzyć szóstego skryptu o rozmaitościach czterowymiarowych z kopii GW. Przenieść obszerne partie o chirurgiach, rozmaitościach Parka i cechowaniu do odpowiednich istniejących projektów topologii i geometrii różniczkowej w wymiarach 3/4 (TD3/DG3/TD4/DG4 po potwierdzeniu rzeczywistych właścicieli). Na obecnym ITER6 są 20 aktywnych rozdziałów DG oraz materiały rozdzielenia w sources/pl/dg_td_split_2026_12_16, w tym TD4-15–19 i DG4-13/15. Codex równolegle rozwija DG/AZ: przed migracją zbadać również aktualną gałąź tych skryptów. Do czasu potwierdzenia docelowych aktywnych rozdziałów **nie usuwać** żadnego bloku GW.

## 2. Kolejność rozdziałów

Numery poniżej projektowe, a nie aktywne identyfikatory. „Nowy” oznacza kandydat do napisania po porównaniu z istniejącymi źródłami; „rozbudowa” oznacza redakcję i uzupełnienie wskazanego GW.

### GRF (21 rozdziałów)

| Nr | Rozdział | Podstawa i uzupełnienie |
|---|---|---|
| 1 | Grafy, multigrafy, izomorfizmy, stopnie | GW01; automorfizmy, grafy symetryczne (odsyłacz ALG) |
| 2 | Drzewa, lasy, mosty i cykle fundamentalne | część matematyczna GW02; kod Prüfera i wzór Cayleya, jeśli nie ma pełnego dowodu |
| 3 | Grafy skierowane i turnieje | GW45, orientacje GW03 |
| 4 | Szlaki i cykle Eulera | GW03; algorytmiczne rozwiązania w AGRF |
| 5 | Spójność, bloki i separatory, twierdzenie Mengera | GW04 |
| 6 | Skojarzenia, Hall i Kőnig | GW05, najpierw teoria dwudzielna |
| 7 | Skojarzenia ogólne i twierdzenie Tutte'a | matematyczna część GW46; 1-faktoryzacje |
| 8 | Hamiltonowskość | GW05; twierdzenia Diraca i Ore'a, domknięcie Bondy'ego–Chvátala, kontrprzykłady |
| 9 | Macierze grafu, przestrzenie cykli i przekrojów | GW06 |
| 10 | Kolorowanie wierzchołków, krawędzi i listowe | kombinatoryczna część GW10; grafy planarne jako zastosowanie w TGRF |
| 11 | Matroidy grafowe, liniowe i dualność | GW47; podstawy algebraiczne z ALG/LA |
| 12 | Wielomian Tutte'a i wielomiany grafowe | GW12; wielomian chromatyczny, niezawodność, specjalizacje |
| 13 | Klasy grafów, cięciwowość i grafy doskonałe | GW52 |
| 14 | Minory, separatory i struktura klas grafów | GW52; twierdzenie Robertsona–Seymoura z uczciwie wydzielonym statusem dowodu |
| 15 | Szerokość drzewowa i ścieżkowa | GW53; szerokość gałęziowa i jej relacja do minorów, bez dublowania algorytmów |
| 16 | Ekstremalna teoria grafów | GW41: Mantel, Turán, Erdős–Stone, Kővári–Sós–Turán |
| 17 | Teoria Ramseya i metoda probabilistyczna | GW41/42; lemat lokalny Lovásza (nowy, jeśli nie występuje gdzie indziej) |
| 18 | Grafy losowe | GW42, progi i przejście fazowe; koncentracja miar z RP |
| 19 | Laplasjan, twierdzenie Kirchhoffa i sieci elektryczne | GW08; matematyczna teoria widma i Hodge'a grafu |
| 20 | Ekspandery, nierówności Cheegera i spacery losowe | GW43 |
| 21 | Grafy odległościowo regularne, iloczyny i grafy nieskończone | uzupełnienie: przykłady, wzrost i lokalne własności; metryczne grafy i grupy w TGRF |

### AGRF (14 rozdziałów)

| Nr | Rozdział | Podstawa i uzupełnienie |
|---|---|---|
| 1 | Reprezentacje grafów i model złożoności | GW37 |
| 2 | BFS, DFS, silna spójność, mosty i bloki | GW37, GW45; pełne pseudokody i inwarianty |
| 3 | Binarne drzewa wyszukiwania | GW02: wstawianie, wyszukiwanie, usuwanie, minimum/maksimum i następnik |
| 4 | Drzewa czerwono-czarne | GW02: rotacje, czarna wysokość, naprawy po wstawianiu i usuwaniu |
| 5 | Drzewa AVL, B i B+ | GW44; pełne naprawy w każdym przypadku |
| 6 | Kopce, kolejki priorytetowe, LCA, drzewa przedziałowe | GW44; jeżeli brak, kopce binarne, złożoności zamortyzowane i zapytania dynamiczne |
| 7 | Najkrótsze ścieżki | GW38: Dijkstra, Bellman–Ford, DAG, Floyd–Warshall, Johnson |
| 8 | A* i wyszukiwanie tras | GW38: heurystyki dopuszczalne/spójne, ponowne otwieranie, dwukierunkowa Dijkstra, hierarchie kontrakcji |
| 9 | Minimalne drzewa rozpinające i DSU | GW39; Prima, Kruskala, Borůvki, amortyzacja przy kompresji ścieżek |
| 10 | Algorytmy skojarzeń | algorytmiczna część GW46, GW48; Hopcroft–Karp, Edmonds, węgierski |
| 11 | Maksymalny przepływ i cyrkulacje | GW40; Ford–Fulkerson, Edmonds–Karp, Dinic |
| 12 | Minimalny koszt i uogólnienia przepływów | GW48; certyfikaty z PRMO, nie powielać LP |
| 13 | Metody zachłanne, programowanie dynamiczne i szerokość drzewowa | GW47/53, hierarchia problemów |
| 14 | Złożoność, aproksymacja i algorytmy parametryzowane | GW49; uzupełnić parametryzację, NP-trudność, świadków i ograniczenia |

**Weryfikacja obecna:** BST i czerwono-czarne już zawierają wstawianie/usuwanie w GW02, AVL/B/B+ w GW44; Dijkstra, A*, Bellman–Ford, Johnson i hierarchie kontrakcji już w GW38. Nie odtwarzać ich od zera; sprawdzić nowe braki (np. operacje kopca, testy algorytmów, warianty dynamiczne).

### TGRF (20 rozdziałów; główny cel uzupełnień wymiarowych)

| Nr | Rozdział | Podstawa i uzupełnienie |
|---|---|---|
| 1 | Realizacja geometryczna grafu i kompleks CW | GW07; odróżnić wymiar grafu od wymiaru przestrzeni otaczającej |
| 2 | Grupa fundamentalna, nakrycia, grafy Schreiera | GW07/17; AT jako źródło twierdzeń ogólnych |
| 3 | Grafy metryczne i drzewa rzeczywiste | GW50 |
| 4 | Grafy planarne i wzór Eulera | GW09 |
| 5 | Kryteria planarności i grafy zewnętrznie planarne | GW10; Kuratowski, Wagner, testy i certyfikaty |
| 6 | Grafy na powierzchniach orientowalnych i nieorientowalnych | GW11; **uzupełnić** porządki rotacji ze znakami, wstęgi, przekroje, charakterystykę Eulera |
| 7 | Rodzaj grafu, grafy dualne i dualność | GW09/11/12; genus orientowalny/nieorientowalny, dualność lokalna i globalna, minimalne zanurzenia |
| 8 | Triangulacje, grafy dualne i dane sklejania | GW13/16; przykład tej samej nieetykietowanej struktury grafu i różnych sklejonych powierzchni |
| 9 | Grafy kolorowane jako kod kompleksów n-wymiarowych | **nowy**: (n+1)-regularne grafy z kolorami krawędzi, sklejanie n-sympleksów, reszty kolorowane, pseudorozmaitości |
| 10 | Kryteria rozmaitości i równoważności kodów | **nowy**: ogniwa sympleksów, orientacja, brzeg, krystalizacje, ruchy dipolowe; rozróżnić graf od pełnego kodu PL |
| 11 | Przestrzenne grafy w wymiarze trzy | **nowy**: zanurzenia w R³/S³, graf jako obiekt splątany, diagramy, izotopie i lokalne ruchy; powiązanie TWZ |
| 12 | Grafy dualne triangulacji 3-rozmaitości i szkielety | **nowy**: 4-kolorowane grafy, sklejanie czworościanów, idealne triangulacje, szkielety i dualny 2-kompleks; przykłady S³ i rozmaitości soczewkowych |
| 13 | Grafy rozkładów i rozmaitości grafowe | grafowa część GW21/24; grafy JSJ, grafy składowych Seiferta i dane sklejania; TD3 właścicielem twierdzeń o 3-rozmaitościach |
| 14 | Diagramy Heegaarda, grafy przecięć i kodowanie 3-wymiarowe | **nowy**: diagramy, grafy przecięć, dane dodatkowe; spójność z TD3 i TWZ |
| 15 | Grafowe kody 4-rozmaitości | **nowy**: 5-kolorowane grafy, triangulacje, grafy diagramów trisekcji; uzgodnić z TD4-19, nie kopiować teorii trisekcji |
| 16 | Grafy ważone i plumbing jako kod operacji | grafowa część GW23/25/26/27: macierz przecięć i jej ograniczenia; całe rachunki chirurgiczne w TD4/DG4 |
| 17 | Grafy rozkładów w wymiarach n≥5 | **nowy**: dualne grafy triangulacji, 2-szkielety, grafy incydencji uchwytów/Morse'a, ruchy Pachnera i ograniczenia rekonstrukcji; teoria chirurgii w TD |
| 18 | Grafy Cayleya, działania grup i teoria Bassa–Serre'a | GW17 |
| 19 | Geometria grup, quasiizometrie i hiperboliczność | GW57 |
| 20 | Konfiguracje punktów na grafach, grafowe grupy warkoczowe i synteza | **nowy**: związki z AT/TWZ; porównanie wymiarów, kategorii i rodzaju kodowanej informacji |

#### Rdzeń wymiarowy TGRF: co jest, czego nie ma

* **Wymiar 0 i 1:** izolowane punkty i grafy 1-wymiarowe, 1-rozmaitości (okrąg, przedział z brzegiem), warunek stopnia 2/1, grafy rozgałęzione nie są 1-rozmaitościami. GW07/50 daje podstawy; uzupełnić klasyfikację i związek z triangulacją.
* **Wymiar 2:** GW09–13 ma planarne i powierzchniowe zanurzenia, dualność, grafy wstęgowe. Rozbudować nieorientowalność, systemy rotacji, genus, zanurzenia komórkowe, pełne dane sklejania, kod kolorowany 3-krawędziowo i przykłady powierzchni zamkniętych/z brzegiem. Jawnie rozróżnić graf abstrakcyjny, osadzony i graf dualny triangulacji.
* **Wymiar 3:** istnieje już GW20/21/24/59/64 o uzupełnieniach węzłów, JSJ, Seifercie i chirurgii (to nie jest kompletna teoria grafów w wymiarze 3). Brakuje systematycznej teorii grafów przestrzennych, 4-kolorowanych grafów kodujących sklejenia, dualnych 2-kompleksów, szkieletów, diagramów Heegaarda i różnicy między grafem JSJ a kodem całej rozmaitości.
* **Wymiar 4:** GW22–34/65–66 jest bardzo obszerny na temat uchwytów, plumbing, form przecięcia, wymiernej kontrakcji, teorii cechowania, egzotycznych struktur. Brakuje równoległego do wymiaru 3 systemu kodów triangulacji/5-kolorowanych grafów, danych trisekcyjnych i testu „jakie informacje gubi abstrakcyjny graf”. Grafowy trzon uzupełnić w TGRF; dowody 4-wymiarowe migrować do TD4/DG4.
* **Wymiar dowolny n:** wyprowadzić konstrukcję kompleksu z (n+1)-kolorowanego grafu; każdemu wierzchołkowi grafu przypisać n-sympleks o etykietowanych wierzchołkach, każdej krawędzi koloru i sklejenie ścian przeciwnych do wierzchołka i. Rozliczyć kod gluing, reszty podgrafów, lokalne ogniwa i osobliwości, orientowalność, kategorie topologiczna/PL/gładka. Same sąsiedztwa n-sympleksów nie wystarczają do odtworzenia rozmaitości — trzeba zachować permutacje ścian i dane incydencji. Dla n≥5 dopełnić grafowe odczytanie uchwytów i chirurgii w zakresie, w jakim dane grafowe rzeczywiście wystarczają; nie obiecywać klasyfikacji dowolnych rozmaitości na podstawie grafu. Nie zakładać, że dowolna rozmaitość topologiczna jest triangulowalna.

**Poziom dowodów:** skonstruować przykłady kodów sfery, torusa, przestrzeni soczewkowej oraz reprezentacji wybranej 4-rozmaitości (zweryfikowane sklejenia); jawnie rozliczyć warunki ogniw, zorientowanie i homologiczne obliczenia. Twierdzenia o krystalizacjach, ruchach dipolowych i równoważności triangulacji stosować z określoną kategorią i hipotezami; nie traktować ich jako prostych faktów o dowolnych grafach.

### DGR (12 rozdziałów)

1. Kompleksy metryczne i triangulacje — GW13/16, metryczne modele, relacja do TGRF.
2. Dyskretna krzywizna Gaussa i twierdzenie Gaussa–Bonneta — GW54.
3. Triangulacje Delaunaya i komórki Voronoia — GW54; wyższy wymiar i warunki niezdegenerowania, geometria wypukła GWY.
4. Laplasjan kotangensowy, energia i metryka — GW54/16; dodatniość, kontrprzykłady.
5. Operatory Hodge'a na kompleksach — GW16/55, rozdzielić kombinatoryczne i metryczne.
6. Dyskretny rachunek form różniczkowych — GW55; Whitney, dualność, warunki aproksymacji; DG i FA.
7. Krzywizna grafów — GW51; Olliviera, Formana, Bakry'ego–Émery'ego, nie utożsamiać niesprowadzalnych pojęć.
8. Grafy Reeba i funkcje Morse'a — GW14, rozwinięcie w wymiarze większym niż 2, ograniczenia rekonstrukcji.
9. Dyskretna teoria Morse'a — GW15.
10. Kompleksy Morse'a–Smale'a — GW56; analogie i różnice wersji ciągłej i dyskretnej.
11. Trwałość homologiczna — GW56 rozszerzyć do dowolnego wymiaru, filtracje Vietorisa–Ripsa/Čecha, redukcje macierzy, przykłady.
12. Dyskretna geometria i aproksymacja rozmaitości — GW16/55; stabilność, zbieżność przy kontrolowanych rodzinach triangulacji, przykłady niestabilności; wyniki GMT/FA przywołać, nie przepisywać.

### TWZ (20 rozdziałów)

1. Węzły, sploty i izotopie — GW18 (podstawy i konwencje).
2. Diagramy i ruchy Reidemeistera — GW18; schematyczne przykłady.
3. Liczba splecenia, dualność Alexandera i niezmienniki elementarne — GW18.
4. Grupa węzła, prezentacja Wirtingera i rachunek Foxa — GW18.
5. Powierzchnie Seiferta, rodzaj i macierze — GW18.
6. Wielomiany Alexandera i Conwaya, niezmiennik Arfa, sygnatura — GW18.
7. Wielomian Jonesa i nawias Kauffmana — GW18, GW19.
8. Grafy Taita, wielomian Tutte'a i macierze Goeritza — GW19.
9. Wielomiany HOMFLY-PT i Kauffmana — GW60.
10. Warkocze i domknięcia — GW18, uzupełnić relację twierdzeń Alexandera i Markowa, dokładne ruchy.
11. Węzły pierwsze, torusowe, satelitarne i rozkład — GW18/21; rozbudować operacje satelitarne, kable i sumy spójne.
12. Sploty wymierne i węzły dwumostowe — GW59.
13. Uzupełnienia węzłów, peryferia, rozkłady i chirurgie Dehna — GW20/21; korelacja TD3.
14. Hiperboliczna geometria uzupełnień — GW64/20.
15. Geometria różniczkowa węzłów — GW58; ewentualnie energia i grubość, bez kopiowania DG.
16. Homologia Khovanova — GW61.
17. Homologia Floera węzłów — GW62.
18. Węzły legendrianowskie i poprzeczne — GW63; struktury kontaktowe jako odsyłacz do DG3/TD3.
19. Konkordancja, rodzaj 4-wymiarowy i węzły ribbon — część GW22/62; niezmienniki, przykłady, rozróżnienie gładkie/topologiczne.
20. Węzły wyższych wymiarów i przestrzenne — **nowy**: zanurzenia sfer S^p w S^n, kodim 2, spinning, uzupełnienia i grupy, ograniczenia metod klasycznych; porównanie z grafami przestrzennymi i TD. Rozróżnić klasyczne węzły S¹⊂S³ i węzły powierzchniowe w wymiarze 4. Nie powtarzać całej chirurgii 4-rozmaitości.

## 3. Mapa istniejących jednostek (każda rozliczona)

Poniższa tabela wskazuje głównego właściciela oraz miejsca podziału, nie jest poleceniem automatycznego usuwania plików. Części dzielonych rozdziałów migrują według konkretnych etykiet i sekcji, nie przez powielenie całych dowodów.

| GW | Docelowy właściciel / podział |
|---|---|
| GW-00 | Nowe wstępy i mapa zależności całej serii; historyczny GW pozostaje. |
| GW-01 | GRF-01 |
| GW-02 | GRF-02; AGRF-03/04 (BST i czerwono-czarne) |
| GW-03 | GRF-03/04 |
| GW-04 | GRF-05; odsyłacze AGRF-02/11 |
| GW-05 | GRF-06/08 |
| GW-06 | GRF-09 |
| GW-07 | TGRF-01/02/03 |
| GW-08 | GRF-19; DGR-05 odsyłacz |
| GW-09 | TGRF-04/07 |
| GW-10 | TGRF-05 (planarność); GRF-10 (kolorowania ogólne) |
| GW-11 | TGRF-06/07 |
| GW-12 | GRF-12; TGRF-07 dualność planarna jako zastosowanie |
| GW-13 | TGRF-08; DGR-01 (metryczne triangulacje) |
| GW-14 | DGR-08 |
| GW-15 | DGR-09/10 |
| GW-16 | TGRF-08/10; DGR-01/04/05/12 |
| GW-17 | TGRF-02/18 |
| GW-18 | TWZ-01–07,10,11 (rozdzielić 14 obecnych sekcji) |
| GW-19 | TWZ-08 |
| GW-20 | TWZ-13/14; TD3 dla ogólnych chirurgii rozmaitości |
| GW-21 | TGRF-13 dla grafu JSJ; TD3 dla pełnej teorii, TWZ-11/13 odsyłacze |
| GW-22 | TWZ-19 dla konkordancji; TD4 dla uchwytów, form i twierdzenia Freedmana |
| GW-23 | TGRF-16 dla kodu grafowego; TD4 dla plumbing/form przecięcia, TD3 dla brzegu |
| GW-24 | TD3 dla rozwłóknień Seiferta; TGRF-13 grafy gwiaździste |
| GW-25 | TD4 rachunek Kirby’ego; TGRF-16 opis operacji na grafie; DG3/TD3 kontakt |
| GW-26 | TD4/DG4 wymierna kontrakcja; TGRF-16 przykład i odsyłacz |
| GW-27 | TD4/DG4 uogólniona wymierna kontrakcja; TGRF-16 dane grafowe |
| GW-28 | DG4/TD4 teoria Seiberga–Wittena i zastosowania |
| GW-29 | DG4/TD4 analityczne podstawy cechowania |
| GW-30 | DG4/TD4 analiza, przestrzenie moduli i niezmienniki |
| GW-31 | TD4/DG4 konstrukcja rozmaitości Parka |
| GW-32 | DG4/TD4 egzotyczność Parka, klasy podstawowe |
| GW-33 | TD4/DG4 chirurgia wzdłuż węzła, porównać TD4-15; TWZ-19 odsyłacz |
| GW-34 | TD4/DG4 synteza; TGRF-20 mapa porównawcza |
| GW-37 | AGRF-01/02 |
| GW-38 | AGRF-07/08 |
| GW-39 | AGRF-09 |
| GW-40 | AGRF-11 |
| GW-41 | GRF-16/17 |
| GW-42 | GRF-17/18 |
| GW-43 | GRF-20 |
| GW-44 | AGRF-05/06 |
| GW-45 | GRF-03; AGRF-02 algorytmy |
| GW-46 | GRF-07 teoria; AGRF-10 algorytmy |
| GW-47 | GRF-11 matroidy; AGRF-13 algorytmy |
| GW-48 | AGRF-10/12 |
| GW-49 | AGRF-14 |
| GW-50 | TGRF-03 |
| GW-51 | DGR-07 |
| GW-52 | GRF-13/14 |
| GW-53 | GRF-15; AGRF-13 programowanie dynamiczne |
| GW-54 | DGR-02/03/04 |
| GW-55 | DGR-05/06/12 |
| GW-56 | DGR-10/11 |
| GW-57 | TGRF-19 |
| GW-58 | TWZ-15 |
| GW-59 | TWZ-12 |
| GW-60 | TWZ-09 |
| GW-61 | TWZ-16 |
| GW-62 | TWZ-17/19 |
| GW-63 | TWZ-18 |
| GW-64 | TWZ-14 |
| GW-65 | TD4-17/DG4, istniejące rozwłóknienia Lefschetza; TGRF-16 tylko graf włókna |
| GW-66 | TD3/DG3/TD4/DG4 otwarte księgi i wypełnienia; TWZ-18 odsyłacz |

## 4. Wdrożenie dopiero po PRMO

1. Zamrozić dokładny HEAD, spisać wszystkie etykiety, odsyłacze z innych skryptów, rysunki statyczne, HTML i rejestr audytów; porównać aktualny stan prac Codex nad DG/TD. Ustalić rzeczywistych właścicieli 3D/4D oraz wolne ID nowych skryptów.
2. Budować najpierw GRF (własność pojęć), następnie AGRF, potem TGRF od grafów i powierzchni do wymiaru dowolnego, DGR, TWZ. Sekcje GW04/05/06/08/10/12/13/16/18/22/23/25 dzielić na poziomie etykiet. Utrzymać dotychczasowe źródła aktywne, dopóki wszystkie nowe cele nie działają.
3. Dla każdego przenoszonego twierdzenia, przykładu i ilustracji ustalić dokładnie jednego właściciela. Zachować stare etykiety lub jawny alias GW do nowego rozdziału; przetestować także Reader, linki między skryptami i wyszukiwarkę. Nigdy nie zmieniać identyfikatorów aktywnych tylko dlatego, że zmieniła się kolejność.
4. Nie powtarzać ukończonych audytów matematycznych niezmienionego bloba. Dla zmienionych fragmentów i nowych rozdziałów dwa odczyty matematyczne, dwa DG-01, E3/R3/S3; po każdym formalnym odbiorze płynnie do następnego. Modyfikacje przejść między rozdziałami rozliczać osobno.
5. Każdy nowy skrypt: manifest, preambuła, rejestry, CI/PDF, resolver, przeniesienie właściwego HTML/TikZ i test przeglądarkowy. PDF kontrolny kumulatywny co ok. 5 rozdziałów. Przed wyłączeniem starego GW: bilans 65/65 źródeł, 908 dowodów, 381 przykładów, 70 rejestracji HTML i 173 odsyłaczy (z uzasadnieniem usuniętych rzeczywiście duplikatów, nie mechanicznymi licznikami).
6. Po przeglądach wymiarowych sprawdzić jeszcze lukę w 3D oraz w n≥5 w relacji z TD/DG. Zweryfikować pełne kody na konkretnych triangulacjach; szczególnie nie twierdzić, że sam graf dualny wystarcza do rekonstrukcji rozmaitości. Stary PDF GW pozostaje w historii jako zamknięta wersja 772-stronicowa.
