# DA-09–12 — trzeci odczyt celowany i inwentaryzacja DK-01

Data 2026-12-09. Gałąź da-r3-s3-09-12-repair-20261209. Kontynuacja [raportu 02](2026-12-09-DA-09-12-R3-S3-targeted-repair-02.md). Historyczne odbiory M/E udokumentowane tamże na zgodnych blobach pierwotnych. Nie otwierano ponownie 12 czystych odczytów, nie przeliczano przykładów.

## Odczyt 17 otwartych grup

| Grupa | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| 09-03 | PASS | PASS | Przyporządkowanie stopni 4,6,12 do A4,S4,A5 jest jawne, a reprezentacja PV i algebraiczność rozwiązania ograniczone do V; cytowany zakres klasyfikacji zachowany. |
| 09-06 | PASS | PASS | Dla 1≤i<n przeskalowanie daje rekurencję; przy i=n wyraz z A_{n+1}=0, nie występuje (-1)!; dla i=0 mnożenie przez n!S daje dokładnie P_{-1}. Współczynnik T^{n+1} zgodny. Działa również n=1. |
| 09-08 | PASS | PASS | Moniczna część bezkwadratowa i regularny punkt całkowity zapewniają prosty pierwiastek i lokalny zarodek; układ afiniczny w p_j, przypadek d=0 zachowany. |
| 09-10 | PASS | PASS | w w domknięciu algebraicznym, m∈{4,5}, E_c zależne od pary potencjał/n, współczynniki zerowe poza zakresem. Historyczne rachunki bez zmian. |
| 10-02 | PASS | PASS | B_k wielomianem R, separant niezerowy w char. 0; indukcja zachowuje ograniczenie zmiennych. |
| 10-05 | PASS | PASS | Ewaluacja różniczkowa komutuje z D; zerowanie DA(a) wynika z A(a)=0, niezerowe mianowniki jawne. |
| 11-01 | otwarte | otwarte | Usunięto dwuznaczność singletonu i generowanego ideału przez S_a i jawne reguły. |
| 11-02 | otwarte | otwarte | Lemat o zerowym iloczynie poprawny dla przemiennego zredukowanego B, ale w drugim lemacie prawa strona wyglądała jak zbiór iloczynów, nie ideał. Wprowadzono U i {U}; poprawiono zastosowanie w dowodzie Ritta–Raudenbuscha. |
| 11-03 | PASS | PASS | h=0 daje R i {J,0}=J; n=0 i n>0 obsługiwane, dowód korzysta z radykalności R/J. |
| 11-04 | PASS | PASS | r>0, pierwsze ideały minimalne, charakterystyczne A_i i iloczyny H_i; zgodne z dowodem rozkładu oraz DA-10. |
| 11-05 | PASS | PASS | Lokalna zmiana R w przykładach jawna, derywacja Q zerowa, ogólny R w ostatnim przykładzie. Notacja generowania ma zachowane znaczenie. |
| 12-01 | otwarte | otwarte | Ewaluację przeniesiono przed definicje V_L i I_K; dopisano konwencję singletonu w V_E. |
| 12-02 | PASS | PASS | t formalne w ciele Q(t), Dt=1; m=1, p,q w Q[t], q≠0; wyliczenia i domknięcie zachowane. |
| 12-03 | otwarte | otwarte | Jawna topologia indukowana oraz jednoznaczność zbioru składowych; poprawiono odwołanie gramatyczne do ideałów składowych. |
| 12-04 | PASS | PASS | R→R/p→Frac(R/p) to ewaluacja w punkcie, jądro p; typ E i a ustalone. |
| 12-05 | otwarte | otwarte | Jawna ewaluacja R_z→L, kolejność definicji klasy [g], zakres i=1,…,n w dowodzie; podstawienie nadal wyznacza homomorfizm na ilorazach. |
| 12-06 | PASS | PASS | b∈X, 0∈Y; a↦a-b i c↦c+b są odwrotne, kierunki homomorfizmów zgodne. |

12/17 grup odczytanych czysto; 5/17 grup po 10 celowanych zamianach (4 w DA-11, 6 w DA-12) wymaga jednego odczytu. Łącznie 24/29 pierwotnych grup z lokalnym PASS. Nie są to liczniki pełnego DK-01. W grupie 11-02 odczyt pierwszego lematu czysty, drugiego jeszcze nie; licznik grup zachowuje ostrożniejszy status.

## Inwentaryzacja jednostek na aktualnych źródłach

Wyniki PASS poniżej wynikają z udokumentowanych odczytów grup, nie z automatycznej ekstrakcji. Jednostki oznaczone otwarte wymagają wyłącznie brakującego odczytu R3/S3 lub ostatniej korekty; nie oznacza to utraty historycznych E3/DG-01. Licznik obejmuje definicje, twierdzenia, lematy, wnioski, stwierdzenia, uwagi i przykłady, nie liczy osobno etykiet równań. Przy grupach obejmujących kilka jednostek zachowano rzeczywisty zakres. Odczytane grupy dotyczą tylko określonych sformułowań i ich odpowiednich dowodów; pełne pokrycie tekstu ciągłego nadal otwarte.

### DA-09 — 8c06f950bace38b5366dc7a0a04290200176bb3c

| Jednostka | Wiersze (z dowodem, jeśli bezpośrednio przylega) | R3 | S3 | Podstawa / brak |
|---|---|---|---|---|
| aa:def:kov3-infinity-order | 52–66 | PASS | PASS | lokalny odczyt grupy |
| aa:def:kov3-primitive | 68–88 | otwarte | otwarte | odczyt brakującego pokrycia |
| aa:tw:kov3-classification | 90–114 | PASS | PASS | lokalny odczyt grupy |
| aa:uw:kov3-classical | 116–140 | otwarte | otwarte | odczyt brakującego pokrycia |
| aa:tw:kov3-local-sets | 144–213 | PASS | PASS | lokalny odczyt grupy |
| aa:uw:kov3-sets-cited | 215–233 | otwarte | otwarte | odczyt brakującego pokrycia |
| aa:def:kov3-recurrence | 237–256 | PASS | PASS | lokalny odczyt grupy |
| aa:lem:kov3-transport | 268–333 | PASS | PASS | lokalny odczyt grupy |
| aa:lem:kov3-roots | 335–405 | PASS | PASS | lokalny odczyt grupy |
| aa:tw:kov3-algorithm | 407–567 | PASS | PASS | lokalny odczyt grupy |
| aa:lem:kov3-exponents | 569–620 | PASS | PASS | lokalny odczyt grupy |
| aa:prz:kov3-tetrahedral | 624–694 | PASS | PASS | lokalny odczyt grupy |
| aa:prz:kov3-octa-icosa | 696–824 | PASS | PASS | lokalny odczyt grupy |
| aa:prz:kov3-integer-sets | 826–848 | otwarte | otwarte | odczyt brakującego pokrycia |
| aa:prz:kov3-rational-degenerate | 850–869 | otwarte | otwarte | odczyt brakującego pokrycia |
| aa:prz:kov3-airy | 871–891 | otwarte | otwarte | odczyt brakującego pokrycia |

Tekst ciągły: wstęp i zakresy między jednostkami wymagają uzgodnienia z poprzednimi raportami; nie nadano zbiorczego PASS. Konstrukcje w dowodach poza odczytanymi grupami pozostają otwarte w zakresie brakującego DK-01, bez powtarzania ich matematycznych odbiorów.

### DA-10 — 82d2dd7cba2e6f314954775a06ee726e7f8a81c4

| Jednostka | Wiersze (z dowodem, jeśli bezpośrednio przylega) | R3 | S3 | Podstawa / brak |
|---|---|---|---|---|
| da:def:differential-ranking | 20–34 | PASS | PASS | lokalny odczyt grupy |
| da:def:leader-rank-initial | 36–57 | PASS | PASS | lokalny odczyt grupy |
| da:lem:multivariate-separant | 59–86 | PASS | PASS | lokalny odczyt grupy |
| da:ex:ranking-two-variables | 88–106 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:pseudodivision | 110–137 | PASS | PASS | lokalny odczyt grupy |
| da:ex:pseudodivision | 139–153 | PASS | PASS | lokalny odczyt grupy |
| da:def:differential-reduced | 157–168 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:lem:autoreduced-finite | 170–185 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:differential-reduction | 187–267 | PASS | PASS | lokalny odczyt grupy |
| da:ex:differential-reduction | 269–288 | PASS | PASS | lokalny odczyt grupy |
| da:ex:two-phase-reduction | 290–318 | PASS | PASS | lokalny odczyt grupy |
| da:def:autoreduced-rank | 322–336 | PASS | PASS | lokalny odczyt grupy |
| da:lem:minimal-autoreduced-rank | 338–359 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:def:characteristic-set | 361–369 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:characteristic-reduced-criterion | 371–414 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:cor:characteristic-initial-separant | 416–431 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:def:differential-saturation | 435–444 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:st:saturation-differential | 445–459 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:prime-characteristic-saturation | 461–488 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:cor:prime-remainder-test | 490–507 | PASS | PASS | lokalny odczyt grupy |
| da:ex:prime-characteristic-set | 509–555 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:ex:singular-saturation | 557–582 | PASS | PASS | lokalny odczyt grupy |
| da:ex:saturation-not-prime | 584–606 | PASS | PASS | lokalny odczyt grupy |

Tekst ciągły: wstęp i zakresy między jednostkami wymagają uzgodnienia z poprzednimi raportami; nie nadano zbiorczego PASS. Konstrukcje w dowodach poza odczytanymi grupami pozostają otwarte w zakresie brakującego DK-01, bez powtarzania ich matematycznych odbiorów.

### DA-11 — 10859380f039e560248053f9f3d108b0c6d3af4a

| Jednostka | Wiersze (z dowodem, jeśli bezpośrednio przylega) | R3 | S3 | Podstawa / brak |
|---|---|---|---|---|
| da:def:radical-differential-generation | 20–38 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| da:lem:radical-generation-finite-character | 43–66 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:ex:radical-vs-differential-generation | 68–83 | PASS | PASS | lokalny odczyt grupy |
| da:lem:zero-product-derivatives | 87–104 | PASS | PASS | lokalny odczyt grupy |
| da:lem:radical-intersection-products | 106–134 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| da:lem:radical-saturation-splitting | 136–161 | PASS | PASS | lokalny odczyt grupy |
| da:ex:radical-product-splitting | 163–178 | PASS | PASS | lokalny odczyt grupy |
| da:thm:ritt-raudenbusch | 182–244 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| (bez etykiety) | 246–252 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:ex:nonnoetherian-differential-ring | 254–263 | PASS | PASS | lokalny odczyt grupy |
| da:thm:radical-differential-prime-decomposition | 267–286 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:minimal-differential-primes | 288–321 | PASS | PASS | lokalny odczyt grupy |
| da:cor:radical-characteristic-decomposition | 323–348 | PASS | PASS | lokalny odczyt grupy |
| da:ex:two-constant-branches | 350–373 | PASS | PASS | lokalny odczyt grupy |
| da:ex:zero-ideal-decomposition | 375–386 | PASS | PASS | lokalny odczyt grupy |

Tekst ciągły: wstęp i zakresy między jednostkami wymagają uzgodnienia z poprzednimi raportami; nie nadano zbiorczego PASS. Konstrukcje w dowodach poza odczytanymi grupami pozostają otwarte w zakresie brakującego DK-01, bez powtarzania ich matematycznych odbiorów.

### DA-12 — 4c7bd34533f5f5f39fb8379bced3d10f80d168b2

| Jednostka | Wiersze (z dowodem, jeśli bezpośrednio przylega) | R3 | S3 | Podstawa / brak |
|---|---|---|---|---|
| da:def:kolchin-zero-set | 16–37 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| da:thm:kolchin-galois-connection | 39–65 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| da:ex:kolchin-extension-points | 67–85 | PASS | PASS | lokalny odczyt grupy |
| da:def:kolchin-topology | 89–93 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:kolchin-noetherian | 95–132 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:kolchin-closure | 134–147 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:ex:kolchin-single-point | 149–164 | PASS | PASS | lokalny odczyt grupy |
| da:def:kolchin-irreducible | 168–176 | PASS | PASS | lokalny odczyt grupy |
| da:thm:kolchin-irreducible-prime | 178–198 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:thm:kolchin-components | 200–247 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| da:ex:kolchin-two-points | 249–262 | PASS | PASS | lokalny odczyt grupy |
| da:thm:kolchin-generic-point | 266–291 | PASS | PASS | lokalny odczyt grupy |
| da:thm:kolchin-universal-zeros | 293–314 | otwarte | otwarte | odczyt brakującego pokrycia |
| da:ex:kolchin-no-base-zero | 316–328 | PASS | PASS | lokalny odczyt grupy |
| da:def:kolchin-coordinate-algebra | 332–348 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| da:thm:kolchin-morphism-pullback | 350–388 | otwarte | otwarte | po ostatniej korekcie / zastosowanie |
| da:ex:kolchin-translation-morphism | 390–408 | PASS | PASS | lokalny odczyt grupy |

Tekst ciągły: wstęp i zakresy między jednostkami wymagają uzgodnienia z poprzednimi raportami; nie nadano zbiorczego PASS. Konstrukcje w dowodach poza odczytanymi grupami pozostają otwarte w zakresie brakującego DK-01, bez powtarzania ich matematycznych odbiorów.

## Podsumowanie

49 jednostek teorii, 22 przykładów. Lokalnie pokryte w tej inwentaryzacji: 38; po ostatniej korekcie lub jej zastosowaniu: 8; brakujące uzgodnienie pokrycia: 25. Liczniki dotyczą jednostek formalnych; nie obejmują wszystkich konstrukcji tekstu ciągłego. Rejestry formalne, manifest, ITER6 i CI/PDF niezmienione. Następnie odczyt 5 ostatnich grup oraz uzupełnienie brakującego pokrycia na wskazanych jednostkach, bez ponawiania czystych odczytów.
