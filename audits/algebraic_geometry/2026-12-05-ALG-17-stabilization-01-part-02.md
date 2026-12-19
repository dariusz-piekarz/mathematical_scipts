# ALG-17 — pierwszy odczyt stabilizacyjny, sekcje 5–8

Data: 2026-12-05. Szkic: drafts/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex.

Wejście: 7c67b67139c9f8bec670a47ecfc392fd390b7003. Wyjście: 09f1bcd46478dc078f2fb181a03e7ffca82d27dc (commit cd38cd177e63a1c752f3df6699615d4ecc18b7cd).

## Zakres i ustalenia
- Sekcja 5 (4 dowody, 1 przykład): charakterystyka regularności przez gr, iloraz przez element o regularnej formie początkowej, regularny układ parametrów, DVR. Sprawdzono oszacowanie wzrostu, przypadki e=0 i e=1 oraz jądro mapy stopniowanej. Przykład x^2,y rozróżnia regularny ciąg i minimalne generatory.
- Sekcja 6 (6 dowodów, 1 przykład): maksymalny anihilator, ciąg dokładny, filtracja pierwsza, dzielniki zera, lokalizacja Ass, nośnik i minimalne ideały. Sprawdzono skończoność generatorów przy usuwaniu mianowników oraz przykład ideału zanurzonego.
- Sekcja 7 (4 dowody, 1 przykład): spadek wymiaru, głębokość zero, działanie ideału maksymalnego na Ext, charakterystyka głębokości. Indukcja jest po wymiarze, a równość długości ciągów wynika z niezależnego od wyboru elementu pierwszego niezerowego Ext. Nie zakłada twierdzenia o CM.
- Sekcja 8 (8 dowodów, 1 przykład): Ass po redukcji, ograniczenie głębokości, regularny => CM, równowymiarowość, parametry, ich regularność, nierówność lokalizacyjna oraz lokalizacja CM. Zweryfikowano krok L ∩ xE = xL, argument z nośnikiem i Nakayamą, uniknięcie cykliczności przy dowodzie regularności parametrów oraz sklejanie łańcuchów przy lokalizacji.

Wprowadzono 22 lokalne poprawki: przesunięcie stopniowania, oszacowanie sumy, jawne radykały i lokalizacje ilorazów, definicja anihilatora modułu i równoważność definicji Ass, konwencja zbioru multiplikatywnego, homeomorfizm nośnika ze spektrum ilorazu, uzupełnienie rachunku ideałów pierwszych przykładu zanurzonego, ciało reszt, hipotezy długiego ciągu Ext, istnienie szeregu kompozycyjnego, uzasadnienia radykałów w kryterium parametrów, lokalizacja nośnika i jawna długość ilorazu w przykładzie węzła.

Zweryfikowano cele zewnętrzne ALG-04::tw:dvr, AA-23::aa:tw:krull-quotient-primes, CAT-24::cat:thm:ext-balanced, CAT-24::cat:thm:derived-les. Kontrola całego szkicu: 121 unikalnych etykiet, 112 lokalnych odsyłaczy, środowiska zbilansowane. Nie stwierdzono cyklu w sprawdzanych dowodach. Nie wykonywano kompilacji.

## Status
Partia: 22 dowody i 4 bloki przykładowe, pierwszy odczyt po poprawkach. Narastająco: 8/17 sekcji, 41/70 dowodów, 8/16 bloków przykładowych. Stabilizacja czysta 0/2. E3/DG-01 formalnie otwarte. Następna partia: sekcje 9–12.
