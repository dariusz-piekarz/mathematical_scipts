# AZ1-01 — pierwszy odczyt stabilizacyjny i czysty odczyt przykładów (08.12.2026)

Wejście: 02195e4edf42a3242df34807aa314d9057c5628e, blob 5fed714b829d19fb63fe94b888b5377c53f7ff2a; zależności na ITER6 978f70dcb3a4e004b715cdbb2c610e2ae91692e1. Odczyt ręczny całej treści, nie wykonano CLI przyrostowego. Wszystkie pięć bezpośrednio wskazanych zależności zachowuje bloby z raportu naprawczego; AGENTS/DK-01 stosowane. Pełne drzewo ITER6 (7107 elementów, bez obcięcia) sprawdzone pod kątem nazw plików. Uzupełniono odczyt AT-01/04, archiwalnych DG-01/07/11 oraz archiwalnego rozdziału o funkcjach elementarnych: brak odrębnego twierdzenia o połączeniu dowolnych punktów obszaru skończoną łamaną oraz metryce cięciwowej w sprawdzonych fragmentach. Wyszukiwanie GitHub na domyślnej gałęzi dla czterech fraz nie zwróciło trafień; nie jest to dowód braku w całym archiwum. Własność łamanych pozostaje lokalna. Nie dokonano pełnego semantycznego przeszukania wszystkich źródeł.

## Odczyt teorii
| Jednostka | Wynik i uzasadnienie |
|---|---|
| Wstęp, domains | PASS: C z AM1-05, metryka d z modułu, typy parametrów i warunek skończoności r; R=∞ i r=0 mają określoną interpretację. |
| az1:def:domain | PASS: niepustość, otwartość i spójność względem d; K i U w C, zwartość K, pusty K dozwolony. |
| Droga łamana, tekst ciągły | PASS: wierzchołki i odcinki jawne, m≥1; współczynniki na każdym przedziale nieujemne i sumują się do 1; zgodność wartości na styku, droga stała dozwolona. |
| az1:lem:polygonal-domain | PASS: V zawiera a; kule wypukłe zapewniają otwartość V i dopełnienia, spójność wymusza V=U. |
| Uzwarcenie i S (tekst ciągły) | PASS: C lokalnie zwarta i niezwarta; wzór trafia na S², biegun N pomijany przez skończone z, jawna odwrotność z=(x₁+ix₂)/(1−x₃), ciągłość przy ∞ przez dopełnienia kół; zwarta dziedzina i Hausdorff przeciwdziedzina. Brak użycia holomorficzności. |
| az1:def:chordal | PASS: jawna funkcja na Ĉ×Ĉ, norma i ograniczenie [0,1], normalizacja połową cięciwy i para antypodyczna 0,∞. |
| az1:thm:chordal-formula | PASS: licznik po rozwinięciu 2|z−w|², wzór dla ∞, przeniesienie metryki przez bijekcję, identyczność topologii i zwartość/zupełność. |
| az1:cor:chordal-convergence | PASS: ogon skończony przy granicy skończonej, dodatnia dolna granica χ(zₙ,∞) ogranicza moduły; progi malejące do zera dają równoważność dla ∞ także przy wyrazach równych ∞. |
| az1:thm:inversion-isometry | PASS: podział na pary skończone niezerowe, mieszane (także przez symetrię), równe, 0/∞; I²=id. |
| az1:cor:chordal-comparison | PASS: 1≤mianownik≤1+R² dla wszystkich z,w z koła, także R=0. |
| Tekst końcowy | PASS: zapowiedź późniejszego zakresu, nie stosuje niezdefiniowanych operacji na ∞. |

## Czysty odczyt przykładów 1/1
az1:ex:infty-sequence — PASS: zachowano udokumentowany rachunek raportu naprawczego, dane n≥1 i zₙ∈C jawne; wynik zgodny z charakterystyką granicy, brak granicy skończonej z nieograniczoności.
az1:ex:chordal-nonuniform — PASS: zachowano wcześniejszy rachunek, epsilon=1/2 i dowolne delta, właściwy kierunek identyczności; drugi kierunek jest 1-lipschitzowski. Nie powtarzano rachunków od podstaw, ponieważ dane i zależności bez zmian. Sceptyczny odczyt jeszcze otwarty.

## Techniczna korekta odsyłaczy i zachowanie treści
W parserze application/backend/latex_parser.py (bfe27abc3acaa5838c376e548fe231c4cef4bab8) REPOSITORY_CATEGORIES podaje GT dla general_topology, DG dla differential_geometry_and_topology; module_id używa numeru pliku. Zastąpiono tekstowe wskazania TO-08/17 i DG-01 właściwymi atlasref, bez zmiany twierdzeń, dowodów, przykładów i celów merytorycznych. Porównanie wszystkich wyrażeń matematycznych po pominięciu komentarzy i atlasref: identyczne. Odczyt tekstu i zmienionych odsyłaczy potwierdza równoważność znaczeniową. Wskazane etykiety występują w przypiętych źródłach:
- AM1-05: 8c2905ea778667102e05d6b495d4121963db1c7a
- AM1-19: 86d78d009448c7fd734a7bd1c85c22112aa5c95a
- GT-08: 51b5cd2adf19a0345510bd14d5c0ac318cef3ae1
- GT-17: c481c6a59f9df28daf3175ede8daa3b3d2289b25
- DG-01: 8a02c2470918ae2e6b8ed3adda11e00c2428d0bf
Statyka: 13/13 etykiet, 3 lokalne ref, 8 kwalifikowanych wystąpień; brak brakujących celów, zbilansowane środowiska. Wykonawczy resolver i kompilacja pozostają otwarte. Formalne statusy DK-01, E3, DG-01 bez zmian; odczyt stabilizacyjny teorii 1/2, przykłady 1/1 na zgodnych źródłach. Następny krok: druga odrębna stabilizacja teorii i sceptyczny odbiór przykładów, następnie sceptyczny odbiór teorii; pełna kontrola właścicieli/archiwów przed integracją.
