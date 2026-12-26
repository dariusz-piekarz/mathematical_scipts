# RTPC-28 — druga stabilizacja sekcji 5, partia 2 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section5-part1.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: cor:sobolev-curve-estimate15b i thm:bochner-sobolev-banach-traces15b; dwie jednostki i dwa dowody.

- Oszacowania przyrostu — PASS: addytywność całki Bochnera na przedziałach, oszacowanie normy całki przez całkę normy, skalarna nierówność Höldera z funkcją charakterystyczną przedziału, poprawny wykładnik 1-1/p. Przypadek p=∞ daje lipschitzowskość, a dla wszystkich p, także p=1, bezwzględna ciągłość całki normy daje bezwzględną ciągłość krzywej. Sumowanie po przedziałach o rozłącznych wnętrzach nie liczy wielokrotnie zbiorów dodatniej miary. Rozróżnienie między samą bezwzględną ciągłością a reprezentacją Sobolewa bez RNP poprawne; przy RNP reprezentacja Bochnera i ciągłość na zwartym przedziale dają przynależność do W^{1,1}.
- Norma i zupełność — PASS: liniowość pochodnej dystrybucyjnej z tożsamości testowej i jednoznaczności klasy, aksjomaty normy sumowej, oba ciągi składowe są Cauchy'ego w L^p. Zupełność L^p daje granice f,g. Oszacowanie przejścia L^p→L^1 obejmuje p=1 i p=∞; przejście do granicy w całkach z ograniczonymi testami identyfikuje g jako pochodną f. Zbieżność w normie Sobolewa wynika ze zbieżności obu składników.
- Reprezentant i ślady — PASS: oszacowanie przyrostu dla uporządkowanych końców daje dla dowolnych t,s nierówność normy reprezentanta przez normę w s i całkę normy pochodnej. Uśrednienie po s i oszacowanie L^1 dają dokładnie L^{-1/p}||f||_p+L^{1-1/p}||f'||_p, również dla p=1 i p=∞. Liniowość T z jednoznaczności ciągłego reprezentanta. Ograniczone ewaluacje na C([a,b];X) złożone z T dają oba ograniczone liniowe ślady.

Potwierdzono cztery różne jawne cele odsyłaczy: lokalne thm:bochner-sobolev15b, thm:ac-curve-representation15b i cor:sobolev-curve-estimate15b oraz thm:bochner-lp-complete15b w RTPC-22 (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff; sprawdzono zakres wszystkich p i hipotezy przestrzeni z miarą). Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: druga runda 32/36 jednostek, 25/27 dowodów, 5/5 przykładów. Dotychczas bez korekt w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 5, partia 3 — zerowy ślad początkowy, izomorfizm przez pochodną i reprezentację całkową oraz warunki na oba ślady. Dwie jednostki i dwa dowody. Bez ponawiania partii 1–2.
