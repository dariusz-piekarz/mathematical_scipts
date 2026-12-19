# DA — globalny audyt spójności, partia 28 (11.12.2026)

Migawka odczytu dd50a5a4dcc2bcd88952dc6101ebd7d132c66f7c; podstawa przed zapisem 8c12a00a0bccfcb6a77fc7bf1bb677e365a638e2. Porównanie: zmiany wyłącznie w czterech rejestrach i raporcie AM1; zero zmian w 20 kontrolowanych źródłach. Nie oznacza to jeszcze formalnego uzgodnienia DA w rejestrach.

## Zakres
Z artefaktu produkcyjnego 16513746520 z partii 27 wyprowadzono 17 bezpośrednich zewnętrznych celów DA (18 krawędzi): AA-09/11/12/18/21, TG-01/04, KAT-19/21/22, ALG-04/19/20, MOD-30/32/34/35. Dodatkowo KAT-20 (z wcześniejszej projekcji rejestru) oraz AA-25/26 (ścieżka powrotna). W sumie 20/20 pobranych tekstów, 40516 wierszy liczonych przez split po LF (w tym końcowy pusty element, jeśli występuje). Względem migawki produkcyjnej partii 27 zmiany w AT-11, szkicu LIE-27 i raportach; nie w źródłach badanej grupy. Nie obliczano w tej partii na nowo globalnego grafu.

Skan po odjęciu komentarzy, z rozszerzonym słownikiem: Kovacic, Picard/Vessiot, Liouville, Riccati, Wronski, Kolchin/Kołczyn, Ritt, Raudenbusch, Rosenfeld, Seidenberg, Blum, różniczk-, derywac-, differential, DCF0, DA-nn, ciało stałych; dla ALG/KAT/MOD także Tannaka, Kähler i frazy o ciałach domkniętych. Jest to skan ukierunkowany, nie pełne ponowne czytanie wszystkich dowodów; nie wykrywa dowolnej zależności wyrażonej bez tych terminów.

## Rozstrzygnięcia semantyczne
- AA-25 blob 7e79d68c7760a2326e9304d78adfacbb988de594: trafienia w. 6–13, 477, 486–487, 507–510, odpowiadają powiązaniu z DA-09 omówionemu w partiach 26–27. Klasyfikacja i wniosek o orbitach są niezależne od dowodów DA.
- AA-26 blob 29434f168b60212bce0ec56c4c25914a075053c3: nowo rozliczona niejawna wzmianka w. 737–746 o różniczkowej grupie Galois i parametrach Kovacica. Odczyt w. 609–746: prymitywność z klasyfikacji skończonych grup i długości orbit; konstrukcja półniezmiennika z iloczynu funkcjonałów o jądrach w orbicie, minimalność z faktoryzacji jednorodnego wielomianu i niezmienniczości zbioru zer. Nie korzysta z algorytmu Kovacica. Zastosowanie warunkowe, bez tezy o pełnych listach lokalnych.
- AA-21: dodatnia charakterystyka w. 492, niezależność stopnia transcendencji, nie DA.
- TG-01 blob 7f5a40d32455edb3dd1958b3f1561892d33b8218: w. 415–442 formalna pochodna i rozdzielczość wielomianów; definicja f' jawna, dowód z f=(X-alpha)q, nie z przedłużania derywacji ciała w DA-01. W. 492 dodatnia charakterystyka ciała skończonego.
- ALG-04 blob ae439f8c70f08db07b339bf94118b71202a7ca52: w. 2732–2783 definicja k-derywacji do A-modułu, konstrukcja różniczek Kählera przez wolny moduł i relacje df_i. Porównanie KAT-09 nie prowadzi do DA. Pozostałe trafienia to grupa Picarda, różniczki krzywych, pochodne i formy różniczkowe.
- ALG-19 blob cf28b282a59d8fd69a521ee7f6c4c79951541b5b: grupa/funktor/schemat Picarda, różniczki morfizmów i przestrzenie styczne. Nie Picard–Vessiot.
- ALG-20 blob fc65b9d0f923fb72920b8bca571918910ebe99da: w. 1177–1227 lewostronnie niezmiennicze derywacje snopa, jawne lokalizacje i konstrukcja przez punkty nad liczbami dualnymi; nie wymaga ciał różniczkowych. W. 2561 i dalsze twierdzenie Liego–Kolchina przez indukcję po szeregu pochodnym i lematy o grupach algebraicznych, nie twierdzenia różniczkowej teorii Galois. Pozostałe trafienia to zastosowania tych wyników.
- MOD-32 blob ccc78d9e071d24ce2eca99562dec4698e6fa1b1f: w. 1110–1129 pochodne formalne wielomianu w dowodzie eliminacji kwantyfikatorów dla ciał rzeczywiście domkniętych (rozwinięcie w potęgach Y-r), w. 1223 twierdzenie Tarskiego–Seidenberga; nie Seidenberg z DA.
- AA-09/11/12/18, TG-04, KAT-19–22, MOD-30/34/35: brak trafień użytego rozszerzonego słownika.

DA-17: zweryfikowano listę 13 rzeczywistych wystąpień atlasref w aktualnym źródle (AA-18 dwa, ALG-04 dwa, ALG-19 dwa, ALG-20 siedem); obejmują zarówno definicje, jak i rzeczywiste zastosowania twierdzeń. DA-18: 8 wystąpień (MOD-30 dwa, MOD-32 cztery, MOD-34 i MOD-35 po jednym); m.in. kryterium eliminacji kwantyfikatorów, rozszerzenie elementarne realizujące typ, jednoznaczność modeli pierwszych. Nie ma podstaw do traktowania wszystkich atlasref jako wyłącznie dydaktycznych. Nie znaleziono w badanych źródłach powrotnego użycia wyniku DA w dowodzie.

## Stan
Jawny audyt cykliczności z partii 27 zachowany; ukierunkowany audyt niejawnych zależności bezpośrednich domknięty w zakresie 20 rozdziałów. Bez zmian TeX, bez powtarzania odebranych E3/DG-01 i bez rozszerzania wniosku na wszystkie niejawne zależności w całej bibliotece. Nie wykonano aktualnego CI/PDF; próba listowania przebiegów dedykowanego workflow przez endpoint nie była dostępna. Pozostałe: DA-02 i uzgodnienie czterech rejestrów z aktualnymi blobami, odbiór techniczny manifestu, CI/PDF i pełna aplikacja. AP po DA.
