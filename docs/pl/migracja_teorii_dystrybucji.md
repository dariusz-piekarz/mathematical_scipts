# Teoria dystrybucji i analiza harmoniczna — migracja (etap 9)

Data: 2026-11-28. Nazwa robocza: distribution_theory. Planowany prefiks Atlasu: DT (do potwierdzenia przy przełączeniu identyfikatorów).

## Zrealizowane
- Samodzielny roboczy master `books/pl/distribution_theory.tex`, korzystający z jednej kopii kanonicznej AF 17–25 (9 jednostek, 211 etykiet). Zachowano oryginalną numerację na etapie przejściowym.
- Cztery zewnętrzne odsyłacze do AF importowane z functional_analysis.aux z prefiksem, bez importowania nieprefiksowanych kolidujących etykiet.
- Rozdział roboczy 26: materiał RRC-08 o mnożnikach L2, normie operatora, rachunku mnożników i transformatach Riesza, dostosowany do unitarnej konwencji AF. Nowe tymczasowe etykiety dt; historyczne etykiety PDE pozostają w źródle do momentu bezpiecznego przełączenia.
- Rozdział roboczy 27: funkcja maksymalna Hardy'ego–Littlewooda, słaby typ (1,1) z ME-24 oraz rozwinięcie silnego typu (p,p) z pełnym dowodem; powiązanie z różniczkowaniem miar ME-25.

## Granice migracji
| Źródło | Zakres docelowy | Co pozostaje |
|---|---|---|
| AF 17–25 | wszystkie rozdziały, z późniejszym rozdzieleniem teorii jąder i nuklearności | AF I–III oraz zależności do przeniesionych twierdzeń |
| RRC 06 | ogólne szeregi Fouriera, twierdzenia zbieżności | Sturm–Liouville, rozdzielenie zmiennych i zastosowania PDE |
| RRC 07 | dystrybucje, pochodne, nośniki, regularizacja, ogólna konstrukcja rozwiązań fundamentalnych | rozwiązania i regularność konkretnych PDE |
| RRC 08 | ogólna transformacja Fouriera, gauss, Plancherel, mnożniki, transformata Riesza, potencjały Bessela, zasada nieoznaczoności | zastosowania do ewolucji i równań eliptycznych |
| RRC 16 | jądra osobliwe, wartość główna, rozkład Calderóna–Zygmunda, interpolacja słabego typu, oszacowania ogólne | lokalna regularność W^{2,p}, zamrażanie współczynników, Schauder |
| ME 23 | splot i analiza harmoniczna na grupach lokalnie zwartych | konstrukcja i jednoznaczność miary Haara |
| ME 24–25 | użycie lematu 5r, operator maksymalny i jego oszacowania | twierdzenia pokryciowe i różniczkowanie miar jako wyniki teorii miary |

Nie przepisywać bez porównania: AF 17,22 mają już odwrócenie i Plancherela, AF 19–21 teorię dystrybucji i splot. AF normalizuje Fouriera przez (2π)^(-d/2), RRC przez 1 w transformacie i (2π)^(-d) w odwrotnej. Przy przenoszeniu splotu, Gaussa, delta, mnożników i potencjałów Bessela sprawdzić każdą stałą.

## Warunki aktywacji i usunięcia źródeł AF
1. Porównać wszystkie twierdzenia i etykiety RRC/ME z AF, przenieść unikatowe dowody, przykłady i rysunki; stare etykiety zachować jako aliasy.
2. Przełączyć katalog books.json, katalog rozdziałów i identyfikatory Atlasu jedną spójną migracją. Nie rejestrować tych samych dziewięciu ścieżek w dwóch książkach: audit_chapter_dependencies odrzuca wielokrotną własność.
3. Zaktualizować parser module_id, preambuły generatora, odsyłacze FA-17…FA-25 i wszystkie jawne atlasref. Zachować ścieżkę zgodności starych ID.
4. Przepisać testy AF zakładające 35 jednostek i workflow z sztywną listą 1–33. Przenieść dedykowane testy 17–25 bez usuwania regresji. Zweryfikować odsyłacze AF do przeniesionych rozdziałów (w szczególności Fourier w AF 33).
5. Kompilacja AF i nowego skryptu, testy Atlasu i audyt braku utraty etykiet. Dopiero potem usunięcie starych źródeł i końcowa renumeracja.

Etap 1 pozostaje celowo poza katalogiem aktywnych książek Atlasu. Nie jest to jeszcze fizyczne przeniesienie ani ukończony audyt matematyczny. Nie uruchomiono dodatkowych automatyzacji. Kompilacja roboczego mastera wymaga wcześniejszej kompilacji AF z tego samego stanu repozytorium.

## Etap 2 — uzupełnienia Fouriera
- Rozdział 28: szeregi Fouriera na okręgu, Bessel, Fejér, Parseval, gęstość wielomianów trygonometrycznych i różniczkowanie szeregów; przejęto ogólną część RRC-06, bez zagadnień Sturma–Liouville'a.
- Rozdział 29: skala Bessela H^s, izometria J^s, równoważność H^m i W^{m,2}, gęstość przestrzeni Schwartza, kryterium delta w H^s. Normalizacja unitarna, odsyłacze do AF 17–22.
- Rozdział 30: nierówność Heisenberga, przypadki równości, przesunięcie środka i wariancje. Uwzględniono współczynniki transformaty unitarnej.
- Numeracja 17–30 pozostaje tymczasowa. Rozdziały RRC nadal niezmienione; stare etykiety zachowane. Przed przełączeniem katalogu trzeba dopiąć kontrolę kompilacji, deduplikację oraz migrację pozostałych tematów.

## Etap 3 — całki osobliwe i interpolacja
- Rozdział 31: rozwiązanie fundamentalne laplasjanu, jądra Hessianu, główna wartość, człon delta i oszacowanie L2.
- Rozdział 32: gęstość testów, aproksymacja jedności, rozkład dyadyczny, ogólne twierdzenie o słabym typie (1,1), szczególny przypadek interpolacji Marcinkiewicza i ograniczoność w Lp dla 1<p<∞ (z dowodem przez sprzężenie), Hessian oraz kontrprzykłady końcowe. Nie udowodniono jeszcze zbieżności głównych wartości p.w. dla ogólnych danych Lp.
- RRC i AF pozostają nietknięte. Kompilacja i przełączenie katalogu nadal do wykonania.

## Etap 4 — teoria miary i dystrybucje
- Rozdział 33: splot na grupach lokalnie zwartych z GRTOP-07, algebra L1, modularność, nierówność Younga L1 × Lp i dowód przedłużenia bez założenia sigma-skończoności. Konstrukcja miary Haara i jej własności pozostają w ME.
- Rozdział 34: wzór skoku przez hiperpowierzchnię, skok strumienia, przeszkoda Schwartza i rozbieżność kwadratów aproksymacji delty z RRC-07. Nie przenoszono zastosowań do praw zachowania. Zachowano wszystkie etykiety źródłowe w ME/RRC; nowe mają prefiks dt.
- Do dalszej kontroli: lokalna aproksymacja w Lp, słabe pochodne, lemat Weyla jako zastosowanie PDE, porównanie szczegółów Fourier i zależności katalogowe. Kompilacja wciąż do potwierdzenia.

## Etap 5 — układ zależności i pierwsza deduplikacja
- Ustalono kolejność 18 jednostek w czterech częściach: przestrzenie testowe i rachunek dystrybucji; struktura topologiczna i jądra; analiza Fouriera i splot na grupach; operatory maksymalne i całki osobliwe. Graf jawnych odsyłaczy: zero zależności do późniejszej jednostki w nowym układzie, 263 unikatowe etykiety, cztery odsyłacze zwykłe do AF.
- Master ma przejściową numerację 1–18 przez pominięcie pierwszego ustawienia licznika w każdej jednostce. Źródła AF niezmienione; adapter usunąć po fizycznej migracji.
- Usunięto powtórzenie dowodu ograniczoności operatorów Hessianu w Lp: szczególny przypadek wynika z ogólnego twierdzenia CZ, bez utraty etykiet.
- AF-25 nie można usunąć bez analizy każdego wyniku: zawiera m.in. nieprzedłużalność dystrybucji, kryterium temperowania dla dystrybucji na D, porównanie topologii i odrębne kontrprzykłady. Zostaje do redystrybucji. Podobnie AF-23/24 wymagają rozdzielenia sekcji nuklearności, Hermite'a i jąder bez odwracania zależności dowodowych.
- Nie jest to jeszcze migracja katalogowa; kompilacja nowego mastera nie została przeprowadzona.

## Etap 6 — rozdzielenie AF 23–24
- Roboczy master TD korzysta teraz z czterech jednostek: Montel i nuklearność (w tym funkcje Hermite'a), ogólne topologiczne iloczyny tensorowe, twierdzenie o jądrze Schwartza, induktywne iloczyny tensorowe funkcji testowych. Zachowano wszystkie historyczne etykiety AF 23–24, dodano dwie etykiety sekcji.
- Kolejność wymuszona przez dowód: twierdzenie o jądrze jest wykorzystywane w dowodzie identyfikacji ukończonego iloczynu induktywnego. Zweryfikowano odsyłacze między czterema nowymi jednostkami, brak odsyłaczy do późniejszych jednostek.
- Ze względu na aktywne CI AF oraz testy czytające konkretne pliki, nowe jednostki są tymczasowymi kopiami roboczymi poza aktywnym katalogiem Atlasu. Nie są równocześnie wczytywane ze starymi AF 23–24 w masterze TD. Po przełączeniu katalogu trzeba usunąć stare kopie i zachować aliasy dawnych identyfikatorów. AF 25 nadal do redystrybucji. Kompilacja niepotwierdzona.

## Etap 7 — redystrybucja AF 25
- Rozdział syntetyczny wyłączono z mastera TD i rozprowadzono jego materiał w sześciu fragmentach: porównanie przestrzeni testowych, ograniczenie/przedłużenie dystrybucji, zwarty nośnik, kryterium temperowania i operacje, topologie przestrzeni sprzężonych, identyfikacje tensorowe. Zachowano wszystkie historyczne etykiety, w tym sec:synteza25 przy porównaniu topologii. Skrócono powtórzenia definicji, dowodu równoważności zbieżności ciągów na przestrzeniach Montela i dowodu ciągłości operacji, wskazując wcześniejsze wyniki.
- Pozostawiono pełne dowody nieprzedłużalności, kryterium temperowania, kontrprzykłady topologiczne i identyfikacje. Usunięto nieaktualną zapowiedź dalszej teorii AF i zbędny import etykiety rozdziału 15.
- Fragmenty w masterze nie mają własnych liczników sekcji. Przy fizycznej migracji należy włączyć je do odpowiednich plików kanonicznych i zaktualizować aliasy FA-25. AF pozostaje bez zmian; kompilacja niepotwierdzona.

## Etap 8 — infrastruktura odsyłaczy
- Rezerwacja prefiksu DT w parserze ścieżek i obsługa preambuły DT w generatorze.
- Nowa jawna lista qualified_label_aliases w konfiguracji aliasów, o polach old_document, old_label, target_document, target_label. Resolver najpierw sprawdza istniejącego właściciela, a dopiero przy jego braku stosuje zadeklarowaną migrację. Brak automatycznego wyboru przy kolizjach; nie ma łańcuchów aliasów. Dodano regresje bezpośrednie i z indeksem SQLite.
- Nie wprowadzono jeszcze konkretnych aliasów FA→DT ani rejestracji rozdziałów DT. Testy AF (35 jednostek), dedykowane workflow, rejestracja i źródła wymagają spójnego przełączenia po kontroli kompilacji. Nie wywołano dodatkowych workflow.

## Etap 9 — kandydaci kanonicznych rozdziałów i mapa migracji
- Scalone 19 plików kandydackich w shared/pl/distribution_theory/candidate, z numeracją 01–19 i fragmentami AF-25 włączonymi do treści. Master TD korzysta wyłącznie z tych plików; usunięto adapter liczników.
- catalog/distribution_theory_migration.json zawiera 211 jednoznacznych mapowań historycznych etykiet FA 17–25 do docelowych identyfikatorów DT oraz wykaz 265 etykiet w całym skrypcie. Kontrola statyczna: zero duplikatów, zero odsyłaczy do późniejszych rozdziałów, trzy zewnętrzne odsyłacze do AF.
- Kandydaci nie są indeksowani przez Atlas; nie zmieniono books.json ani aktywnej konfiguracji aliasów, nie usunięto źródeł AF. Poprzedni przebieg CI aplikacji anulowano. Przed przełączeniem konieczna kompilacja, migracja regresji i kontrola wszystkich jawnych odsyłaczy.
