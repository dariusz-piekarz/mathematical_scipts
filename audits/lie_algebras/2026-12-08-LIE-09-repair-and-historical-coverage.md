# LIE-09 — audyt naprawczy i pokrycie historyczne (08.12.2026)

Odczyt c2d90ff15da4c288e982eee9c8e2e87a463ec4fa. Wejście fe879b6eb9566dd507d7417b6c2efdc505bfc47c; wyjście 689ff3ea47b3658773453b1d1638d2d2a0877419. Raport poprzedni: 2026-12-08-LIE-09-material-review.md. Cztery raporty AA-64 i udokumentowane regresje zachowano bez ponawiania.

## Zakres zmian (20 lokalnych zamian)
- Wstęp i uwaga: usunięto trzy tekstowe odwołania do dawnych numerów AA-59/63, zastąpiono stabilnymi etykietami. Wyjaśniono, czego dotyczy odwrotna implikacja.
- Dowód 1: przypadek V=0, T^0, propagacja pierwszej równości jąder, argument wymiarowy, niezmienniczość obu składników i niezależność m. Nie wymaga postaci Jordana ani domkniętości ciała.
- Dowód 2: iterowana reguła derywacji w dowolnej charakterystyce, zakres p,q, jądro ustalonej potęgi, indukcja dla dolnego szeregu centralnego. Nie zakłada się nilpotentności ad_x na całej g.
- Dowód 3: jawne sprawdzenie reprezentacji i rozwiązalności, właściwy odsyłacz do topologii Zariskiego i niepustość zbioru, niezmienniczość U, nilpotentność przez obniżanie flagi, jawne działanie na ilorazie wektorowym U/c. Nie zakłada się, że c jest ideałem U. Engel dotyczy obrazu reprezentacji złożonego z operatorów nilpotentnych, nie tylko generatorów.
- Dowód 4: oddzielono g=0, wyjaśniono komutowanie S,N, toralność Ks, maksymalizację wymiaru i nilpotentność ograniczenia do c. Rachunek odwrotności na W_mu pozostawiono; nie zależy od twierdzenia o sprzężoności.
- Dowód 5 zachowany dosłownie; jego hipotezy (w tym przypadek zerowy) i kierunek zależności zgodne. Wymaga celowanego potwierdzenia integracji z poprawionymi wynikami, nie ponawiania historycznej regresji.
- Przykład sl2: odsyłacze do półprostoty i relacji, uzasadnienie maksymalności Kh przez centralizator. Rachunki jąder i normalizatora niezmienione. Heisenberg: doprecyzowano kwadrat ad_x, obliczono centrum z nawiasów i uzasadniono maksymalność toralnej oraz jej normalizator. Nie dodano nowych przykładów.
- Definicje, diagram i pozostałe jednostki przejrzano; diagram nadal przedstawia poprawny kierunek implikacji. Bez zmian tez, nowych jednostek ani etykiet.

## Kontrole
5 dowodów (4 zmienione, 1 identyczny), 2 zmienione przykłady, 9 zachowanych etykiet; 22/22 różnych celów ref jednoznacznych w LIE-01–09; zagnieżdżenie środowisk zrównoważone. Bloby bezpośrednich zależności:
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: fcf00aa41c4eb011088e651b45d6ccfa54215125
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 3e2a5f60f2b4a3abffeff8e221013125df8563a9
- chapters/pl/lie_algebras/08-sprzezonosc-i-klasyfikacja-algebr-liego.tex: c99722dfcdc570c0ab5cd510a81f5022ef14cf40
Formalne E3/DG-01 otwarte. Stabilizacja zmienionej teorii 0/2+1, przykłady 0/1+1. Manifest wymaga aktualizacji przed końcowym CI. Nie zlecano dodatkowej kompilacji, nie uruchamiano ponownie historycznych testów. Następnie pierwsza stabilizacja zmienionych jednostek i uzgodnienie zachowanego dowodu.

Dodatkowa korekta językowa: wyraźnie odróżniono potęgę operatora równą operatorowi zerowemu od potęgi o wykładniku zero. Blob po korekcie 689ff3ea47b3658773453b1d1638d2d2a0877419; bez zmiany argumentu, etykiet i odsyłaczy. Nie zaliczono czystej stabilizacji.
