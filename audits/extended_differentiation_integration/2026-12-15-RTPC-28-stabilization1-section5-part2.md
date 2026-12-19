# RTPC-28 — pierwsza stabilizacja sekcji 5, partia 2 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section5-part1.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: cor:sobolev-curve-estimate15b i thm:bochner-sobolev-banach-traces15b, dwie jednostki i dwa dowody.

- Oszacowania przyrostu — PASS: reprezentacja ciągła, addytywność całki Bochnera, poprawny wykładnik 1-1/p w nierówności Höldera z funkcją charakterystyczną, przypadek p=∞ i stała Lipschitza, przypadek p=1 bez dodatkowego założenia. Bezwzględna ciągłość dla wszystkich p wynika z całkowalności normy g i sumowania po przedziałach o rozłącznych wnętrzach. Rozróżnienie między samą bezwzględną ciągłością a reprezentacją Sobolewa poprawne; przy RNP reprezentacja całkowa i całkowalność samej krzywej zapewniają odwrotną implikację dla W^{1,1}.
- Zupełność — PASS: liniowość pochodnej dystrybucyjnej wynika z tożsamości testowej i jednoznaczności, norma jest sumą norm Lp, dodatnia określoność na klasach. Dwa ciągi Cauchy'ego w Lp mają granice f,g, a ograniczenie normy L1 przez L^{1-1/p} razy normę Lp (także dla p=1,∞) umożliwia przejście do granicy w obu całkach testowych. Identyfikacja g=f' zamyka dowód zupełności.
- Reprezentant i ślady — PASS: oszacowanie przyrostu dla uporządkowanych końców, uśrednianie względem s po (a,b), poprawne czynniki L^{-1/p} i L^{1-1/p}, konwencja dla p=∞. Jednoznaczność reprezentanta zapewnia liniowość T, nierówność zapewnia jego ograniczoność. Ewaluacje końcowe są ograniczonymi operatorami liniowymi, ich złożenia z T dają oba ślady.

Cztery różne jawne cele odsyłaczy potwierdzono: lokalne thm:bochner-sobolev15b, thm:ac-curve-representation15b i cor:sobolev-curve-estimate15b oraz thm:bochner-lp-complete15b w RTPC-22 (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff). Hipotezy zupełnej skończonej miary i przestrzeni Banacha są spełnione dla wszystkich p. Brak zmian, bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 32/36 jednostek, 25/27 dowodów, 5/5 przykładów. Sekcje 1–4 odebrane. Partia 2 sekcji 5 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 5, partia 3 — zerowy ślad początkowy, izomorfizmy śladu i pochodnej oraz ograniczenie do zerowych śladów na obu końcach. Dwie jednostki i dwa dowody. Bez ponawiania partii 1–2.
