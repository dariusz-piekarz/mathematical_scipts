# GRF-07 — skojarzenia ogólne, twierdzenia Tutte'a i 1-faktoryzacje

Bazowy GW-46 `d4af66ffdb2b4e7fd6a0b967837b5d360a93ecfe`. GRF-07 `77a155efada342b104ce5ed12ca4367cf5cdf020`; dokładny fragment AGRF-10 `a7bed5dfd711c00de0762050b8f321201c45d1a2` (linie 297–koniec, w tym literatura). Stary aktywny GW-46 zachowany. Literatura twierdzenia Tutte'a zostaje również w GRF-07.

Wszystkie 16 starych dowodów (3 teoretyczne + 13 algorytmiczne), 6 przykładów (2+4), 3 TikZ (1+2), 3 definicje, 6 twierdzeń, 1 stwierdzenie i 9 lematów zachowane identycznie. 30 starych etykiet rozdzielonych, 6 nowych. Kwiaty, kontrakcja i algorytmy Hopcrofta–Karpa i Edmondsa pozostają w jednym spójnym fragmencie AGRF-10 wraz z kotwicą gw_46_blossom_contraction.html. Pełne twierdzenie Tutte'a oraz wzór Tutte'a–Berge'a zachowane w GRF-07; w PRMO-40 odsyłacz do `thm:gw-tutte-perfect` pozostaje na liście migracji.

## Audyty nowego zakresu

Nowa sekcja 1-faktoryzacji (zatwierdzona w planie): definicja, dwa twierdzenia z kompletnymi dowodami, dwa przykłady. Nie znaleziono jej odpowiednika w aktywnej teorii grafów pod wskazanymi nazwami.

Pierwszy odczyt M/DG-01: rozkład na skojarzenia doskonałe wymusza regularność; w grafie dwudzielnym o dodatnim stopniu regularności obie klasy mają równą moc przez zliczanie końców krawędzi. Dla dowolnego podzbioru jednej klasy porównujemy dokładnie r|S| krawędzi z co najwyżej r|N(S)|, po czym stosujemy twierdzenie Halla (jego hipotezy sprawdzone). Usunięcie pełnego skojarzenia zmniejsza każdy stopień o jeden, zachowuje dwudzielność i prostotę; indukcja względem r obejmuje r=0. Rozkład grafu pełnego na 2m−1 skojarzeń po etykietach modulo 2m−1: pary niezerowych elementów {i,−i} są rozłączne i pokrywają wszystkie niezerowe etykiety, więc każde skojarzenie jest doskonałe.

Drugi odczyt M/DG-01: przypadek m=1 rozliczony osobno. Krawędź z dodatkową etykietą ma dokładnie jednego właściciela, a każda inna ma dokładnie jeden środek modulo liczbę nieparzystą, ponieważ mnożenie przez 2 jest bijekcją; różne końce gwarantują niezerowość przesunięcia. To dowodzi zarówno rozłączności jak i pokrycia. Dowód dwudzielny nie zakłada spójności, poprawnie uwzględnia r=0 i puste skojarzenia jako rodzinę rozkładu. R3: jawne hipotezy skończoności/prostoty, dodatni lub zerowy stopień, parzysta liczba wierzchołków dla grafu pełnego. S3: wszystkie zbiory, klasy, symbol ∞, zakresy indeksów, sumy rozłączne i arytmetyka modularna jawne. E3: K(3,3) rozkłada się na trzy skojarzenia ze zmianą indeksu, K4 na trzy skojarzenia po dwie krawędzie, dwa rozłączne trójkąty są kontrprzykładem do ogólnej regularności; obliczone dokładnie. Brak nowych całek.

## Odbiór techniczny kandydata

Test `grf/test_grf07_split.py`: pełne zachowanie starych środowisk, 30 starych i 6 nowych etykiet rozliczonych, wszystkie lokalne odsyłacze (156 etykiet całego GRF-01–07 bez kolizji), 160 regularnych grafów dwudzielnych do 4+4 wierzchołków (enumeracja macierzy incydencji i skojarzeń), 25 grafów pełnych o parzystych rzędach do 50; 185 przypadków PASS. Bramki językowe 0 naruszeń.

Izolowany PDF 75 stron, SHA-256 `c259273db207e1a35f03d1366c291e4b390beba48bbd5683d7985c80c8f059bf`; log bez przepełnień, niezdefiniowanych odsyłaczy i powtórzonych kotwic. Spis treści i wszystkie nowe strony 71–75 przejrzane, dodatkowa kontrola głównej konstrukcji na stronie 74. Werdykt: merytoryczny i izolowany techniczny odbiór GRF-07 PASS. AGRF-10 jest zachowanym fragmentem, nie odebranym rozdziałem; pełna produkcja po integracji.
