# AP — porównanie właścicieli ALG-15–18

AP-owner; projekt v2, migawka e9097483286b85b63367e55b081ff9da1b5991e3. Odczyt strukturalny pełnych czterech źródeł, celowane porównanie tez i dowodów, mapa PROJEKTOWA wszystkich etykiet według aktualnej treści. Nie jest to pełny ponowny audyt dowodów ani ostateczna mapa aliasów: jednostki mieszane i nieetykietowane, zasięgi sekcji i odsyłacze wymagają jeszcze dokładnej kontroli. Bez zmian TeX i rejestrów.

## Odbiory i pokrycie

| ALG | Aktualny blob (E3 / DG-01 verified) | Wiersze | Etykiety | Proof | Przykłady E3 | CI / PDF w rejestrze |
|---|---|---:|---:|---:|---:|---|
| 15 | 5a42d552294d3f1057a226698d576a5c1132b152 | 2723 | 67 | 26 | 16 | pass/pass, zgodny blob |
| 16 | 9a550408185710ac8361c158683d2cd7cbcfe3c4 | 2649 | 73 | 34 | 14 | pass/pass, starszy be2c6dc74a77c5958f813b2b8f46c142f45676f7 |
| 17 | 6def4b4e114f9f66318fe819943bca4063ad07af | 4793 | 121 | 70 | 16 | pass/pass, starszy 99497485480622f6a5ba2af3eb9146d916bb6eb6 |
| 18 | 974c9e0b9f9134f498789319f0b907cd36e4335d | 2462 | 66 | 34 | 13 | pass, zgodny blob / brak pola PDF |

Rejestry: catalog/example_detail_audit.json, global_detail_audit.json i audit_registry.json, książka algebraic_geometry_volume_ii. Nie przenosić PASS automatycznie. E3: raporty ALG-15/16/17-e3-dg01-skeptical-confirmation oraz ALG-18-conic-skeptical-confirmation; DG-01: ALG-15/16-integration, ALG-17-technical-review, ALG-18-conic-skeptical-confirmation. Nie uruchomiono CI/PDF ani testów resolvera.

## Rozstrzygnięcia i zależności

| Właściciel | Zachować / wydzielić | Uzasadnienie i warunki |
|---|---|---|
| AP-06 | ALG-18: PID płaski iff bezskrętny (51–117), ograniczony kompleks płaski (338–390), kryteria nad k[ε]/(ε²) i k[t]/(t^{n+1}) (1369 i 2114 i nast.) | Dowolne moduły, nie tylko skończenie generowane. Kompleks wymaga płaskich wyrazów, ograniczenia i H^q=0 dla q>0; dowód używa Tor i długiego ciągu CAT/KAT-24. Zachować wolność i dowolne podniesienia bazy w kryterium wyższych pogrubień; przypadek n=1 nie unieważnia odrębnego argumentu. Definicje R_1/R_n lokalnie. Geometryczny wniosek DVR-flat i zastosowania do deformacji pozostają ALG. |
| AP-09 | ALG-17: edim, regularność jako równość dim i edim, minimalne generatory m, wymiar zero (20–70) | Edim i minimalne generatory potrzebne w AP-14/16; odsyłacz do AA-14/AP-04. Definicja mieszana z regularnością schematu: część geometryczna zostaje ALG. Zachować wcześniejszy kanoniczny algebraiczny cel, nie wymagać AP-18 w dowodzie Hilberta–Samuela. |
| AP-10 | ALG-17: minimalne pierwsze i unikanie pierwszych (727–795), Ass, maksymalny anihilator, dokładność, skończoność, dzielniki zera, lokalizacja, nośnik i minimalne Ass (1257–1553) | Przenieść lematy 727–795 przed nośnik i parametry. Unikanie skończonej rodziny nie jest lematem AA-12 o rozłączności z multiplikatywnym S. Zachować warunek skończonego generowania i noetherowskości. Ogólny Lasker–Noether nadal niepotwierdzony. |
| AP-13 | ALG-16: Veronese i generowanie, nasycenie jednorodne, funkcja/szereg/wielomian Hilberta, addytywność, filtracja jednorodna pierwsza, jednorodna normalizacja (291,363,435,667–792,994–1024,1177–1226) | Formalny szereg Laurenta, skończenie generowane stopniowane moduły nad standardowo stopniowanym pierścieniem wielomianów, przesunięcia stopni. Filtracja wymaga algebraicznego kryterium pierwszości jednorodnej z dowodu ga:lem:proj-homogeneous-prime-chart, wydzielić pomocniczy argument bez Proj. Jednorodna normalizacja nad nieskończonym k daje parametry w stopniu 1 również przy dzielnikach zera; nie zastępuje jej ogólna AA-22 ani liniowa wersja ALG-04 dla dziedzin. |
| AP-14 | ALG-17: gr, generowanie i lokalizacja gr, Rees, Artin–Rees, zgodność filtracji podmodułu, Krull intersection, rząd i dziedzinowość gr; ALG-18: D_I(A), włókna i lokalizacja | AP-09 dostarcza edim i generatory, AP-03 noetherowskość, AP-04 Nakayama. Dodatkowa krawędź AP-06→AP-14: płaskość rozszerzonej Reesa nad k[t] używa kryterium PID. Nie mylić zwykłej Reesa z rozszerzoną, t=0 i t≠0; zachować izomorfizmy oraz skończoność typu przy podanych założeniach. |
| AP-15 | Uzupełnienia adyczne | Z czterech źródeł nie wynika pełny kurs uzupełnień; Artin–Rees to podstawa, nie automatyczny odbiór AP-15. Bez nowego materiału na tym etapie. |
| AP-16 | ALG-17: Hilbert–Samuel, ograniczenie wymiaru, parametry, ograniczenie liczby generatorów m-prymarnego, wymiar i wysokość (559–940, z wyłączeniem lematów AP-10; przykład 151–191) | Zachować konwencję H_M(n)=długość M/m^n M, n≥0 (H_M(0)=0); argument sumowania wielomianu Hilberta i długości. Dowód wysokości po Hilbercie–Samuelu, nie w AP-09. Wykorzystuje AP-13/14/10, wysokość lokalną z AA-23/AP-09. |
| AP-17 | ALG-15: normalność lokalna, normalna lokalna dziedzina dim 1→DVR, przecięcie lokalizacji wysokości 1, podwójne sprzężenie modułu ułamkowego | Pierwszy wynik ma dodatkowy wniosek o schemacie, zostawić w ALG; twierdzenie DVR korzysta z tw:dvr ALG-04 (AP-17). Przecięcie wysokości 1 ma samodzielny dowód bez Serre'a; zachować, w tym pustą rodzinę. Podwójne sprzężenie M^{∨∨} wewnątrz Frac(A), M niezerowy skończenie generowany podmoduł, używa obu twierdzeń. Nie przenosić całej teorii snopów ułamkowych, klas dywizorów ani Picarda. Pełny zakres Dedekinda do dalszej inwentaryzacji. |
| AP-18 | ALG-17: regularność przez gr, iloraz regularny, regularne parametry, regularność⇔DVR, ciągi regularne i Koszul (950–1256,2300–2654); ALG-18: filtrowana iniektywność, colon, gr_I i Sym dla ciągu regularnego (1089–1244) | Regularność dim 1 nie zakłada dziedzinowości, korzysta z gr i AP-17. Koszul: różniczka i znaki, rozszerzenie o element, dokładność dodatnich homologii iff regularność przy lokalnym noetherowskim A, niezerowym skończenie generowanym M i elementach m; samodualność, permutacje. gr_I wynik dla ciągu regularnego zachowuje pełny argument indukcji i przypadek e=0; nie odsyłać wstecz z AP-14 do AP-18. |
| AP-19 | ALG-17: głębokość przez Ext, spadek wymiaru, CM, parametry modułu, lokalizacja (1562–2288) | AP-10 (Ass i nośnik), AP-16 (wymiar i parametry), AP-18 (regularność). Zachować niezerowy skończenie generowany moduł nad niezerowym lokalnym noetherowskim A, dowody lokalizacyjne i maksymalną długość ciągów regularnych. CAT-24 jako interfejs Ext. |
| AP-20 | ALG-17: przecięcia zupełne, CM, Serre R_i/S_i, zredukowanie i normalność, oszacowanie kwadratowe CI (2658–3361,4518–4598) | Normalność Serre'a dla noetherowskich pierścieni, nie tylko dziedzin; odróżnić od normalnej dziedziny w AP-17. Zachować S2-przecięcie i normal depth≥2 oraz kontrprzykłady niezależności warunków. Ostatnie oszacowanie nie wymaga Gorensteina, więc może poprzedzać AP-21. |
| AP-21 | ALG-17: typ CM, zmiana Ext, cokół, Gorenstein, dualność artinowska, moduł kanoniczny, minimalne rezolucje, wymiar injektywny, przykłady (3371–4505,4599–4673) | Moduł kanoniczny B=R/I z R regularnym lokalnym i B niezerowym CM, nie zakładać CI; zachować warunek regularnej prezentacji. Lemat Ext dla skończonej długości wymaga samodualności Koszula AP-18. Dualność D^∨ wymaga skończenie wymiarowej lokalnej k-algebry i k≅D/n, nie dowolnego artinowskiego pierścienia. Kryterium id B skończone iff Gorenstein w istniejącej tezie wymaga CM i ilorazu regularnego pierścienia; nie rozszerzać na wszystkie lokalne noetherowskie bez dodatkowego dowodu. |
| ALG-15/16/18 | Dywizory, Picard, Proj, snopy stopniowane, obfitość, przekroje, płaskie rodziny, stożki normalne, regularne zanurzenia, deformacje | Zachować tw:proj-hilbert-dimension jako twierdzenie geometryczne. W jego dowodzie algebraiczne oszacowania h_S, przejście do domknięcia algebraicznego i zachowanie wymiaru przy rozszerzeniu całkowitym można wydzielić jako materiał AP-13/AP-09 po rozliczeniu zakresu. Nie przenosić lematu o pierścieniach zgodnych od pewnego stopnia w całości: konkluzja jest izomorfizmem Proj. Definicja nasycenia algebraiczna, korespondencja z podschematami pozostaje ALG. Deformacyjna derywacja do porównania AP-22, a małe rozszerzenia i klasyfikacja deformacji zachować w ALG. |

## Projektowa klasyfikacja wszystkich etykiet

Etykiety rozdziałów i sekcji pozostają historycznie w ALG do uzgodnienia zasięgu. Przyporządkowanie AP oznacza kandydata na przeniesienie całej jednostki lub jej algebraicznej części; w przypadku tezy mieszanej nie jest jeszcze decyzją o przekierowaniu aliasu. Geometryczne przykłady zachowują swoje dowody; część z nich może wymagać rozdzielenia, nie kopiowania. ALG-17 jest w znacznej mierze algebraiczny, ale nie aktywujemy ani nie usuwamy rozdziału.

| ALG | Wiersz | Etykieta | Projektowy właściciel |
|---|---:|---|---|
| 15 | 2 | `ga:ch:divisors-picard` | ALG-15 |
| 15 | 5 | `ga:sec:divisor-rational-functions` | ALG-15 |
| 15 | 23 | `ga:lem:divisor-function-field` | ALG-15 |
| 15 | 46 | `ga:def:rational-function-sheaf` | ALG-15 |
| 15 | 73 | `ga:ex:divisor-rational-units` | ALG-15 |
| 15 | 91 | `ga:sec:cartier-divisors` | ALG-15 |
| 15 | 94 | `ga:def:cartier-divisor` | ALG-15 |
| 15 | 142 | `ga:def:cartier-principal-effective` | ALG-15 |
| 15 | 153 | `ga:thm:effective-cartier-ideal` | ALG-15 |
| 15 | 191 | `ga:ex:cartier-double-line` | ALG-15 |
| 15 | 212 | `ga:ex:cartier-infinity` | ALG-15 |
| 15 | 232 | `ga:sec:cartier-line-bundle` | ALG-15 |
| 15 | 241 | `ga:def:cartier-line-bundle` | ALG-15 |
| 15 | 259 | `ga:thm:cartier-line-bundle` | ALG-15 |
| 15 | 352 | `ga:ex:cartier-twists-p1` | ALG-15 |
| 15 | 382 | `ga:sec:cartier-picard` | ALG-15 |
| 15 | 385 | `ga:def:picard-group` | ALG-15 |
| 15 | 414 | `ga:thm:cartier-picard` | ALG-15 |
| 15 | 496 | `ga:thm:picard-cocycles` | ALG-15 |
| 15 | 567 | `ga:ex:cartier-picard-p1` | ALG-15 |
| 15 | 637 | `ga:sec:normal-codimension-one` | ALG-15 |
| 15 | 646 | `ga:def:normal-scheme` | ALG-15 |
| 15 | 656 | `ga:lem:normal-affine-local` | AP-17 |
| 15 | 723 | `ga:ex:normal-cusp-comparison` | ALG-15 |
| 15 | 760 | `ga:thm:normal-local-dvr` | AP-17 |
| 15 | 823 | `ga:def:prime-divisor` | ALG-15 |
| 15 | 841 | `ga:cor:divisor-order` | ALG-15 |
| 15 | 893 | `ga:ex:prime-divisor-orders` | ALG-15 |
| 15 | 920 | `ga:sec:weil-divisors` | ALG-15 |
| 15 | 929 | `ga:def:weil-divisor` | ALG-15 |
| 15 | 944 | `ga:thm:principal-weil-divisor` | ALG-15 |
| 15 | 1002 | `ga:def:divisor-class-group` | ALG-15 |
| 15 | 1017 | `ga:thm:ufd-trivial-class-group` | ALG-15 |
| 15 | 1054 | `ga:ex:weil-affine-plane` | ALG-15 |
| 15 | 1093 | `ga:ex:weil-p1-arbitrary-field` | ALG-15 |
| 15 | 1142 | `ga:sec:normal-intersection-height-one` | ALG-15 |
| 15 | 1151 | `ga:thm:normal-intersection-height-one` | AP-17 |
| 15 | 1241 | `ga:cor:normal-regularity-orders` | ALG-15 |
| 15 | 1281 | `ga:ex:normal-punctured-plane` | ALG-15 |
| 15 | 1311 | `ga:sec:cartier-weil-comparison` | ALG-15 |
| 15 | 1314 | `ga:thm:cartier-weil-comparison` | ALG-15 |
| 15 | 1375 | `ga:cor:picard-class-inclusion` | ALG-15 |
| 15 | 1398 | `ga:def:locally-factorial` | ALG-15 |
| 15 | 1407 | `ga:thm:locally-factorial-cartier-weil` | ALG-15 |
| 15 | 1484 | `ga:ex:cartier-weil-standard-spaces` | ALG-15 |
| 15 | 1524 | `ga:sec:non-cartier-cone` | ALG-15 |
| 15 | 1527 | `ga:ex:quadric-cone-non-cartier` | ALG-15 |
| 15 | 1691 | `ga:sec:divisor-localization` | ALG-15 |
| 15 | 1701 | `ga:thm:class-group-localization` | ALG-15 |
| 15 | 1787 | `ga:cor:class-group-codim-two` | ALG-15 |
| 15 | 1803 | `ga:ex:class-group-localization-p1` | ALG-15 |
| 15 | 1843 | `ga:sec:class-group-factoriality` | ALG-15 |
| 15 | 1846 | `ga:thm:class-group-factoriality` | ALG-15 |
| 15 | 1945 | `ga:cor:cartier-weil-factorial-equivalence` | ALG-15 |
| 15 | 1997 | `ga:sec:quadric-cone-class-picard` | ALG-15 |
| 15 | 2000 | `ga:ex:quadric-cone-class-picard` | ALG-15 |
| 15 | 2090 | `ga:ex:punctured-cone-picard` | ALG-15 |
| 15 | 2155 | `ga:sec:weil-divisor-sheaves` | ALG-15 |
| 15 | 2163 | `ga:def:reflexive-sheaf` | ALG-15 |
| 15 | 2175 | `ga:lem:fractional-module-double-dual` | AP-17 |
| 15 | 2283 | `ga:def:weil-divisor-sheaf` | ALG-15 |
| 15 | 2302 | `ga:thm:weil-divisor-sheaf` | ALG-15 |
| 15 | 2475 | `ga:sec:reflexive-rank-one-class-group` | ALG-15 |
| 15 | 2478 | `ga:thm:reflexive-class-group` | ALG-15 |
| 15 | 2575 | `ga:thm:reflexive-product` | ALG-15 |
| 15 | 2642 | `ga:ex:reflexive-quadric-cone` | ALG-15 |
| 15 | 2704 | `ga:sec:divisors-picard-summary` | ALG-15 |
| 16 | 2 | `ga:ch:proj-hilbert-ample` | ALG-16 |
| 16 | 5 | `ga:sec:proj-affine-gluing` | ALG-16 |
| 16 | 20 | `ga:lem:proj-homogeneous-prime-chart` | ALG-16 |
| 16 | 87 | `ga:thm:proj-chart-transitions` | ALG-16 |
| 16 | 142 | `ga:ex:proj-weighted-charts` | ALG-16 |
| 16 | 167 | `ga:sec:proj-graded-module-sheaves` | ALG-16 |
| 16 | 170 | `ga:thm:proj-graded-module-sheaf` | ALG-16 |
| 16 | 217 | `ga:def:proj-twist` | ALG-16 |
| 16 | 228 | `ga:thm:proj-degree-one-twists` | ALG-16 |
| 16 | 262 | `ga:ex:proj-weighted-twist-multiplication` | ALG-16 |
| 16 | 288 | `ga:sec:proj-veronese` | ALG-16 |
| 16 | 291 | `ga:def:proj-veronese` | AP-13 |
| 16 | 304 | `ga:thm:proj-veronese-invariance` | ALG-16 |
| 16 | 363 | `ga:lem:proj-veronese-generation` | AP-13 |
| 16 | 384 | `ga:sec:proj-closed-subschemes` | ALG-16 |
| 16 | 387 | `ga:thm:proj-homogeneous-quotient` | ALG-16 |
| 16 | 435 | `ga:def:proj-saturated-ideal` | AP-13 |
| 16 | 452 | `ga:thm:proj-saturated-correspondence` | ALG-16 |
| 16 | 534 | `ga:cor:proj-closed-saturated` | ALG-16 |
| 16 | 558 | `ga:ex:proj-double-point-saturation` | ALG-16 |
| 16 | 596 | `ga:ex:proj-veronese-conic` | ALG-16 |
| 16 | 649 | `ga:sec:proj-hilbert-polynomial` | ALG-16 |
| 16 | 667 | `ga:def:proj-hilbert-function` | AP-13 |
| 16 | 679 | `ga:thm:proj-hilbert-series` | AP-13 |
| 16 | 731 | `ga:thm:proj-hilbert-polynomial` | AP-13 |
| 16 | 773 | `ga:cor:proj-hilbert-additivity` | AP-13 |
| 16 | 793 | `ga:ex:proj-hilbert-hypersurface` | AP-13 |
| 16 | 840 | `ga:ex:proj-hilbert-saturation` | ALG-16 |
| 16 | 865 | `ga:sec:proj-hilbert-euler` | ALG-16 |
| 16 | 874 | `ga:lem:proj-coherent-graded-presentation` | ALG-16 |
| 16 | 914 | `ga:lem:proj-hilbert-global-sections` | ALG-16 |
| 16 | 977 | `ga:def:proj-euler-characteristic` | ALG-16 |
| 16 | 994 | `ga:lem:proj-graded-prime-filtration` | AP-13 |
| 16 | 1025 | `ga:thm:proj-hilbert-euler` | ALG-16 |
| 16 | 1100 | `ga:cor:proj-scheme-hilbert-euler` | ALG-16 |
| 16 | 1139 | `ga:ex:proj-hilbert-euler-plane-curve` | ALG-16 |
| 16 | 1174 | `ga:sec:proj-hilbert-dimension-degree` | ALG-16 |
| 16 | 1177 | `ga:lem:proj-graded-noether-normalization` | AP-13 |
| 16 | 1227 | `ga:thm:proj-hilbert-dimension` | ALG-16 |
| 16 | 1352 | `ga:def:proj-degree` | ALG-16 |
| 16 | 1364 | `ga:st:proj-degree-positive-integer` | ALG-16 |
| 16 | 1383 | `ga:ex:proj-degree-veronese` | ALG-16 |
| 16 | 1411 | `ga:sec:proj-hyperplane-sections` | ALG-16 |
| 16 | 1414 | `ga:thm:proj-hyperplane-hilbert` | ALG-16 |
| 16 | 1493 | `ga:lem:proj-zero-dimensional-degree` | ALG-16 |
| 16 | 1566 | `ga:cor:proj-degree-linear-section` | ALG-16 |
| 16 | 1598 | `ga:ex:proj-degree-conic-tangent` | ALG-16 |
| 16 | 1628 | `ga:sec:proj-line-bundle-morphisms` | ALG-16 |
| 16 | 1636 | `ga:thm:proj-morphism-by-sections` | ALG-16 |
| 16 | 1700 | `ga:cor:proj-morphism-classification` | ALG-16 |
| 16 | 1722 | `ga:def:proj-very-ample` | ALG-16 |
| 16 | 1735 | `ga:ex:proj-generated-not-very-ample` | ALG-16 |
| 16 | 1769 | `ga:sec:proj-ample-line-bundles` | ALG-16 |
| 16 | 1780 | `ga:lem:proj-segre-embedding` | ALG-16 |
| 16 | 1814 | `ga:lem:proj-very-ample-tensor-generated` | ALG-16 |
| 16 | 1846 | `ga:def:proj-ample` | ALG-16 |
| 16 | 1853 | `ga:thm:proj-ample-criteria` | ALG-16 |
| 16 | 1916 | `ga:cor:proj-ample-tensor-powers` | ALG-16 |
| 16 | 1952 | `ga:ex:proj-ample-projective-space` | ALG-16 |
| 16 | 1976 | `ga:sec:proj-separation-points-tangents` | ALG-16 |
| 16 | 1992 | `ga:def:proj-separation-points-tangents` | ALG-16 |
| 16 | 2012 | `ga:thm:proj-separation-embedding` | ALG-16 |
| 16 | 2164 | `ga:ex:proj-point-tangent-separation` | ALG-16 |
| 16 | 2194 | `ga:sec:proj-cohomological-ampleness` | ALG-16 |
| 16 | 2197 | `ga:lem:proj-zero-regular-generation` | ALG-16 |
| 16 | 2320 | `ga:thm:proj-cohomological-ampleness` | ALG-16 |
| 16 | 2368 | `ga:ex:proj-vanishing-not-ample` | ALG-16 |
| 16 | 2387 | `ga:sec:proj-section-ring` | ALG-16 |
| 16 | 2390 | `ga:def:proj-section-ring` | ALG-16 |
| 16 | 2407 | `ga:lem:proj-eventual-ring-equality` | ALG-16 |
| 16 | 2444 | `ga:thm:proj-ample-section-ring` | ALG-16 |
| 16 | 2603 | `ga:ex:proj-section-ring-p1` | ALG-16 |
| 16 | 2632 | `ga:sec:proj-hilbert-ample-summary` | ALG-16 |
| 17 | 2 | `ga:ch:local-algebra` | ALG-17 |
| 17 | 5 | `ga:sec:local-regularity` | ALG-17 |
| 17 | 20 | `ga:def:local-embedding-dimension` | AP-09 |
| 17 | 35 | `ga:st:local-maximal-generators` | AP-09 |
| 17 | 56 | `ga:cor:local-regular-zero` | AP-09 |
| 17 | 71 | `ga:def:local-associated-graded` | AP-14 |
| 17 | 89 | `ga:thm:local-graded-surjection` | AP-14 |
| 17 | 120 | `ga:lem:local-graded-localization` | AP-14 |
| 17 | 151 | `ga:ex:local-affine-regular` | AP-16 |
| 17 | 192 | `ga:ex:local-node-and-dual-numbers` | AP-14 |
| 17 | 240 | `ga:sec:local-artin-rees` | ALG-17 |
| 17 | 248 | `ga:def:local-rees` | AP-14 |
| 17 | 267 | `ga:lem:local-rees-finite` | AP-14 |
| 17 | 310 | `ga:thm:local-artin-rees` | AP-14 |
| 17 | 362 | `ga:cor:local-adic-submodule` | AP-14 |
| 17 | 388 | `ga:ex:local-artin-rees-shift` | AP-14 |
| 17 | 420 | `ga:sec:local-krull-intersection` | ALG-17 |
| 17 | 423 | `ga:thm:local-krull-intersection` | AP-14 |
| 17 | 456 | `ga:cor:local-finite-order` | AP-14 |
| 17 | 493 | `ga:cor:local-graded-domain` | AP-14 |
| 17 | 513 | `ga:ex:local-krull-jacobson` | AP-14 |
| 17 | 531 | `ga:sec:local-hilbert-samuel` | ALG-17 |
| 17 | 559 | `ga:def:local-hilbert-samuel` | AP-16 |
| 17 | 578 | `ga:thm:local-hilbert-samuel-polynomial` | AP-16 |
| 17 | 643 | `ga:lem:local-hilbert-samuel-quotient` | AP-16 |
| 17 | 690 | `ga:lem:local-chain-hilbert-bound` | AP-16 |
| 17 | 728 | `ga:lem:local-minimal-primes-finite` | AP-10 |
| 17 | 768 | `ga:lem:local-prime-avoidance` | AP-10 |
| 17 | 796 | `ga:lem:local-system-parameters` | AP-16 |
| 17 | 847 | `ga:lem:local-primary-generator-bound` | AP-16 |
| 17 | 894 | `ga:thm:local-hilbert-samuel-dimension` | AP-16 |
| 17 | 914 | `ga:cor:local-krull-height` | AP-16 |
| 17 | 941 | `ga:sec:local-regular-characterization` | ALG-17 |
| 17 | 950 | `ga:thm:local-regular-graded` | AP-18 |
| 17 | 1045 | `ga:lem:local-graded-regular-quotient` | AP-18 |
| 17 | 1102 | `ga:def:local-regular-sequence` | AP-18 |
| 17 | 1120 | `ga:thm:local-regular-parameters` | AP-18 |
| 17 | 1174 | `ga:cor:local-regular-dvr` | AP-18 |
| 17 | 1208 | `ga:ex:local-parameters-not-minimal-generators` | AP-18 |
| 17 | 1257 | `ga:sec:local-associated-primes` | ALG-17 |
| 17 | 1268 | `ga:def:local-associated-prime` | AP-10 |
| 17 | 1284 | `ga:lem:local-max-annihilator` | AP-10 |
| 17 | 1306 | `ga:lem:local-ass-exact` | AP-10 |
| 17 | 1337 | `ga:thm:local-ass-finite` | AP-10 |
| 17 | 1372 | `ga:thm:local-zero-divisors-ass` | AP-10 |
| 17 | 1394 | `ga:thm:local-ass-localization` | AP-10 |
| 17 | 1442 | `ga:def:local-module-support` | AP-10 |
| 17 | 1459 | `ga:lem:local-support-min-ass` | AP-10 |
| 17 | 1511 | `ga:ex:local-embedded-associated-prime` | AP-10 |
| 17 | 1554 | `ga:sec:local-depth` | ALG-17 |
| 17 | 1562 | `ga:lem:local-depth-dimension-drop` | AP-19 |
| 17 | 1606 | `ga:def:local-depth` | AP-19 |
| 17 | 1620 | `ga:lem:local-depth-zero` | AP-19 |
| 17 | 1655 | `ga:lem:local-ext-residue-action` | AP-19 |
| 17 | 1683 | `ga:thm:local-depth-ext` | AP-19 |
| 17 | 1774 | `ga:ex:local-depth-embedded` | AP-19 |
| 17 | 1800 | `ga:sec:local-cohen-macaulay` | ALG-17 |
| 17 | 1810 | `ga:lem:local-ass-regular-reduction` | AP-19 |
| 17 | 1874 | `ga:thm:local-depth-associated-bound` | AP-19 |
| 17 | 1907 | `ga:def:local-cohen-macaulay` | AP-19 |
| 17 | 1924 | `ga:cor:local-regular-cm` | AP-19 |
| 17 | 1940 | `ga:cor:local-cm-ass-equidimensional` | AP-19 |
| 17 | 1981 | `ga:def:local-module-parameters` | AP-19 |
| 17 | 1991 | `ga:lem:local-module-parameters` | AP-19 |
| 17 | 2071 | `ga:thm:local-cm-parameters` | AP-19 |
| 17 | 2137 | `ga:thm:local-depth-localization-bound` | AP-19 |
| 17 | 2189 | `ga:cor:local-cm-localization` | AP-19 |
| 17 | 2238 | `ga:ex:local-cm-node` | AP-19 |
| 17 | 2289 | `ga:sec:local-koszul` | ALG-17 |
| 17 | 2300 | `ga:def:local-koszul` | AP-18 |
| 17 | 2327 | `ga:st:local-koszul-basic` | AP-18 |
| 17 | 2385 | `ga:lem:local-koszul-extension` | AP-18 |
| 17 | 2437 | `ga:thm:local-koszul-regular` | AP-18 |
| 17 | 2504 | `ga:cor:local-regular-permutation` | AP-18 |
| 17 | 2527 | `ga:thm:local-koszul-self-dual` | AP-18 |
| 17 | 2619 | `ga:ex:local-koszul-two-elements` | AP-18 |
| 17 | 2655 | `ga:sec:local-complete-intersections` | ALG-17 |
| 17 | 2658 | `ga:def:local-complete-intersection` | AP-20 |
| 17 | 2686 | `ga:thm:local-ci-cm` | AP-20 |
| 17 | 2725 | `ga:cor:local-hypersurface-cm` | AP-20 |
| 17 | 2743 | `ga:ex:local-ci-fat-point` | AP-20 |
| 17 | 2777 | `ga:sec:local-serre-normality` | ALG-17 |
| 17 | 2786 | `ga:def:local-serre-conditions` | AP-20 |
| 17 | 2829 | `ga:lem:local-serre-s1-ass` | AP-20 |
| 17 | 2859 | `ga:thm:local-serre-reduced` | AP-20 |
| 17 | 2913 | `ga:lem:local-serre-s2-intersection` | AP-20 |
| 17 | 2965 | `ga:lem:local-normal-depth-two` | AP-20 |
| 17 | 3013 | `ga:thm:local-serre-normality` | AP-20 |
| 17 | 3177 | `ga:cor:local-cm-normal-serre` | AP-20 |
| 17 | 3202 | `ga:ex:local-serre-s2-not-r1` | AP-20 |
| 17 | 3222 | `ga:ex:local-serre-r1-not-s2` | AP-20 |
| 17 | 3363 | `ga:sec:local-cm-type` | ALG-17 |
| 17 | 3371 | `ga:def:local-cm-type` | AP-21 |
| 17 | 3398 | `ga:lem:local-ext-change-regular` | AP-21 |
| 17 | 3507 | `ga:cor:local-type-reduction` | AP-21 |
| 17 | 3557 | `ga:sec:local-artinian-gorenstein` | ALG-17 |
| 17 | 3560 | `ga:def:local-socle` | AP-21 |
| 17 | 3572 | `ga:def:local-gorenstein` | AP-21 |
| 17 | 3586 | `ga:cor:local-gorenstein-socle` | AP-21 |
| 17 | 3608 | `ga:thm:local-ci-gorenstein` | AP-21 |
| 17 | 3639 | `ga:lem:local-artinian-k-dual` | AP-21 |
| 17 | 3722 | `ga:ex:local-artinian-types` | AP-21 |
| 17 | 3767 | `ga:sec:local-canonical-modules` | ALG-17 |
| 17 | 3782 | `ga:lem:local-finite-length-ext` | AP-21 |
| 17 | 3824 | `ga:thm:local-canonical-existence` | AP-21 |
| 17 | 3943 | `ga:lem:local-canonical-artin-type` | AP-21 |
| 17 | 4000 | `ga:thm:local-canonical-gorenstein` | AP-21 |
| 17 | 4080 | `ga:ex:local-canonical-ci` | AP-21 |
| 17 | 4102 | `ga:sec:local-gorenstein-injective` | ALG-17 |
| 17 | 4105 | `ga:def:local-injective-dimension` | AP-21 |
| 17 | 4118 | `ga:lem:local-injective-test` | AP-21 |
| 17 | 4156 | `ga:lem:local-minimal-free-resolution` | AP-21 |
| 17 | 4193 | `ga:thm:local-regular-injective-dimension` | AP-21 |
| 17 | 4229 | `ga:thm:local-canonical-injective-dimension` | AP-21 |
| 17 | 4323 | `ga:lem:local-artin-finite-injective` | AP-21 |
| 17 | 4440 | `ga:thm:local-gorenstein-injective` | AP-21 |
| 17 | 4506 | `ga:sec:local-strict-hierarchy` | ALG-17 |
| 17 | 4518 | `ga:lem:local-ci-quadratic-bound` | AP-20 |
| 17 | 4599 | `ga:ex:local-gorenstein-not-ci` | AP-21 |
| 17 | 4674 | `ga:ex:local-hilbert-samuel-examples` | AP-21 |
| 17 | 4719 | `ga:sec:local-algebra-summary` | ALG-17 |
| 18 | 2 | `ga:ch:flat-families-deformations` | ALG-18 |
| 18 | 5 | `ga:sec:family-flat-introduction` | ALG-18 |
| 18 | 18 | `ga:def:family-over-base` | ALG-18 |
| 18 | 30 | `ga:st:family-constant` | ALG-18 |
| 18 | 49 | `ga:sec:family-flat-pid` | ALG-18 |
| 18 | 52 | `ga:thm:family-pid-flat` | AP-06 |
| 18 | 119 | `ga:cor:family-dvr-flat` | ALG-18 |
| 18 | 136 | `ga:ex:family-torsion-embedded-point` | ALG-18 |
| 18 | 161 | `ga:sec:family-flat-closure` | ALG-18 |
| 18 | 164 | `ga:thm:family-flat-closure-affine` | ALG-18 |
| 18 | 195 | `ga:cor:family-saturation` | ALG-18 |
| 18 | 216 | `ga:ex:family-saturation-vertical` | ALG-18 |
| 18 | 233 | `ga:thm:family-flat-closure-global` | ALG-18 |
| 18 | 274 | `ga:sec:family-hilbert` | ALG-18 |
| 18 | 315 | `ga:lem:family-flat-affine-sections` | ALG-18 |
| 18 | 339 | `ga:lem:family-flat-complex` | AP-06 |
| 18 | 393 | `ga:thm:family-flat-hilbert-base-change` | ALG-18 |
| 18 | 446 | `ga:thm:family-hilbert-constant` | ALG-18 |
| 18 | 512 | `ga:thm:family-hilbert-dvr` | ALG-18 |
| 18 | 581 | `ga:ex:family-projective-conic` | ALG-18 |
| 18 | 666 | `ga:ex:family-hilbert-nonreduced-base` | ALG-18 |
| 18 | 690 | `ga:sec:family-normal-cone` | ALG-18 |
| 18 | 705 | `ga:def:family-extended-rees` | AP-14 |
| 18 | 728 | `ga:thm:family-extended-rees-fibers` | AP-14 |
| 18 | 802 | `ga:lem:family-extended-rees-localization` | AP-14 |
| 18 | 826 | `ga:def:family-normal-cone` | ALG-18 |
| 18 | 863 | `ga:st:family-normal-cone-symmetric` | ALG-18 |
| 18 | 908 | `ga:thm:family-deformation-normal-cone` | ALG-18 |
| 18 | 969 | `ga:st:family-normal-cone-cartier` | ALG-18 |
| 18 | 1004 | `ga:ex:family-normal-cone-coordinate` | ALG-18 |
| 18 | 1032 | `ga:ex:family-normal-cone-cusp` | ALG-18 |
| 18 | 1078 | `ga:sec:family-regular-immersion` | ALG-18 |
| 18 | 1089 | `ga:lem:family-filtered-injectivity` | AP-18 |
| 18 | 1103 | `ga:lem:family-regular-ideal-colon` | AP-18 |
| 18 | 1127 | `ga:thm:family-regular-ideal-graded` | AP-18 |
| 18 | 1218 | `ga:cor:family-regular-ideal-symmetric` | AP-18 |
| 18 | 1245 | `ga:def:family-regular-immersion` | ALG-18 |
| 18 | 1257 | `ga:thm:family-regular-normal-bundle` | ALG-18 |
| 18 | 1288 | `ga:ex:family-regular-immersion-nonreduced` | ALG-18 |
| 18 | 1333 | `ga:sec:family-first-order` | ALG-18 |
| 18 | 1346 | `ga:def:family-first-order-deformation` | ALG-18 |
| 18 | 1370 | `ga:thm:family-dual-flat` | AP-06 |
| 18 | 1441 | `ga:cor:family-dual-algebra-extension` | ALG-18 |
| 18 | 1468 | `ga:ex:family-dual-double-point` | ALG-18 |
| 18 | 1504 | `ga:sec:family-embedded-deformations` | ALG-18 |
| 18 | 1526 | `ga:lem:family-embedded-flat-intersection` | ALG-18 |
| 18 | 1559 | `ga:thm:family-embedded-tangent` | ALG-18 |
| 18 | 1642 | `ga:cor:family-embedded-global` | ALG-18 |
| 18 | 1709 | `ga:ex:family-embedded-double-point` | ALG-18 |
| 18 | 1746 | `ga:sec:family-abstract-deformations` | ALG-18 |
| 18 | 1760 | `ga:def:family-derivation` | ALG-18 |
| 18 | 1774 | `ga:st:family-ambient-automorphism` | ALG-18 |
| 18 | 1806 | `ga:st:family-derivation-action` | ALG-18 |
| 18 | 1835 | `ga:thm:family-abstract-tangent` | ALG-18 |
| 18 | 1950 | `ga:st:family-abstract-automorphisms` | ALG-18 |
| 18 | 1979 | `ga:cor:family-hypersurface-t1` | ALG-18 |
| 18 | 2009 | `ga:ex:family-abstract-double-point-char` | ALG-18 |
| 18 | 2032 | `ga:ex:family-abstract-node` | ALG-18 |
| 18 | 2066 | `ga:sec:family-higher-deformations` | ALG-18 |
| 18 | 2074 | `ga:def:family-higher-deformation` | ALG-18 |
| 18 | 2115 | `ga:thm:family-higher-flat` | AP-06 |
| 18 | 2177 | `ga:st:family-small-extension-kernel` | ALG-18 |
| 18 | 2218 | `ga:thm:family-hypersurface-lifting` | ALG-18 |
| 18 | 2310 | `ga:ex:family-node-higher-lift` | ALG-18 |
| 18 | 2334 | `ga:ex:family-obstructed-square-zero` | ALG-18 |
| 18 | 2414 | `ga:sec:family-summary` | ALG-18 |

## Kontrola jawnych krawędzi w przenoszonych blokach

Ekstrakcja leksykalna odsyłaczy z etykietowanych tez i bezpośrednio następujących proof, tylko do etykiet czterech źródeł. Potencjalnie wsteczne lub pozostające w ALG: 7 wystąpień. Nie jest pełnym grafem (nie uwzględnia niejawnych użyć, wszystkich makr, tekstu między blokami ani innych książek).

| Źródło | AP | Cel | Projektowy właściciel celu |
|---|---|---|---|
| ga:ex:proj-hilbert-hypersurface | AP-13 | ga:ex:proj-veronese-conic | ALG-16 |
| ga:lem:proj-graded-prime-filtration | AP-13 | ga:lem:proj-homogeneous-prime-chart | ALG-16 |
| ga:ex:local-parameters-not-minimal-generators | AP-18 | ga:ex:local-affine-regular | ALG-17 |
| ga:ex:local-cm-node | AP-19 | ga:ex:local-node-and-dual-numbers | ALG-17 |
| ga:ex:local-serre-r1-not-s2 | AP-20 | ALG-15::ga:ex:normal-cusp-comparison | ALG-15 |
| ga:ex:local-hilbert-samuel-examples | AP-16 | ga:ex:local-node-and-dual-numbers | ALG-17 |
| ga:ex:local-hilbert-samuel-examples | AP-16 | ga:thm:local-regular-graded | AP-18 |

Każdą taką krawędź rozliczyć przed migracją; w szczególności kryterium jednorodnej pierwszości wydzielić z dowodu mapy Proj, a pozostałe krawędzie do zastosowań geometrycznych rozróżnić jako lekturę lub rzeczywistą przesłankę. Kontrola liczbowa po korekcie przykładów: 327 unikatowych etykiet, 128 kandydatów AP, 199 pozostaje w ALG na etapie projektowym. Bez nadania statusów, bez uruchamiania testów. Następnie dokładne granice bloków ALG-00/01/04 i ALG-15–18, wszystkie odsyłacze/aliasy oraz interfejsy ALG-03/12/22; uzgodnienie właścicieli przed wykonaniem migracji. Uzupełnić krawędź AP-06→AP-14 i AP-10→AP-16 oraz AP-09→AP-14 w projekcie v2, bez zmiany kolejności numeracji.

### Uzupełnienie po odczycie przykładów

Powyższa tabela krawędzi jest migawką pierwszej klasyfikacji (7 trafień). Po pełnym odczycie przykładów ALG-17 w.151–239 i 4674–4717 skorygowano trzy cele w tabeli etykiet: przykład lokalizacji wielomianowej do AP-16 (używa twierdzenia Hilberta–Samuela o wymiarze), węzeł i liczby dualne do AP-14 (obliczenie gr i edim; zachować kontekst geometryczny w ALG), zbiorczy przykład Hilberta–Samuela do AP-21, ponieważ używa regularności z AP-18 i pierścienia D z bezpośrednio poprzedzającego przykładu Gorensteina niebędącego CI. Nie przenosić ostatniego przykładu jako całości do AP-16 bez zmiany jego zależności. Wstępne siedem krawędzi: po tych korektach pozostają trzy jawne przypadki do rozliczenia (filtracja pierwsza→algebraiczny składnik map Proj, przykład hiperpłaszczyzny→przykład Veronese'a, kontrprzykład Serre'a→przykład normalizacji ostrza). Dodatkowo odsyłacz węzła do sekcji ALG-16 dotyczy definicji standardowego stopniowania: przy migracji kierować do AP-13, nie usuwać sekcji ALG. Definicja H_M(n) obejmuje n=0 i H_M(0)=0. Bilans końcowy 128 AP i 199 ALG; zakres nadal projektowy.
