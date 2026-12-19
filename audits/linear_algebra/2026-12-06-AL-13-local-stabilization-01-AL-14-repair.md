# AL-13–14 — stabilizacja lokalna i audyt naprawczy, 06.12.2026

Stan odczytu 9fc0289eda2bcb3583002ee355f16b8ff6522903. Przydział AL-13–16, aktualne standardy i rejestry sprawdzone.

## AL-13 — pierwsza czysta stabilizacja lokalna

Blob 48253fcdc3dfc896d2279d3746019ad9760b7327 bez zmian. Sprawdzono kompletne jednostki z piętnastoma naprawami z raportu 2026-12-06-AL-13-repair-AL-14-16-reconciliation.md.
- Sprzężona transpozycja: (M*)_ji=conj(m_ij), poprawna także dla prostokątnych macierzy; nad R transpozycja. Addytywność w pierwszym argumencie i wymiar sumy prostej poprawne.
- Rzut na prostą: a*a dodatnie, e jednostkowy, mianownik rzeczywisty, konwencja liniowości drugiego argumentu, H=U^perp i rozkład ortogonalny. Obie wizualizacje: norma 1, azymut i wzniesienie, pierwszy suwak beta przy alpha=35°, w drugim u2=v2-h(v1,v2)v1, ortogonalność, normalizacja i tolerancja. Kod niezmieniony; wykonanie/oględziny interaktywne nie były częścią tego odczytu.
- Rzut nieortogonalny: P²=P, transpozycja różna, iloczyn skalarny -1; zespolony rzut B*B=2, h reszt =0; równania normalne: także odwrotność przez jednoznaczność rozkładu; regresja: A^TA, A^Ty, wyznacznik 6, rozwiązanie (7/6,1/2), reszta i norma²=1/6; niepełny rząd: warunek sumy i prostopadłość do jądra.
- AL-09 i AL-12 zgodne z odbiorem, cele lokalne istnieją. FA-13 odsyłacz tematyczny, nie przesłanka dowodu. Nie wykryto nowej usterki w zmienionym zakresie. 1/2, bez ponawiania historycznych odczytów niezmienionych jednostek.

## AL-14 — pierwszy odczyt naprawczy

55315dd98593584d2a002ac253c0caf29512d136 → bee81195df7b4f31eac0b4a1c75628bf0e68d3d7. Historyczny blob 8216c60505324854e2339928bb9be562724e1db2 i 2/2 (re_audit_from_ch12/14_iteration_01_2026-11-22.md oraz 02) pozostają dowodami dla niezmienionego zakresu. Odczytano bieżące źródło, 17 dowodów, 10 bloków przykładów, uwagi i wizualizację.
- Wielomian charakterystyczny: niezależność bazy, stopień, znak, kryterium, krotności i blok trójkątny; Jordan 2×2 ma g=1 i D=I g=2. Suma bezpośrednia przez iloczyny wielomianowe, kryterium diagonalizacji i przypadek n=0.
- Schur: niezmiennicza prosta, kompresja (bez założenia niezmienniczości dopełnienia), indukcja i diagonalne krotności; normalność T-lambda I, równość norm, wektor własny sprzężenia, niezmienniczość ortogonalnego dopełnienia dla T i T*, ograniczenie normalne. Samosprzężenie i unitarność; rzeczywiste twierdzenie przez zespolenie, części rzeczywistą/urojoną i indukcję. Przykłady H, diagonalny (1,i), rzeczywista (2,1;1,2), obrót o pi/2.
- Rzuty spektralne: ortogonalność, sumowanie, wielomiany Lagrange'a, ślad, wyznacznik i odwrotność; Rayleigh — oba warunki równości, dodatnia określoność, supremum normy. Przykłady P3/P1 i H.
- Przemienne operatory: niezmienniczość przestrzeni własnych, ograniczenia samosprzężone, wielomiany projektorów dla diagonalizowalnych nad dowolnym K; triangularizacja przez wspólną prostą, iloraz i flagę, ortonormalizacja dostosowana do flagi. Przykłady diagonalny z wielokrotną wartością 2, T=2S+I oraz N²=0.
- Korekty (17): def:lin14-charpoly — krotność; prop:lin14-charpoly — znak wyznacznika; thm:lin14-eigen-independence; prz:lin14-diagonalization2; thm:lin14-schur — notacja; thm:lin14-schur — dziedzina i przeciwdziedzina; prz:lin14-hermitian2 — obliczenia; prz:lin14-hermitian2 — rzeczywista zmiana bazy; thm:lin14-real-spectral — początek indukcji; thm:lin14-real-spectral — krok indukcyjny; wizualizacja AL-14; cor:lin14-functional-polynomial — P_lambda; thm:lin14-rayleigh — maksimum; prop:lin14-normal-operator-norm — język; thm:lin14-simultaneous-schur — definicja flagi; thm:lin14-simultaneous-schur — izomorfizm; thm:lin14-simultaneous-schur — wymiar dopełnienia.
- 43 etykiety, listing niezmieniony, zagnieżdżenie środowisk sprawdzone. 19 różnych poprzednich celów ref istnieje (AL-12 171edf2ced4448e5c4c00f9c111edaaa930e51bc, AL-13 48253fcdc3dfc896d2279d3746019ad9760b7327 i lokalne); nowe odsyłacze wskazują lokalne twierdzenia lub istniejący wynik AL-13. OP-14 thm:op14-spectral-normal sprawdzony na 74d3701503c238394121572c240ce714b62f8dad: niezerowa zespolona przestrzeń Hilberta, ograniczony normalny operator; odsyłacz tematyczny. Wizualizacja: wartości własne A_t z wielomianu, różne dla każdego t; warunek wyznacznika także gdy Av=0. Kod t=1, suwak kąta; nie uruchamiano.
- Nie dodano przykładów ani nowych twierdzeń. Zmieniony zakres 0/2. Nie nadano formalnego E3/DG-01.

## Dalej

AL-13 druga lokalna stabilizacja, AL-14 pierwsza, AL-15 odczyt naprawczy. Manifest odroczony do zakończenia zmian; testy/CI/PDF dla zmienionych źródeł nieodebrane. AL-15/16 bez zmian. E3/DG-01 12/25.
