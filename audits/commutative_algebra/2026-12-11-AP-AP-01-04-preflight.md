# AP-01–04 — przygotowanie pierwszej migracji

AP-owner; migawka b03674104a2130dc7521d35a31bfec3a451e9fb5. Projekt kanonicznych celów, nie aktywacja. Źródła aktualne zgodnie z mapami AA i ALG; nie zmieniono cudzych skryptów. 93 etykiet źródłowych, 82 projektowych celów po scaleniu. Wszystkie cele poniżej zachowują pełną tezę lub wymagają wyraźnego rozliczenia przed przekierowaniem. Nie są to jeszcze wpisy produkcyjnych aliasów.

| AP | AA | ALG | Cele kanoniczne |
|---|---:|---:|---:|
| AP-01 | 11 | 2 | 13 |
| AP-02 | 22 | 7 | 23 |
| AP-03 | 20 | 4 | 21 |
| AP-04 | 25 | 2 | 25 |

## Kolejność i granice pierwszej partii

**AP-01.** AA-12 w.9–273, z wprowadzeniem wspólnych konwencji 19–24 i definicją zbioru multiplikatywnego 275–283 przeniesioną przed w.168. To korekta poprzedniej mapy: definicja jest potrzebna już przy dowodzie przecięcia ideałów pierwszych. Zastrzeżenie o konstrukcji lokalizacji jest zapowiedzią, nie dowodową zależnością AP-01 od AP-02. ALG-00 w.1026–1062: definicja i dwumianowy dowód pokrywają AA-12; stary tw:pierwiastek zachować jako krótki wniosek obejmujący obie tezy (pierwiastnik jest ideałem i zredukowanie ilorazu), z odsyłaczami do aa:tw:radical-ideal i aa:st:nilradical-reduced, nie jako drugi pełny dowód. ALG-04 w.1793–1848: Spec, aksjomaty V(I), funktorialność, baza i quasi-zwartość D(f); argument o przecięciu pierwszych oprzeć na wcześniejszym aa:tw:radical-intersection-primes. Zachować przypadek pustego pokrycia, pierścienia zerowego i pustego spektrum. Lokalizacyjny wariant argumentu można zachować przy AP-02 jako istniejący wariant, bez powielania tezy. Geometryczne uwagi AA-12 i przykłady realnych zer zachować, odsyłacz do późniejszego NS jest lekturowy. Nie utożsamiać Spec z przestrzenią punktów afinicznych.

**AP-02.** AA-12 w.285–860 oraz etykieta rozdziałowa aa:ch:lokalizacja (nawigacja również do AP-01/03); włączyć AA-23 w.158–244 bez otaczającej teorii wymiaru. W szczególności do bijekcji aa:tw:prime-local-correspondence dołączyć zachowanie i odzwierciedlanie inkluzji oraz osobny nieetykietowany rachunek ilorazu lokalizacji z AA-23. ALG-04 w.61–164,203–229,269–302: zachować szerszy przypadek 0∈S, wtedy relacja uniwersalna, pierścień zerowy, wszystkie ułamki równe, warunek uniwersalny wyłącznie do pierścienia zerowego przy homomorfizmach unitalnych; oba zbiory pierwszych puste. Rozszerzenie założeń wymaga lokalnej kontroli zmienionych dowodów, a nie automatycznego przeniesienia odbioru. Zachować przykłady AA-12 i rysunek w.768–782. W.405–444 ALG-04: lokalizacja dowolnego modułu, homomorfizmy i dokładność, pełne dobre określenie działań do kontroli DK-01. W.4703–4789: dokładny kompleks lokalizacji, zachować algebraiczne definicje różniczki oraz d²=0 wyodrębnione z rachunku 4570–4620, bez uzależniania AP od snopów. Ustalić algebraiczną notację ograniczeń i zerowość modułu wykrywaną lokalizacjami w maksymalnych; zachować znak homotopii i przypadek q=0. Wynik geometryczny o kohomologii pozostaje ALG. Lokalizacja a płaskość: izomorfizm tensorowy w AP-06, nie wymagany w AP-02. Definicję lokalnego pierścienia zachować tutaj przed lokalizacją w pierwszym, AP-04 używa tej samej definicji.

**AP-03.** AA-12 w.861–949, AA-13 w.7–228 i 277–455; 229–276 pozostaje w kolejce AP-05 (twierdzenie o skończonych prezentacjach i przykład Z/6), 456–528 w AP-10 (prymarność). Scalić definicje aa:def:noetherian-ring-intro i aa:def:noether-full, zachowując obie historyczne etykiety, ACC i konwencję r=0. ALG-01 w.543–629: lemat ACC jest duplikatem AA-12, Hilbert ma alternatywny dowód przez stabilizację L_d; zachować oba istniejące dowody pod jednym wynikiem z rozróżnieniem metody, bez dodawania nowego przykładu. ALG-01 w.631–656: wn:noetherian-polys pozostaje w ALG, bo zawiera skończony podzbiór pierwotnych równań; korzysta z aa:wn:hilbert-finite-vars. W.1110–1129: lem:maximal-exists pozostaje odrębnym wnioskiem z aa:lem:noether-max-ideal-family, nie aliasować do ogólniejszego lematu o rodzinie bez wskazania konkretnej rodziny. ALG-04 w.469–519: noetherowskość modułu, ACC oraz zachowanie w rozszerzeniach, pełny argument przecięć i obrazów; tw:noeth-mod zachować jako odrębny wynik, używać aa:tw:noether-submodules-fg lub AA-16 dla zgodności definicji, nie usuwać dowodu bez porównania zakresów. AA-16 ogólne moduły i długość pozostają w AA, AP jawnie importuje. Oba przykłady nieskończonego pierścienia wielomianów mają różne tezy (nie-ACC i podmoduł nie-fg), zachować obie etykiety i rachunki.

**AP-04.** AA-14 cały rozdział (w.8–koniec, etykieta rozdziałowa) z zachowaniem przykładów, argumentu o nilpotentności Jacobsona, rozkładu produktu lokalnego i dowodu artinowski→noetherowski. Definicja pierścienia lokalnego z AP-02 nie powtarza się jako druga kanoniczna definicja. ALG-04 w.521–561: Nakayama i minimalna liczba generatorów — teza AA-14 mocniejsza (nie wymaga noetherowskości), dowód przez eliminację generatora i iloraz; alias do odpowiednich pełnych wyników AA. Wersja z podmodułem i Jacobsonem oraz oba kontrprzykłady pozostają. Geometria przestrzeni kostycznej to zastosowanie w AP-09/ALG, nie przesłanka Nakayamy.

## Kanoniczne cele etykiet (projekt)

| Źródło | Wiersz | Etykieta historyczna | Cel |
|---|---:|---|---|
| AA-12 | 4 | `aa:ch:lokalizacja` | `AP-02::aa:ch:lokalizacja` |
| AA-12 | 28 | `aa:def:ideal-radical` | `AP-01::aa:def:ideal-radical` |
| AA-12 | 41 | `aa:tw:radical-ideal` | `AP-01::aa:tw:radical-ideal` |
| AA-12 | 78 | `aa:tw:radical-product` | `AP-01::aa:tw:radical-product` |
| AA-12 | 95 | `aa:st:nilradical-reduced` | `AP-01::aa:st:nilradical-reduced` |
| AA-12 | 117 | `aa:prz:radical-examples` | `AP-01::aa:prz:radical-examples` |
| AA-12 | 139 | `aa:prz:nilradical-z12` | `AP-01::aa:prz:nilradical-z12` |
| AA-12 | 169 | `aa:lem:prime-avoid-S` | `AP-01::aa:lem:prime-avoid-S` |
| AA-12 | 211 | `aa:tw:radical-intersection-primes` | `AP-01::aa:tw:radical-intersection-primes` |
| AA-12 | 241 | `aa:uw:radical-geometry` | `AP-01::aa:uw:radical-geometry` |
| AA-12 | 257 | `aa:prz:real-zero-set-not-radical` | `AP-01::aa:prz:real-zero-set-not-radical` |
| AA-12 | 276 | `aa:def:multiplicative-set` | `AP-01::aa:def:multiplicative-set` |
| AA-12 | 294 | `aa:prz:naive-local-relation` | `AP-02::aa:prz:naive-local-relation` |
| AA-12 | 310 | `aa:def:localization` | `AP-02::aa:def:localization` |
| AA-12 | 329 | `aa:tw:localization-well-defined` | `AP-02::aa:tw:localization-well-defined` |
| AA-12 | 399 | `aa:st:local-zero-kernel` | `AP-02::aa:st:local-zero-kernel` |
| AA-12 | 421 | `aa:prz:local-z` | `AP-02::aa:prz:local-z` |
| AA-12 | 446 | `aa:tw:localization-universal` | `AP-02::aa:tw:localization-universal` |
| AA-12 | 479 | `aa:def:ideal-extension-local` | `AP-02::aa:def:ideal-extension-local` |
| AA-12 | 492 | `aa:lem:local-ideal-is-ideal` | `AP-02::aa:lem:local-ideal-is-ideal` |
| AA-12 | 509 | `aa:lem:local-ideal-membership` | `AP-02::aa:lem:local-ideal-membership` |
| AA-12 | 533 | `aa:tw:localization-saturation` | `AP-02::aa:tw:localization-saturation` |
| AA-12 | 560 | `aa:prz:localization-saturation-z` | `AP-02::aa:prz:localization-saturation-z` |
| AA-12 | 573 | `aa:tw:localization-radical` | `AP-02::aa:tw:localization-radical` |
| AA-12 | 607 | `aa:prz:localization-radical-example` | `AP-02::aa:prz:localization-radical-example` |
| AA-12 | 632 | `aa:tw:prime-local-correspondence` | `AP-02::aa:tw:prime-local-correspondence` |
| AA-12 | 680 | `aa:def:local-ring` | `AP-02::aa:def:local-ring` |
| AA-12 | 693 | `aa:tw:localization-at-prime` | `AP-02::aa:tw:localization-at-prime` |
| AA-12 | 723 | `aa:tw:localization-residue-field` | `AP-02::aa:tw:localization-residue-field` |
| AA-12 | 784 | `aa:prz:z-local-five` | `AP-02::aa:prz:z-local-five` |
| AA-12 | 799 | `aa:prz:local-kxy` | `AP-02::aa:prz:local-kxy` |
| AA-12 | 842 | `aa:uw:localization-zerodivisors` | `AP-02::aa:uw:localization-zerodivisors` |
| AA-12 | 863 | `aa:def:noetherian-ring-intro` | `AP-03::aa:def:noetherian-ring-intro` |
| AA-12 | 873 | `aa:tw:noetherian-acc` | `AP-03::aa:tw:noetherian-acc` |
| AA-12 | 914 | `aa:prz:noetherian-example` | `AP-03::aa:prz:noetherian-example` |
| AA-12 | 940 | `aa:uw:ring-further` | `AP-03::aa:uw:ring-further` |
| AA-13 | 3 | `aa:ch:noether-hilbert` | `AP-03::aa:ch:noether-hilbert` |
| AA-13 | 29 | `aa:def:noether-full` | `AP-03::aa:def:noetherian-ring-intro` |
| AA-13 | 41 | `aa:lem:noether-max-ideal-family` | `AP-03::aa:lem:noether-max-ideal-family` |
| AA-13 | 59 | `aa:tw:noether-quotients` | `AP-03::aa:tw:noether-quotients` |
| AA-13 | 79 | `aa:tw:noether-localizations` | `AP-03::aa:tw:noether-localizations` |
| AA-13 | 101 | `aa:prz:noether-local-ring` | `AP-03::aa:prz:noether-local-ring` |
| AA-13 | 155 | `aa:def:noether-fg-module` | `AP-03::aa:def:noether-fg-module` |
| AA-13 | 166 | `aa:lem:noether-submodules-free` | `AP-03::aa:lem:noether-submodules-free` |
| AA-13 | 194 | `aa:tw:noether-submodules-fg` | `AP-03::aa:tw:noether-submodules-fg` |
| AA-13 | 214 | `aa:prz:noether-need` | `AP-03::aa:prz:noether-need` |
| AA-13 | 281 | `aa:tw:hilbert-basis` | `AP-03::aa:tw:hilbert-basis` |
| AA-13 | 352 | `aa:wn:hilbert-finite-vars` | `AP-03::aa:wn:hilbert-finite-vars` |
| AA-13 | 370 | `aa:prz:hilbert-not-pid` | `AP-03::aa:prz:hilbert-not-pid` |
| AA-13 | 381 | `aa:tw:noether-module-finite-algebra` | `AP-03::aa:tw:noether-module-finite-algebra` |
| AA-13 | 408 | `aa:prz:noether-cusp-algebra` | `AP-03::aa:prz:noether-cusp-algebra` |
| AA-13 | 433 | `aa:prz:noether-leading-coefficients-example` | `AP-03::aa:prz:noether-leading-coefficients-example` |
| AA-14 | 3 | `aa:ch:artin-local` | `AP-04::aa:ch:artin-local` |
| AA-14 | 19 | `aa:def:artinian-ring` | `AP-04::aa:def:artinian-ring` |
| AA-14 | 30 | `aa:prz:artin-basic` | `AP-04::aa:prz:artin-basic` |
| AA-14 | 48 | `aa:lem:artin-quotient` | `AP-04::aa:lem:artin-quotient` |
| AA-14 | 65 | `aa:tw:artin-domain-field` | `AP-04::aa:tw:artin-domain-field` |
| AA-14 | 83 | `aa:wn:artin-primes-maximal` | `AP-04::aa:wn:artin-primes-maximal` |
| AA-14 | 99 | `aa:def:jacobson-radical` | `AP-04::aa:def:jacobson-radical` |
| AA-14 | 127 | `aa:tw:jacobson-unit-criterion` | `AP-04::aa:tw:jacobson-unit-criterion` |
| AA-14 | 155 | `aa:tw:local-nonunits` | `AP-04::aa:tw:local-nonunits` |
| AA-14 | 183 | `aa:prz:local-artin-examples` | `AP-04::aa:prz:local-artin-examples` |
| AA-14 | 215 | `aa:tw:artin-finite-maximals` | `AP-04::aa:tw:artin-finite-maximals` |
| AA-14 | 243 | `aa:tw:artin-jacobson-nilpotent` | `AP-04::aa:tw:artin-jacobson-nilpotent` |
| AA-14 | 283 | `aa:wn:artin-semisimple-quotient` | `AP-04::aa:wn:artin-semisimple-quotient` |
| AA-14 | 306 | `aa:tw:artin-local-product` | `AP-04::aa:tw:artin-local-product` |
| AA-14 | 374 | `aa:prz:artin-z12` | `AP-04::aa:prz:artin-z12` |
| AA-14 | 424 | `aa:lem:artin-mod-over-fields` | `AP-04::aa:lem:artin-mod-over-fields` |
| AA-14 | 457 | `aa:tw:artin-implies-noether` | `AP-04::aa:tw:artin-implies-noether` |
| AA-14 | 515 | `aa:tw:nakayama-local` | `AP-04::aa:tw:nakayama-local` |
| AA-14 | 551 | `aa:wn:nakayama-submodule` | `AP-04::aa:wn:nakayama-submodule` |
| AA-14 | 572 | `aa:tw:nakayama-minimal-generators` | `AP-04::aa:tw:nakayama-minimal-generators` |
| AA-14 | 609 | `aa:prz:nakayama-example` | `AP-04::aa:prz:nakayama-example` |
| AA-14 | 636 | `aa:tw:nakayama-jacobson-general` | `AP-04::aa:tw:nakayama-jacobson-general` |
| AA-14 | 664 | `aa:prz:nakayama-non-fg-counterexample` | `AP-04::aa:prz:nakayama-non-fg-counterexample` |
| AA-14 | 698 | `aa:prz:nakayama-two-generators-square-zero` | `AP-04::aa:prz:nakayama-two-generators-square-zero` |
| AA-14 | 734 | `aa:uw:artin-to-modules` | `AP-04::aa:uw:artin-to-modules` |
| AA-23 | 158 | `aa:tw:krull-localization-primes` | `AP-02::aa:tw:prime-local-correspondence` |
| ALG-00 | 1035 | `tw:pierwiastek` | `AP-01::tw:pierwiastek` |
| ALG-01 | 551 | `lem:acc` | `AP-03::aa:tw:noetherian-acc` |
| ALG-01 | 584 | `tw:hilbert-basis` | `AP-03::aa:tw:hilbert-basis` |
| ALG-01 | 1111 | `lem:maximal-exists` | `AP-03::lem:maximal-exists` |
| ALG-04 | 69 | `def:loc` | `AP-02::aa:def:localization` |
| ALG-04 | 103 | `st:loc-popr` | `AP-02::aa:tw:localization-well-defined` |
| ALG-04 | 138 | `tw:loc-up` | `AP-02::aa:tw:localization-universal` |
| ALG-04 | 204 | `tw:Ap-local` | `AP-02::aa:tw:localization-at-prime` |
| ALG-04 | 270 | `tw:idealy-loc` | `AP-02::aa:tw:prime-local-correspondence` |
| ALG-04 | 424 | `tw:loc-exact` | `AP-02::tw:loc-exact` |
| ALG-04 | 487 | `tw:noeth-mod` | `AP-03::tw:noeth-mod` |
| ALG-04 | 522 | `lem:nakayama` | `AP-04::aa:tw:nakayama-local` |
| ALG-04 | 545 | `wn:generatory-local` | `AP-04::aa:tw:nakayama-minimal-generators` |
| ALG-04 | 1793 | `ga:def:prime-spectrum` | `AP-01::ga:def:prime-spectrum` |
| ALG-04 | 4704 | `tw:affine-cech-exact` | `AP-02::tw:affine-cech-exact` |

Zachowanie historycznych identyfikatorów: jeśli kilka starych celów wskazuje ten sam pełny wynik, jeden fizyczny label kanoniczny, pozostałe bezpośrednie aliasy. aa:tw:krull-localization-primes musi wskazywać wynik obejmujący również porządek; nie przekierować do węższej bijekcji przed rozszerzeniem. Stare aa:def:noether-full jest równoważne aa:def:noetherian-ring-intro razem z następującą równoważnością ACC, więc scalenie musi zachować obie informacje. Nie nadawać aliasów do samych numerów stron. Alias aplikacji nie zapewnia samoczynnie zgodności LaTeX: wymagane importy etykiet i testy wydruku. Historyczne etykiety mieszane, których pełny zakres pozostaje w ALG, nie mogą zostać przesunięte bez rozliczenia konkluzji.

## Istniejące aliasy do przepięcia

| Rodzaj | Stary identyfikator / źródło | Obecny cel | Projektowy cel |
|---|---|---|---|
| źródłowy | DA-02::AA-aa:def:ideal-radical | AA-12::aa:def:ideal-radical | AP-01::aa:def:ideal-radical |
| źródłowy | DA-02::AA-aa:tw:radical-ideal | AA-12::aa:tw:radical-ideal | AP-01::aa:tw:radical-ideal |
| źródłowy | DA-02::AA-aa:prz:radical-examples | AA-12::aa:prz:radical-examples | AP-01::aa:prz:radical-examples |
| źródłowy | DA-02::AA-aa:def:localization | AA-12::aa:def:localization | AP-02::aa:def:localization |
| źródłowy | DA-10::AA-aa:tw:localization-saturation | AA-12::aa:tw:localization-saturation | AP-02::aa:tw:localization-saturation |

Konfiguracja odczytana na blobie 34106c0b3626abc4658534b90c8f21454671bfa6; 5 źródłowych i 0 kwalifikowanych istniejących aliasów do projektowych celów tej partii. Nie zmieniano konfiguracji. Przed zmianą sprawdzić, czy żaden alias nie ma bezpośredniego właściciela, który pozostaje aktywny; resolver preferuje istniejącego właściciela. Utrzymać bezpośrednie cele, bez łańcuchów.

## Bramki i odbiory

Dotychczasowe E3/DG-01 oraz lokalna rewalidacja R3/S3 pozostają historycznie zachowane na blobach z raportów AA-12–14, AA-22–24 i ALG-00/01/04. Przenieść dowód odbioru tylko w zakresie identycznego fragmentu, skontrolować zmienione założenia i tekst. Bez ponawiania niezmienionych jednostek; dla zmiany merytorycznej zastosować procedurę AGENTS (nie mylić z lokalną rewalidacją R3/S3). Nie przyznano AP statusu E3, DG-01, DK-01 ani CI/PDF. Nie uruchomiono testów. Aktualne drzewo wskazuje 739 plików chapters/pl/**/*.tex; pełnego skanu przychodzących nie wykonano. GitHub code search obejmuje gałąź domyślną, nie jest dowodem pokrycia ITER6. Potrzebny skan przypiętej migawki, obejmujący również importy, testy, manifesty i archiwa. Odczytano plany AA i ALG; nie znaleziono w odczytanych fragmentach jawnego przekazania praw modyfikacji tych źródeł AP-owner. Raport nie jest takim przekazaniem. Nie aktywować AP równolegle z niezmienionymi właścicielami etykiet. Nie usuwać części AA-12/13/23 przed rozliczeniem AP-05/09/10, zachować numery i historyczne odsyłacze aż do atomowej migracji.

Następnie: przygotować skan odbiorców na ITER6 w partiach lub wykonawczym środowisku repozytorium i uzgodnić własność AA/ALG; potem przygotować nieaktywne szkice AP-01–04 wraz z mapą źródło→fragment i walidacją przed atomową aktywacją. Nie tworzyć nowych przykładów.
