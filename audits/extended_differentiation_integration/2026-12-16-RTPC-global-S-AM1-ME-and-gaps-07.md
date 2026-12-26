# RTPC — globalny S, etap 07: archiwa AM1/ME i końcowy zakres uzupełnień

Data: 2026-12-16. Baza odczytu: `2ea8bcb1bb7b4d8dfc97ab54aebe7d0d30b93ab7` (ITER6). Kontynuacja etapów 01–06; bez ponawiania odebranych E3/DG-01, matematyki, PDF i resolvera. Zmiana wyłącznie dokumentacyjna. S globalny pozostaje otwarty do wykonania wskazanych delt i ich odbioru.

## 1. Źródła historyczne, właściciele i identyfikatory

Porównano ostatni stan przed usunięciem źródła z aktywnym materiałem, w tym 29 rozdziałami RTPC. Liczby odnoszą się do etykiet, nie do niezależnych twierdzeń ani certyfikowanej równoważności tekstu.

| Źródło | Rodzic commitu usuwającego | Etykiety | Fizyczna etykieta | Alias zamiast fizycznej etykiety | Właściciele |
|---|---|---:|---:|---:|---|
| AM1-36 | `241b8d16f6bad77814b839a77873d758c93c41a4` | 32 | 32 | 0 | RTPC-04 (30), RTPC-03 (2) |
| AM1-37 | `54246d3120d10ef40882ac8bd8f2592f7e61553a` | 22 | 22 | 0 | RTPC-05 (18), RTPC-03 (4) |
| AM1-38 | `d7c221be677425c5b99aea907af7046754cb2bf5` | 31 | 31 | 0 | RTPC-06 (28), RTPC-03 (3) |
| AM1-39 | `7f85e034e8041948ae74d3e07ee6ba441b86a204` | 10 | 10 | 0 | RTPC-07 (10) |
| AM1-40 | `e9687200b4d6b55cfa011bf2e0e0be3fab7f2179` | 17 | 17 | 0 | RTPC-09 (17) |
| AM1-41 | `ff3ecbe7083969f565a7b6d13b1bad6f7463e714` | 30 | 30 | 0 | RTPC-08 (23), RTPC-01 (4), RTPC-03 (2), RTPC-06 (1) |
| AM1-42 | `71d8e603f5277068decb6c93ba25d1f44cfb1811` | 45 | 45 | 0 | RTPC-11 (45) |
| AM1-43 | `b3ac0241cb61d55ed7b35e66fc35d7f551621001` | 18 | 18 | 0 | RTPC-12 (18) |
| ME-30 | `755a2e8b4209be22ea47acb2bc2250067b5e755e` | 47 | 0 | 47 | RTPC-22/23/27/28 |
| ME-32 | `755a2e8b4209be22ea47acb2bc2250067b5e755e` | 28 | 28 | 0 | RTPC-13 (28) |

Razem 280/280 etykiet: 205 AM1, 28 ME-32 fizycznie, 47 ME-30 przez dokładnie jeden alias kwalifikowany z dokładnie jednym aktywnym celem. 28 kwalifikowanych aliasów ME-32 również ma fizyczne cele w RTPC-13. Nie znaleziono duplikatu fizycznej etykiety w badanym zbiorze. Kluczowe przekierowania ME-30:

| Dawna etykieta ME-30 | Aktywny cel |
|---|---|
| `ch:vector-measures-30` | RTPC-27::`rtpc:ch:vector-measures-comparison` |
| `sec:vector-intro-30` | RTPC-27::`rtpc:sec:vector-intro` |
| `def:vector-measure-30` | RTPC-27::`def:vector-measure15b` |
| `ex:basic-vector-measures-30` | RTPC-27::`rtpc:ex:constant-direction-vector-measure` |
| `sec:vector-variation-30` | RTPC-27::`rtpc:sec:vector-variation` |
| `def:vector-variation-30` | RTPC-27::`def:vector-variation15b` |
| `thm:vector-variation-measure-30` | RTPC-27::`prop:variation-measure15b` |
| `ex:semivariation-not-variation-30` | RTPC-27::`rtpc:ex:ell2-exact-semivariation` |
| `lem:vector-variation-ac-30` | RTPC-27::`rtpc:lem:vector-variation-ac` |
| `sec:bochner-30` | RTPC-22::`rtpc:sec:bochner-arbitrary-measure` |
| `def:bochner-30` | RTPC-22::`rtpc:def:bochner-arbitrary-measure` |
| `thm:bochner-basic-30` | RTPC-22::`rtpc:thm:bochner-arbitrary-measure` |
| `thm:variation-density-30` | RTPC-22::`rtpc:cor:bochner-arbitrary-variation` |
| `lem:bochner-differentiation-30` | RTPC-28::`thm:bochner-lebesgue-differentiation15b` |
| `sec:birkhoff-30` | RTPC-23::`sec:birkhoff15b` |
| `def:birkhoff-30` | RTPC-23::`def:birkhoff15b` |
| `thm:birkhoff-basic-30` | RTPC-23::`thm:birkhoff-basic15b` |
| `thm:birkhoff-measure-30` | RTPC-27::`thm:birkhoff-vector-measure15b` |
| `thm:bochner-birkhoff-30` | RTPC-23::`thm:bochner-implies-birkhoff15b` |
| `thm:birkhoff-pettis-30` | RTPC-27::`thm:birkhoff-hierarchy15b` |
| `ex:birkhoff-infinite-variation-30` | RTPC-23::`ex:birkhoff-not-bochner15b` |
| `ex:birkhoff-not-strong-30` | RTPC-23::`rtpc:ex:birkhoff-not-strong` |
| `def:birkhoff-sum-set-30` | RTPC-23::`def:birkhoff-sum-set15b` |
| `lem:birkhoff-refinement-30` | RTPC-23::`lem:birkhoff-refinement15b` |
| `eq:birkhoff-uniform-tail-30` | RTPC-23::`eq:birkhoff-uniform-tail15b` |
| `thm:birkhoff-convex-30` | RTPC-23::`thm:birkhoff-convex15b` |
| `thm:birkhoff-limit-30` | RTPC-23::`thm:birkhoff-limit15b` |
| `cor:birkhoff-dct-30` | RTPC-23::`cor:birkhoff-dct15b` |
| `thm:birkhoff-strong-pettis-30` | RTPC-27::`cor:birkhoff-strong-pettis15b` |
| `thm:birkhoff-seminorm-30` | RTPC-27::`prop:birkhoff-seminorm15b` |
| `thm:birkhoff-multipliers-30` | RTPC-27::`thm:birkhoff-multipliers15b` |
| `ex:pettis-not-birkhoff-30` | RTPC-27::`ex:pettis-not-birkhoff15b` |
| `ex:birkhoff-q-incomplete-30` | RTPC-27::`ex:birkhoff-q-incomplete15b` |
| `sec:rnp-30` | RTPC-28::`rtpc:sec:rnp` |
| `def:RNP-30` | RTPC-28::`def:rnp15b` |
| `eq:RNP-30` | RTPC-28::`rtpc:eq:rnp-density` |
| `lem:rnp-partition-30` | RTPC-28::`rtpc:lem:rnp-partition` |
| `lem:FTC-Banach-30` | RTPC-28::`rtpc:lem:FTC-Lipschitz-Banach` |
| `lem:nonatomic-divisibility-30` | RTPC-28::`rtpc:lem:nonatomic-divisibility` |
| `thm:rnp-lipschitz-equiv-30` | RTPC-28::`thm:rnp-lipschitz15b` |
| `eq:rnp-partition-jumps-30` | RTPC-28::`rtpc:eq:rnp-partition-jumps` |
| `eq:rnp-interval-average-30` | RTPC-28::`rtpc:eq:rnp-interval-average` |
| `sec:rnp-examples-30` | RTPC-28::`rtpc:sec:rnp-examples` |
| `thm:hilbert-rnp-30` | RTPC-28::`thm:rnp-hilbert15b` |
| `ex:L1-no-RNP-30` | RTPC-28::`rtpc:ex:L1-no-RNP` |
| `sec:vector-applications-30` | RTPC-28::`rtpc:sec:vector-applications` |
| `idx:30:wniosek:15` | RTPC-28::`rtpc:cor:rnp-lipschitz-representation` |

Kontrola materiałowa: porównanie bloków tekstu AM1-36–43/ME-32 wykazało zgodność poza dwoma zmienionymi blokami AM1-38; przedłużenie afiniczne jest w RTPC-06 (`ma1:kh:lem:acstar-affine-extension`), a ogólny lemat oraz dowód rozpatrują luki wewnętrzne, brzegowe i skrajne odcinki. ME-30 przepisano znacznie szerzej; sam alias nie jest dowodem zachowania treści. Sprawdzono rzeczy rozbite między jednostkami: dwie konstrukcje miary (stały kierunek i gęstość Bochnera, RTPC-27), osobne definicje wariacji i półwariacji (RTPC-27), skalarną charakterystykę Birkhoffa (RTPC-23) i hierarchię/relacje przy ośrodkowości (RTPC-27), RNP w skończonym wymiarze, brak RNP C([0,1]) i L1 (RTPC-28), przykład polarnego rozkładu miary gradientu BV (RTPC-27). Nie twierdzimy, że porównanie tekstu zastąpiło pełną recenzję semantyczną zrewidowanych dowodów.

## 2. Konkretna pozostała delta archiwalnego AM2-26

Archiwum: `docs/pl/am2_materials/26-calki-funkcji-wektorowych.tex` (12 numerowanych jednostek). Trzy przykłady mają odpowiedniki w istniejącym RTPC (Bochner bez Riemanna, Riemann bez Bochnera i przykład przestrzeni funkcji ciągłych); przykład rachunku współrzędnymi jest ilustracją kryterium, nie samodzielną luką. Brak pełnego odbioru poniższych ośmiu pozostałych jednostek w potrzebnym zakresie; nie wznawiać całego rozdziału archiwalnego.

| Archiwalna etykieta `ma2:` | Docelowy zakres | Działanie |
|---|---|---|
| `thm:vector-integral-coordinates` | RTPC-21 | Równoważność Riemann w skończonym wymiarze ze współrzędnymi; wykorzystać ciągłość map liniowych i ich sumy |
| `cor:vector-integral-lebesgue-finite` | RTPC-21 | Skończenie wymiarowe kryterium Lebesgue'a, z odsyłaczem do skalarnego |
| `prop:vector-integral-norm` | RTPC-21 | Oszacowanie przez całkę z normy przy jej całkowalności, a niezależnie przez supremum |
| `ex:vector-integral-norm-failure` | RTPC-21 | Przykład e_k w punktach enumeracji wymiernych w ośrodkowej przestrzeni; brak Riemannowskiej całkowalności normy |
| `thm:vector-riemann-sufficient` | RTPC-21 | Ograniczoność i ciągłość p.w. wystarczają do całkowalności Riemanna w Banachu |
| `thm:vector-riemann-bochner` | RTPC-22 | Riemann i silna mierzalność implikują Bochner; szczególnie w przestrzeni ośrodkowej |
| `prop:vector-riemann-weak` | RTPC-24/25 | Riemann implikuje Dunforda i Pettisa; archiwum gwarantuje Pettisa w refleksywnym X, można uzyskać bez refleksywności przez przybliżanie zbiorów mierzalnych sumami przedziałów oraz zupełność, po audycie dowodu |
| `ex:vector-operator-strong-not-norm` | RTPC-21 | Diagonalna rodzina U_t e_k=e^{ikt}e_k; silna całka operatorowa istnieje, a normowa całka Riemanna nie istnieje (różne sumy dla lewych końców i środków) |

Korekty wspólnej podstawy RTPC-21: `prop:riemann-seminorm15a` i `thm:riemann-functorial15a` zakładają ciągłość f, choć liniowość i komutacja z ciągłą mapą liniową wynikają z samych sum. Rozdzielić warunek całkowalności skalarnej seminormy od supremum; ustalić ograniczoność całkowalnej funkcji w każdej seminormie przez porównanie sum po ustalonym drobnym podziale ze zmiennym punktem pośrednim. Zachować lokalność opartą na `rtpc:cor:lcs-riemann-local` i zupełności ciągowej; nie usuwać potrzebnych hipotez. RTPC-22 `prop:riemann-bochner15b` obejmuje obecnie ciągłe funkcje, więc potrzebne jest właściwe rozszerzenie. Powtórne wprowadzanie zachowanych przykładów i twierdzeń nie jest potrzebne.

## 3. Rachunek różniczkowy w Banachu

- RTPC-17/18: dopisać odsyłacz do AM2-15 (`ma2:thm:continuous-block-partials`), gdzie dla skończonego iloczynu rzeczywistych przestrzeni unormowanych udowodniono różniczkowalność Frécheta przy istnieniu pochodnych blokowych na wspólnym otoczeniu i ciągłości w punkcie w normach operatorowych. W RTPC-18 jest definicja i kierunek od C1 do pochodnych częściowych; odwrotne kryterium należy uwidocznić bez dublowania pełnego dowodu.
- RTPC-18: istniejący materiał o ekstremach związanych (ogólny warunek Lagrange'a, Lusternik–Graves) został wcześniej rozliczony; nie powtarzać.
- RTPC-28: `cor:dominated-parameter-derivatives15b` daje już C^m i wzory na wszystkie pochodne względem rzeczywistego parametru przy wspólnych zbiorach wyjątkowych i lokalnych całkowalnych majorantach; bez nowej jednostki dla tego samego przypadku. Uogólnienie na wielowymiarowy/normowany parametr nie zostało w tej iteracji zlecone.
- FSG-03: twierdzenia o stałym rzędzie (rozdzielonym i skończenie wymiarowym) mają właściciela FSG; nie duplikować materiału geometrii i wariacyjnego. AM2-21 zachowuje lokalno-globalne sklejenie odwrotności z założoną różnowartościowością. Nie dodawać na tym etapie globalnego twierdzenia Hadamarda ani teorii operatorów superpozycji bez wykazanej potrzeby.

Kontrola konkretnej zależności RTPC-17/19: RTPC-17 korzysta z `ma2:lem:vector-increment`; dowód lematu RTPC-19 stosuje Hahn–Banacha (FA-06) i skalarne twierdzenie Lagrange'a (AM1-22), nie twierdzenie RTPC-17. Ta para odsyłaczy rozdziałowych nie stanowi cyklu dowodu. To kontrola celowana, nie raport o pełnej acykliczności grafu wszystkich niejawnych zależności.

## 4. Dalsza realizacja w skróconym trybie

1. Jedna partia RTPC-21 (wspólna podstawa i odzyskane jednostki Riemanna).
2. Jedna partia RTPC-22/24/25 (relacje całek) oraz minimalny odsyłacz RTPC-17/18.
3. Dla zmienionych jednostek: przygotowanie, pojedynczy audyt naprawczy, pojedynczy E3/DG-01, pojedynczy S3/R3, zakresowy odbiór techniczny i formalizacja istniejących rejestrów bez ponawiania wcześniejszych bramek. Bez PR, commit bezpośrednio ITER6.
4. Końcowy S wyłącznie po rozliczeniu delty. Nie oznaczać PASS na podstawie samego pokrycia etykiet. Nie kompilować dla niniejszej dokumentacji.

