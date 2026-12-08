# DA-01–02 — stabilizacja; DA-03 — pełny odczyt kompletności

Stan odczytu 712d314c1580c107cbcf6a33c89b46da1e6e7fbf; naprawy źródeł 8f43e7cf8214f6f8adbd8b663b1e5d488f714cb5, w tym zapisie dodatkowa korekta składni twierdzenia Liouville'a. Gałąź da-r3-s3-01-04-repair-20261208. Bloby przed ostatnią korektą składni: 01: d6c67347c7ab493655822caf1e7cd093828d1b2e; 02: 2d158d76aa3a9805ba57cb8143b8fefa3232db3b; 03: 55b99530f0ba719e078864683757c784405b9b30; 04: a05895f544ecd04220ee6bd3e0de4f0fd9c250dd. Odczytano AGENTS, DK-01, plan i rejestry. Nie przyznano formalnego PASS.

## DA-01 — rewalidacja dwóch jednostek
| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| aa:st:differential-field-rules | PASS lokalny | PASS lokalny | niezerowe liczby całkowite mają odwrotności w char 0, D(1)=0, D(a^-1) dla a≠0; przypadek n=0 poprawny |
| da:tw:transcendence-basis-derivation | PASS lokalny | PASS lokalny | delta:K[B]→L i F→L, wzór ilorazowy działa w L, rozdzielczy wielomian minimalny wymusza wartość D; każde dwa elementy należą do wspólnego skończonego podrozszerzenia |

Bez zmian DA-01. Lokalny pierwszy czysty odczyt 2/2; drugi i sceptyczny odbiór oraz uzgodnienie zależności pozostają otwarte.

## DA-02 — odczyt jednostek z poprzednich napraw
Korekta ewidencyjna: poprzedni raport wymieniał 13 (nie 12) jednostek z defektem S3. Nie jest to nowa jednostka audytowa; skorygowano licznik na podstawie tabeli.
| Jednostka | R3 | S3 | Ustalenie |
|---|---|---|---|
| da:ex:polynomial-derivation | PASS lokalny | defekt | jawnie przypadek n=0 |
| da:thm:differential-ideal-quotient | PASS lokalny | PASS lokalny | przypadek I=R, typy i rzutowanie, generowanie dla A także pustego |
| da:thm:differential-radical | PASS lokalny | PASS lokalny | n,m całkowite, iteracje, odwracalność n! |
| da:ex:radical-positive-characteristic | PASS lokalny | PASS lokalny | q∈F_p[x] |
| da:def:differential-polynomial | PASS lokalny | PASS lokalny | zakres i,j, istnienie i jedyność w następnym wyniku |
| da:thm:differential-polynomial-universal | PASS lokalny | defekt | jawne e,f∈N_0 w regule formalnej pochodnej |
| tekst o podstawianiu | PASS lokalny | PASS lokalny | (K,D), m, (L,D_L), punkt i homomorfizm |
| da:ex:differential-polynomial-eval | PASS lokalny | defekt | jawny alias K{y} w lokalnym kontekście |
| definicje rzędu i separantu | PASS lokalny | PASS lokalny | stopień tylko dla niestałych, współczynniki w odpowiednim pierścieniu, r=0 |
| da:ex:separant | PASS lokalny | PASS lokalny | a∈K, L=K, niezerowy wielomian nie musi mieć niezerowej wartości |
| tekst o rozwiązaniach | PASS lokalny | PASS lokalny | typy ciał i P, zbiór rozwiązań |
| da:st:differential-evaluation-kernel | PASS lokalny | PASS lokalny | n≥1, P w pierwiastniku, brak dzielników zera |
| da:ex:linear-differential-equation | PASS lokalny | defekt | alias K{y}, zdefiniowany przed użyciem |

9/13 czysty odczyt lokalny, 4/13 z korektami. Rachunki historyczne zachowane; odrębny czysty odczyt czterech jednostek i uzgodnienie zależności otwarte.

## DA-03 — brakujące pokrycie
Odczytano źródło 522 wiersze na blobie 45dbbb33fb3f204d5ca88c4f416226550cf99e45. Jednostki wcześniej odczytane zachowują dowody w zakresie zgodnych źródeł.
| Jednostka / wiersze | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp 7–15 | PASS lokalny | PASS lokalny | motywacja i wcześniejsze narzędzia |
| aa:def:liouville-form 19–42 | PASS lokalny | defekt | n całkowite, typy elementów |
| tekst 44–50 | PASS lokalny | defekt | logarytmy w interpretacji analitycznej, nie dowolnym ciele |
| aa:prz:liouville-rational 52–67 | PASS lokalny | defekt | lokalny dysk poza ±i |
| aa:def:liouville-polynomial-part 71–99 | zachowany | zachowany | wcześniejszy odczyt |
| aa:lem:liouville-polynomial-parts 101–153 | zachowany | zachowany | wcześniejszy odczyt |
| aa:uw:liouville-negative-powers 155–164 | PASS lokalny | defekt | jawnie przypadek E poprzedniego lematu |
| tekst 168–172 | PASS lokalny | defekt | F,L,D,C_F i współczynniki |
| aa:lem:liouville-algebraic-descent 174–202 | PASS lokalny | defekt | n,j, jedyne przedłużenie, ślad i norma, n=0 |
| aa:lem:liouville-log-descent 204–252 | PASS lokalny | defekt | struktura F(t), C, n,j,p_j,q_j,p_k; m=0,1,≥2 |
| aa:lem:liouville-exp-descent 254–292 | PASS lokalny | defekt | przedłużenie D, C, typy, indeksy i P=0 |
| aa:tw:liouville-elementary-integration 296–374 | PASS lokalny | defekt | n, generatory, warunki u,v, etapy j, przestępny w_j i D na E_j; n=0 i r=0 |
| aa:uw:liouville-scope 376–389 | PASS lokalny | PASS lokalny | jawny zakres bez nowych stałych |
| aa:prz:liouville-norm-sqrt 393–421 | zachowany | zachowany | wcześniejszy odczyt |
| aa:prz:liouville-log-step 423–443 | zachowany | zachowany | wcześniejszy odczyt |
| aa:prz:liouville-exp-step 445–462 | PASS lokalny | defekt | generator, D, stopień względem t |
| aa:prz:liouville-new-constants 464–475 | PASS lokalny | defekt | generator, D, p_m,m,C |
| aa:prz:liouville-nonclosed-constants 477–504 | PASS lokalny | PASS lokalny | reszty całkowite pochodnych logarytmicznych, współczynniki wymierne, kontrast Q(i) |
| tekst 508–521 | PASS lokalny | defekt | typy K,D,f,u_j,c_j, n i brak nowych stałych |

12 jednostek z defektem S3 (w tym tekst ciągły), 26 zamian i jedna dodatkowa korekta składni. Nie dodano wyników lub przykładów. Zachowano etykiety, środowiska i cele odsyłaczy; dodano wskazania do istniejących definicji i lematu. Pełny resolver i rewalidacja zależności pozostają otwarte; nie wykonano CI/PDF, nie zmieniono manifestu ani rejestrów globalnych. Formalne DK-01/E3/DG-01 nadal otwarte; bez scalania z ITER6. DA-13 pozostaje odroczony.
