# Plan dwóch skryptów Atlasu: geometria wypukła i analiza wypukła
Data: 24 XII 2026. Kolejność zatwierdzona przez Dariusza: najpierw ukończyć GW (teorię grafów i węzłów), potem geometria wypukła, a następnie analiza wypukła. Programowanie matematyczne i optymalizacja pozostają odrębnym, przyszłym skryptem. Proponowane identyfikatory: GWY (convex_geometry) i AWY (convex_analysis); nie używać konfliktowego GW.

## Audyt zakresu Atlasu przed rozpoczęciem
Sprawdzono catalog/books.json na ITER6 i sekcje źródeł. Nie ma samodzielnych skryptów geometrii wypukłej lub analizy wypukłej.
- GMK-42/43/45: przestrzenie afiniczne, kombinacje afiniczne, współrzędne barycentryczne, sympleksy, objętość i rzuty. W GWY wykorzystać jako podstawę; bez powielania geometrii afinicznej.
- AL-12/13: geometria euklidesowa, ortogonalność i rzuty. FA-05/06/07/09: seminormy, funkcjonał Minkowskiego, twierdzenie Hahna–Banacha, separacja, zbiory polarne, twierdzenie bipolarne, twierdzenie Kreina–Milmana. Rozwinąć ich geometryczną treść w skończonym wymiarze, a twierdzenia ogólne wykorzystywać przez dokładne odsyłacze.
- FA-26: jednostajna wypukłość, refleksywność i twierdzenie Milmana–Pettisa. Zachować właściciela, nie powtarzać pełnych dowodów w GWY/AWY.
- AM1-26 i AM2-20: wypukłość funkcji rzeczywistych, nierówność Jensena, kryteria różniczkowe, silna wypukłość. AM2-26: ekstrema związane, mnożniki Lagrange'a i ograniczenia nierównościowe. Podstawy w AWY zwięźle ujednolicić, rozbudować tylko nowe zagadnienia.
- FSG (function_space_geometry)-04: funkcjonały wypukłe, metoda bezpośrednia, subgradienty i odwzorowania proksymalne. Pozostawić istniejący rozdział i docelowo dodać wzajemne odsyłacze, nie usuwać jego zastosowań do geometrii funkcjonalnej.
- TM (measure_theory)-15, RRC (partial_differential_equations)-26/29: dualność L^p, metoda wariacyjna, operatory monotoniczne i nierówności wariacyjne; używać jako zastosowań, nie powielać dedykowanej teorii RRC.
- Geometric_measure_theory: miara Hausdorffa, formuły pola i koobszaru, BV i obwód; GWY buduje na tych narzędziach teorię miar powierzchni oraz nierówności geometrycznych.
- TS-03/06/17/18: sterowalność, LQR/LQG i zasada maksimum Pontriagina. Pozostają w TS; geometria i analiza wypukła dostarczą im fundamentów.

## I. Geometria wypukła (GWY) — 27 rozdziałów
### A. Struktura zbiorów i dualność geometryczna
1. Wypukłość w przestrzeniach afinicznych i euklidesowych. Otoczka afiniczna i wypukła, kombinacje wypukłe, wymiar, przykłady.
2. Wnętrze względne, domknięcie i brzeg. Zbiory wypukłe niepełnego wymiaru, lokalna struktura, zbiory otwarte i domknięte.
3. Stożki i kierunki recesji. Stożek wypukły, stożki polarne i dualne, przestrzeń liniowości, ograniczoność.
4. Odległość od zbioru, rzuty i hiperpłaszczyzny podpierające. Twierdzenia o separacji, charakterystyka przez półprzestrzenie, dowody geometryczne w R^n.
5. Funkcja podparcia, funkcjonał Minkowskiego i zbiory polarne. Dualność biegunowa, twierdzenie bipolarne, dualne normy; odsyłacz do FA.
6. Ściany, punkty ekstremalne i eksponowane. Twierdzenia Minkowskiego i Straszewicza, relacja do twierdzenia Kreina–Milmana.
### B. Geometria kombinatoryczna i wielościany
7. Twierdzenia Carathéodory'ego i Radona. Reprezentacje wypukłe, ostrość wymiaru, rozkłady zbiorów punktów.
8. Twierdzenie Helly'ego i konsekwencje. Wersja skończona i zwarta, przecięcia rodzin wypukłych, zastosowania geometryczne.
9. Dalsza kombinatoryka wypukła. Twierdzenie Tverberga, wersje kolorowe i ułamkowe twierdzenia Helly'ego; zakres dowodów jasno opisany.
10. Wielościany i politopy. Reprezentacje przez wierzchołki i nierówności, twierdzenie Minkowskiego–Weyla, wielościany nieograniczone.
11. Kraty ścian i dualność politopów. Ściany właściwe, stożki normalne, wachlarze normalne, politopy proste i symplicjalne.
12. Kombinatoryka politopów. Charakterystyka Eulera, wektory f i h, relacje Dehna–Sommerville'a, politopy cykliczne i główne twierdzenia o ograniczeniach.
13. Sumy Minkowskiego i zonotopy. Suma politopów, normalne wachlarze, zonotopy, przykład brył generowanych odcinkami.
### C. Ciała wypukłe i teoria Brunna–Minkowskiego
14. Metryka Hausdorffa i zbieżność ciał wypukłych. Twierdzenie Blaschkego o wyborze, aproksymacja politopami, ciągłość objętości.
15. Funkcja radialna, funkcja podparcia i geometria brzegu. Punkty regularne, normalne, stożki styczne i normalne, regularność prawie wszędzie.
16. Wypukłe krzywe i hiperpowierzchnie. Odwzorowanie Gaussa, krzywizny, ścisła i silna wypukłość, różnica między gładką a niegładką granicą.
17. Twierdzenie Brunna–Minkowskiego. Dowód geometryczny, przypadki równości, zastosowania do objętości.
18. Ciała równoległe, wzór Steinera i objętości wewnętrzne. Pole powierzchni, średnia szerokość, współczynniki geometryczne.
19. Objętości mieszane i miary mieszane. Wielomian objętości, wieloliniowość, monotoniczność, interpretacje geometryczne.
20. Nierówności Minkowskiego i Aleksandrowa–Fenchela. Nierówność izoperymetryczna i przypadki równości; głębokie twierdzenia wyraźnie wydzielone.
21. Miary powierzchni i problem Minkowskiego. Istnienie i jednoznaczność z dokładnością do translacji, przypadki polytopowe i gładkie, problem Christoffela kontekstowo.
22. Rzuty i przekroje ciał wypukłych. Wzory Cauchy'ego i Kuboty, ciała rzutowe, geometria całkowa, relacje objętości przekrojów.
23. Symetryzacje i nierówności afiniczne. Symetryzacja Steinera i Minkowskiego, nierówność Blaschkego–Santaló, wskazanie zakresu nierówności odwrotnych.
### D. Geometria metryczna, arytmetyczna i wysokowymiarowa
24. Elipsoidy Johna i Löwnera. Maksymalna elipsoida wpisana, minimalna opisana, rozkład Johna, porównania norm i odległość Banacha–Mazura.
25. Geometria liczb. Kraty, lemat Blichfeldta, twierdzenie Minkowskiego o ciele wypukłym, kolejne minima, kraty a politopy (bez pełnej teorii liczb).
26. Wartościowania i niezmienniki ciał wypukłych. Addytywność, ciągłość, objętości wewnętrzne, twierdzenie Hadwigera jako wynik centralny; wielomiany Ehrharta jako osobne zastosowanie dyskretne i wyraźne rozróżnienie.
27. Geometria wypukła wysokich wymiarów. Zjawiska koncentracji, przekroje i rzuty, pozycje ciał, twierdzenie Dvoretzky'ego jako głęboki wynik; wybrane nierówności z dokładnymi założeniami.

## II. Analiza wypukła (AWY) — 29 rozdziałów
### A. Funkcje wypukłe i ich struktura
1. Funkcje o wartościach rozszerzonych, dziedzina efektywna, funkcje właściwe, wypukłość.
2. Epigrafy, zbiory podpoziomowe i półciągłość dolna. Domknięcie wypukłe, obwiednia wypukła; nie mylić z quasiwypukłością.
3. Operacje na funkcjach wypukłych. Sumy, supremum, złożenia, przekształcenia afiniczne, perspektywa, funkcje wskaźnikowe i odległości.
4. Regularność, ciągłość i lokalna lipschitzowskość na wnętrzu względnym. Zachowanie na brzegu dziedziny, przykłady nieciągłości.
5. Pochodne kierunkowe i kryteria wypukłości. Pochodne Gâteaux i Frécheta, macierz Hessego, funkcje różniczkowalne.
6. Ścisła i silna wypukłość, gładkość gradientu. Moduły, oszacowania kwadratowe, równoważności przy właściwych założeniach.
7. Nierówności wypukłości, Jensen, log-wypukłość, quasiwypukłość. Nierówności funkcjonalne i ich stosunek do klasycznej wypukłości (bez utożsamiania).
### B. Rachunek subróżniczkowy i sprzężenia
8. Podróżniczka i subgradienty. Istnienie, pochodne kierunkowe, nieróżniczkowalność, subgradienty wielowartościowe.
9. Rachunek podróżniczkowy. Reguła sumy, złożenia, maksimum i supremum, warunki kwalifikacji, kontrprzykłady.
10. Stożki styczne i normalne, ograniczenia i funkcje wskaźnikowe. Warunek Fermata, warunki optymalności geometrycznej.
11. Sprzężenie Fenchela–Legendre'a. Nierówność Fenchela–Younga, sprzężenia norm, funkcji kwadratowych, wykładniczych i wskaźnikowych.
12. Twierdzenie Fenchela–Moreau. Bisprzężenie, domknięcie wypukłe, dualność epigraficzna, wersje skończone i w parach dualnych.
13. Transformacja Legendre'a i funkcje typu Legendre'a. Istotna gładkość, istotna ścisła wypukłość, odwracalność gradientu.
14. Rachunek sprzężeń i splot infimalny. Sumy i obrazy liniowe, kwalifikacja, dokładność i osiąganie infimum.
### C. Minimalizacja, dualność i zbieżność
15. Funkcje recesji i istnienie minimów w skończonym wymiarze. Koercywność, zbiory poziomowe, ograniczoność i jednoznaczność.
16. Minimalizacja w przestrzeniach Banacha i Hilberta. Słaba półciągłość dolna, refleksywność, metoda bezpośrednia i przykłady utraty zwartości.
17. Dualność Fenchela–Rockafellara. Słaba i silna dualność, luka dualna, warunki kwalifikacji i osiąganie ekstremów.
18. Dualność perturbacyjna i ograniczenia. Funkcja wartości, punkty siodłowe lagranżjanu, warunki KKT i warunek Slatera jako teoria (bez pełnego programowania matematycznego).
19. Twierdzenia minimaksowe. Twierdzenia von Neumanna i Siona, warunki zwartości i półciągłości, funkcje siodłowe.
20. Epi-zbieżność, zbieżność Mosco i stabilność minimów. Zachowanie rozwiązań, ekwikoercywność i przypadki niejednoznaczności.
### D. Operatory monotoniczne i narzędzia geometryczne
21. Operatory monotoniczne i cyklicznie monotoniczne. Podróżniczki, twierdzenie Rockafellara o cyklicznej monotoniczności.
22. Operatory maksymalnie monotoniczne. Twierdzenie Minty'ego, suma operatorów i warunki kwalifikacji; odsyłacze do RRC.
23. Rezolwenty i odwzorowania proksymalne. Jednoznaczność w przestrzeni Hilberta, silna nieekspansywność, związek z projekcją.
24. Obwiednia Moreau i regularyzacja Yosidy. Rozkład Moreau, gładkość, aproksymacja i kontrola parametrów.
25. Dywergencje Bregmana i geometria funkcji wypukłych. Tożsamość trzech punktów, projekcje Bregmana, związki z funkcjami typu Legendre'a.
### E. Rozszerzenia i zastosowania
26. Wypukłe funkcjonały całkowe. Wymierność, dolna półciągłość, sprzężenie całek pod jawnymi hipotezami, przykłady w L^p.
27. Wypukłość funkcji macierzy samosprzężonych. Funkcje spektralne, wartości własne, dodatnia półokreśloność; rozróżnienie wypukłości spektralnej i operatorowej.
28. Nierówności wariacyjne i zagadnienia równowagi. Stożki normalne, inkluzje monotoniczne, wybrane zastosowania, odsyłacze do RRC/TS.
29. Log-wklęsłość i nierówności typu Prékopy–Leindlera. Marginalizacja, połączenie z Brunnem–Minkowskim, przykłady geometryczno-analityczne.

## Granice i realizacja
GWY: skupienie na zbiorach i ciałach w skończonym wymiarze, geometrii kombinatorycznej, metrycznej i miarowej; FA pozostaje właścicielem ogólnych przestrzeni lokalnie wypukłych i teorii przestrzeni Banacha. AWY: funkcje i operatory, skończony i nieskończony wymiar, teoria dualności i warunki optymalności; metody algorytmiczne (simpleks, metody punktu wewnętrznego, LP/QP/SOCP/SDP, metody gradientowe, Newtona, ADMM, programowanie całkowitoliczbowe, nieliniowe i niedające się zredukować do wypukłości) do osobnego skryptu „Programowanie matematyczne i optymalizacja”. Właściwe działanie operatora proksymalnego i rezolwenty w AWY, schematy obliczeniowe w przyszłym skrypcie. 
Przy głębokich wynikach (np. Aleksandrow–Fenchel, Hadwiger, Dvoretzky) rozróżnić dowody pełne, dowody przypadków szczególnych i wyniki zewnętrzne z precyzyjną hipotezą. Nie podawać fikcyjnych krótkich dowodów.
Szacunkowo GWY 250–350 stron, AWY 280–380 stron (nie twarde limity). Ilustracje: otoczki, separacja, polarność, ściany, sumy Minkowskiego, przekroje, elipsoidy, krzywizny, epigrafy, subgradienty, sprzężenie, obwiednia Moreau; wyłącznie tam, gdzie wnoszą treść.
Procedura: po ukończeniu GW wykonać GWY-01–27, a następnie AWY-01–29 w kolejności; pełne dwa audyty matematyczne, dwa DG-01, E3/R3/S3, niezależne testy, odsyłacze, skład i rejestracja; kończyć rozdział i natychmiast rozpoczynać następny, meldować rozpoczęcie i zakończenie, PDF kumulatywny co ok. 5 rozdziałów (osobny dla każdego skryptu), na końcu pełne audyty globalne i produkcyjny PDF.
## Literatura wiodąca
- Rolf Schneider, Convex Bodies: The Brunn–Minkowski Theory, wyd. 2 (https://www.cambridge.org/core/books/convex-bodies-the-brunnminkowski-theory/400F6173EE613859F144E9598DDD8BDF).
- R. Tyrrell Rockafellar, Convex Analysis (https://press.princeton.edu/books/paperback/9780691015866/convex-analysis).
- H. H. Bauschke, P. L. Combettes, Convex Analysis and Monotone Operator Theory in Hilbert Spaces, wyd. 2 (https://link.springer.com/book/10.1007/978-3-319-48311-5).
