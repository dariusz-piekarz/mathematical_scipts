# AT — konsolidacja, etap 2: podstawowe zależności

Stan wejścia: e832fa6ce860ab24f0d8de99c2da6f291f6b6085.
Commit poprawek: 0af25faa84d47732dab98f8ded5cb75e834f913f.

## Wykonane

- C02: AT-02 otrzymał etykietę def:at-wolna-prezentacja przy istniejącej definicji, zawierającej dowód wolności podgrup dowolnej rangi. Dodano odsyłacze w AT-08,10,11,12,13 (łącznie 7 wystąpień). Nie powielano dowodu.
- C03: dotychczasowy dowód liczby Lebesgue'a w AT-04 wydzielono jako lemat lem:at-liczba-lebesguea, bez zmiany jego rachunku; dodano 6 odsyłaczy w AT-05,07,09,13,20. W AT-04,06,07,16 dodano wskazania do istniejącego twierdzenia GT-03::thm:topog-sklejanie-domkniete. Pozostałe użycia lematu o sklejaniu wymagają ujednolicenia, szczególnie AT-04,06; resolver kwalifikowany niepotwierdzony.
- C05 częściowo: w AT-12 wskazano dokładną sekcję algebraicznego wyprowadzenia zbieżności dla filtracji malejącej (sec:at-filtracja-malejaca); wprowadzono etykietę dokładnej pary (sec:at-dokladna-para). Kwestie klasy Thoma, dualności i konstrukcji dla nieskończonej bazy pozostają otwarte.
- C06 częściowo: AT-14 otrzymał krótki samodzielny dowód kryterium Lucasa modulo 2 z rozkładu (1+t)^u w F_2[t]. Pozostałe cztery wejścia symplicjalne i odsyłacz do stabilności kwadratów pozostają otwarte. Nowe uzasadnienie wymaga lokalnego odczytu.
- C07 częściowo: dwa dokładne odsyłacze AT-17 do sekcji dokładnej pary AT-12; pozostał odsyłacz do stopnia stabilnego.

## Kontrola po zapisie

15 zmodyfikowanych rozdziałów: AT-02,04,05,06,07,08,09,10,11,12,13,14,16,17,20. Porównanie GitHub: 50 dodanych, 25 usuniętych wierszy. Wszystkie 385 wcześniejszych etykiet w tych plikach zachowano (sprawdzono przed zapisem); po zapisie odczytano 389 etykiet, w tym 4 nowe. Każdy z czterech nowych celów występuje dokładnie raz w zmienionych plikach, a łącznie prowadzi do nich 16 nowych wystąpień ref. Próba odczytu wszystkich 32 plików w jednym wywołaniu przekroczyła limit narzędzia; nie potwierdzono jeszcze globalnej unikalności etykiet ani pełnego resolvera. Wydzielenie lematu może zmienić numerację dalszych twierdzeń; trzeba sprawdzić PDF, manifest i rejestry przy odbiorze. Nie uruchomiono CI ani kompilacji.

## Stan kolejki

C01, C02, C08, C14 wdrożone (C14 wymaga lokalnego odbioru diagramu). C03, C05, C06, C07 częściowo wdrożone. C04, C09–13, C15 otwarte. Nie powtarzać zaliczonych E3/DG-01 dla niezmienionych treści. Nie dokonano scalenia z gałęzią roboczą. Następnie: C03 pozostałe wskazania i C04/C05/C06 — geometria, Thoma, zależności symplicjalne.