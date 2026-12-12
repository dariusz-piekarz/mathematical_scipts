# DA-01 — stabilizacja dodatkowych napraw; DA-02 — odczyt DK-01

Odczyt źródeł na 73a9d8a80fc8d4388cafe9b388e394fb190f1608, korekty w c15786315b922ee697eb687d7cf46e959c61a758. Gałąź przygotowawcza da-r3-s3-01-04-repair-20261208. Bloby po korektach: 01: d6c67347c7ab493655822caf1e7cd093828d1b2e; 02: 60e7c05fa370dc36a2c387477c0dcdf9490b571c; 03: 45dbbb33fb3f204d5ca88c4f416226550cf99e45; 04: a05895f544ecd04220ee6bd3e0de4f0fd9c250dd.

## DA-01 — odczyt 10 jednostek dodatkowo naprawionych

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | rola f,F,D określona na poziomie motywacji |
| aa:st:differential-field-rules | defekt | defekt | odwrotność tylko niezerowej liczby całkowitej, nie zera; poprawiono |
| aa:prz:differential-rational-field | PASS lokalny | PASS lokalny | x przestępny, formalna pochodna i iloraz, niezależność reprezentacji, przypadek P=0 osobno |
| aa:prz:zero-derivation-and-positive-characteristic | PASS lokalny | korekta językowa | element alpha w domknięciu K, p pierwsza, reguła Leibniza prowadzi do 1=0 |
| akapit o różnicy funkcji pierwotnych | PASS lokalny | PASS lokalny | f,F,G∈L, addytywność, stałe |
| aa:tw:algebraic-derivation-extension | PASS lokalny | korekta językowa | poprawiono składnię warunku o m_alpha^D; rozdzielczość i wzór niezmienione |
| da:tw:transcendence-basis-derivation | defekt szczegółowości | defekt | jawnie przedłużono delta:K[B]→L na K(B), wskazano że dowód ilorazu działa dla wartości w L |
| aa:tw:differential-trace-norm | PASS lokalny | PASS lokalny | domknięcie zawiera L, zanurzenia K-liniowe, normy niezerowe |
| aa:prz:new-constant-obstruction | PASS lokalny | PASS lokalny | t przestępny, t-x stała spoza K |
| aa:uw:elementary-versus-liouvillian | PASS lokalny | PASS lokalny | zakres j i typy theta_j,u,a jawne |

6/10 bez zmian, 2/10 z istotną korektą, 2/10 tylko językowe (nie zmieniają matematyki). Dla dwóch istotnie poprawionych jednostek nie zaliczać czystej stabilizacji. Oceny są lokalne; odrębna rewalidacja zależności pozostaje otwarta. Bez ponawiania historycznych rachunków.

## DA-02 — pozostały zakres DK-01

Odczyt całego pliku 428 wierszy (stan 73a9d8a); da:ex:differential-ideal i da:st:differential-localization były już objęte wcześniejszym odczytem. Odczytano odpowiednie definicje AA-09, AA-11, AA-12 na blobach ee2571b14268c5b02146afc91da7cea83eb03fa7, 2f2acd42686a863c26294c0dcdf44ccad76a0954, 3b434de8c555b8ed7c86141e4f25947a94a77f74. Konwencja AA dopuszcza pierścień zerowy; nie ograniczać ilorazu do ideałów właściwych.

| Jednostka / wiersze w stanie odczytu | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp 6–14 | PASS lokalny | PASS lokalny | kontekst i import AA |
| da:def:differential-ring i tekst 17–33 | PASS lokalny | PASS lokalny | derywacja, stałe, homomorfizm, podpierścień |
| da:ex:polynomial-derivation 35–43 | PASS lokalny | defekt | R, x, n, współczynniki, zmiana R |
| da:def:differential-ideal 46–57 | PASS lokalny | PASS lokalny | przecięcie niepustej rodziny, A także puste |
| da:thm:differential-ideal-quotient 59–96 | PASS lokalny | defekt | typy homomorfizmu, r,a,j, D na ilorazie, I=R |
| da:ex:differential-ideal 98–111 | zachowany odczyt | zachowany odczyt | bez zmian |
| da:thm:differential-radical 114–149 | PASS lokalny | defekt | n i m całkowite, iteracje; Q-algebra zapewnia odwracalność n! |
| da:ex:radical-positive-characteristic 151–160 | PASS lokalny | defekt | q∈F_p[x] |
| da:st:differential-localization 162–201 | zachowany odczyt | zachowany odczyt | bez zmian |
| da:def:differential-polynomial 204–221 | PASS lokalny | defekt | kwantyfikacja i,j i zapowiedź istnienia derywacji |
| da:thm:differential-polynomial-universal 223–273 | PASS lokalny | defekt | D_A, typ P, c,e,M w definicji pochodnej; przypadek e=0 |
| tekst o podstawianiu 275–282 | PASS lokalny | defekt | jawny kontekst (K,D), m, (L,D_L) |
| da:ex:differential-polynomial-eval 284–293 | PASS lokalny | defekt | P∈K{y}, a∈K i L=K, indeksy |
| definicje rzędu i separantu 295–306 | PASS lokalny | defekt | K charakterystyki 0, m=1, dziedzina stopnia i pierścień współczynników, przypadek r=0 |
| da:thm:separant-highest-derivative 308–344 | PASS lokalny | PASS lokalny warunkowy | niezerowość separantu, indukcja i pusta suma, korzysta z doprecyzowanego kontekstu sekcji |
| da:ex:separant 346–358 | PASS lokalny | defekt | P∈K{y}, a∈K, L=K |
| tekst o rozwiązaniach 360–371 | PASS lokalny | defekt | (K,D),(L,D_L), m, dziedzina P |
| da:st:differential-evaluation-kernel 372–389 | PASS lokalny | defekt | jawne P∈sqrt([A]), n≥1; przypadek A pusty dopuszczony |
| da:ex:linear-differential-equation 390–427 | PASS lokalny | defekt | K,D,P, indeksy i współczynniki derywacji K[t] |

25 lokalnych zamian w DA-02, 4 w DA-01. Automatyczne porównanie sekwencji etykiet i środowisk oraz zachowania wcześniejszych celów ref/eqref PASS dla 2/2 zmienionych źródeł. Dodano jeden odsyłacz do istniejącej definicji wielomianu różniczkowego. Nie wykonano pełnego resolvera, CI, PDF, aktualizacji manifestu i rejestrów ani scalania. Nie przyznano formalnego DK-01/E3/DG-01. DA-02 wymaga pierwszego czystego odczytu 12 naprawionych jednostek i uzgodnienia zależności, DA-01 odrębnego odczytu dwóch istotnie zmienionych jednostek. DA-13 pozostaje odroczony.
