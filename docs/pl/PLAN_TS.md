# Teoria sterowania — plan rozbudowy
Decyzja 24 XII 2026: rozbudowa istniejącego skryptu do 28 rozdziałów TS-00–27. Zachowujemy istniejące identyfikatory oraz etykiety, rozdział wstępny TS-00 wydrukujemy jako rozdział 0. ZGA odłożona do czasu AZ II.

## Zakres
- TS-00: pojęcie układu sterowania, stan, wejście, wyjście, sprzężenie zwrotne.
- TS-01: równania Sylvestera i Lapunowa (istniejący).
- TS-02: dyskretne równanie Lapunowa i stabilność spektralna w czasie dyskretnym (istniejący).
- TS-03: sterowalność, obserwowalność i stabilizowalność (istniejący).
- TS-04: gramiany obserwowalności i realizacje minimalne (istniejący).
- TS-05: układy z wymuszeniem i transmitancje (istniejący).
- TS-06: równania Riccatiego i sterowanie liniowo-kwadratowe (istniejący).
- TS-07: uogólnione twierdzenia o równaniach Riccatiego (istniejący).
- TS-08: układy liniowe zależne od czasu.
- TS-09: sprzężenie od stanu, rozmieszczanie biegunów, obserwatory i zasada separacji.
- TS-10: stabilność wewnętrzna i BIBO, sprzężenie zwrotne.
- TS-11: kryteria stabilności Routha–Hurwitza i Jury'ego.
- TS-12: charakterystyki Bodego, kryterium Nyquista, zapasy stabilności.
- TS-13: linie pierwiastkowe i regulatory PID.
- TS-14: sterowanie dyskretne i próbkowanie.
- TS-15: osiągalność przy ograniczeniach sterowania.
- TS-16: filtracja Kalmana.
- TS-17: sterowanie liniowo-kwadratowo-gaussowskie.
- TS-18: zasada maksimum Pontriagina.
- TS-19: programowanie dynamiczne i równanie Hamiltona–Jacobiego–Bellmana.
- TS-20: sterowanie predykcyjne z ograniczeniami.
- TS-21: sterowalność nieliniowa i nawiasy Liego.
- TS-22: linearyzacja przez sprzężenie zwrotne i funkcje Lapunowa dla sterowania.
- TS-23: stabilność wejście–stan, pasywność i rozpraszanie energii.
- TS-24: odporność na niepewność modelu i twierdzenie o małym wzmocnieniu.
- TS-25: sterowanie H∞ i liniowe nierówności macierzowe.
- TS-26: redukcja rzędu i obcięcie zrównoważone.
- TS-27: metody numeryczne projektowania i porównania regulatorów.

## Integracja i właściciele
Wykorzystujemy RRZ jako podstawę rozwiązań i stabilności, DT jako podstawę transformaty Laplace'a, FSG w zakresie rachunku wariacyjnego, LA w zakresie funkcji macierzy, a RP w zakresie podstaw estymacji i procesów losowych. Sterowanie PDE pozostaje w PDE-32. Przed rozdziałem sprawdzamy rzeczywiste istniejące etykiety i hipotezy. Nie powtarzamy ustalonych dowodów. Przykłady czysto matematyczne lub cywilne.

## Procedura
Po kolei rewidujemy TS-01–07, następnie TS-00 i TS-08–27. Dwa niezależne pełne audyty matematyczne, dwa DG-01, E3, R3, S3, naprawy i rewalidacja delty; trzecia kontrola matematyczna jeśli wymaga tego trudność. W każdej całce określamy obszar/granice, zmienną całkowania i miarę/różniczkę. Na końcu trzy globalne audyty, zakresowy CI/PDF i resolver, integracja katalogu i rejestrów.
