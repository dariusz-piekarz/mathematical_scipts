# AGRF-10 — odbiór kandydata: algorytmy skojarzeń

Kandydat nieaktywny, źródło `98ef40c68190178afa43f072938d6ae514767bd5`.
Fragment GW-46 `a7bed5dfd711c00de0762050b8f321201c45d1a2`;
historyczne GW-48 `ee32c2bae890cb6ab75f3c4369bb3812dee8ad4d`.
Część GW-48 o przepływach i redukcji ważonych skojarzeń
pozostaje w `GW-48-AGRF-12-przeplywy-minimalnego-kosztu.tex`
(blob `c97902600499f6ed38557ce2d65d101553fbbccc`), gdyż
dowody korzystają z wcześniejszej teorii przepływu.
Niezależna od przepływów część o macierzy przydziału
została dołączona tutaj (algorytm węgierski).
Razem 16 dowodów, 5 przykładów, 3 TikZ, 33 etykiety.
Wszystkie dowody, przykłady, obrazy obu migrowanych
fragmentów zachowane dosłownie po normalizacji
kwalifikowanego odsyłacza do twierdzenia Berge'a.
13 różnych celów lokalnych oraz kwalifikowane odsyłacze
do GW-05 i GW-46 sprawdzone.

Podstawa historyczna: `2026-12-24-GW-46-rozbudowa-i-audyty.md`
i `2026-12-24-GW-48-rozbudowa-i-audyty.md`, pełne audyty
M/DG-01/E3/R3/S3 na historycznych blokach.
M1 delty: warstwowe augmentacje Hopcrofta–Karpa,
kontrakcja i rozwijanie kwiatu, identyfikatory
równoległych krawędzi i dowód Edmondsa niezmienione.
Zadanie pełnej macierzy i certyfikat przydziału
nie korzystają z żadnego twierdzenia przypisanego
do AGRF-11/12.
M2: sprawdzono zależności po podziale: Berge i
teoria ogólna skojarzeń są w pierwszym tomie,
a metody przepływowe w następnych rozdziałach.
Dopuszczalne etykiety u_i+v_j<=c_ij certyfikują
optymalność bez ogólnej dualności LP. Pełny
graf dwudzielny jest potrzebny dla podanego
wariantu węgierskiego. Rozróżnienie danych
wielowartościowych po kontrakcji, zachowanie
identyfikatorów. Nie powtarzamy teorii z PRMO-40;
jego istniejący odsyłacz do algorytmu węgierskiego
będzie przekierowany w migrowanym rejestrze.

DG-01 dwa przejścia: dziedziny grafów prostych i
multigrafów, typy krawędzi i certyfikatów przydziału,
zakres odsyłaczy, kolejność zależności. E3/R3/S3:
przejrzano historyczne przykłady, ilustracje, język,
pełne nazwy, zastąpiono „tożsamość kolejnych krawędzi”
przez precyzyjne identyfikatory, zachowano literaturę
i przesunięto ją na koniec. Rozdział bez całek.

Testy ponowione: 1600 grafów ogólnych, 1400 przypadków
Tutte–Berge, 329 początkowych skojarzeń, 1293 kontrakcje
(438 zagnieżdżonych), 292 rozwinięcia, 4982 grafy
dwudzielne/5799 faz — PASS. Algorytm węgierski: 921
macierzy, 1393 aktualizacje etykiet — PASS (modele
przepływowe GW48 również PASS; należą do AGRF12).
Rzeczywisty silnik ilustracji gw_46_blossom_contraction.html
(blob `eed47bddd97f1546f784bcfd5211a861fcceb07c`): pięć
etapów, rozłączność końców, naprzemienność, kontrakcja
i rozwinięcie oraz końcowe skojarzenie doskonałe PASS.
Kotwica sec:gw-blossom-contraction zachowana.

Podgląd 96 stron; SHA256
`18e3b102e1b098b3459f55b78338aa4cba7bdcfd740cfd2427d75e3a91560bd5`.
Nowe strony i diagramy sprawdzone wizualnie, bez
niezdefiniowanych odsyłaczy i przepełnień;
siedem łagodnych underfull w zachowanej treści.
Kontrolny PDF po 10 rozdziałach, aktywny routing
i produkcyjny CI po pełnej migracji.
