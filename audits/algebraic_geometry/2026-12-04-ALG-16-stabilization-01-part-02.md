# ALG-16 — pierwszy odczyt stabilizacyjny, część 2 (sekcje 5–8)

Data: 2026-12-04. Szkic: drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex.

## Zakres
14 dowodów, 5 przykładów, definicje i argumenty poza blokami proof, od sekcji o funkcji Hilberta do końca przekrojów hiperpłaszczyznami.

- Wymierność szeregu: poprawne przesunięcie K(-1), addytywność wymiarów i indukcja po liczbie zmiennych; odczyt współczynników i jednoznaczność wielomianu. Rachunki hiperpowierzchni i podwójnego punktu sprawdzone.
- Przedstawienie snopa koherentnego przez moduł stopniowany, jądro A_+-torsyjne, surjektywność sekcji dla dużych stopni; filtracja pierwsza i indukcja po stopniu wielomianu. Równość z charakterystyką Eulera we wszystkich całkowitych skręceniach, także ujemnych. Przykład stożkowej i krzywej sześciennej: wartości chi 1 i 0, bez założenia gładkości.
- Jednorodna normalizacja Noether przez liniową zmianę zmiennych nad nieskończonym ciałem; oszacowania funkcji Hilberta, skończoność lokalnych rozszerzeń całkowitych także dla pierścieni z nilpotentami; przejście do domknięcia algebraicznego. Stopień jako dodatnia całkowita różnica skończona i przykład Veronese'a.
- Przekroje: uniknięcie podprzestrzeni związanych z filtracją pierwszą, zanikanie jądra po przejściu do snopów, zachowanie stopnia. Długość schematu zerowymiarowego z uwzględnieniem stopni ciał reszt; dwa przekroje stożkowej.

## Poprawki
Commit 4267da3c26fa7d3097a72d74138b1e336fc6cff6, blob a9a6937452ddd225c94cb67760b3cbf5ee619164 (wcześniej 535b8fe16fe64e68400565883951f2e9b29b2e14).
14 lokalnych zmian: przypadek modułu zerowego, jawny porządek indukcji po stopniu, definicja chi dla zamkniętego podschematu, uzasadnienie kontrakcji w dowodzie zachowania wymiaru przez rozszerzenia całkowite, wskazanie zanurzenia dla schematu zerowymiarowego, kwalifikacja odsyłaczy i korekty redakcyjne.
Zweryfikowane etykiety źródłowe:
- ALG-14 (ab1ff035211aaa78c3aa1112b163e39969a8ebaa): ga:thm:serre-generation, ga:thm:serre-projective, ga:thm:projective-twist-cohomology, ga:cor:serre-projective-scheme, ga:thm:affine-cohomology-vanishing.
- ALG-04 (be582b8847f23a6e6437fe4a190ad61b133ddf24): wn:dim-integral.
- ALG-01 (686bffdb8beaa1ced08cef374189c581b526ac1c): tw:zariski-lemma.

## Wniosek
Nie wykryto błędnych wyników przykładów ani twierdzeń. Odczyt nie jest czysty ze względu na poprawki. Pokrycie pierwszego odczytu: 8/14 sekcji, 23/34 dowodów, 9/14 przykładów. Stabilizacja całego rozdziału 0/2. Bez nowych przykładów, kompilacji, integracji i formalnego nadania E3/DG-01. Następny zakres: sekcje 9–12.
