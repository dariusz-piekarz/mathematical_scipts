# LIE-11 — pierwszy odczyt stabilizacyjny, korekty lokalne (08.12.2026)

Odczyt wejściowy 4b5d4e4dc9755e4a64771481bf97a41472ebbf8b; uzgodnienie przed zapisem ae675b32bf7cd3789b713b8f0a20536cb5679b04. Aktywny przydział LIE-owner. Źródło chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex: 0adc185690401d7e7eec23995ae731786de71232 → 8f6cb2b0dc0732cbde5ad265cc958e8dec00eec7. Odczyt całych trzech sekcji, czterech dowodów, dwóch definicji, dwóch przykładów, wstępu, akapitu H^1 oraz diagramu i podpisu. 15 lokalnych operacji korekty; brak zmiany strategii dowodów i danych przykładów. Zachowano wszystkie historyczne dowody rachunkowe AA-66, bez ponawiania regresji.

## Wynik jednostkowy R3/S3

PASS oznacza czysty odczyt jednostki na wejściu, która po tym odczycie nie została zmieniona. Defekt oznacza usterkę znalezioną i poprawioną w obecnej partii; niezależne potwierdzenie zmienionej jednostki pozostaje otwarte.

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Wstęp | PASS | PASS | Zakres skończenie wymiarowy, charakterystyka i domknięcie algebraiczne przy jednoznaczności wagi; odsyłacz do LIE-10 i konwencja działania. |
| aa:lem:lie-faithful-trace | PASS | PASS | Forma śladu na g, ideał jądra, obrazy komutantów, kryterium Cartana dla wiernego obrazu, także V=0 i g=0. |
| aa:def:lie-casimir | PASS | PASS | Odwracalność macierzy Grama daje bazę sprzężoną; skończona suma endomorfizmów również dla nieskończonego wymiaru V, w wymiarze g=0 zerowy operator. |
| aa:lem:lie-casimir-identity | PASS | PASS | Jednostki macierzowe dają izomorfizm, symetria B zapewnia prawidłowe indeksy; niezmienniczość daje zerowy obraz tensora, homomorfizm reprezentacji i komutator iloczynu dają tezę. |
| aa:def:lie-one-cocycle | PASS | PASS | K-liniowość i oba kwantyfikowane warunki. |
| Akapit H^1 | PASS | PASS | Z^1 jest podprzestrzenią z liniowości warunku, B^1 jest obrazem odwzorowania liniowego i zawiera się w Z^1. |
| aa:tw:lie-whitehead-one — sformułowanie | PASS | PASS | Wszystkie hipotezy o K, g, M i jednoznaczne H^1. |
| Dowód Whiteheada | defekt szczegółowości konstrukcji | defekt | Jawne uzasadnienie l≠0, typ wartości własnej i niezmienniczość jądra C_B-cI, liniowość przy przejściu od ideałów do g, działanie na ilorazie i oba mniejsze wymiary w indukcji. Znak w formule Casimira i niezerowość dim(l)/dim(M) poprawne. |
| aa:tw:lie-weyl-complete-reducibility — sformułowanie | PASS | PASS | Dowolne ciało charakterystyki zero, skończony wymiar, jawna suma prosta podmodułów. |
| Dowód Weyla | defekt kompletności konstrukcji | defekt | U ustalone przed rozdzieleniem przypadków K; jawne obliczenie jądra q przy rozkładzie; relacje K-zrównoważenia potrzebne dla dobrze określonego nawiasu i działania po rozszerzeniu skalarów; reguła i utożsamienie U_Kbar z obrazem; macierz rzutu z rozszerzenia rozwiązuje dokładnie ten sam układ. Oba rozwinięcia komutatora Hom i korekta s-T poprawne, brak cyklu z Whiteheadem. |
| Diagram i podpis | PASS | defekt | Doprecyzowano, że oznaczenia dotyczą pierwszej części dowodu nad ciałem algebraicznie domkniętym. |
| aa:prz:weyl-endomorphisms | defekt weryfikacji hipotezy zastosowania | PASS | Jawne przywołanie półprostoty sl_n(K) z obliczeń formy Killinga i kryterium Cartana, odsyłacz do twierdzenia Weyla. Dotychczasowy rozkład i rachunek komutatora poprawne. |
| aa:prz:weyl-nonsemisimple | defekt szczegółowości | defekt | Jawna niepółprostota jednowymiarowej algebry abelowej, normalizacja generatora dopełnienia, trywialność U i W z podanych działań; zachowane obliczenie niezerowego kocyklu. |

Dowody 1 i 2: pierwszy czysty odczyt 2/4, ich bloki proof pozostały identyczne. Dowody 3 i 4 po korektach 0/2+1. Oba przykłady zmienione, 0/1+1. DK-01 pozostaje otwarte do czystego potwierdzenia dotkniętych jednostek; nie anulowano czystego pokrycia jednostek niezmienionych.

## Kontrole

9/9 etykiet zachowanych, 14/14 różnych celów ref występuje dokładnie raz w źródłach 02,03,10,11, środowiska zrównoważone. Bloby trzech zależności zgodne: fcf00aa41c4eb011088e651b45d6ccfa54215125, 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e, 6acaf291bdbf941ce699c1afdfc920d43e271e8f. Sprawdzono hipotezy kryterium macierzowego Cartana, rozkładu algebry półprostej, definicji reprezentacji oraz półprostoty modeli klasycznych. Kontrola statyczna, nie CI. Manifest i formalne E3/DG-01 otwarte; bez nowego CI, P2 i produkcyjnego ledger. LIE-10 nadal odroczony technicznie. Następnie drugi czysty odczyt dowodów 1–2, pierwszy czysty odczyt 3–4 i obu przykładów oraz uzupełniające potwierdzenie R3/S3.
