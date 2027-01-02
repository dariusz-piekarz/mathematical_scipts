# RTPC-28 — pierwsza stabilizacja sekcji 5, partia 1 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section4-part4.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: def:bochner-sobolev15b i thm:bochner-sobolev15b, dwie jednostki i jeden dowód.

- Definicja — PASS: klasy Bochnera na zupełnym przedziale Lebesgue'a, wszystkie 1≤p≤∞, inkluzja Lp w L1, całkowalność iloczynów z funkcjami testowymi, niezależność od reprezentantów. Rzeczywiste testy wystarczają także nad C przez liniowość. Wyraźne rozróżnienie pochodnej dystrybucyjnej i punktowej pochodnej słabej.
- Implikacja od reprezentacji — PASS: przedłużenie g zerem na końcach, różniczkowanie całki Bochnera bez RNP, skalarne całkowanie przez części bez wyrazów brzegowych, całkowalność wektorowych iloczynów, rozdzielanie punktów przez funkcjonały, zerowanie całki stałego wektora razy pochodna testu.
- Implikacja odwrotna — PASS: w=f-G jest Bochnerowsko całkowalna, jej pochodna dystrybucyjna jest zerowa. Wybór testu o całce 1, definicja c, konstrukcja zwartej funkcji pierwotnej testu o całce zero i wniosek o zerowaniu całek w-c. Argument skalarny z jądrem wygładzającym ma poprawny zakres promienia, normalizację i oszacowanie w punktach Lebesgue'a. Istotna ośrodkowo-wartościowość w-c i przeliczalna rodzina normująca dają jeden zbiór wyjątkowy; nie wymaga się ośrodkowości X. Przypadek Z={0} jest uwzględniony.
- Jednoznaczność — PASS: dwa ciągłe reprezentanty klasy f są identyczne na całym [a,b], także na końcach; normowa pochodna reprezentanta identyfikuje obie ewentualne klasy g poza sumą zbiorów wyjątkowych. Brak użycia RNP jest uzasadniony, ponieważ g od początku należy do przestrzeni Bochnera.

Trzy różne jawne cele odsyłaczy potwierdzono: def:bochner-lp15b i thm:pettis-meas15b w RTPC-22 (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff; sprawdzono w szczególności konstrukcję funkcjonałów normy dokładnie 1 na niezerowej ośrodkowej podprzestrzeni), lokalne thm:bochner-lebesgue-differentiation15b odebrane w sekcji 2. Bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 30/36 jednostek, 23/27 dowodów, 5/5 przykładów. Sekcje 1–4 odebrane. Partia 1 sekcji 5 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 5, partia 2 — oszacowania przyrostu reprezentanta Sobolewa, zupełność przestrzeni Sobolewa i operatory śladu. Dwie jednostki i dwa dowody. Bez ponawiania partii 1.
