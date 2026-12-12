# AL-09–11 — stabilizacja i audyt naprawczy, 06.12.2026

Przydział AL-09–12 potwierdzony. Standardy i rejestry odczytane. Zachowano wcześniejsze odczyty niezmienionego zakresu.

## AL-09 — lokalny czysty odczyt
Blob 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3 bez zmian. Odczytano pięć twierdzeń zawierających siedem lokalnych napraw z poprzedniego raportu: suma ortogonalna (n=dim V i hipoteza niezdegenerowania tylko na U), diagonalizacja (permutacja bazy i odpowiadające d_i), bezwładność (n i definicja izometrii, obie implikacje), kryterium Sylvestera (wiodący blok i zakres j, n=0 i n=1), forma naprzemienna (det J=1 także w charakterystyce 2). Nie wykryto nowego defektu w tym zakresie. Poprzedni odczyt zachowany dla pozostałej treści. Całość 1/2, nie 2/2.

## AL-10 — pierwszy pełny odczyt stabilizacyjny
Blob e7b832aea663d87a6bf941b6cee470eefe03ac24 -> 91f14ea934623c83a80989c2553ced96b55fa759. Dwie wyłącznie językowe korekty: kapitalizacja po kropce i „cztery rodzaje generatorów” zamiast „cztery generatory”. Porównanie potwierdza brak zmian dowodów, wzorów, przykładów i odsyłaczy poza tymi dwoma wyrażeniami.
- Istnienie i jednoznaczność: cztery rodziny generatorów, N w jądrze L_b, faktoryzacja, dowód rozpiętości przez iloraz T/S; diagram złożenia poprawny.
- Rachunek prosty: zerowanie obydwu czynników, rozdzielające funkcjonały przez rozszerzenie baz; nie wymaga skończonego wymiaru.
- Bazy i rząd: funkcjonały L_pq, delta, macierz współczynników i rozkład kolumnowy, przypadek t=0; współrzędne przykładu (2,-2,3,-3), tensor z I_2 nieprosty.
- Odwzorowania: składanie, identyczność, odwrotności, indeksy Kroneckera i transpozycja; przykład (0,-3,0,-3); rząd iloczynu przez dopełnienia jąder i niezależne obrazy, także rozmiary zero.
- Izomorfizmy: zamiana, przykład determinantowy o wartościach 1,-1, L_w oraz R_u i obie kompozycje; jednostka z lewej i prawej. Wieloczynnikowa indukcja i niezależność nawiasowań: liczba czynników po prawej maleje, zgodność na generatorach; linearyzacja i przykład L_b(t)=4.
- Hom i dualność: rozpisanie w_l w bazie U, iniektywność Theta i obraz operatorów skończonego rzędu; odwrotność przez bazę dualną; dobrze określona Phi; dowód niesurjektywności w obu nieskończonych wymiarach poprzez niezależne psi_j. Działa nad dowolnym ciałem przy przyjętych założeniach wyboru.
- Sumy proste i ilorazy: obie kompozycje, dopełnienie, q⊗id na obu składowych, przykład 6-2=4. Kontrakcja: ewaluacja, ślad i wymiar zero, bez iloczynu skalarnego.
Sprawdzono wcześniejsze odsyłacze oraz cele AA-18 (be03b5ffdaef6e8833da46e147799df82b0c322c) i DG-03 (206cda331f391b2ae8f46fe23e27796c3f6ac14d); bez zmiany ich treści. Odczyt merytoryczny 1/2.

## AL-11 — pełny pierwszy audyt naprawczy
Blob 9abab6d88725a072ae2d5ae1b4c836820dfdc5f0 -> a51b6ff7ecdc31c7248055d95d99228529cf48ff. 19 dowodów, 6 przykładów, 2 uwagi i 2 rysunki. 34 lokalne uzupełnienia:
- sec:lin11-podstawy: definicja ideału generowanego i jednorodności; dwuliniowość ilorazu; konkatenacja z uwzględnieniem stopnia 0, łączność przez AL-10, homomorfizm uniwersalny także dla skalarów; jawne jednostki macierzowe E_ij w przykładzie.
- sec:lin11-symetryczna: jednorodny ideał, przemienność, jądro homomorfizmu jako ideał; formalne wielomiany odróżnione od funkcji nad skończonym ciałem, bijekcja przegród i wykładników; przykład charakterystyki 2 nie zeruje e1e2.
- sec:lin11-zewnetrzna: kwadraty i zmiana znaku bez dzielenia przez 2, stopnie 0 i 1, uniwersalność algebry i potęgi; uzasadnienie zerowania na składnikach ideału także gdy p/q=0, dla k=1 ideał nie ma składnika. Diagram zgodny z faktoryzacją; cel DG-03::thm:wedge-algebra-universal istnieje.
- sec:lin11-baza-wedge: determinantowe funkcjonały, uzasadnienie macierzy delta dla rosnących krotek, pusta baza, wymiary, współrzędne; minory przykładu 1,1,2 i nieprosty dwuwektor z niezerowym kwadratem wyłącznie nad R.
- sec:lin11-operator-wedge: identyczność i składanie, porządek baz, definicja podmacierzy, Cauchy–Binet (1,1,2) i (1,2,-1), det AB=1; najwyższa potęga także n=0. Rysunek pola det=3*2-1*1=5 zgodny z podpisem.
- sec:lin11-dual-formy: stopień 0 (K*→K), dodatnie stopnie przez uniwersalność, delta_I,J i baza; zamiast nieudowodnionego uogólnionego rozwinięcia Laplace'a pełny rozkład permutacji na przetasowanie i dwie permutacje bloków, znak i dwa wyznaczniki; przypadki pustych bloków; trzy składniki przykładu 1,-0,0.
- sec:lin11-projekcje: permutacje i znak, k! par złożenia, idempotencja, zerowanie ideałów przez reindeksowanie i parowanie permutacji o przeciwnych znakach; iniektywność obu ograniczeń oraz k=1; nie dzielono przez 2 w argumentach ważnych w każdej charakterystyce. Podsumowanie pozostawiono.
Historyczny ch10_iteration_03.md dotyczy poprzedniej numeracji AL-11, innego blobu; wykorzystano zakres jako wskazówkę, nie nadano statusu automatycznie. AL-11 0/2.

## Technika
AL-09 bez zmian; AL-10 tylko dwie korekty językowe; AL-11 zachowane wszystkie 42 etykiety, liczby dowodów, przykładów, uwag i rysunków; stos środowisk poprawny. Manifest dla AL-10 i AL-11 odświeżony po porównaniu starych hashy. Nie dodano nowych bloków przykładów ani nie zmieniono testów. Nie wykonano pełnego CI, synchronizacji listingów ani wizualnego odbioru PDF. AL-12 bez zmian. Formalne E3/DG-01 pozostają 8/25.
