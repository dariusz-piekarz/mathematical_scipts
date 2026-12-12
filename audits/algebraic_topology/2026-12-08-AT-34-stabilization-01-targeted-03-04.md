# AT-34 — ukierunkowany odbiór pierwszej stabilizacji sekcji 3–4

Właściciel AT-34, gałąź at-34-draft-staging, wyłącznie sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex. Wejście a57204dbc9a09095631a5c2727aadc24c1ec4b9f, blob 3b95974cdb7154de2af3c7aed2ab76e0d9ccc2c1. Aktualny ITER6 4b5d4e4dc9755e4a64771481bf97a41472ebbf8b: brak równoległego AT-34 w sprawdzanych ścieżkach; niezmienione AGENTS.md i dokumenty DK-01/pilotażu, bloby AA-06, AA-15, KAT-23, KAT-24, AT-13, AT-33. Przypięto poprzedni raport i plan. Nie powtarzano pełnego odczytu właścicieli ani sekcji 1–2. Porównanie z blobem 972d823fcd9c7badd72940ee08f51aa47efbe8d7 potwierdziło dokładnie dziesięć zmienionych jednostek oraz identyczność U16. Kontekst U16 po poprawce sformułowania U15 zachowuje sens klasyfikacji rozszerzeń grup; zależność do KAT-24 niezmieniona.

## Odczyt jednostek
ID | Linie | Jednostka | R3 | S3 | Rodzaj odbioru | Uzasadnienie
---|---|---|---|---|---|---|---
U13 | 422–488 | Abelianizacja i H¹ | PASS | PASS | czysty 1. odczyt | Rachunek d₁,d₂ oraz δ¹ poprawny; iloraz określony jako grupa funkcji modulo podgrupę; naturalność w G.
U14 | 490–520 | Rozszerzenia | PASS | PASS | czysty 1. odczyt | Trójka (E,i,p), dokładność, zadane działanie, niezależność podniesienia i relacja równoważności określone.
U15 | 522–644 | Klasyfikacja H² | PASS | PASS | czysty 1. odczyt | Ustalone G,M; przekrój, normalizacja, cocykl, zmiana przekroju, łączność i odwrotności w E_c; oba kierunki równoważności poprawne.
U16 | 646–656 | Rozgraniczenie Ext¹ | PASS | PASS | zachowany | Zachowano wcześniejszy czysty odczyt; tekst i znaczenie zależności U15 bez zmian.
U17 | 658–734 | Iloczyn kubkowy | PASS | PASS | czysty 1. odczyt | Ekwiwariantne parowanie i zakresy p,q,j jawne; oba składniki w punkcie rozdzielenia anulują się. Przypadki p=0, q=0 i oba zerowe sprawdzone; przejście modulo kobrzegi poprawne.
U18 | 736–768 | Pierścień kohomologii | PASS | PASS | czysty 1. odczyt | A jako moduł addytywny, działanie zachowuje jedynkę, iloczyn ekwiwariantny; zakresy krotki i prefiksów jawne; oba nawiasowania dają ten sam iloczyn.
U19 | 769–818 | Grupa nieskończona cykliczna | PASS | PASS | czysty 1. odczyt | R Laurent, jądro augmentacji, injektywność, lewa i prawa rezolucja, kierunki różniczek; typ operatora t-1 i izomorfizmy poprawne.
U20 | 820–890 | Grupa skończona cykliczna | PASS | PASS | czysty 1. odczyt | D,N jako operatory, DN=ND=0, ker D=im N, ker N=DR; m=1, obie parzystości oraz stopień zero poprawne.
U21 | 892–916 | Współczynniki trywialne | PASS | PASS | R3/S3; 1+1 otwarte | G,t,m,D,N odziedziczone przez jawny odsyłacz; rachunek dla Z i m=1 zgodny z U20. Oceniono kompletność; niezależna ścieżka rachunku 1+1 pozostaje otwarta.
U22 | 918–1019 | Uśrednianie | PASS | PASS | czysty 1. odczyt | λ jest R-liniowe; mapy niezmienników i koinwariantów odwrotne; K_n i T_n mają poprawne stopnie, ekwiwariantność, równoważenie, tożsamości kontrakcji.
U23 | 1021–1037 | Hipotezy uśredniania | PASS | PASS | czysty 1. odczyt | G skończona, ciało k, M z liniowym działaniem; warunek charakterystyki i kontrast z Z dla grupy cyklicznej poprawne.

Dziesięć jednostek ponownie odczytanych po poprawkach, bez dalszej zmiany TeX. Z tego dziewięć to jednostki teorii; U21 to rachunek, którego kryteria kompletności sprawdzono tutaj, nie zaliczając niezależnego odbioru 1+1. U16 zachowana, nie liczona jako nowy odczyt. W sekcjach 1–4 22 jednostki teorii po pierwszym odczycie, w tym U12 z otwartą zależnością od sekcji 7, oraz 1 rachunek U21 z osobną ścieżką. Nie przypisujemy tych wyników drugiej stabilizacji ani formalnego DG-01.

## Kontrola pomocnicza
W kodzie JS sprawdzono regułę Leibniza dla S3 działającej przez permutację współrzędnych na pierścieniu (F5)^3, mnożenie współrzędne, p,q=0,1,2, trzy deterministyczne pary kołańcuchów na każdej parze stopni i wszystkie krotki długości p+q+1. Wynik: 33282/33282 zgodnych wartości wektorowych. Test skończony nie zastępuje dowodu ogólnego. Nie jest wykonaniem narzędzi repozytorium ani CI.

Brak zmian źródła, brak formalnego manifestu P2 i CLI, CI/PDF, integracji i statusów rejestrowych. Następnie pierwszy odczyt stabilizacyjny sekcji 5–6 (w szczególności typy funktorów, mapy transferu, kompleksy podwójne i hipotezy LHS). DK-01 całego rozdziału i niezależny odbiór rachunków nadal otwarte.
