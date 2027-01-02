# GW — plan rozbudowy po odbiorze bieżącej wersji

## Podstawa

Inwentarz 42 aktywnych źródeł i wyszukiwanie nazw oraz treści
w całym GW. Nie dodawać na siłę nowych rozdziałów o zagadnieniach
już pokrytych: GW-02 ma pełne BST i drzewa czerwono-czarne,
GW-38 algorytmy Dijkstry i A*, GW-39 algorytmy Prima i Kruskala
oraz DSU, GW-40 algorytmy Forda--Fulkersona, Edmondsa--Karpa
i Dinica; GW-18 obejmuje wielomiany Alexandera, Conwaya i Jonesa,
warkocze i rozkład na węzły pierwsze. GW-23–34 zawierają obszerną
topologię i geometrię czterorozmaitości. Uzupełnienia powinny obejmować
brakujące powiązania z geometrią różniczkową, nie powielać w całości
ogólnych twierdzeń DG, GMK, AT, RP oraz planowanego programowania
matematycznego i optymalizacji.

## Etap A. Domknięcie podstaw teorii grafów

| Jednostka | Zakres | Powód |
|---|---|---|
| GW-37 | Silnie spójne składowe, kondensacja DAG, algorytmy Kosaraju i Tarjana, bloki i drzewo bloków; dowody i złożoność | DFS i mosty są, SCC oraz struktura blokowa brakuje |
| GW-05 | Twierdzenie Tutte'a o skojarzeniach doskonałych; algorytmy Edmondsa i Hopcrofta–Karpa; ważone skojarzenia | Jest teoria Halla/Berge'a/Kőniga, brak algorytmów zaawansowanych |
| GW-10 | Twierdzenie Brooksa, kolorowanie krawędzi, twierdzenia Kőniga i Vizinga, kolorowania listowe jako dalsze rozwinięcie | Obecnie 5 kolorów, wzmianka o 4; brak teorii indeksu chromatycznego |
| GW-40 | Cyrkulacja z ograniczeniami dolnymi, przepływ o minimalnym koszcie, potencjały i cykle resztowe, zadanie przydziału | Obecnie tylko maksymalny przepływ; ogólną optymalizację LP/dualność zostawić osobnemu skryptowi |
| GW-02 lub osobny blok | AVL: rotacje, insercja i delecja; B/B+ i ewentualnie drzewa przedziałowe/Fenwicka | RB jest ukończone; AVL jedynie wzmianka; nie dublować BST |
| Nowy | Matroidy, zbiory niezależne, bazy i wymiana, matroid grafowy, dualność, algorytm zachłanny | Uzasadnienie strukturalne drzewa rozpinającego, powiązanie z GW-12/39 |
| Nowy | Grafy cięciwowe, doskonałe, dekompozycje i szerokość drzewowa; algorytmiczne zastosowania | Most między separatorami, rekurencją i obliczalnością |
| GW-41/42 | Twierdzenie Erdősa--Stone'a (z jasno wskazanymi narzędziami), rozkład stopni, faza przejścia i składowa olbrzymia w grafach losowych | Istnieją progi i podstawy teorii ekstremalnej; zakres zaawansowany po fundamentach |

## Etap B. Geometria grafów i dyskretna geometria różniczkowa

1. **GW-07: geometria metryczna grafów.** Geodezyjne, drzewa
   metryczne, ℝ-drzewa (zupełność tylko przy właściwych hipotezach),
   przykłady braku jednoznaczności geodezyjnej.
2. **GW-08: ciepło na grafach.** Równanie ciepła, półgrupa
   macierzowa, jądro cieplne, przepływ masy i związek z GW-43.
3. **Nowy rozdział: dyskretna geometria różniczkowa powierzchni.**
   Triangulacje metryczne, kąty i krzywizna wierzchołkowa, dyskretne
   twierdzenie Gaussa–Bonneta wraz z dowodem dla powierzchni bez
   brzegu i odpowiednim wkładem brzegu; triangulacje Delaunaya,
   Voronoi, laplasjan kotangensowy, energia Dirichleta. Wyraźnie
   odróżnić zanurzenie geometryczne od danych kombinatorycznych.
4. **Nowy rozdział: dyskretny rachunek form różniczkowych.** Formy jako
   kołańcuchy, operator różniczki zewnętrznej, dualne komórki,
   dyskretny operator Hodge'a z wagami geometrycznymi, pochodna
   sprzężona, laplasjan i dyskretna teoria Hodge'a. Zależność od
   wybranej triangulacji, jawne założenia stabilności i zbieżności.
5. **Nowy rozdział: dyskretne odpowiedniki krzywizny Ricciego.**
   Krzywizna Olliviera (odległość Wassersteina), Formana i
   Bakry'ego–Émery'ego; rozróżnić definicje, normalizację,
   modele grafów i twierdzenia porównawcze. Nie utożsamiać
   bez dodatkowych hipotez z klasyczną krzywizną Ricciego.
6. **GW-14/15: uzupełnienia Morse'a i Morse'a–Smale'a.**
   Grafy Reeba, stabilność, gradientowe połączenia, kompleksy
   Morse'a–Smale'a i ich dyskretne odpowiedniki; homologia
   persistentna tylko w zakresie związku z filtrowanymi grafami.
7. **GW-17: geometria grup.** Metryki słowne, quasiizometrie,
   hiperboliczność w sensie Gromowa, przykłady drzew i grafów
   Cayleya, brzeg hiperboliczny. Powiązać z działaniami na
   przestrzeniach metrycznych i odsyłać do ciągłej geometrii.

## Etap C. Geometria węzłów i splotów

| Jednostka | Zakres |
|---|---|
| Nowy | Geometria krzywych zamkniętych w ℝ³: krzywizna, torsja, reper Freneta i Bishopa, krzywizna całkowita; twierdzenie Fenchela oraz twierdzenie Fáry'ego–Milnora o nietrywialnych węzłach. Wyraźnie odróżnić ich geometrię od typu izotopii. |
| Nowy | Sploty wymierne, węzły dwumostowe, ułamki łańcuchowe, nakrycia rozgałęzione i przestrzenie soczewkowe. Wykorzystać GW-20/23/24, nie powielać ogólnej teorii chirurgii. |
| GW-18 lub nowy | Wielomian HOMFLY-PT i powiązania z wielomianami Jonesa i Conwaya; poszerzenie przykładów o klasyfikację prostych diagramów. |
| Nowy | Homologia Khovanova: kompleks sześcianu rozwiązań, gradacje, różniczka i kategoryfikacja wielomianu Jonesa; następnie osobne wprowadzenie do homologii Floera węzłów, τ i związek z rodzajem czterowymiarowym. Głębokie twierdzenia importować z wyraźnie opisanymi hipotezami. |
| GW-20 | Hiperboliczna geometria uzupełnień: parametry kształtu idealnych czworościanów, równania sklejania i kompletności, torusy horosferyczne, objętość i przykłady. Nie powtarzać modeli hiperbolicznych GMK. |

## Etap D. Geometria kontaktowa i symplektyczna w niskich wymiarach

- **Nowy rozdział:** węzły legendrowskie i poprzeczne, fronty,
  projekcje lagrange'owskie, niezmienniki Thurston--Bennequina
  i rotacji, stabilizacje i nierówność Bennequina. Ogólną teorię
  struktur kontaktowych traktować jako niezbędny wstęp albo odsyłacz
  do DG, ale zastosowania do węzłów i chirurgii rozwinąć tutaj.
- **Nowy rozdział:** włóknienia Lefschetza, cykle zanikające,
  monodromia przez skręty Dehna, grafy włókien osobliwych,
  otwarte księgi i ich związek z geometrią kontaktową oraz
  symplektycznymi uchwytami. Rozliczyć z GW-20/25/31 i DG.
  W razie nadmiernej długości rozdzielić włóknienia i otwarte
  księgi na dwie jednostki.

## Kolejność i standard

Realizować A → B → C → D. W etapie B można rozpocząć po podstawach
GW-37/05/10/40, zanim powstaną wszystkie dalsze rozdziały czysto
kombinatoryczne. Długie rozdziały GW-18 i GW-20 nie powinny być
rozszerzane bezgranicznie; samodzielny blok ma własny rozdział.
Nie wykorzystywać ponownie nieaktywnych identyfikatorów GW-35/36
bez sprawdzenia ich historii. Nowe identyfikatory nadać od GW-44
według ostatecznego planu; kolejność wejść książki ustalić według
zależności merytorycznych, zachować dotychczasowe etykiety, dodać
precyzyjne kotwice ilustracji. Rysunki statyczne i interaktywne
tylko tam, gdzie pomagają zrozumieć geometrię lub algorytm.
Każdą jednostkę domknąć zgodnie z przyjętym standardem GW,
z odrębnymi audytami dla nowych twierdzeń i przykładów oraz
rewalidacją zmienionych i powiązanych modułów.

## Pełna docelowa kolejność skryptu (propozycja na 65 jednostek)

**Z** — zachować obecną zasadniczą treść; **U** — uzupełnić istniejący rozdział;
**N** — nowy rozdział. Numery GW są trwałymi identyfikatorami, nie pozycją
drukowaną. Nowe identyfikatory GW-44–66 są proponowane bez zajmowania
GW-35/36. Pozycje w tej tabeli wyznaczają docelową kolejność wejść książki.
Zachowuje się względną kolejność wszystkich 42 obecnych wejść; nowe są
wstawiane po odpowiednich fundamentach. To plan maksymalnego sensownego
zakresu, bez sztucznej presji na objętość.

| Pozycja | ID | Dział | Decyzja i zakres |
|---:|:---:|---|---|
| 1 | GW-00 | Jak czytać skrypt | U: po ukończeniu zaktualizować mapę działów i zależności. |
| 2 | GW-01 | Podstawy teorii grafów | U: operacje i klasy grafów, graf liniowy, automorfizmy, produkty podstawowe, przykłady izomorfizmu. |
| 3 | GW-02 | Drzewa, mosty i cykle fundamentalne | U: pozostawić komplet BST/RB, dopisać odsyłacz do GW-44; nie powielać wstawiania/usuwania BST. |
| 4 | GW-44 | Zrównoważone drzewa i struktury wyszukiwania | N: AVL z pełnymi naprawami, porównanie RB/AVL, B- i B+-drzewa, wyszukiwanie/wstawianie/usuwanie; LCA i drzewa przedziałowe w zakresie przydatnym algorytmom. |
| 5 | GW-03 | Teoria Eulera | U: struktura grafów skierowanych potrzebna obiegom; rozróżnić słabą i silną spójność, odsyłacz do GW-45. |
| 6 | GW-45 | Grafy skierowane, kondensacja i turnieje | N: DAG, SCC i graf kondensacji (strukturalnie), turnieje, twierdzenie o ścieżce Hamiltona w turnieju; algorytmy SCC dopiero GW-37. |
| 7 | GW-04 | Spójność i twierdzenie Mengera | U: bloki dwuspójne, drzewo bloków i punktów artykulacji, struktura separatorów; DFS w GW-37. |
| 8 | GW-05 | Skojarzenia, Hall i Hamilton | U: przykłady skojarzeń i pokryć; pełny następny rozdział o ogólnych skojarzeniach. |
| 9 | GW-46 | Zaawansowana teoria skojarzeń | N: twierdzenie Tutte'a, algorytmy Hopcrofta–Karpa i Edmondsa (kontrakcja kwiatów), poprawność i złożoność; ważone przydziały GW-48. |
| 10 | GW-37 | BFS, DFS i algorytmy grafów skierowanych | U: SCC Kosaraju/Tarjana, dwuspójne bloki, graf kondensacji, zastosowania porządku topologicznego, pseudokody i przykłady. |
| 11 | GW-38 | Najkrótsze drogi ważone | U: zachować Dijkstrę, A*, Bellmana–Forda, Floyda–Warshalla, Johnsona; ewentualnie 0–1 BFS i najkrótsze drogi w DAG bez powielania GW-37. |
| 12 | GW-39 | Minimalne drzewa rozpinające | U: algorytm Borůvki, porównanie Prima/Kruskala/DSU; matroidy w GW-47. |
| 13 | GW-47 | Matroidy i algorytmy zachłanne | N: aksjomaty niezależności, bazy i wymiana, rząd, dualność, matroid grafowy, poprawność algorytmu zachłannego; powiązanie z GW-12. |
| 14 | GW-40 | Maksymalny przepływ i sieci warstwowe | U: wprowadzić ograniczenia dolne i redukcję wykonalności cyrkulacji; dalsza teoria kosztów w GW-48. |
| 15 | GW-48 | Przepływy o minimalnym koszcie i przydziały | N: koszt, potencjały, cykle resztowe, warunek optymalności, metoda kolejnych najkrótszych ścieżek, algorytm węgierski i ważone skojarzenia dwudzielne. Ogólna dualność LP w osobnej optymalizacji. |
| 16 | GW-49 | Problemy trudne i algorytmy przybliżone na grafach | N: podstawy złożoności, redukcje dla pokrycia wierzchołkowego, kliki, kolorowania i cyklu Hamiltona, komiwojażer, drzewo Steinera, przykładowe algorytmy przybliżone. |
| 17 | GW-41 | Ekstremalna teoria grafów | U: twierdzenie Kőváriego–Sósa–Turána, Erdősa–Stone'a, wzrost funkcji ekstremalnej; konieczne lematy i przykłady. |
| 18 | GW-42 | Grafy losowe | U: rozkład stopni, przybliżenie procesem rozgałęziającym, faza przejścia i składowa olbrzymia; odróżnić progi pojawiania się podgrafów od powstawania dużych składowych. |
| 19 | GW-43 | Ekspandery, widmo i spacery losowe | U: spektralna charakterystyka grafów, podstawowy przypadek Perrona–Frobeniusa, grafy dwudzielne, spektralne partycjonowanie; nowe pojęcia krzywizny GW-51. |
| 20 | GW-06 | Macierze incydencji, cykle i przekroje | Z: fundamentalna algebra grafu; odsyłacze do GW-47, GW-55. |
| 21 | GW-07 | Graf jako przestrzeń topologiczna | U: metryka długości, przykłady geodezyjnych i nakryć metrycznych; rozbudowana teoria metryczna w GW-50. |
| 22 | GW-50 | Grafy metryczne, geodezyjne i ℝ-drzewa | N: odległości we wnętrzach krawędzi, istnienie geodezyjnych, drzewa metryczne, ℝ-drzewa, działania izometryczne i przykłady; hipotezy zupełności. |
| 23 | GW-08 | Laplasjan i dyskretna teoria Hodge'a | U: równanie ciepła na grafie, półgrupa, jądro cieplne, zachowanie masy, dyfuzja i związek z oporem efektywnym. Algebraiczny Hodge już istnieje. |
| 24 | GW-51 | Krzywizna i geometria spektralna grafów | N: krzywizny Olliviera, Formana, Bakry'ego–Émery'ego, ich definicje, normalizacje, modele i wybrane twierdzenia porównawcze; nie utożsamiać różnych krzywizn. |
| 25 | GW-09 | Planarność i wzór Eulera | Z: podstawy planarności, odsyłacz do GW-54, gdzie wzór Eulera stanie się punktem wyjścia geometrycznej krzywizny. |
| 26 | GW-10 | Kryteria planarności i kolorowania | U: twierdzenia Brooksa, Kőniga o indeksie chromatycznym i Vizinga, graf liniowy, kolorowanie listowe; cztery kolory jako jawny wynik zewnętrzny. |
| 27 | GW-52 | Klasy grafów i struktura minorowa | N: grafy cięciwowe, porządki eliminacji, grafy doskonałe, wybrane klasy specjalne; twierdzenie Robertsona–Seymoura jako zaawansowany wynik z jasno określonym zakresem. |
| 28 | GW-53 | Dekompozycje i szerokość drzewowa | N: dekompozycje drzewowe, worki i separatory, szerokość drzewowa i ścieżkowa; algorytmy dynamiczne dla podstawowych problemów na grafach o ograniczonej szerokości. |
| 29 | GW-11 | Grafy na powierzchniach i homologia | U: geometria zanurzeń komórkowych, graf wstęgowy i metryka, odsyłacze do GW-54 i GW-55. |
| 30 | GW-12 | Wielomian Tutte'a i dualność | U: interpretacja matroidowa, specjalizacje związane z kolorowaniami i przepływami; nie powtarzać GW-47. |
| 31 | GW-13 | Triangulacje rozmaitości i grafy dualne | U: relacja triangulacji topologicznej, PL i gładkiej; metryczne triangulacje jako wstęp do GW-54. |
| 32 | GW-54 | Dyskretna geometria różniczkowa powierzchni | N: metryka triangulacji, defekt kątowy, dyskretne twierdzenie Gaussa–Bonneta (także brzeg), Delaunay, Voronoi, laplasjan kotangensowy, energia i krzywizna. |
| 33 | GW-14 | Grafy Reeba i funkcje Morse'a | U: przykłady Reeba dla bardziej złożonych powierzchni, krytyczne poziomy i metryczne informacje grafu; stabilność w GW-56. |
| 34 | GW-15 | Dyskretna teoria Morse'a Formana | U: porównanie z gradientem ciągłym, kompleks Morse'a–Smale'a; uzupełnić przykład 2D i odsyłać do GW-56. |
| 35 | GW-56 | Kompleksy Morse'a–Smale'a, filtracje i stabilność | N: rozkłady z gradientów, dyskretne odpowiedniki, stabilność/Reeb, filtracje grafów i trwałość homologii w niezbędnym zakresie; ogólna teoria w AT. |
| 36 | GW-16 | Od triangulacji do topologii rozmaitości | U: powiązać topologiczny i metryczny laplasjan, granice bezpośredniej rekonstrukcji geometrii z grafu. |
| 37 | GW-55 | Dyskretny rachunek form różniczkowych | N: kołańcuchy, dualne komórki, metryczny operator Hodge'a, iloczyny skalarne, różniczka i operator sprzężony; dyskretne Laplace'a i Hodge'a twierdzenia z hipotezami. |
| 38 | GW-17 | Grafy Cayleya i Bass–Serre | U: metryka słowna i działania izometryczne, powiązanie z GW-50; dalsza geometria grup w GW-57. |
| 39 | GW-57 | Geometryczna teoria grup na grafach | N: quasiizometrie, hiperboliczność w sensie Gromowa, cienkie trójkąty, brzeg grafu Cayleya, przykłady i relacja z geometrią rozmaitości o ujemnej krzywiźnie. |
| 40 | GW-18 | Klasyczna teoria węzłów i splotów | U: kod Gaussa/Dowkera, praktyczna klasyfikacja prostych diagramów, wyraźne powiązanie z węzłami wymiernymi i nowymi niezmiennikami; nie powielać Jonesa, Alexandera, Conwaya. |
| 41 | GW-58 | Geometria różniczkowa węzłów | N: geometryczne krzywe zamknięte, krzywizna, torsja, reper Freneta i Bishopa, krzywizna całkowita, twierdzenia Fenchela oraz Fáry'ego–Milnora; geometryczne ograniczenia typu węzła. |
| 42 | GW-19 | Grafy Taita i macierze Goeritza | U: relacje z nowymi wielomianami i klasyfikacją diagramów alternujących, odsyłacz do GW-60. |
| 43 | GW-60 | Nowe wielomiany węzłów i splotów | N: HOMFLY-PT, wielomian Kauffmana, normalizacje skein i specjalizacje Jonesa/Conwaya; obliczone przykłady. |
| 44 | GW-61 | Homologia Khovanova | N: sześcian rozwiązań, gradacje, różniczka, niezmienniczość w zakresie rozwiniętym, kategoryfikacja wielomianu Jonesa; przykłady. |
| 45 | GW-20 | Uzupełnienia węzłów i chirurgia Dehna | U: doszczegółowić idealne triangulacje i dane brzegowe jako wstęp do GW-64; zachować istniejące twierdzenia o chirurgii. |
| 46 | GW-64 | Geometria hiperboliczna uzupełnień węzłów | N: parametry kształtu czworościanów idealnych, równania sklejania i kompletności, końce horosferyczne, objętość, konkretne triangulacje. |
| 47 | GW-59 | Sploty wymierne i węzły dwumostowe | N: ułamki łańcuchowe, klasyfikacja, obliczenia niezmienników i nakrycia rozgałęzione prowadzące do przestrzeni soczewkowych. |
| 48 | GW-21 | JSJ i grupy trójrozmaitości | U: grafy rozmaitości (graph manifolds), dane geometrycznego sklejania, więcej przykładów części Seiferta i hiperbolicznych. |
| 49 | GW-22 | Węzły i czterorozmaitości | U: rozszerzyć pojęcia konkordancji, rodzaju czterowymiarowego i węzłów ribbon; jawnie powiązać τ i s z GW-61/62. |
| 50 | GW-62 | Wprowadzenie do homologii Floera węzłów | N: diagramy Heegaarda, kompleks, filtracje i gradacje w potrzebnym zakresie, niezmiennik τ, związki z rodzajem i konkordancją; rezultaty analityczne z wyraźnymi hipotezami. |
| 51 | GW-23 | Grafy plumbingowe i formy przecięcia | Z/U: zachować rachunki; dopisać geometryczne powiązania z grafami osobliwych włókien i GW-65. |
| 52 | GW-24 | Rozmaitości Seiferta | U: interpretacja geometryczna i lokalne modele orbifoldowe, obliczone przykłady geometrii przestrzeni całkowitej; odsyłacz do odrębnej geometrii orbifoldów. |
| 53 | GW-25 | Rachunek Kirby'ego | U: powiązać z przestrzeniami kontaktowymi, diagramami Legendrian i uchwytami symplektycznymi w GW-63; nie powtarzać istniejących ruchów. |
| 54 | GW-63 | Geometria kontaktowa węzłów | N: podstawy kontaktowe do zastosowań, węzły Legendrian i poprzeczne, fronty, projekcje lagrange'owskie, niezmiennik Thurston–Bennequina, liczba rotacji, stabilizacje i nierówność Bennequina. |
| 55 | GW-26 | Wymierna kontrakcja | Z/U: zachować szczegółowe konstrukcje, geometryczne hipotezy i odsyłacze do GW-63/65. |
| 56 | GW-27 | Uogólniona wymierna kontrakcja | Z: zachować istniejący pełny rachunek, dodać tylko potrzebne odsyłacze do geometrii włókien. |
| 57 | GW-65 | Włóknienia Lefschetza i monodromia | N: lokalny model osobliwości, cykle zanikające, skręty Dehna, faktoryzacja monodromii, grafy włókien osobliwych, rysunki i związek z chirurgią. |
| 58 | GW-66 | Otwarte księgi i chirurgia kontaktowo-symplektyczna | N: rozkłady na otwarte księgi, kontaktowe struktury podparte, twierdzenie Giroux jako jawnie przyjęty wynik, stabilizacja, chirurgia kontaktowa i uchwyty/wiązki Lefschetza. |
| 59 | GW-28 | Wprowadzenie do Seiberga–Wittena | Z: zachować teorię zaawansowaną i powiązania z GW-65/66 tam, gdzie konieczne. |
| 60 | GW-29 | Analityczne podstawy teorii Seiberga–Wittena | Z: bez duplikacji RTPC/DG i operatorów. |
| 61 | GW-30 | Analiza Seiberga–Wittena i model ściany | Z: zachować obecny pełny aparat analityczny. |
| 62 | GW-31 | Konstrukcja egzotycznej rozmaitości Parka | U: włókna osobliwe i monodromia z odsyłaczem do GW-65, nie powielać rachunków krat. |
| 63 | GW-32 | Niezmienniki Seiberga–Wittena Parka | Z: zachować komory i rachunki, brak przymusowego rozwijania teorii niepotrzebnej do GW. |
| 64 | GW-33 | Chirurgia wzdłuż węzła | U: powiązać zastosowania nowych niezmienników węzłów i geometrie fibracji; jasno określać ograniczenia. |
| 65 | GW-34 | Synteza grafów, węzłów i struktur gładkich | U: końcowa mapa zależności, nowe rodzaje krzywizny, grafy metryczne, triangulacje, teoria węzłów, geometria kontaktowa i symplektyczna; porównanie zakresów GW, DG, AT, GMK i optymalizacji. |

W GW-00,06,09,26–30,32 zmiany mają pozostać oszczędne i wynikać z
rzeczywistej potrzeby odsyłaczy. Nie robić rozbudowy tylko po to, aby
zmienić każdy rozdział. Numery GW-55/56,59/60/64 nie muszą odpowiadać
kolejności wejść — to stabilne identyfikatory, a tabela ustala
porządek dydaktyczny.

## Kolejność wykonywania, a nie tylko czytania

1. **Pakiet A:** GW-44,45,46,47,48 i rozszerzenia GW-01–05,37,39,40.
2. **Pakiet B:** GW-49,52,53 i rozszerzenia GW-10,41–43,12.
3. **Pakiet C:** GW-50,51,54,55 i rozszerzenia GW-06–08,11,13,16.
4. **Pakiet D:** GW-56,57 i rozszerzenia GW-14,15,17.
5. **Pakiet E:** GW-58,59,60,61,62,64 oraz GW-18–22.
6. **Pakiet F:** GW-63,65,66 oraz GW-23–27,31,33.
7. **Domknięcie:** GW-00 i GW-34, rozliczenie całości zależności,
   globalne trzy audyty, Reader oraz jeden końcowy PDF.

Każde zadanie ma własny zakres matematyczny i kończy się odbiorem
przed następnym; integracja ilustracji sensowna, lokalna. Matematyka
ogólna będąca własnością DG/AT/GMK ma jawne odsyłacze i uzgodnioną
notację, ale nie jest powielana tylko w celu zwiększenia objętości.
