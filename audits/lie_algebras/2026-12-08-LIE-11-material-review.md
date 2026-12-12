# LIE-11 — przegląd materiałowy (08.12.2026)

Odczyt 1c1c09c18f3c298722925960235f7b8cd29ea91d. Decyzja użytkownika: odroczyć odbiór techniczny LIE-10 do usunięcia blokady DA, rozpocząć przegląd materiałowy 11. Źródło chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex, blob 078ddb483215a19e2b3881172c2318e7c3f0d470. Odczytano AGENTS.md i aktualne standardy/rejestry oraz cztery raporty AA-66 (audits/abstract_algebra/ch66_iteration_01.md–04.md). Bez modyfikacji TeX-u.

## Uzgodnienie historyczne

Bezpośrednie porównanie 144 wierszy z odebranym blobem c70d1424dee20274c65199e3a2da5c9806311043: jedyna różnica w wierszu 1, komentarz AA-66 → AA-50. Cztery dowody, dwie definicje, dwa przykłady, diagram i odsyłacze identyczne. Historyczne regresje JS: 29 modeli i 90 kontroli skalara Casimira, 27 modeli blokowych, 2682 tożsamości kocyklu, 234 kontrole przekrojów, 261 kontroli rzutów; pomocniczy SymPy 16 modeli w dwóch bazach, 264 równości. Historyczny CI 45444685201 (143/143), PDF 419 stron, fizyczne 416–419, artefakt 14945059069. Zachować jako historyczne dowody, nie powtarzać rachunków bez konkretnej przyczyny. Brak nowego odbioru CI/PDF.

## Materiał i zależności

3 sekcje, 4 dowody, 2 definicje, 2 przykłady, 1 diagram, 9 unikatowych etykiet, 10 wystąpień ref i 10 różnych celów. Wszystkie cele mają po jednym właścicielu w odczytanych źródłach 03/11; bilans i zagnieżdżenie środowisk bez błędów. LIE-03 blob 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e: sześć zewnętrznych celów aa:prop:killing-properties, aa:lem:lie-orthogonal-ideals, aa:tw:cartan-linear, aa:cor:semisimple-perfect, aa:tw:semisimple-decomposition, aa:tw:cartan-semisimple; sformułowania odczytane, właściwe hipotezy o ciele i skończonym wymiarze. LIE-10 blob 6acaf291bdbf941ce699c1afdfc920d43e271e8f: wstęp wymaga zamiany historycznego numeru AA-65 na stabilny odsyłacz aa:tw:lie-highest-uniqueness. Nie zmieniać etykiet. Pierwszy lemat Whiteheada pozostaje w 11; nie dublować w planowanym 19. Dowód Whiteheada nie używa Weyla: redukcja do wiernego nieprzywiedlnego działania i indukcja po wymiarze; następnie Weyl z Whiteheada, zstępowanie rzutu przez układ liniowy. Nie wykryto błędu głównej strategii dowodowej.

## Kandydaci do celowanego audytu naprawczego (DK-01)

Wstęp: S3 defekt historycznego numeru, R3 do potwierdzenia po ustaleniu zakresu nieprzywiedlnych reprezentacji.
aa:lem:lie-faithful-trace: S3 doprecyzować ciało V, typ B i jądro jako ortogonalne do całej g; R3 sprawdzić przypadek zerowy i zastosowanie kryterium Cartana.
aa:def:lie-casimir i aa:lem:lie-casimir-identity: S3 jawnie przestrzeń V nad K, typ operatora, indeksy, dziedzina i przeciwdziedzina odwzorowania tensorowego; R3 uzasadnienie istnienia bazy sprzężonej i niezależności, nie wymuszać skończonego wymiaru V bez potrzeby.
aa:def:lie-one-cocycle i akapit H^1: S3 jawna K-liniowość i przestrzenie Z^1, B^1; R3 wykazać podprzestrzenie oraz inkluzję potrzebną dla ilorazu.
aa:tw:lie-whitehead-one: S3 nazwać reprezentację rho i jej ograniczenie, kwantyfikatory oraz indeksy; R3 sprawdzić perfekcyjność jądra, wierne działanie dopełnienia, skalar śladu i indukcję bez rozszczepialności.
aa:tw:lie-weyl-complete-reducibility i diagram: S3 typy rho_V, rho_U, jawnie g_Kbar, V_Kbar, U_Kbar jako rozszerzenia skalarów; R3 sprawdzić zanurzenie U_Kbar w V_Kbar, zgodność działania i rzut, skończoność układu, przypadki zerowe.
aa:prz:weyl-endomorphisms: S3 jawna przestrzeń sprzężona i typy działania, R3 sprawdzić rozkład oraz identyfikację tensorową.
aa:prz:weyl-nonsemisimple: S3 wskazać bazę e_1,e_2 nad K, x jako generator i przekrój s przed f; R3 sprawdzić reprezentację, brak dopełnienia i niezerowy kocykl. Historyczne rachunki zachować.
Są to ustalenia przeglądu i zakres odczytu naprawczego, nie pełne potwierdzenie R3/S3; DK-01, stabilizacja zmienionych jednostek i formalne E3/DG-01 pozostają otwarte. Bez rozszerzania zakresu, nowego CI, zmian rejestrów formalnych ani produkcyjnego ledger/P2. LIE-10 zachowuje odbiór matematyczny, techniczny pozostaje odroczony; nie ingerowano w DA.

Następnie: celowany audyt naprawczy czterech dowodów, dwóch definicji, tekstu ciągłego i dwóch przykładów; następnie stabilizacja zmienionego zakresu 2+1/1+1.
