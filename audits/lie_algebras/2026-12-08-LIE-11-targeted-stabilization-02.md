# LIE-11 — drugi odczyt stabilizacyjny, potwierdzenie DK-01 (08.12.2026)

Odczyt wejściowy 214fe2427205bc1480fa446ad490995f2c4aa1a7; uzgodnienie przed zapisem 1590589cb60ce68c4a135423c1ba56903dcce399. Aktywny przydział LIE-owner. Źródło chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex, blob 8f6cb2b0dc0732cbde5ad265cc958e8dec00eec7, bez zmian względem pierwszej stabilizacji. Odczyt wszystkich trzech sekcji, czterech dowodów, dwóch definicji, dwóch przykładów oraz tekstu ciągłego i diagramu. Brak koniecznych korekt. Zachowano historyczne regresje AA-66, bez ponawiania rachunków.

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Wstęp | PASS | PASS | Zakres twierdzenia o wadze najwyższej, odsyłacz i konwencja działania. |
| aa:lem:lie-faithful-trace | PASS | PASS | Jądro jest ideałem, obraz komutanta jest komutantem obrazu, wszystkie hipotezy Cartana spełnione, wierność przenosi rozwiązalność. Także g=0. Drugi czysty odczyt. |
| aa:def:lie-casimir | PASS | PASS | Baza sprzężona jednoznaczna z odwracalnej macierzy Grama; suma skończona także przy nieskończenie wymiarowym V; pusta suma określona. |
| aa:lem:lie-casimir-identity | PASS | PASS | Phi wysyła bazę tensorową na jednostki macierzowe, Omega_B na identyczność; niezmienniczość daje zerowy obraz tensora, homomorfizm rho daje komutator. Drugi czysty odczyt. |
| aa:def:lie-one-cocycle | PASS | PASS | K-liniowość i oba warunki z kwantyfikatorami. |
| Akapit H^1 | PASS | PASS | Z^1 jest podprzestrzenią, B^1 obrazem liniowym zawartym w Z^1; iloraz określony. |
| aa:tw:lie-whitehead-one — sformułowanie | PASS | PASS | Ciało algebraicznie domknięte charakterystyki zero, półprostota i skończone wymiary, teza H^1=0. |
| Dowód Whiteheada | PASS | PASS | Trywialne działanie i perfekcyjność; rozkład na ideał jądra i niezerowe półproste dopełnienie, ograniczenie wierne i nieprzywiedlne, przestrzeń własna jest podmodułem. Skalar c=dim(l)/dim(M) niezerowy; znak w zu=cf(z) poprawny, liniowe przejście na g. W indukcji oba wymiary maleją, po odjęciu kobrzegu f_0 ma wartości w N i jest kocyklem. Nie zakłada się pełnej redukowalności. Pierwszy czysty odczyt po korektach. |
| aa:tw:lie-weyl-complete-reducibility — sformułowanie | PASS | PASS | Dowolne ciało charakterystyki zero, podmoduł i dopełnienie, suma prosta, skończony wymiar. |
| Dowód Weyla | PASS | PASS | U ustalone przed podziałem przypadków. Komutator na Hom poprawny, defekt przekroju należy do Hom(W,U) i jest kocyklem; Whitehead stosowalny do skończenie wymiarowego M; s-T jest przekrojem i homomorfizmem, obraz dopełnia U. Rozszerzenie skalarów zachowuje relacje zrównoważenia, nawias, działanie i iniekcję U_Kbar→V_Kbar; macierz Killinga zachowana, półprostota zachowana. Rzut nad Kbar rozwiązuje ten sam skończony układ; eliminacja Gaussa daje rzut nad K. Przypadki U=0, U=V, V=0 i g=0 objęte konstrukcją. Pierwszy czysty odczyt po korektach. |
| Diagram i podpis | PASS | PASS | Kontekst pierwszej części dowodu nad ciałem algebraicznie domkniętym, kwantyfikator x, strzałki i równania zgodne. |
| aa:prz:weyl-endomorphisms | PASS | PASS | Typy V i V*, jednostki macierzowe, działanie tensorowe i komutator; ślad daje rozkład, zerowe przecięcie dzięki char K=0. Półprostota sl_n(K) z przywołanej formy Killinga i Cartana. Pierwszy czysty odbiór. |
| aa:prz:weyl-nonsemisimple | PASS | PASS | Jawna niepółprostota, reprezentacja na bazie, generator dopełnienia normalizowalny, obraz e_1 poza prostą. U,W trywialne, s przekrojem, defekt kocyklem z poprzedniej konstrukcji (niezależnej od domknięcia algebraicznego), f niezerowy, wszystkie kobrzegi zerowe. Pierwszy czysty odbiór. |

DK-01: 13/13 jednostek, R3/S3 potwierdzone merytorycznie. Dowody 1–2 po 2/2; 3–4 po 1/2; przykłady po pierwszym czystym odbiorze. Sceptyczne odbiory i formalne E3/DG-01 otwarte.

Kontrole: 9 etykiet, 17 wystąpień ref, 14/14 różnych celów jednoznacznych w źródłach 02,03,10,11, środowiska zrównoważone. Bloby trzech zależności zgodne: fcf00aa41c4eb011088e651b45d6ccfa54215125, 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e, 6acaf291bdbf941ce699c1afdfc920d43e271e8f. Kontrola statyczna, nie CI. Manifest i CI/PDF otwarte. Bez produkcyjnego ledger, P2 i dodatkowego CI. LIE-10 nadal odroczony technicznie. Następnie drugi czysty odczyt 3–4 oraz odrębny sceptyczny odbiór 1–2 i obu przykładów.
