# RTPC global S — etap 2: 18 wspólnych jednostek AM2/RTPC
Migawka b6ef099aecd5e8dff10de1941619f89d63db3c95, bez zmian źródeł. Odczyt AGENTS.md i decyzji zakresowej 2026-12-13-RTPC-AM2-reuse-and-banach-scope.md (uzupełnienie 15.12). Porównano całe bloki twierdzeń/definicji/przykładu i bezpośrednio następujących dowodów, normalizując białe znaki, komentarze i etykiety, oraz kontekst hipotez. AM2-15 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac, AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, RTPC-17 cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1, RTPC-19 9c878afbe70cc4627ebc060a180fc1e88970bf43. Nie nadawano ponownie E3/DG-01.

| Wspólna etykieta ma2: | AM2 (rozdz./wiersz) | RTPC (rozdz./wiersz) | Właściciel i rozliczenie |
|---|---|---|---|
| def:frechet | 15/25 | 17/37 | AM2-15 pierwotna jednostka, RTPC-17 zgodna kopia; te same hipotezy i treść |
| thm:frechet-gateaux | 15/71 | 17/64 | AM2-15, RTPC-17 zgodna kopia tezy i dowodu |
| prop:frechet-uniform | 15/100 | 17/91 | AM2-15, RTPC-17 zgodna kopia |
| ex:frechet-counterexample | 15/129 | 17/159 | AM2-15, RTPC-17 zgodna kopia przykładu |
| thm:frechet-chain | 15/262 | 17/254 | RTPC-17 kanoniczna reguła łańcuchowa; AM2 łączy ją z liniowością i afinicznością, RTPC ma osobno prop:sum-linear14; odsyłacz AM2 do RTPC, nie odwracać |
| thm:frechet-bilinear | 15/319 | 17/281 | RTPC-17 pełny dowód; teza identyczna, AM2 odsyła i powtarza oszacowania, zachować |
| lem:vector-increment | 15/410 | 19/259 | RTPC-19 wersja nad R/C przez realifikację, jawne FA-06::cor:norming i AM1-22::ma1:thm:lagrange; AM2 wersja rzeczywista, poprawna |
| def:c1 | 15/571 | 17/320 | RTPC-17 i AM2-15 ta sama definicja dla rzeczywistych przestrzeni unormowanych; błędna informacja redakcyjna AM2 o rozszerzeniu zakresu względem RTPC, zob. niżej |
| thm:mean-value-inequality | 16/79 | 17/367 | RTPC-17 ogólny zakres przestrzeni unormowanych; AM2-16 globalny kontekst Banacha, dowód jawnie bez zupełności; teza tekstowo identyczna, doprecyzowanie x=y |
| lem:ftc-banach | 16/182 | 17/328 | RTPC-17 pełna konstrukcja całki z zupełności; AM2-16 ma zupełność F w nagłówku i odsyła do definicji RTPC-19; dowód różny, zgodny |
| thm:integral-increment | 16/212 | 17/344 | RTPC-17 ogólny E unormowany/F Banacha i jawny typ całki (R), dodatkowe oszacowanie; AM2-16 globalnie E,F Banacha |
| cor:derivative-lipschitz | 16/261 | 17/388 | RTPC-17 ogólniejszy kontekst; jawna niezależność lokalnej tezy C1 od V,M; AM2 poprawna wersja dydaktyczna |
| prop:lipschitz-derivative | 16/281 | 17/408 | tekst i dowód identyczne, RTPC-17 ogólniejszy kontekst; zachować oba |
| thm:linear-approximation-bound | 16/374 | 17/426 | RTPC-17 ogólniejszy kontekst, prawidłowe prop:sum-linear14 zamiast zbiorczej reguły AM2; teza identyczna |
| cor:lower-increment | 16/391 | 17/443 | tekst i dowód identyczne, RTPC-17 ogólniejszy kontekst; zachować oba |
| cor:quadratic-remainder | 16/445 | 17/465 | RTPC-17 jawnie F Banacha, AM2-16 F Banacha w nagłówku; różnica (R), zgodne |
| thm:continuous-gateaux | 16/539 | 17/492 | RTPC-17 E unormowana, F Banacha dla dowodu całkowego; AM2 E,F Banacha w nagłówku; dalszy wniosek RTPC bez zupełności na mocy następnej jednostki |
| cor:pointwise-gateaux | 16/565 | 17/519 | RTPC-17 ogólna wersja unormowana, AM2 Banacha; identyczny dowód przez lemat przyrostu, nie wymaga całki i zupełności |

Kontrola tekstowa 18/18: 6 identycznych bloków wraz z dowodem (gdy występuje), 3 o identycznym sformułowaniu i różnym dowodzie, 9 różnic sformułowania/środowiska. Identyczność tekstu nie utożsamia globalnych hipotez. 18/18 rozliczono na poziomie zakresu i przypisania właściciela; 17 bez ujawnionego defektu interfejsu, 1 uwaga redakcyjna AM2. W AM2-15 w. 576–579 sformułowanie „definicja z RTPC rozszerzona na przestrzenie unormowane” jest nieaktualne: RTPC-17 w. 319–325 już jawnie używa przestrzeni unormowanych. Przekazać właścicielowi AM2 do korekty opisu bez zmiany definicji. Nie modyfikowano AM2 ani nie awansowano statusów.

Zależność RTPC-17 -> RTPC-19 (lemat przyrostu) jawnie opisana w RTPC-17 w. 364, stosowana także w dowodzie punktowej ciągłości Gâteaux. Nie mylić z kierunkiem AM2-15 -> RTPC-17 dla reguły łańcuchowej; nie usuwać kwalifikowanych celów ani nie zastępować dowodu odsyłaczem zwrotnym. Zależności FA-06 z etapu 1 zachowane.

Wstępny odczyt pełnego drzewa 9585 wpisów (truncated=false): archive/pl zawiera obecnie działy AA, ALG, DA, a nie osobny katalog RTPC; obecne są także audits/history, audits/previous i sources/pl (m.in. migracyjne archiwa innych działów). To wyłącznie rozpoznanie ścieżek, nie przeszukanie treści i historii. Kwerenda archiwalna pozostaje otwarta.

Decyzja użytkownika z 15.12, zapisana w 2026-12-13-RTPC-AM2-reuse-and-banach-scope.md: po RTPC-29 rozliczyć ogólne ekstrema związane, AM2-26, Lusternik–Graves i rzeczywiste luki rachunku funkcyjnego. Nie utożsamiać tej decyzji z gotowym materiałem. Następny etap: RTPC-18 wobec AM2-17/18/20/21/22/26, rozliczenie węzłów niejawnych i archiwów. Globalny S otwarty. Żadnego nowego CI/PDF/resolvera.
