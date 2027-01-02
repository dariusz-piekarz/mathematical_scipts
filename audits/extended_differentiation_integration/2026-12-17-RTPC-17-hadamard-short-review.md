# RTPC-17 — pochodne Hadamarda: odbiór delty w skróconej procedurze

Data: 2026-12-17. Bezpośrednio ITER6, zgodnie z ustaleniem użytkownika. Baza odczytu `cdbf13374c6321bf202730af6a600a0521c0f1a1`; źródłowy commit `d375e0f255a5a433cd32eaf96d0a9e2e4f4eb03b`. Kontynuacja globalnego S, etap 09. Nie ponawiano odbioru wcześniejszych jednostek ani pozostałych 28 rozdziałów.

## Zakres i manifest

- RTPC-17: `chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex`.
- Poprzedni blob `cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1`; aktualny blob `e78c43fb1c46aacd57ba375ad313c6cede70b12d`.
- Jedna sekcja `rtpc:sec:hadamard`, 7 oznaczonych jednostek (2 definicje, 3 twierdzenia, 1 stwierdzenie, 1 uwaga), 4 bloki dowodów oraz tekst ciągły. Brak zmian poza dodaną sekcją; po usunięciu wstawki źródło jest identyczne z poprzednim.
- Zachowano wszystkie stare etykiety, brak nowych egzemplarzy istniejących przykładów. Nowe zależności: `AM2-01::ma2:thm:finite` (blob `d59f49a4be995e49ad0414898c1f0ba57d5d4f52`) — równoważność norm; `GT-07::thm:topog-heine-borel` (blob `68938a73015cb1857de29369f0d6939d0420fb18`) — zwartość w przestrzeni euklidesowej. Odczytano oba cele; zależności nie tworzą nowego cyklu (AM2-01 już odwołuje się do GT-07; w tych źródłach brak odsyłaczy zwrotnych RTPC).

## 1. Przygotowanie i jeden audyt naprawczy

Rozróżniono pochodną kierunkową jedno-/dwustronną i różniczkowalność reprezentowaną operatorem ciągłym; bez warunku zupełności dla tych wyników. Ujęto granicę ciągową i epsilon-delta, jednoznaczność i dopuszczalność argumentów. W odczycie naprawczym uściślono: notację kuli o dowolnym środku; dopuszczalność ciągów w oszacowaniu Lipschitza; traktowanie f:U→V jako odwzorowania F-wartościowego w regule łańcuchowej; obie własności obrazu sfery w izomorfizmie współrzędnościowym; liniowość wymaganą przy przejściu od dodatniego do dwustronnego parametru oraz świadectwo nieliniowości w użytym przykładzie. Uwzględniono przypadek E={0}.

## 2. Jeden wspólny E3/DG-01 — wynik merytoryczny

**DG-01, delta, PASS:** odczytano obie definicje wraz z uzasadnieniami w tekście, wszystkie cztery dowody i uwagę z zastosowaniami.
- Porównanie: rozkład reszty Frécheta, ograniczoność kierunków, osobno zerowe przyrosty; kierunek stały daje Gâteaux; ciągłość przez parametry pierwiastkowe i kierunki dążące do zera (bez założenia lokalnej ograniczoności f).
- Jednostajność: pokrycie skończone zwartego K, kontrola normy operatora A, ograniczoność K zapewniająca wspólną dziedzinę ilorazów; odwrotnie zwartość zbioru zbieżnego ciągu z jego granicą. Rozpatrzono supremum rozszerzone i wymiar zero; dla sfery wykorzystano udowodnione wyniki AM2-01, GT-07 i wcześniejsze kryterium jednostajności RTPC-17.
- Lipschitz: różnica ilorazów ograniczona przez L||v_n-h||, osobno obie konwencje parametru, operator Gâteaux pozostaje ograniczony.
- Reguła łańcuchowa: wewnętrzny iloraz b_n jest dopuszczalnym kierunkiem dla g (punkt rzeczywiście w V), zbiega w F; dowód obowiązuje dla jednej bądź obu stron. Złożenie operatorów ograniczone z normą co najwyżej iloczynem norm.

**E3, delta, PASS merytoryczny (`direct_e3_review`):** odczytano wszystkie 3 nowe zastosowania w uwadze, wykorzystujące wcześniejsze odebrane przykład i twierdzenie; nie powtarzano dawnych rachunków.
1. `ex:continuous-gateaux-not-frechet14`: wcześniejsza równość f(t,t²)=t/2 (także w dowodzie `prop:chain-fails14`) daje Q=1/2 dla v_t=(1,t)→(1,0), a dla stałego kierunku Q=0. Gâteaux i ciągłość nie implikują Hadamarda.
2. `thm:l1-gateaux14`: norma jest 1-Lipschitzowska, zatem istniejący liniowy Gâteaux przechodzi w Hadamarda; wcześniej wykazany brak Frécheta zachowany. Wymiar nieskończony.
3. `ex:nonlinear-directional14`: dla t>0 iloraz to |a|+|b|, ciągły względem v; przeciwne kierunki (1,0),(-1,0) dają 1, nie jest to operator liniowy; dla niezerowego kierunku granice jednostronne różne. Nie można pomylić z definicją liniową.

## 3. Jeden wspólny S3/R3 (DK-01) — oddzielna kontrola

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| `rtpc:def:hadamard-directional` | PASS | PASS | Otwarta dziedzina, dopuszczalny iloraz, kwantyfikacja wszystkich ciągów, granica w normie F; dodatni i niezerowy parametr rozróżnione. |
| `rtpc:def:hadamard` | PASS | PASS | Operator w L(E,F), dla każdego h, jednoznaczność; nie obiecywano liniowości pochodnej tylko kierunkowej. |
| `rtpc:thm:hadamard-comparison` | PASS | PASS | Wspólny lokalny kontekst E,F,U; reszta określona na kuli, granice pełne, zerowe przyrosty; ciągłość w punkcie, nie w otoczeniu. |
| `rtpc:thm:hadamard-compact` | PASS | PASS | K niepusty zwarty normowo, supremum w rozszerzonej półosi, zakres t i v; wymiar skończony oraz E={0}. |
| `rtpc:prop:hadamard-lipschitz` | PASS | PASS | L≥0, wszystkie y,z z tego samego otoczenia W; ciągi i typy pochodnych określone, każda wersja osobno. |
| `rtpc:rem:hadamard-strict` | PASS | PASS | Zmienny kierunek, punkt i wartość Q jawne; norma na rzeczywistym l¹ i warunek współrzędnych; oddzielenie jednostronności od liniowości. |
| `rtpc:thm:hadamard-chain` | PASS | PASS | Otwarte U,V, f:U→V, g:V→G, b∈F, właściwa dziedzina g; operator złożony E→G. |
| Tekst ciągły sekcji | PASS | PASS | Kontekst ciało R, przestrzenie unormowane, Q_x i dziedzina, równoważność ciągowa i epsilon-delta, jednoznaczność; zmiana znaku i liniowość. |

## 4. Technika i formalizacja

Kontrole statyczne: 8 nowych etykiet (sekcja + 7 jednostek), brak duplikatów względem starego źródła RTPC-17; 9 różnych lokalnych celów `ref` znalezionych w aktualnym rozdziale, 2 cele atlasref odczytane w źródłach właścicieli, poprawne zagnieżdżenie środowisk. Zakresowo bez zmian makr, preambuły, aplikacji i nowych rysunków. Nie uruchomiono odrębnej kompilacji produkcyjnej ani resolvera, zgodnie z grupowaniem przewidzianym w etapie 09 (lokalny silnik jest dostępny, ale konfiguracja kpathsea nie rozpoznaje wymaganych pakietów; brak dowodu kompilacji). CI/PDF i resolver produkcyjny pozostają OPEN dla nowego bloba; merytoryczny odczyt nie jest formalnym E3/DG-01. Zachowano historyczne odbiory dla wcześniejszych blobów; nie przypisano im nowego źródła. Rejestry formalne uzupełnić po wspólnym odbiorze na zgodnych wejściach. Globalny S pozostaje OPEN.

**RTPC-28 — następnie:** różniczkowanie całki Bochnera względem parametru z otwartego zbioru przestrzeni Banacha: określoność operatora, mierzalność kierunków/operatorów, majoranta normy i kontrola reszty Frécheta. Potem uzgodniony zakres RTPC-18, wspólny zakresowy odbiór techniczny i formalizacja. Bez powtórnego audytu wcześniejszych rozdziałów.

### Uzupełnienie: automatyczne przebiegi push

Po zapisie źródła uruchomiły się automatyczne workflow (bez dodatkowego żądania). Odbiór logów:
- `50063241511`: historyczna regresja AF-14 faktycznie czyta kanoniczny RTPC-17. Dwa testy kontraktu miały stałe sprzed rozszerzenia (57 etykiet, 24 dowody); pozostałe 19/21 przeszły. Uzgodniono wszystkie liczniki z rzeczywistą deltą (65 etykiet, 28 dowodów, 29 ref/eqref/pageref/hyperref łącznie, poprzednio 16; 14 twierdzeń, 10 stwierdzeń, 10 definicji, 5 uwag). Dodano test jawnego kontraktu etykiet sekcji i dwóch atlasref. Bez wyłączenia lub osłabienia bramek. Commit `beb9c2fd65045d9fb8a8b338941b5d342b808d6f`. Lokalna kontrola trzech testów (środowiska, kontrakt Hadamarda, matematyka śródtekstowa w akapitach) 3/3 PASS. Automatyczny odbiór po korekcie: `50063757719` oraz `50063757827` w toku przy zapisie.
- `50063241843`: globalny skaner presnopu — pięć wystąpień w `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex`. Poza zakresem RTPC, do koordynatora DG/TD.
- `50063241626`: etap resolvera na źródłowym commicie zaraportował 0 nierozwiązanych, 0 niejednoznacznych i 0 wewnątrzskryptowych kolizji; 19817 zindeksowanych etykiet. Późniejszy globalny skan terminologii map zgłosił 4 nieoczekiwane wystąpienia, cały workflow FAIL. Nowa sekcja nie zawiera terminów chart/karta. Nie uznano całego przebiegu za formalny PASS. Wykorzystać ten wynik resolvera w końcowym rozliczeniu, jeśli wejścia pozostaną identyczne; po zmianach RTPC-28/18 rozliczyć faktyczne delty.
