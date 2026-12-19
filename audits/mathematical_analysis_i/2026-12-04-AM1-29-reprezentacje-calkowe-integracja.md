# AM1-29 — reprezentacje całkowe i szereg Leibniza (04.12.2026)

Projekt: SHA-256 e1ab19c14af7debfc94baf0e5aa6b14716bc5f867206bb894b3caff474dbe810, Git blob b238246451e08cd5d2f1bb0a7f088ba41d5dbbc7. Przeniesiono identyczny blok po przykładzie Newtona–Leibniza, przed sekcją Ograniczenia całki Riemanna i norma całkowa. Zachowano wszystkie 25 etykiet, dodano 3. AM1-29: 877804b6e4be8273051f1c791bd65f13d244e212 → 9fe15097f06161228d2cc617658b7dd28885ba5e.

## Odczyt pierwszy
Sprawdzono dziedziny i ciągłość integrandów, hipotezy Newtona–Leibniza, orientację przy x<1 lub y<0 oraz końce zdegenerowane. Charakterystyka e wynika z log(e)=1 i iniektywności logarytmu, nie z nowej definicji. Równość arctan(1)=pi/4 wynika z redukcji, dodatniości cos i zakresu gałęzi odwrotnej. Skończona tożsamość geometryczna daje dokładne reszty obydwu szeregów; całkowalność wynika z ciągłości. Bez koniecznych poprawek.

## Odczyt drugi
Sprawdzono niezależnie wymnożenie sumy przez 1+z, mianownik dodatni dla z>=0, podstawienie z=t^2 lub z=t, potęgi po całkowaniu, znak (-1)^(N+1), ograniczenia przez t^(2N+2) lub t^(N+1), zbieżność reszty i czynnik 4 przy oszacowaniu pi. Wszystkie trzy tezy poprawne; brak koniecznych poprawek.

## Kontrola (+1)
N=0, t=0 i t=1 są dopuszczalne; żadna zamiana granicy i całki nie jest potrzebna. Również odwrócone granice całkowania i równe końce są jawnie obsłużone. Przykład AM1-10 zapowiadał identyfikację sumy szeregu harmonicznego naprzemiennego; odsyłacz do niego wskazuje właściwy cel. 13 odrębnych istniejących celów odsyłaczy i dwa cele wewnętrzne projektu sprawdzono w rzeczywistych plikach. Brak kolizji trzech nowych etykiet w sprawdzonych czterech rozdziałach. Wykonano 1302 dokładne kontrole tożsamości geometrycznej oraz nierówności resztowych dla N=0,...,30, t=j/20, j=0,...,20, z=t i z=t^2, w arytmetyce Fraction. Dodatkowo 20 pomocniczych porównań sum i przedziałów błędu z numerycznymi przybliżeniami pi/4 oraz log 2 przy 90 cyfrach roboczych (nie dowód). Statyczna kontrola nawiasów i środowisk. Odczyty 2+1 w jednej iteracji, bez koniecznych poprawek; nie jest to niezależna recenzja ludzka.

## Zależności i status
- 10-zbieznosc-warunkowa-i-przestawienia.tex: cb3d4e8d8342734407ff41be85baca9f403d83ae
- 18-funkcje-elementarne.tex: a3e954389975eaf19262ffc8edfb0dd940e2fc55
- 20-pochodna.tex: 2390cd4ae30bb3a6fc18a35ab60379330c4c03e0
- 29-calka-riemanna.tex: 877804b6e4be8273051f1c791bd65f13d244e212
W inwentarzu przed zmianą pozostawała starsza migawka AM1-29 (14c6b7e84517f9e8dc1dbb950893dd57adcb9cf6); zaktualizowano ją do rzeczywistego nowego bloba, nie przypisując historycznym audytom aktualnego odbioru. E0 bez zmian. Nie dodano odrębnych przykładów. Pełny odbiór DG-01 i E3, globalna kontrola etykiet, CI i PDF nadal otwarte. Kolejny etap: dowód niewymierności pi metodą Nivena w AM1-30 oraz powiązania z istniejącymi wynikami AM1-33/34.
