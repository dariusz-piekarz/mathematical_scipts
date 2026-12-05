# AM1 — różniczkowanie i całkowanie szeregów: pierwszy odczyt naprawczy

05.12.2026. Projekt poza aktywnym tomem: `drafts/pl/mathematical_analysis_i/rozniczkowanie-i-calkowanie-szeregow.tex`.
Blob wejściowy ad78d9766ac971da12baf052d78f18aa0c2f0393; blob po poprawkach f6c6935d64d98d6c4815784e7a4d54f6192a71b3.
Migawka zależności użyta przy pisaniu: 5ff1c376f94a708a2651e87baf515b821b1b72d2. AM1-18 61b585fe2af4a3753679e4d8f7e4445cf19a7034; AM1-22 2a5919bcd4239d01d5cfbbe4420aa5283688aba5; AM1-30 f19a65822a1afaf68b2cb40dfa955afd4cb06c30; AM1-33 e38a9145ec2f903dbd3f8ac3de9a71d8980b2a2e.

## Odczyt naprawczy
- uniform-derivative-limit: sprawdzono warunek Cauchy'ego z punktem bazowym, Lagrange'a dla różnic, przejście do granicy przy ustalonych x,y, wybór jednego n przed granicą ilorazu i jednostronne końce. Nie wymaga ciągłości pochodnych ani całek.
- termwise-differentiation: zastosowanie do sum częściowych; na otwartym przedziale domknięty odcinek obejmujący punkt bazowy i badany podprzedział. Doprecyzowano indeks zerowy w przykładzie sinusowym.
- power-series-differentiation: kontrola majoranty n(r/rho)^(n-1), sprzeczność przy większym promieniu, przypadek nieskończonego promienia, iteracja dla kolejnych pochodnych. Zakres R>0 jawny.
- riemann-termwise-integration: liniowość sum częściowych, zachowanie całkowalności, wspólne oszacowanie dla zmiennego końca; potrzebne przeniesienie istniejącego twierdzenia z AM1-33 bez zmiany etykiety.
- power-series-integration: całkowanie na odcinku zawartym wewnątrz promienia, orientacja, punkt środkowy, sprzeczność przy większym promieniu przez ograniczony czynnik (n+1)(s/t)^n/t.
- Przykłady: x^2+x/n; stałe n oraz przybliżenia modułu; szereg sinusowy; pochodna szeregu geometrycznego; całka geometrycznego na [0,1/2]; rozwinięcie logarytmu. Sprawdzono kontrprzykłady i obliczenia. Uzupełniono odniesienie do całkowalności funkcji ciągłych i oba brzegi rozwinięcia logarytmu.
- Wykryto błąd mapy wstawienia: przykłady całkowe korzystają z Newtona–Leibniza. Cały blok AM1-30 należy umieścić po tym wzorze, przed reprezentacjami całkowymi logarytmu i arcusa tangensa. Zachować ma1:thm:riemann-uniform-limit i ma1:ex:parameter-moving-spike z rysunkiem; w AM1-33 pozostawić ma1:cor:parameter-uniform-limit.
- Wstępna kontrola statyczna pierwotnego projektu: 11 różnych etykiet, pary środowisk zgodne. Po poprawkach wymagana ponowna kontrola etykiet i zależności, pełne odczyty oraz aktualny stan repozytorium.

Stabilizacja 0/2. Nie wykonano czystych odczytów stabilizacyjnych ani odbioru E3/DG-01. Nie wykonano pełnego przeszukania archiwalnych źródeł, CI ani PDF. Aktywnych rozdziałów AM1 i AM2 nie zmieniono.
