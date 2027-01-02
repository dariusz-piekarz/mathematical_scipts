# AP-09 — lokalna rewalidacja i pierwszy odczyt nowej teorii, partia 03

Wejście 63015f9ee8658679357ea89dfaa2b081d7ff70c7, blob ff63ef6fa3ef208257c1994a86a4bab5c1df03b8; gałąź ap-09-inactive-draft-2026-12-13. Odczytano AGENTS.md i wymagane standardy, plan lokalny i inwentaryzację. AP-owner wyłącznie szkicu. Nie zmieniano aktywnych źródeł.

## Zachowanie dowodów historycznych

Odczytano raporty AA-global-consistency-final-07-23 (4c67406), AA-24-restabilization-skeptical (6511a94), ALG-04-final-technical-acceptance (46e35f5), ALG-17-e3-dg01-skeptical-confirmation (a76109c). AA-23: potwierdzenie lokalnego odbioru na 79c95c5, AA-24: historyczne 2+1 na 5966b50, bez formalnego odbioru na tamtym etapie. W ALG-04 twierdzenie tw:dim-trdeg z dowodem identyczne na ae439f8 i odebranym bebfb26. W ALG-17 trzy jednostki początkowe i ga:cor:local-krull-height wraz z dowodami (gdzie są) identyczne na 6def4b4 i odebranym szkicu 9949748. Nie powtarzano 2+1 ani obliczeń przykładów na zgodnych jednostkach.

Lokalny odczyt różnic z partii 02:
- AA-23: definicja wysokości pierwszego i kresu górnego, typ J, całkowitość indeksu w nilradykale — R3/S3 zgodne; wnioski o lokalizacji i wysokości: AP-02 dostarcza bijekcji zachowującej i odzwierciedlającej inkluzje, zachowane 1 w S i 0 poza S; dla A_p S jest multiplikatywny z pierwszości p. Nie otwierano niezwiązanych dowodów.
- Dowód K[U,V]: lokalnie sprawdzono działanie K na ilorazie również zerowym, zanurzenie współczynników i założenie o dodatnim stopniu/pierwotności w zastosowaniu Gaussa; gdy jeden wielomian jest stały względem V, staje się jednostką w K(U)[V]. Zmiana odsyłacza nie zmienia hipotez. Dla g spoza (f) mamy g różny od zera i nieodwracalny, gdyż należy do właściwego pierwszego.
- Przykłady AA-23: sprawdzono dopisane typy i kontekst krzyżujących się prostych, konstrukcję wielomianów w przeliczalnie wielu zmiennych z AP-03 i homomorfizm zerowania skończonej rodziny (jądro rozpięte przez jednomiany z przynajmniej jednym wskazanym czynnikiem), indeks p liczby pierwszej w przykładzie lokalizacji. Nie powtarzano historycznych obliczeń.
- AA-24: lifting i kontrakcja łańcuchów, AP-07 spełnia hipotezy dla niezerowych rozszerzeń całkowitych; w dowodzie wymiaru wielomianów D[Y_n]/(g) niezerowy przez iniekcję D, redukcja moniczna zmniejsza stopień, skończoność modułowa daje całkowitość. Odczyt wykazał dwie lokalne niekompletności S3: odsyłacz AA-11 obejmuje n>=1, a nie n=0; m_i wymagają jawnego typu. Naprawiono poniżej, nie resetować wcześniejszych odbiorów AA-24. Wniosek o skończenie generowanych algebrach: normalizacja AP-08 obejmuje niezredukowane niezerowe algebry, stopień transcendencji tylko dla dziedzin, argument wyznacznikowy ma moduł A zawierający 1. Przykłady ostrza: nowy odsyłacz i typ funkcji nu nie zmieniają rachunku; nie powtarzano go.
- ALG-17: działanie ciała reszt na m/m² dobrze określone (oba składniki różnic iloczynu w m²), Nakayama stosowalny do skończenie generowanego m/J, m(m/J)=(m²+J)/J; przypadek e=0 daje J=0 i m=0. Rozdzielenie definicji regularnego pierścienia i schematu nie zmienia definicji algebraicznej.

## Pierwszy odczyt zakresów nowej/adaptowanej teorii

| Zakres (wiersze wejściowe) | R3 | S3 | Wynik |
|---|---|---|---|
| 39–45, konwencja dim(0) | PASS | PASS | Spektrum puste, -infty najmniejszym elementem uporządkowanego zbioru; nie rozszerzano hipotez pozostałych tez. |
| 541–566, zmieniona uwaga o transcendencji | PASS | PASS | Frac i trdeg jawnie określone przed użyciem, zapowiedź nie jest zależnością dowodową. |
| 686–758, adaptowany drugi dowód | naprawa | naprawa | Niezależny wybór normalizacji dla R i A, d=0, jawny zakres uniwersalnego oszacowania. Nie zalicza się jako czysty pierwszy odczyt tego dowodu. |
| 855–878, wysokość właściwego ideału | PASS | PASS | V(I) niepuste, minimum także dla wyłącznie nieskończonych wysokości; porządek wysokości i zgodność dla pierwszego. |
| 880–884, wymiar lokalny | PASS | PASS | Każdy łańcuch kończący się poniżej m przedłuża się, równość również dla wymiaru nieskończonego. |
| 886–906, adaptowana definicja edim | PASS | PASS | Ciało reszt i działanie jawne; regularność wyłącznie algebraiczna. |
| 946–953, twierdzenie o wysokości jako odsyłacz | PASS | PASS | Noetherowskość, właściwość I, minimalny pierwszy, r=0 i r=1 dopuszczalne; odsyłacz do aktualnego dowodu, nie nowy dowód. |

Nowe/adaptowane zakresy: 6/7 czystych w tym odczycie, jeden wymaga kolejnego lokalnego odczytu po korekcie. Nie przypisano formalnego DK-01. Historyczne części nie są liczone jako nowe stabilizacje.

## Naprawy znalezione w odczycie

- S3: konwencja n=0 niezależna od definicji AA-11
- S3: parametry zmiany trójkątnej
- S3: zmienne i wybór normalizacji
- R3: normalizacja i przypadek d=0
- R3: wykluczenie d=0 przy niezerowym pierwszym
- S3: zakres nierówności i niezależny wybór normalizacji dla A

Zakres alternatywnego dowodu: przy d=0 i niezerowym pierwszym kontrakcja do ciała k byłaby zerowa, sprzeczność z nieporównywalnością. Dla d>0 maksymalna niezależna podrodzina obrazów ma co najwyżej d-1 elementów; Frac ilorazu R' jest algebraiczne nad Frac(B') przez całkowitość. Oszacowanie łańcuchowe obowiązuje dla każdej skończenie generowanej dziedziny i można użyć go dla B wybranego w normalizacji A. Nie używa się twierdzenia o wysokości ani późniejszej teorii Hilberta–Samuela.

## Kontrole i punkt wznowienia

11/11 bezpośrednich blobów zależności zgodnych z ITER6 01d80440b211379d106318568e2015e9367977ed i gałęzią szkicu. 23/23 różnych zewnętrznych celów zostało potwierdzonych w partii 02; zmiany nie dodają nowych różnych celów. 29 etykiet, 15/15 lokalnych ref, poprawne zagnieżdżenie środowisk, 23 różnych atlasref. 969 wierszy, 15 dowodów, 9 historycznych przykładów. Brak nowych przykładów. Bez pełnego skanu importerów, formalizacji E3/DG-01/DK-01, CI/PDF i aktywacji.

Następnie: jeden lokalny odczyt dwóch korekt S3 historycznego dowodu wymiaru wielomianów; czysty pierwszy odczyt poprawionego drugiego dowodu (następnie druga stabilizacja i sceptyczny odbiór wyłącznie nowej/adaptowanej teorii). Nie powtarzać sześciu czystych zakresów na niezmienionych wejściach w ramach pierwszej stabilizacji. Potem pakiet migracyjny i kontrola importerów.
