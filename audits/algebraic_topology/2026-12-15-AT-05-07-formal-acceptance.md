# AT-05–07 — formalizacja lokalnych odbiorów (15.12.2026)

Przypięte wejście c2a2ff185cc7f8cf5b71021d0cbdc730ca3c1732. Zachowano historyczne 2+1, 23 przykłady, 21 sekcji oraz istniejące pełne lokalne odbiory DK-01. Nie powtarzano dowodów, E3/DG-01, resolvera ani kompilacji. Podstawa: audits/algebraic_topology/2026-12-15-AT-05-12-local-evidence-and-05-07-pdf.md, raport AT-02–04-formal-acceptance.md, mapa AT-00-14-explicit-dependency-map.md i raporty historyczne w rejestrach. CI 49400451999, PDF 16812924156 (883 strony): wcześniej odebrane 74/74 strony fizyczne 64–137. To nie jest aktualny PDF PR #67.

## Zależności i granice odbioru
20 historycznych par rozdział–ścieżka, 4 identyczne i 16 zmienionych; piny bieżące odczytane z przypiętego drzewa. Zmiany AT-01/02 rozliczone przez późniejsze lokalne odbiory i formalizację AT-02–04; nie ma jawnych celów AT-01/02 w AT-05/06 ani AT-02/03 w AT-07. AT-03: doprecyzowanie stopni całkowitych, cykli, typu delta i współczynników, zachowana homologia i dokładność. AT-04: doprecyzowania konstrukcji symplicjalnych i punktów bazowych; nowy cel liczby Lebesgue'a rozliczony w konsolidacji 11 z 8 XII. AT-05: późniejszy lokalny DK-01, względem jego końcowego bloba tylko terminologia tensorowania. AT-06: końcowy blob lokalnego DK-01 identyczny; Hurewicz, Whitehead, grupy względne i długi ciąg z doprecyzowanymi typami oraz punktami bazowymi. AA-03 aa:def:dzialanie: bezpośrednio porównane historyczne i bieżące środowisko, tylko dopisano oznaczenie G curvearrowright X; aksjomaty niezmienione. DG-08/09/20 identyczne na zapisanych pinach. GT-03 oraz AT-12: rozliczenie lokalne w audits/algebraic_topology/2026-12-15-AT-05-12-local-evidence-and-05-07-pdf.md; AT-12 jest zapowiedzią, nie przesłanką dowodu. Literalna obecność wszystkich 44+52+25=121 różnych argumentów ref w sprawdzonym zbiorze plików; nie zastępuje rozpoznania właściciela przez resolver. Nie twierdzimy, że wszystkie historyczne sformułowania są identyczne ani że odtworzono pełny graf niejawny. Odbiór lokalny oparty na późniejszych istniejących DK-01 i ich uzgodnionych wejściach, nie na automatycznej równoważności starych i nowych blobów.

## AT-05
Źródło 48b0cbe63af983517b750df1fcc5d74f3963be95, 8/8 sekcji, PDF 64–87 (24/24). Historyczne piny 6, identyczne 2.
- chapters/pl/algebraic_topology/01-jezyk-i-podstawowe-konstrukcje-topologiczne.tex: be4bbef428226b18de40264f31f5a3c4d09b067b
- chapters/pl/algebraic_topology/02-podstawy-algebry-abstrakcyjnej-grupy-pierscienie-i-moduly.tex: 251d08b192459f5ffda32a23121a8062f26c78b0
- chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex: 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b
- chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex: 2f9c415001ae94d1a5b61d542f3aa7733f178f40
- chapters/pl/differential_geometry_and_topology/08-homologia-przestrzeni.tex: f141c671deb7d9ce9ff7ad48f0b245454b0ffd86
- chapters/pl/differential_geometry_and_topology/20-twierdzenie-smale-a-o-h-kobordyzmie.tex: 388db05e7e5f2ebfab9c82870e8ca0a83563b88e

## AT-06
Źródło 39c91f05c6c841b0e85e7709ea35c574ad8b629c, 7/7 sekcji, PDF 88–121 (34/34). Historyczne piny 7, identyczne 2.
- chapters/pl/algebraic_topology/01-jezyk-i-podstawowe-konstrukcje-topologiczne.tex: be4bbef428226b18de40264f31f5a3c4d09b067b
- chapters/pl/algebraic_topology/02-podstawy-algebry-abstrakcyjnej-grupy-pierscienie-i-moduly.tex: 251d08b192459f5ffda32a23121a8062f26c78b0
- chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex: 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b
- chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex: 2f9c415001ae94d1a5b61d542f3aa7733f178f40
- chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex: 48b0cbe63af983517b750df1fcc5d74f3963be95
- chapters/pl/differential_geometry_and_topology/09-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex: d040695ee872d6c7cae097950004cfa3ca1bff59
- chapters/pl/differential_geometry_and_topology/20-twierdzenie-smale-a-o-h-kobordyzmie.tex: 388db05e7e5f2ebfab9c82870e8ca0a83563b88e
- chapters/pl/general_topology/03-odwzorowania-ciagle.tex: 0a54f9566d13b77080081455128136ff00e2b864

## AT-07
Źródło 219564f485aa8370427054f4be40b0207358a199, 6/6 sekcji, PDF 122–137 (16/16). Historyczne piny 7, identyczne 0.
- chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex: 11b4178f0c6a9959a97d7f23799c1a45c0f58a95
- chapters/pl/algebraic_topology/01-jezyk-i-podstawowe-konstrukcje-topologiczne.tex: be4bbef428226b18de40264f31f5a3c4d09b067b
- chapters/pl/algebraic_topology/02-podstawy-algebry-abstrakcyjnej-grupy-pierscienie-i-moduly.tex: 251d08b192459f5ffda32a23121a8062f26c78b0
- chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex: 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b
- chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex: 2f9c415001ae94d1a5b61d542f3aa7733f178f40
- chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex: 48b0cbe63af983517b750df1fcc5d74f3963be95
- chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex: 39c91f05c6c841b0e85e7709ea35c574ad8b629c
- chapters/pl/general_topology/03-odwzorowania-ciagle.tex: 0a54f9566d13b77080081455128136ff00e2b864
- chapters/pl/algebraic_topology/12-ciagi-spektralne-od-filtracji-do-fibracji-serre-a.tex: 95730bb12bdb14b252d32964bdc4dbc3aa5f0923

## Decyzja
E3 i verified zachowane, reviewed_blob uzgodnione dla 3/3 rozdziałów, kanoniczne CI/PDF pozostają PASS w dotychczasowym zakresie z aktualnymi pinami, historyczne pola migawkowe inwentarza bez zmiany. Globalne S, PR #67 i aktualny PDF jego drzewa otwarte. Nie zmieniano żadnego TeX.
