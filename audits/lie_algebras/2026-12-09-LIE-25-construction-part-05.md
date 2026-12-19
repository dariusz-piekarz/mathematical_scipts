# LIE-25 — tworzenie grupy 5 i domknięcie szkicu (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Commit źródłowy 8df99b35c982ecc066d8f2152da98e3f7220646e, blob 308f84c9be1a07a57362f933a4c30155fa86f323. Grupy 1–4 zachowane bajtowo (poprzedni blob e6a05a446e6fe34ed6a00f85ff0c7940f090c588). Odczyt AGENTS.md, standardów, planu, rejestrów i raportu przeglądu; zgodność źródeł i bezpośrednich zależności sprawdzona przed zapisem.

## Kontrola R3/S3 przy tworzeniu

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst sekcji | Oddzielono ogólną konstrukcję od kryteriów symetryzowalnych i nierozkładalnych | A, r, g, Q, Delta, dodatni symetryzator i graf |
| lie:lem:kac-moody-symmetrizer-unique | Dowód przez ilorazy na krawędziach i spójność, przypadek n=1, niezależność typu | Jawne macierze D,D' i skalar c>0 |
| lie:def:kac-moody-matrix-types i komentarz | Rozłączność i zupełność trzech typów w oznaczonym zakresie, przypadek nieokreślony ma wartości obu znaków | Rzeczywista forma, jądro, ograniczenie do nierozkładalnych symetryzowalnych A |
| lie:prop:kac-moody-symmetric-form | Macierz Grama, jawny wzór odbicia i rachunek niezmienniczości bez założenia dodatniej określoności | Rzeczywista rozpiętość kraty, forma dwuliniowa, nie mylić z iloczynem skalarnym |
| lie:thm:kac-moody-finite-dimension | Zstępowanie wysokości, wykluczenie wielokrotności prostych korzeni z wolnej algebry, ograniczenie całkowitych współczynników, rozkład na składowe, uśrednianie iloczynu skalarnego po skończonej grupie ograniczeń; odwrotny kierunek nie zakłada symetryzowalności | Rozróżnienie grupy W(A) na h* i jej obrazu na rzeczywistej rozpiętości kraty; jawne normy i współrzędne |
| lie:thm:kac-moody-finite-serre-agreement | Pełny rząd, istnienie układu korzeni z wcześniejszej klasyfikacji (także dla bloków), zgodność prezentacji, każdy niezerowy ideał przecina H przez proste składniki, jądro sigma zerowe | Oddzielne algebry s(A), s_h(A), g(A), generatory i toralna H |
| lie:thm:kac-moody-affine-kernel | Moduły współrzędnych nie zwiększają formy; zerowanie formy daje jądro; propagacja zer przez spójność; jednowymiarowość; rząd nad Q,R,C; pierwotność i jednoznaczność przez Bézouta | Jądra nad R,Q,Z, kolumny a,b,q, NWD |
| lie:cor:kac-moody-affine-null-lattice | Delta jest niezerowym elementem kraty, ustalanym przez W; opis całkowitego jądra i jądra formy; nieskończony wymiar, wymiar h i centrum | Rozróżnienie delta w h* i centrum w h, A oraz A^T; nie twierdzi, że delta jest korzeniem bez osobnego dowodu |
| Uwaga końcowa | Nieskończony wymiar w typie nieokreślonym, bez nieuprawnionego przenoszenia corank=1 | Zakres LIE-26: realizacje pętlowe i afiniczne |

Kontrola przy pisaniu, nie odrębna stabilizacja ani formalna DK-01. Grupa 5: 1 definicja, 6 dowodów, 920 dodatkowych wierszy. Łącznie 3177 wierszy, 30 dowodów, 45 etykiet, 58 różnych celów ref. Etykiety: 3: \label{lie:ch:kac-moody}; 30: \label{lie:sec:cartan-realization}; 33: \label{lie:def:cartan-realization}; 67: \label{lie:lem:cartan-realization-dimension}; 117: \label{lie:thm:cartan-realization-exists}; 174: \label{lie:thm:cartan-realization-unique}; 282: \label{lie:def:kac-moody-root-lattice}; 322: \label{lie:sec:kac-moody-preliminary}; 338: \label{lie:def:kac-moody-preliminary}; 392: \label{lie:prop:kac-moody-preliminary-universal}; 462: \label{lie:prop:kac-moody-sign-involution}; 519: \label{lie:thm:kac-moody-preliminary-triangular}; 645: \label{lie:thm:kac-moody-preliminary-tensor-module}; 777: \label{lie:thm:kac-moody-preliminary-free-parts}; 878: \label{lie:cor:kac-moody-preliminary-weights}; 964: \label{lie:sec:kac-moody-quotient}; 980: \label{lie:lem:kac-moody-ideals-graded}; 1075: \label{lie:thm:kac-moody-largest-ideal}; 1138: \label{lie:def:kac-moody-algebra}; 1152: \label{lie:thm:kac-moody-quotient-structure}; 1290: \label{lie:lem:kac-moody-serre-commutators}; 1390: \label{lie:thm:kac-moody-serre-relations}; 1508: \label{lie:def:kac-moody-serre-quotient}; 1544: \label{lie:cor:kac-moody-serre-surjection}; 1608: \label{lie:sec:kac-moody-roots-weyl}; 1629: \label{lie:def:kac-moody-root-space}; 1650: \label{lie:thm:kac-moody-root-decomposition}; 1753: \label{lie:thm:kac-moody-center}; 1827: \label{lie:def:kac-moody-weyl-group}; 1850: \label{lie:prop:kac-moody-simple-reflections}; 1905: \label{lie:lem:kac-moody-locally-nilpotent}; 1957: \label{lie:prop:kac-moody-local-exponential}; 2025: \label{lie:thm:kac-moody-simple-ad-nilpotent}; 2072: \label{lie:thm:kac-moody-weyl-automorphisms}; 2178: \label{lie:cor:kac-moody-weyl-invariance}; 2204: \label{lie:def:kac-moody-real-imaginary-roots}; 2218: \label{lie:cor:kac-moody-real-root-multiplicity}; 2260: \label{lie:sec:kac-moody-types}; 2293: \label{lie:lem:kac-moody-symmetrizer-unique}; 2333: \label{lie:def:kac-moody-matrix-types}; 2394: \label{lie:prop:kac-moody-symmetric-form}; 2468: \label{lie:thm:kac-moody-finite-dimension}; 2679: \label{lie:thm:kac-moody-finite-serre-agreement}; 2897: \label{lie:thm:kac-moody-affine-kernel}; 3070: \label{lie:cor:kac-moody-affine-null-lattice}.

## Zależności i kontrola techniczna

- LIE-01: 00d7ba943406312085218c36b25ec1664bbd7e42 (właściciel typu skończonego i klasyfikacji diagramów, realizacje skończonych układów).
- LIE-02: 185d0df723aa0fea74bfe9782bbe824f105e7e2c.
- LIE-06: 503dadfefe755b62e34237a834c4329ce44ce1f1 (rozkład na proste ideały).
- LIE-07: 43dbbf00fe7400f236690ebd5f09f913117a61dd (prezentacja i istnienie skończonej półprostej algebry).
- LIE-24: 3734c30e487ae00a694d1b50faf1248debc34ab4 (gradacja wielostopniowa; zależność szkicowa).

5/5 kontrolowanych zależności zgodnych z przeglądem. 58/58 różnych celów ref istnieje w szkicu lub odczytanych źródłach. Stos środowisk i lokalna unikatowość etykiet PASS. Nie dodano przykładów. Pełny resolver i skan archiwów otwarte, brak wykonawczego checkoutu i P2. Bez aktywacji, formalnych E3/DG-01/DK-01, zmian rejestrów produkcyjnych i manifestów, CI/PDF.

## Punkt wznowienia

5/5 grup napisanych w LIE-25. Pokrycie ukończonego materiału 25/27, odbiór matematyczny 24/27 według planu. Nie zalicza się Gabbera–Kaca, pełnej klasyfikacji afinicznej, dowodu że delta jest korzeniem, teorii reprezentacji i wzoru Weyla–Kaca jako napisanych wyników. Zakres zgodny z przeglądem. Następnie pierwszy audyt naprawczy całego LIE-25, R3/S3 osobno dla wszystkich jednostek i tekstu ciągłego, z kontrolą zależności i terminologii; następnie dwie czyste stabilizacje i sceptyczny odbiór. Integracja LIE-18–24 odrębnie.
