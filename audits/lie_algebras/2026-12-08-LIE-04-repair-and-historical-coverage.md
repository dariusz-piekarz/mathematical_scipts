# LIE-04 — przegląd materiałowy i audyt naprawczy (08.12.2026)

Źródło chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex, wejście 823f2d5bc1fc28ca747e79f3387b1bf9ff60d780, wyjście 3e2a5f60f2b4a3abffeff8e221013125df8563a9, ref dd22d6578e90794b92c6180ce84bb35b85a1108e. Odczyt sześciu raportów AA-59 I–VI. Porównanie z historycznym blobem 80070ac0fa8356846c254e0bc9e5b3478c1f5fe1: identyczna treść po pominięciu pierwszego komentarza. V–VI to dwa czyste odczyty sześciu dowodów i przykładu. Raporty II–III i V dokumentują dokładne regresje macierzowe, m.in. 12 modeli po zmianie bazy, 120 trójek sl2 oraz modele z wielokrotnymi wagami. Nie powtarzano historycznych obliczeń.

## Konieczne doprecyzowania
- Lemat o uogólnionych przestrzeniach własnych: wskazano wcześniejszą definicję derywacji; dowód dwumianowy bez zmian, wykładnik p+q-1 wystarcza.
- Rozkład Jordana: jawny odsyłacz do derywacji wewnętrznych w sensie ad, hipoteza twierdzenia o postaci Jordana, przypadek zerowy i jednolity wykładnik nilpotentności N.
- Wspólny rozkład wagowy: podzielność wielomianu minimalnego ograniczenia i odsyłacz do kryterium diagonalizowalności; przypadki t=0 i g=0, odsyłacz do niezmienniczości Killinga.
- Maksymalna toralna: jawne komutowanie s z centralizatorem i niezmienniczość centralizatora dla ad_n, niezbędne przy zastosowaniu Engela. Pozostałe kroki bez zmian; Lie dotyczy reprezentacji c na g.
- Definicja korzenia: wskazano oba wyniki składające się na rozkład.
- Parowanie korzeni przeciwległych i trójka sl2: dowody bez zmian; historyczne pokrycie V–VI obejmuje anihilator, oba jądra, argument śladu komutatora, normalizację i niezależność liniową. Sprawdzenie aktualności zależności historycznych i zakresu sceptycznego pozostaje otwarte.
- Przykład sl3: jawny test śladowy dla wpisów pozadiagonalnych, wybór H i niezerowość funkcjonałów. Wzory, rysunek A2 i normalizacja bez zmian. Nie dodano nowych przykładów.

Zmienione bloki proof: 2, 3, 4 z 6; pozostałe trzy identyczne. Zachowano wszystkie 10 etykiet, 1 przykład, 6 dowodów. Kontrola statyczna: 18 jednoznacznych celów LaTeX, 2 cele kwalifikowane w źródłach, środowiska zrównoważone. Zależności aktualne:
- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex b7c0d58b4fd43c8f4153a76b6f66a038e907389a
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex fcf00aa41c4eb011088e651b45d6ccfa54215125
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e
- chapters/pl/linear_algebra/19-podprzestrzenie-niezmiennicze-i-wielomian-minimalny.tex f69eea630279c7d78d4b85dea9e5fe9293f66d22
- chapters/pl/linear_algebra/20-postac-jordana.tex 5c175e72b264b00124b370fb703c6626f6e80abf

Stabilizacja zmienionej teorii 0/2+1, przykładu 0/1+1. Manifest wymaga przeliczenia przed odbiorem technicznym. Nie zlecano dodatkowego CI. Formalne E3/DG-01 otwarte. Następnie pierwszy czysty odczyt zmienionych jednostek oraz uzupełnienie brakującej rewalidacji historycznej.
