# GMK-22 — odbiór lokalny
Baza: f0cc3a262cf9e130f78a4984ab665fa1bff45950, draft/geometrie-modelowe.
Zakres: nowy rozdział 22, master 01–22, aktualizacja planu. Źródła 01–21 bez zmian.
SHA256 GMK-22: 61b924c281ab766d427cb1892a1d0deaa4ccfbef0ad59db66f83cb7d6652d30c.

## Odczyty naprawczy, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyka oraz semantyka i hipotezy) potwierdziły wszystkie główne twierdzenia. Dopisano jednoznaczność parametryzacji do przesunięcia i zwrotu, jawną prędkość minimalnej drogi, uzasadnienia funkcjonału liniowego w modelu Kleina i bijekcji dróg przez F, rozróżnienie domknięcia euklidesowego od metryki hiperbolicznej, jednostajną dodatnią odległość cięciwy od mało obróconej prostej, jednoznaczność odbicia z odległości do wszystkich punktów osi, znaki iloczynów, zamianę końców idealnych przez inwersję, dokładny rachunek minimum. E3: 12000 prób (po 4000 dla liniowości w modelu Kleina i izometrii inwersji, rzutów i kąta równoległości, wspólnych prostopadłych i minimum). Rachunki liczbowe P=3+4i, Q=5i, d=ln2 zgodne.

- Prosta, odcinek, półprosta: R3 PASS (istnienie i jedyność, bez gładkości w definicji, degeneracja A=B, izometria parametru); S3 PASS (metryka na R, typ odwzorowania, kierunki, domknięcie odcinka).
- Opis prostych w modelu Poincarégo/Kleina: R3 PASS (równoważności algebraiczne, niezerowy funkcjonał, odwracalność, ortogonalność i odwrotność); S3 PASS (współrzędne, równania cięciw, nieskończone proste).
- Półpłaszczyzna: R3 PASS (F, odwrotność, długość/odległość, każdy przypadek pary punktów); S3 PASS (dziedzina, pion, promień i środek).
- Wzajemne położenia: R3 PASS (przeplatanie końców, rozłączność, dokładnie dwie graniczne, nieskończenie wiele obu innych rodzajów); S3 PASS (euklidesowe domknięcie, rodzaje równoległości i punkty idealne).
- Odbicia: R3 PASS (obie inwersje, normy różniczek, iloraz elementów długości, inwolucja i dokładny zbiór punktów stałych; dowód jedyności); S3 PASS (dziedziny modeli, parametry, orientacja, sprzężenie).
- Prostopadłość i rzut: R3 PASS (izometryczna normalizacja, jedyność, oba przypadki położenia P, rachunek minimum), S3 PASS (metryka i infimum, oznaczenie d), E3 jawny przykład.
- Wspólna prostopadła: R3 PASS (ultrarównoległe: oba końce po tej samej stronie, istnienie i jedyność łuku, minimum; graniczne: brak prostopadłej i nieosiągnięty zerowy infimum), S3 PASS (normalizacja do osi, c,r,s oraz typy punktów).
- Kąt równoległości: R3 PASS (dwa kąty równe przez inwersję, sinus/cosinus i tożsamość połowy, granice i monotoniczność); S3 PASS (d>0, kierunek do końca idealnego, miara nieskierowana).
- Tekst ciągły i dziewięć diagramów: geometryczne łuki, pęk prostych w Kleinie, rzut, inwersja, wspólne prostopadłe i kąt równoległości. Rysunki nie zastępują dowodów.

## Odbiór techniczny
Reader: 22 dokumenty, 1072 jednostki, 349 etykiet, 299/299 odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i braków. PDF: 213 stron, GMK-22 od s. 204; 444 poprawne linki wewnętrzne, zero widocznych komend LaTeX, brak ostrzeżeń odsyłaczy i Overfull, jeden historyczny Underfull w GMK-07. Ogląd wszystkich stron nowego rozdziału i ostatniej tabeli. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-23 — okręgi, horocykle i hipercykle.
