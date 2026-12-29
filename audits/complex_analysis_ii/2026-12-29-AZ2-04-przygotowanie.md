# AZ2-04 — przygotowanie materiałowe i szkic (29.12.2026)

Właściciel `AZ2-owner`: wyłączny przydział treści AZ2-04, plik `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex`, ten raport i plan lokalny. Baza rozpoznania `b8637dbb8b0da8bcdb7a271365318c539d95e5b7`, rodzic niniejszego zapisu `56a3143623eb75d721e6b189576ec2ab8d533528`. AZ2-01–03 są przekazane centralnie i ich źródła są niezmienione; nie otwierano ich audytów. AZ II nadal nie występuje jako aktywny tom w catalog/books.json.

## Rozpoznanie materiału i właścicieli

- Plan AZ II (`89753470d997e96cf90c16e4a9a8aeb181cb9f0f`) zatwierdza zakres: topologia zwartych powierzchni, rodzaju i homologii, topologiczny dowód Riemanna–Hurwitza, jawne gładkie modele hipereliptyczne. Nie odnaleziono szkicu AZ2-04 w drafts/pl/complex_analysis_ii ani aktywnego rozdziału AZ II.
- Odczytano bieżące źródła AT-03/04/05/08/09/11/18 (kanoniczne ID resolvera TOP-…), z przeglądem istniejących kontraktów: charakterystyka Eulera kompleksu, pokrycia i podnoszenie, homologia komórkowa/symplicjalna, współczynniki uniwersalne, twierdzenie o triangulacji, klasa fundamentalna/PD i forma przecięcia. Klasyfikacja powierzchni jest w TOP-18 jawnie przyjętym wynikiem zewnętrznym; również TGRF-06 korzysta z klasyfikacji, nie dowodzi jej. W AZ2 przyjmujemy klasyfikację jedynie do interpretacji rodzaju; sam dowód Riemanna–Hurwitza korzysta z definicji homologicznej, bez klasyfikacji.
- Przeszukano aktywne i archiwalne ścieżki pod kątem Riemanna–Hurwitza i modeli hipereliptycznych. Wyniki wskazują ALG-04 oraz historyczne wersje ALG-04 w archive/pl/algebraic_geometry i sources/pl/commutative_algebra_migration_archive; AZ1-11/28 i AZ2-02 zawierają odwołania, nie wymagany dowód dla abstrakcyjnych powierzchni. ALG-04::tw:RH stosuje różniczki wymierne i dywizory kanoniczne; pozostaje u właściciela ALG. Nowy dowód topologiczno-analityczny nie zależy od ALG-04. Nie przenoszono ani nie kopiowano jednostek.
- AZ2-01/02/03 dostarczają orientacji, lokalnej postaci potęgowej, stopnia i nakrycia poza zbiorem wartości krytycznych. AZ1-03/09 dostarczają lokalnego logarytmu oraz lokalnej odwrotności holomorficznej. Zastosowania zostały przypisane do konkretnych etykiet.

## Wejścia i cele

| Właściciel | Blob wejścia | Bezpośrednie cele kwalifikowane |
|---|---|---|
| AZ2-01 | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | `az2:def:riemann-surface`, `az2:prop:canonical-orientation` |
| AZ2-02 | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` | `az2:cor:compact-source`, `az2:def:local-multiplicity`, `az2:def:degree`, `az2:thm:constant-degree`, `az2:thm:local-power-form` |
| AZ2-03 | `dc396852412749ddc98661b4a34f5a6705fe46c5` | `az2:prop:branched-covering-regular-part` |
| ALG-04 | `35888fbcc5b7415a0c06d763b76573ee37be49d3` | `tw:RH` |
| TOP-05 | `48b0cbe63af983517b750df1fcc5d74f3963be95` | `def:homologia-singularna`, `thm:symplicjalna-singularna`, `thm:komorkowa-singularna`, `prop:h0-singularne` |
| TOP-08 | `b804bb787655339604ffc691a851e3fb10d7ae54` | `def:at-singular-cohomology`, `sec:at-wspolczynniki-uniwersalne`, `ch:kohomologia-singularna` |
| TOP-09 | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` | `fact:at-smooth-triangulation` |
| TOP-03 | `0d9e32a21c87f5f4e3d8f76cef84a17d073f427b` | `thm:euler-homologia` |
| TOP-11 | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` | `thm:klasa-fundamentalna-16`, `thm:poincare-dualnosc-16`, `thm:forma-przeciecia-16`, `thm:przeciecie-kubek-16` |
| TOP-18 | `035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d` | `ex:bordism-low-v9` |
| TOP-04 | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` | `prz:cw-sfera-torus`, `thm:podnoszenie-nakrycie` |
| AZ1-03 | `6a7235de1819226b60878f91af8cbda40b2aefe2` | `ma2:thm:log-branches` |
| AZ1-09 | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | `az1:cor:local-holomorphic-inverse` |

Na przypiętym rodzicu sprawdzono 13/13 blobów źródłowych i zgodność planu, wszystkie bez zmian. Rejestry odczytane:
- `catalog/audit_registry.json`: `9e9e41693d48236a459085e48a61281bd06252e9`
- `catalog/example_detail_audit.json`: `6eb18a7198366306e7a862e5bce591e4c4b0f710`
- `catalog/global_detail_audit.json`: `154940760cf7e53739a8699fd477349c110d6476`
- `catalog/global_library_inventory.json`: `4776354ad3e66d063e22686f93e80959b6777984`
- `catalog/books.json`: `f8ae799a38ad1cb17a4b8c22afd70c9323d9473f`
Dziewięciu aktywnych właścicieli dowodowych (TOP-03/04/05/08/09/11/18 i AZ1-03/09) ma E3, DG-01/verified, CI i PDF na aktualnych blobach. ALG-04 ma E2/DG-01 in_progress z wcześniejszym blobem oraz CI/PDF stale; wskazany jest wyłącznie porównawczo, nie stanowi przesłanki dowodu. AZ2-01–03 mają odbiór merytoryczny udokumentowany w planie i raportach, nie formalną aktywację. Żadnego statusu nie nadano ani nie zmieniono.

## Szkic

Blob `871312e6d90f8661a7a0ff4b973abe5b741e1f3d`: 855 wierszy, 4 sekcje, 3 definicje, 5 wyników (3 stwierdzenia, lemat i twierdzenie), 6 dowodów (w tym uzasadnienie definicji charakterystyki Eulera) i 1 przykład obejmujący obie parzystości oraz jawne modele stopnia 5 i 6.
1. Definicja charakterystyki Eulera i jej niezależność od triangulacji; całkowita homologia zwartej powierzchni, w tym brak torsji w H₁.
2. Forma przecięcia z PD, znak, unimodularność; całkowity dowód istnienia bazy symplektycznej przez rozkład ortogonalny (również ranga 0). Rodzaj topologiczny i interpretacja uchwytowa z jawnym kontraktem klasyfikacji.
3. Rachunek komórek dla skończonych nakryć, odcięcie dysków wokół wartości krytycznych z kontrolą całych przeciwobrazów, dołączenie komórek i obie postacie wzoru Riemanna–Hurwitza, również przypadek braku rozgałęzienia.
4. Model w dwóch częściach afinicznych, lokalne mapy przy prostych zerach i nad nieskończonością; sklejenie, Hausdorff, drugi aksjomat przeliczalności, zwartość i spójność przed zastosowaniem twierdzenia o stopniu. Przypadek parzysty i nieparzysty; rodzaj oraz dwa konkretne wielomiany.

## Kontrole przygotowawcze

Statyka: 14/14 etykiet unikatowych, 7/7 lokalnych odsyłaczy i 28/28 kwalifikowanych wystąpień (27 różnych celów) obecnych w przypiętych źródłach. Bilans środowisk bez błędów. Parser lexical-0.2 (blob `5c582c0b7b16ba2f94eb6df56d98e00b826c9b13`): 33 segmenty, pokrycie 34083/34083 znaków, self-test 21/21, 0 diagnostyk. W izolowanej kopii źródła: kontrola terminologii 1/1 plik, 0 naruszeń; kontrola chart=mapa 1/1, 0 naruszeń i self-test PASS; skaner standardów matematycznych self-test PASS, 0 kandydatów. Nie jest to formalny audyt ani wykonawczy resolver.
Nie uruchamiano CI i PDF zgodnie z kolejnością etapów; brak zmian w aktywnym katalogu, rejestrach i wspólnej infrastrukturze. Pozostawiono centralne bramki znane z AZ2-01–03.

## Wznowienie

Następnie jeden pełny audyt naprawczy AZ2-04 na blobie `871312e6d90f8661a7a0ff4b973abe5b741e1f3d`, obejmujący wszystkie cztery sekcje. Szczególna kontrola: przejście z homologii całkowitej do wymiernej, znak i całkowita baza formy przecięcia, topologia komórek podniesionych, warunek wyczerpania przeciwobrazów dysków, sklejenie i spójność modelu hipereliptycznego przed użyciem wyniku globalnego, obliczenia nad nieskończonością. Dalej jeden wspólny E3/DG-01 i jeden wspólny S3/R3. Nie powtarzać odebranych zakresów AZ2-01–03.
