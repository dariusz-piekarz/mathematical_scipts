# ALG-24 — pierwsza stabilizacja 03 i druga stabilizacja 01 (07.12.2026)

Odczyt §11–12, przykład rzutowy oraz drugi odczyt teorii §1–4. Źródło przed: 69cb57d6eaf556d94f47f5a086ee2cd0077718bc; po: 615c7407e5321976c1b82251fc647e16899b9c45. Zachowano wszystkie 43 etykiety, §1–11 bajtowo identyczne.

## Pierwsza stabilizacja
- §11: PASS dla teorii (wnioski o zależności od linearyzacji i różnicy między dobrym a geometrycznym ilorazem). 
- Przykład ga:ex:git-torus-linearization: czysty audyt PASS. Rachunki z repair-02 wykorzystane bez powtarzania; odczyt kompletności: wagi sekcji po skręceniu, parzystość dla c=0, orbity i skończoność stabilizatora schematowego, mapy dla c=±1, pusty przypadek |c|>1, wagi HM dla obu rodzajów punktów i punktów osiowych. Środowisko niezmienione. Czysty audyt 2/2; sceptyczny 0/2.
- §12: oba dowody poprawne: naturalność operacji na rodzinach Quot i kolejność odwrotności, identyfikacja morfizmów z trywialnej wiązki przez sekcje i g=α₂⁻¹φₘα₁. Trywialność działania skalarów także na funktorze. Zmieniony blob ALG-23 (1ea1820d0509e6698f9c6d24161eb2278bea3f9c, poprzednio bcbb12e7656ac543d3b5fd7438b95c4e4c6c7637): ponownie sprawdzono deklaracje ga:def:hilb-quot-schemes oraz ga:thm:quot-grothendieck; hipotezy bardzo obfitej wiązki, koherencji i rzutowości są zgodne. Nie ponawiano pełnego audytu ALG-23. W podsumowaniu §12 konieczne jawne odróżnienie założeń §8 od dodatkowych hipotez §9 (charakterystyka zero, reduktywność strukturalna); poprawiono też składnię zdania. Sekcję ponowić; 2 dowody jeszcze niezaliczone w liczniku sekcyjnym.

## Druga stabilizacja
- §1 PASS: kolejność odwróconych działań, kołączność dla uniwersalnych punktów, liniowa niezależność współczynników i kojednostka.
- §2 PASS: jednoznaczność rzutu na trywialne składniki, zgodność wyborów skończonych podkomodułów, naturalność, dokładność i liniowość nad A^G.
- §3 PASS: ekwiwariantne przedłużenie na Sym(V), dokładność na ilorazie, jednorodny ideał i ścisły spadek stopnia w indukcji; przypadek braku dodatnich niezmienników.
- §4 PASS: uniwersalność dla afinicznego celu; rzut po lokalizacji zapewnia właściwość rozszerzonego ideału pierwszego; obrazy rozłącznych podschematów rozdzielone niezmiennikami o sumie 1. Przykładu afinicznego nie przeliczano i nie nadano sceptycznego odbioru.

Łącznie: pierwsza stabilizacja 11/12 sekcji, 15/17 dowodów; druga 4/12 sekcji, 5/17 dowodów; przykłady czysty audyt 2/2, sceptyczny 0/2. DG-01 in_progress; CI/PDF i odbiory formalne otwarte.
