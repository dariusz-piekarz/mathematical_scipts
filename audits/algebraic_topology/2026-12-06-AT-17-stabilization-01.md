# AT-17 — pierwszy czysty odczyt stabilizacyjny (2026-12-06)

Faza: stabilization; clean: true; stabilization: 1/2; blob: c3b51e4738df9b18ac56b4573463624a5ff3c2b0 (commit źródła 2f278221). W odczycie nie wykryto koniecznych zmian merytorycznych ani redakcyjnych. Nie zmieniano źródła ani formalnych rejestrów E3/DG-01.

## DG-01 — zakres ponownego odczytu
- W. 7–283: uramowania gładkie i aproksymacja ciągłych (jednostajna kontrola najmniejszego rozciągnięcia); identyfikacja normalnej przez iloraz; pusta baza, przypadek brzegu Q, zmiana metryki, dodatnie skalowanie promienia, lokalna odwracalność rodziny e_t i argument zwartości zapewniający wspólny promień. Homotopia w uzwarceniu zachowuje punkt bazowy.
- W. 374–741: relacja kobordyzmu uramowanego, gładkie ściągnięcie i względna transwersalność; normalna pochodna przy zerze, klasa zerowa (pusty przeciwobraz), odwracalność G wzdłuż M i kontrola całego przeciwobrazu małego dysku; stopień 1, k=1, n=0; zgodność z zawieszeniem i sumą klas. Stabilny pierwszy pień odwołuje się do AT-16.
- W. 743–980: orientacja normalna najpierw, zgodność z pierwszą ścianą w definicji iloczynu kapowego AT-11. Przejście przez dobrą parę (Q,A), względny iloczyn kapowy, wycięcie do trywializacji, otwarty kołnierz i naturalność. Rachunek przetasowań bez znaku dodatkowego; argument dotyczy klasy homologii, a nie tylko ewaluacji i zachowuje torsję. Sprawdzono n=0, M puste, współczynniki modulo 2. Dla klasy Eulera sprawdzono homotopię przekrojów po zapomnieniu podpory, lokalną normalizację klasy Thoma, przypadek k>m.
- W. 981–1329: relacja równoważności, orientacja produktu i brzegu, odwrotności w grupach, zanik liczb charakterystycznych, addytywność i wymiar zero. Obliczenie Omega_2^O przez uchwyt i klasyfikację powierzchni. Kierunek dostateczny twierdzenia Thoma nie jest przedstawiany jako dowiedziony.
- W. 1330–1762: klasyfikacja wiązki normalnej, izotopia osadzeń po stabilizacji i obrót obu bloków o wyznaczniku +1, konstrukcja J z funkcją kołnierzową (różnowartościowość i różniczka), orientacja walca i obu końców, skończony etap CW, względna transwersalność, radialna homotopia p_epsilon i lokalna linearyzacja g_t, jednostajne oszacowanie na brzegu rurki, porównanie iniekcji wiązek, przypadek pusty, zgodność stabilizacji z dołączeniem normalnej prostej oraz dodawaniem.
- W. 1763–1908: kontrola nowych zer w trakcie aproksymacji, wersja względna na walcu, punkt bazowy przestrzeni Thoma poza obszarem gładkim; rozróżnienie MO, MSO, MU i zakresu dalszych wyników.

## E3 — przykłady
Ponownie sprawdzono 8 bloków: stopień S1 (lokalne znaki i włókno puste), włókno Hopfa, zera przekroju liniowego, niskie grupy kobordyzmu, torus i butelkę Kleina, RP2, RP2×RP2, RP4 versus RP2×RP2. Rachunki Stiefela–Whitneya i niezależność dwóch klas są poprawne. Źródłowy wzór interaktywnego ściągnięcia oraz indeksy aktualizowanych śladów sprawdzono w odczycie; nie uruchamiano listingu ani nie wykonywano odbioru wizualnego PDF.

## Integralność
12 dowodów, 8 przykładów, 18 unikatowych etykiet, brak brakujących lokalnych ref/eqref, zgodne liczności środowisk. Zweryfikowano 13 celów etykiet w 7 rozdziałach zależnych:
DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d (3);
DG-15 40ffa495e4fb898f11b031f73d6390667291f5d7 (2);
DG-16 05d1387d7a72b8376d9bed945b36e469bd276824 (1);
DG-17 82ee0db52ea6cd3fcdb1429f468e7a0bd74a5c87 (1);
DG-19 f585f65a9a43c38f3f3397729b31c46b821c45c7 (2);
AT-11 739627de81c28127018f6d79883524c405fc19b5 (2);
AT-16 6ef572193d6e13c706d8b0c51e3a4039ce8c2901 (2).
Nie jest to globalny audyt cykliczności.

## CI
Na commicie źródła 2f278221: AT-17–18 run 47633499347 PASS; bramka notacyjna 47633499414 PASS; AT-17–DG-19 47633499421 w toku podczas kontroli; globalny AT 47633499492 FAIL. Odbiór PDF pozostaje otwarty.

Następnie drugi niezależny odczyt stabilizacyjny na identycznym blobie i odczyt sceptyczny. E3/DG-01 pozostają formalnie otwarte.
