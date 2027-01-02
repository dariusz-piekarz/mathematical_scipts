# LIE-20 — pierwszy odczyt stabilizacyjny, z poprawką lokalną (09.12.2026)

Właściciel LIE-owner. Wejście 7717671175fc53d0d0a6dfad62634b8cc79e2040, poprawka 333fa16bb0c55bb987b6b448fa331f3dece2ca16, aktualny blob 07134a2859e018491ccb0571179d0ccdd07ca9d6. Zakres 33 grup teorii i 17 dowodów. Odczyt wykrył 2 braki S3 w jednej jednostce (lie:lem:levi-exp-product): definicja skończonego eksponentu następowała po pierwszym użyciu w tezie, a przejście od wielomianów jednej zmiennej do dwóch zmiennych nie miało jawnego rozszerzenia definicji. Przeniesiono definicję przed tezę; jawnie podano pierścień End_K(V)[u,t], jego nilpotentną podalgebrę N[u,t] oraz uzasadnienie skończoności eksponentu. Teza, rachunki i zastosowanie w dowodzie Malcewa bez zmiany. Porównanie całego starego i nowego tekstu potwierdza identyczność poza wskazanym lematem; etykiety, odsyłacze i numeracja wierszy zachowane. Początkowy konflikt 409 przy równoległym zapisie gałęzi rozwiązano przez ponowny odczyt (źródło i plan nie zmieniły się), następnie zapis.

## Odczyt jednostek formalnych

| Jednostka i zakres | Sprawdzenie | R3 | S3 | Czyste odczyty |
|---|---|---|---|---|
| lie:def:abelian-extension, w. 15–27 | Dokładność, zgodność działania i centralność są jawne; i jest iniekcją, p surjekcją. | PASS | PASS | 1/2 |
| lie:prop:extension-action, w. 31–53 | Podniesienia różnią się przez i(M); Jacobi daje reprezentację; centralność iff działanie zerowe. | PASS | PASS | 1/2 |
| lie:def:extension-equivalence-splitting, w. 55–60 | F zachowuje obie mapy, przekrój ma dziedzinę g i przeciwdziedzinę e. | PASS | PASS | 1/2 |
| lie:prop:extension-linear-section, w. 64–79 | T_s na M⊕g i argumenty jawne; pT_s=x; jedyność b przez iniekcję i. | PASS | PASS | 1/2 |
| lie:prop:extension-cocycle, w. 85–134 | Znak omega_s'−omega_s=d¹b; Jacobi i naprzemienność również w char. 2; argumenty i−1 na obrazie. | PASS | PASS | 1/2 |
| lie:prop:extension-from-cocycle, w. 136–165 | Współrzędna M: współczynniki m,n,l kasują się przez tożsamość modułu, reszta to d²omega. s0 ma kocykl omega. | PASS | PASS | 1/2 |
| lie:thm:abelian-extension-classification, w. 167–198 | T_s izomorfizm nad jądrem i ilorazem, eta=omega+d¹b daje T_{s_b}; przekrój s−i b dla klasy zerowej. | PASS | PASS | 1/2 |
| lie:def:abelian-semidirect-product, w. 200–207 | Iloczyn półprosty ma zerowy kocykl, czynnik idealny po lewej. | PASS | PASS | 1/2 |
| lie:cor:extension-split-central, w. 209–215 | Trywialne działanie daje zerowe nawiasy mieszane; klasa zerowa dokładnie rozszczepiona. | PASS | PASS | 1/2 |
| lie:lem:casimir-two-cocycle, w. 223–283 | Sprawdzono znaki d²omega(v_i,x,y): człony omega([x,v_i],y) i −omega([y,v_i],x) znoszą się z komutatorami; d^n dla (h,V), zakres i,j jawny. | PASS | PASS | 1/2 |
| lie:thm:whitehead-two, w. 285–406 | Derywacja D przez Killinga, b=−kappa(a,·); c≠0 dzięki dim l>0 w char. 0; Weyl i rozwiązanie układu nad K. Kwantyfikacja omega_L jawna. | PASS | PASS | 1/2 |
| lie:cor:whitehead-one-descent, w. 408–416 | f_L jest kocyklem, liniowy układ dla m rozwiązywalny nad K; skończoność i półprostota zachowane. | PASS | PASS | 1/2 |
| lie:lem:radical-solvable-quotient, w. 422–433 | Rozwiązalny przeciwobraz radykału ilorazu daje drugą inkluzję. | PASS | PASS | 1/2 |
| lie:lem:abelian-ideal-in-radical, w. 435–448 | Każdy wyraz r^(j) jest ideałem g dzięki Jacobiemu; ostatni niezerowy wyraz abelowy. | PASS | PASS | 1/2 |
| lie:def:levi-subalgebra, w. 450–458 | Warunek sumy prostej przestrzeni, bez żądania ideału dla s. | PASS | PASS | 1/2 |
| lie:thm:levi-decomposition, w. 462–510 | Indukcja zmniejsza wymiar przez a≠0; h=q⁻¹(sbar), H²(b,a)=0; przecięcie z r zerowe przez iniekcję q|s. | PASS | PASS | 1/2 |
| lie:prop:levi-semidirect-product, w. 512–546 | D_v to derywacja r; nawias na sumie przeniesiony przez T; mieszany znak minus zgodny. | PASS | PASS | 1/2 |
| lie:lem:levi-nilpotent-operators, w. 558–609 | Stałość wielomianu charakterystycznego w L[[t]][X], brak dzielników zera; współczynnik t daje λ([x,y])=0; d-krotny iloczyn zerowy. | PASS | PASS | 1/2 |
| lie:lem:nilpotent-derivation-exp, w. 611–634 | Skończone sumy, identyczność i odwrotność, dwumianowa reguła iterowanej derywacji. | PASS | PASS | 1/2 |
| lie:lem:levi-exp-product, w. 636–703 | Rachunek formalnego logarytmu i równania ∂uF=Z'+[Z,F] poprawny; wykryto dwa defekty S3, naprawiono; czysty odczyt otwarty. | PASS | defekt; poprawiono, czysty odczyt otwarty | 0/2 |
| lie:thm:levi-malcev-conjugacy, w. 705–765 | f=t2−t1 jest 1-kocyklem, m można wybrać w [s1',a], exp(ad_{−m})t1=t2; złożenie przez lemat o eksponentach; jego teza niezmieniona. | PASS | PASS | 1/2 |

## Odczyt tekstu ciągłego

| Grupa | Sprawdzenie | R3 | S3 | Czyste odczyty |
|---|---|---|---|---|
| 1.1, w. 5–14 | K dowolne, oba wymiary dowolne; moduł a abelowa algebra rozróżnione. | PASS | PASS | 1/2 |
| 1.2, w. 28–30 | Odwrotność i^{-1} określona na obrazie przed użyciem; iloraz i ideał. | PASS | PASS | 1/2 |
| 1.3, w. 61–63 | Równoważność oraz przenoszenie przekroju przez F. | PASS | PASS | 1/2 |
| 2.1, w. 81–84 | Oznaczenia CE i skróty H², Z², B² zgodne z 19. | PASS | PASS | 1/2 |
| 2.2, w. 216–218 | Przypadki zerowe i ograniczenie do abelowego jądra. | PASS | PASS | 1/2 |
| 3.1, w. 219–222 | K char. 0 i skończone wymiary, lemat z osobnym zakresem. | PASS | PASS | 1/2 |
| 4.1, w. 418–421 | Od tej sekcji g nie musi być półprosta, r=rad(g). | PASS | PASS | 1/2 |
| 4.2, w. 459–461 | Rzut ograniczony do s izomorfizm iff dopełnienie. | PASS | PASS | 1/2 |
| 4.3, w. 547–553 | Ideałowość s iff zerowy nawias mieszany; semidirect a suma prosta. | PASS | PASS | 1/2 |
| 5.1, w. 554–557 | ad_z zdefiniowany przed użyciem; eksponenty dopiero po uzasadnieniu. | PASS | PASS | 1/2 |
| 5.2, w. 766–768 | Sprzężoność nie oznacza dosłownej równości. | PASS | PASS | 1/2 |
| 6.1, w. 769–808 | Powrót do dowolnego K jawny; ponowne ograniczenie dla Whiteheada; skróty H^j przed schematami. | PASS | PASS | 1/2 |

## Wynik

Pierwszy czysty odczyt 32/33 grup i 16/17 dowodów; jednostka z poprawką 0/2, R3 bez nowych defektów (33/33), S3 czyste 32/33. Nie zalicza się poprawianej jednostce odczytu czystego ani formalnego DK-01. Pozostałe jednostki zachowują 1/2, bo ich tekst i tezy zależności pozostają niezmienione. Następnie odrębny czysty odczyt zmienionego lematu (teza i dowód), potem druga stabilizacja całego zakresu i sceptyczny odbiór.

Kontrola źródłowa 23 etykiet, 51/51 różnych celów odsyłaczy i zbilansowane środowiska PASS. LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-03 62c47b460862349d6fae32fa07697839883cb791, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b: 4/4 zgodne. Brak globalnego resolvera, P2, CI/PDF, aktywacji i formalnych awansów. Pełny skan historii Git pozostaje otwarty.
