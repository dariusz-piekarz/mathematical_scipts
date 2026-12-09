# LIE-18–21 — uzgodnienie zależności i preflight integracji (09.12.2026)

Właściciel: LIE-owner. Zakres: cztery odebrane matematycznie szkice; nie ponawiano odbiorów. Stan drzewa sprawdzony na HEAD f2d1b6a18e9b602022c35476bb1d69d5d6bc996c (drzewo 2e9213d81bbe4b16550b35753fc1373bbdba7364); równoległe commity robocze mogą zmienić wejścia, ponownie sprawdzić przed staging.

## Szkice i rejestr

| Rozdział | Aktualny blob | SHA-256 źródła | Bajty |
|---|---|---|---:|
| 18 | 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a | 70c222aa2b970be8513ed927104ecccbfe4bce078eee005ca0b020b9414abff6 | 35745 |
| 19 | cd88310719b98fd2386f6784a38ce08e8b934d7b | 0c89b3d9e4518e7869f7e880fc376ab8cf771a624fa3279a8c89bd5a45e4fedf | 35112 |
| 20 | 874dc9a53b47c5ff7da00e20798862e61823222a | ef6b382cfc2d689d434110575b1949382248127288919bb5c317d983fb1ea3b8 | 80204 |
| 21 | 30750381649f75e60a4021df88bd50b8494d25b1 | 3fc18349a8ad67cbec188b9e21bf521739b0a5adc5418ce47b54078b75914212 | 52826 |

4/4 zgodne z odbiorami: LIE-18 20/20 R3/S3, teoria 2+1 i przykłady 1+1 zachowane po lokalnej rewalidacji; LIE-19 22/22, 9 dowodów; LIE-20 33/33, 17 dowodów; LIE-21 32/32, 12 dowodów. Dowód ostatniego: audits/lie_algebras/2026-12-09-LIE-21-skeptical-acceptance.md (90762d8b371b22e269cf6b5ccc50ef65b8753810). Dodano wyłącznie wpis LIE-21 do drafts w catalog/global_detail_audit.json (commit 7e0f03821fb245f11792c512bfaa288626cda247; blob 3554ecdb9d2497ca9c17b669d629eb1c92a72fa7; weryfikacja odczytem po zapisie). Baseline szkicu 0e76b88d7722c5671ba53334f7dc5b67609f25e2 potwierdzony na 3281a6423a037978e91cde77542d5883f7182e9e. Porównanie całych obiektów JSON przed/po potwierdza zachowanie pozostałych wpisów, 8→9 szkiców. Wszystkie cztery LIE mają in_progress z aktualnym reviewed_blob. Nie nadano formalnego DG-01 ani E3. Aktywny katalog, entry point, manifest, E3 i inwentaryzacja LIE nadal mają 17 rozdziałów.

## Uzgodnienie zależności

Odczytano aktualne źródła wszystkich 11 unikalnych zewnętrznych rozdziałów z raportów odbioru 18–21. Bez zmiany względem odpowiednich dowodów: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, 03 62c47b460862349d6fae32fa07697839883cb791, 05 b5b68e3ded6467214fa4012decc77bc2fb960f02, 06 503dadfefe755b62e34237a834c4329ce44ce1f1, 11 3a92b587b657eb784db0c6d2c47bf63244fa4994, 12 9bc75d67cb910f72920df49aa20a638275be8075, 17 e568b6d885c1c6ec65603f7f79d3b70ffd549618; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; AL-11 569958d13750da3a2c9b71d2fb2a898e44127988.

Dwa odchylenia blobów rozliczone punktowo:
- AL-10: f85a9195b0ac27177a3a4b3bb1a003cd969b7b8d → 4914539f93225e5a5af56eb6e6d122787408a420. Odczytano stary plik na fbe0bf6887c34dd9fd7211b547420bcae586f19a i aktualny. Dokładne porównanie jednostki thm:lin10-wielokrotny od etykiety do końca proof: identyczna. LIE-18 używa jej do linearyzacji wieloliniowych funkcjonałów współrzędnościowych w dowodzie PBW, więc nie zmieniły się hipotezy ani konkluzja zastosowania. LIE-21 był już odebrany z nowym blobem. Nie powtarzano dowodów.
- TOP-03 (kanoniczne źródło chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex): 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1 → 23e7c354d5ee3a84106b1afa6a695e70beb0f77d. Odczytano stary blob i aktualny plik. Jednostka def:kohomologia-algebraiczna od etykiety do końca definicja identyczna. LIE-19 ma jeden kwalifikowany odsyłacz tematyczny atlasref TOP-03::def:kohomologia-algebraiczna, nie wymaga importu całego TOP do kompilacji LIE; wykonawczy resolver pozostaje otwarty. Brak wpływu na dowody LIE-19.
- Zależności między szkicami zachowane. Nie uznano zgodności jednostek za pełną rewalidację całych zmienionych rozdziałów AL/TOP.

Sprawdzono rzeczywiste SHA-256 i długości bajtowe trzech źródeł AL przeciw manifestowi e261b4ac76389831a3a3d533375ac9df3c1e2839. Obliczenie na pobranej treści UTF-8 z testem wzorcowym SHA-256("abc"). Wyniki:
| AL | Blob | Bajty | SHA-256 | Zgodność |
|---|---|---:|---|---|
| 10 | 4914539f93225e5a5af56eb6e6d122787408a420 | 60047 | f0976fb901690c92913bae1f5ebd144b11dc408e1031d83e538bdb6b70aa2a1f | PASS |
| 11 | 569958d13750da3a2c9b71d2fb2a898e44127988 | 61971 | 05f151eb48c1944e00016ac7dfed5e5c27ac44a181dc9b3d47d5264fa233ffb4 | PASS |
| 20 | 08423a0cff7acb0c97969b704f5000c235640d44 | 29741 | de47a47df5668e5cf5104b14f7da0b35d0a7207eb6cdfd928729ea80f3b63cfd | PASS |

Usunięta historyczna rozbieżność AL-20 jest teraz potwierdzona także hashem. Nie wykonano pełnego generatora manifestu AL ani pełnej kompilacji AL.

## Właściciele i zakres archiwów

Wykorzystano wcześniejsze przeglądy materiałowe 18–21, właścicieli AL-10/11, AA-18, LIE-11 i pozostałe wskazane wyżej. Aktualne drzewo Git zawiera 7486 wpisów i nie było obcięte; kontrola nazw TeX powiązanych z Ado/Whiteheadem/CE/obwiednią nie wskazała dodatkowego rozdziału Ado poza szkicem LIE-21. To nie jest pełny skan treści historycznych, który pozostaje otwarty. Nie twierdzimy, że wyczerpano wszystkie archiwa. Nie przenoszono etykiet ani dowodów.

## Blokada integracji i dokładna kolejność

Bieżący entry point LIE c8246932f4b9c279479c617ba08bbac48d0c4238 ma 17 inputów i tylko externaldocument{representation_theory}; katalog 3758170b4a40ad3d178e3221315c29c57b2eba42 i manifest LIE 581cd08584d40df070b7ebdc883b67c2bfb8c575 również 17. Bieżące aa-tg-validation.yml e6b9636d0eacc3f7078bb33697da67cd8e43fcf2 sprawdza manifesty AA TG TR LIE DA, kompiluje i porównuje aux/toc pięciu książek bez AL, sprawdza logi pięciu książek i nie publikuje PDF/log AL. Bez AL nie rozwiąże nowych odsyłaczy LIE do AL-10/11 w świeżym checkoutcie. AA/AL importy również brakujące w bieżącym entry poincie.

Stara gałąź lie-18-integration-staging pozostaje na 34c133def30a8f1f2aee4db1fe812409127b079a. Jej workflow b52d4ba9d1705cc69fdc3dcf052d91dba180a704 ma AL we wszystkich trzech listach kompilacji/stabilizacji/kontroli oraz manifestach i artefaktach; entry point d1de7126f18f6ed932d889a9e5d1b5f91a0e764e ma dodatkowe externaldocument dla AA i AL. Nie scalać starej staging bez odtworzenia na aktualnym ITER6; nie nadpisywać infrastruktury centralnej. Propozycja uzgodnienia z właścicielem infrastruktury: przenieść powyższą minimalną zmianę workflow na aktualny kontrakt, objąć AL zależnościami/routingiem bez osłabienia bramek i sprawdzić aktualne regresje oraz manifesty; nie deklarować, że sama statyczna propozycja rozwiązuje problem.

Po uzgodnieniu infrastruktury: świeża staging od bieżącego ITER6; jednocześnie 18–21 w kolejności po 17, przenieść identyczne odebrane bloby do chapters/pl/lie_algebras (ew. zmiana komentarza o szkicu udokumentowana jako techniczna), dopisać inputy i importy AA/AL; wygenerować manifest na rzeczywistych bajtach, uzgodnić katalog, rejestry, inwentaryzację, aliasy, makra i regresje liczników. Zachować historyczne dowody odbioru, bez ponawiania matematyki na zgodnych wejściach. Sprawdzić wykonawczo TOP-03 i wszystkie odsyłacze oraz bramki P2. Zbiorczy aa-tg-validation na zintegrowanych wejściach (brak osobnego CI LIE-21), PDF i formalne statusy po pozytywnych dowodach. Nie uruchomiono CI na nieaktywnym szkicu ani nie aktywowano źródeł. Bez nowych staging, zmian TeX, workflow i manifestów. Właściciel infrastruktury nadal musi uzgodnić zmianę. Dalszy przegląd materiałowy LIE-22 — rzeczywiste formy zespolonych algebr półprostych, zespolenie — można prowadzić niezależnie, zgodnie z uzgodnionym planem.
