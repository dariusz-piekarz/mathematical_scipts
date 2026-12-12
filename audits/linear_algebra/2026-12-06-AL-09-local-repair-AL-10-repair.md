# AL-09 i AL-10 — audyt naprawczy, 06.12.2026

Przydział AL-09–12 potwierdzony, aktualne standardy odczytane. Historyczny ch09_iteration_06.md dotyczy poprzedniej numeracji AL-10 i innego blobu; ch10_iteration_03.md dotyczy obecnego AL-11. Nie nadawano statusów na podstawie dawnej numeracji.

## AL-09
Stary blob f9c5eaef6076a9fa5a396ec9011545792feb080b, nowy 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3.
Ponowny odczyt całości: 14 dowodów, 7 przykładów, uwaga i rysunek. Odczyt nie jest w całości czystą stabilizacją. Wprowadzono 7 lokalnych korekt: n w twierdzeniu o sumie ortogonalnej i bezwładności, oznaczenie bazy po permutacji, definicja izometrii form, jawny zakres indeksów w kryterium Sylvestera, definicja wiodącego bloku, determinant bloku J i odwołanie do niezdegenerowania. Pozostałe fragmenty: zweryfikowano obliczenie L=M*J_V, równość obrazów, polaryzację i indukcję, oba znaki bezwładności, normę i GS, rzut oraz charakterystykę 2. Przykłady i rysunek bez zmian. Stabilizacja niezmienionego zakresu 1/2; lokalnie zmienionego 0/2.

## AL-10
Stary blob c68dea2f9f0b1feebf0a49b3f697bd15a2d2899f, nowy e7b832aea663d87a6bf941b6cee470eefe03ac24. Pełny pierwszy audyt naprawczy 20 dowodów, 5 przykładów, 2 uwag, kontrprzykładu w tekście oraz diagramu.
- sec:lin10-konstrukcja: precyzja nośnika, przestrzeni funkcjonałów, cztery obrazy generatorów N, faktoryzacja przez iloraz, jednoznaczność i rozpiętość w dowolnej realizacji; diagram zgodny z własnością uniwersalną.
- sec:lin10-proste: tożsamości i zerowanie, odsyłacze do uzupełniania bazy i argumentu Zorna.
- sec:lin10-bazy: definicja delta, bazy dualne, rozkład współczynników i obie nierówności w twierdzeniu o rzędzie tensora; oba przykłady sprawdzone, także puste bazy.
- sec:lin10-mapy: konstrukcja indukowanych odwzorowań i składanie, zgodność Kroneckera; jawny rachunek (0,-3,0,-3), dowód rzędu przez dopełnienie jądra; wymiary zerowe.
- sec:lin10-kanoniczne: zamiana czynników nie jest ich równością (wartości determinantowej formy 1,-1); uzupełniona liniowość L_w, konstrukcja odwrotnego izomorfizmu beta, jawna odwrotność prawej jednostki.
- sec:lin10-wielokrotne: indukcja dla k>=1, dowód niezależności od drogi zmiany nawiasów na generatorach, linearyzacja i przykład L_b(t)=4.
- sec:lin10-hom: jawne współczynniki w dowodzie iniektywności Theta; dobre określenie i dwuliniowość Phi przed linearyzacją; w uwadze o nieskończonym wymiarze uzasadniono niesurjektywność poprzez odwzorowanie V do W* o nieskończonym rzędzie (wybór baz Hamela, zgodny z AL-01). Bez nowego bloku przykładu.
- sec:lin10-ilorazy: oba składania dla sumy prostej, jawne działanie q⊗id na składowych, przykład wymiaru ilorazu 4.
- sec:lin10-kontrakcja: ewaluacja jest dwuliniowa, ślad z rozkładu Theta i baz dualnych; przypadek n=0 i brak potrzeby iloczynu skalarnego.
- Podsumowanie zgodne z zakresem. Sprawdzono cele odsyłaczy tematycznych AA-18 (blob be03b5ffdaef6e8833da46e147799df82b0c322c, trzy etykiety) i DG-03 (blob 206cda331f391b2ae8f46fe23e27796c3f6ac14d, thm:tensor-istnienie). AL-08 pozostaje właścicielem definicji wieloliniowości, AL-10 teorii iloczynu tensorowego. Nie zmieniano AL-08 ani celów odsyłaczy tematycznych.

## Stan techniczny
Zachowano 36 i 41 etykiet w tej samej kolejności, liczby środowisk, zrównoważone środowiska. Manifest odświeżono dla obu źródeł po sprawdzeniu poprzednich hashy. Nie wykonano pełnego CI, synchronizacji listingów ani kompilacji/PDF. Nie zmieniono testów i innych rozdziałów. AL-10 stabilizacja 0/2; formalne E3/DG-01 obu rozdziałów pozostają otwarte. Globalny odbiór po całym skrypcie.
