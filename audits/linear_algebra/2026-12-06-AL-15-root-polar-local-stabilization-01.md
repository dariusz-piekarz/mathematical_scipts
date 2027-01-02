# AL-15 — pierwsza czysta stabilizacja lokalna dodatniego pierwiastka i rozkładu biegunowego

Odczyt b56009050435d951de715beef978a239943f4a41, zgodność źródeł i zależności potwierdzona przed zapisem na b56009050435d951de715beef978a239943f4a41. AL-15: 55a2b5051fed1a4153523e5d5654a546fde466e1. Poprzedni raport: 2026-12-06-AL-13-16-local-skeptical-AL-15-root-uniqueness-repair.md.

## Zakres odczytu
- def:lin15-positive-square-root: rzeczywisty lub zespolony rozkład spektralny macierzy hermitowskiej dodatnio półokreślonej; V*V=I; sprzężenie iloczynu VDV* i nieujemność sumy sqrt(lambda_i)|y_i|². Kwadrat daje H bez dzielenia przez wartości własne, także przy lambda_i=0. Istnienie dla ustalonego rozkładu nie wymaga jeszcze jego niezależności.
- prop:lin15-positive-root: SH=HS z S²=H; hipotezy thm:lin14-simultaneous spełnione dla obu ciał. Wspólna baza własna daje na E_lambda(H) mnożenie przez sqrt(lambda), również dla wielokrotnej i zerowej wartości własnej. Każdy wektor E_lambda ma współrzędne zerowe przy innych wartościach własnych. Ograniczenia na wszystkich składnikach sumy prostej wyznaczają dowolnego kandydata S bez używania niezależności definicji od bazy; stąd niezależność konstrukcji. Dla n=0 jedyny kandydat pusty.
- thm:lin15-polar: A*A=V(Sigma*Sigma)V*, dodatniość z normy Ax. E jest m×n i E diag(sigma_1,...,sigma_r,0,...,0)=Sigma. W=UEV* ma właściwe jądro; E*E i EE* są macierzami diagonalnymi z r jedynkami. Odpowiednie rzuty mają wymiary n×n i m×m. Jednoznaczność z A=X|A| na im|A|=(ker A)^perp i zerowania ker A. Dla A=0 mamy W=0, również przy m=0 lub n=0; dla kwadratowej odwracalnej A oba rzuty są identycznościami.
- rem:lin15-polar-unitary: przy odwracalności |A| odwrotna istnieje; przy osobliwości i m=n oba dopełnienia mają wymiar n-r, a W przenosi ortonormalną bazę początkowej przestrzeni na bazę obrazu A. Izometria między dopełnieniami daje ortogonalne/unitarne rozszerzenie i nie zmienia Q|A|. Niezależność od SVD wynika z jedyności W i pierwiastka.

## Zależności i regresja
AL-13: 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2; AL-14: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7; AL-12: 171edf2ced4448e5c4c00f9c111edaaa930e51bc; OP-03: 1cef580f04a5ffa42a3daa4572d585e996e306f3. Sprawdzono thm:lin14-simultaneous i cele odsyłaczy sekcji. Porównanie całego AL-15 z db8219542f01c590d1bd32a5a76694b5b02a8c01 po wyłączeniu jednostki prop:lin15-positive-root daje identyczny tekst; etykiety i listingi identyczne. Nie zmieniano źródeł ani przykładów w tej iteracji.

## Wynik
Lokalna stabilizacja 1/2, bez nowych usterek. Pozostały zakres 2/2 zachowany. AL-13/14/16: wcześniejszy odbiór merytoryczny 2+1 bez ponawiania. Nie uruchomiono testów, CI, generatora manifestu ani kompilacji/PDF. Formalne E3/DG-01 nadal 12/25. Dalej druga lokalna stabilizacja AL-15, następnie sceptyczny odbiór i wspólna bramka techniczna AL-13–16.
