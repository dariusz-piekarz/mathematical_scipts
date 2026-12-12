# AP-06 — druga stabilizacja, partia 7

AP-owner; wyłącznie nieaktywny szkic. Punkt wznowienia 3d1507dfb2a0059055a690256b4f308caade60be, drzewo 7e8b0ea5c88e1a7e7731567a2516a4c012729d78, AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan add42eb3310aaa53c1cfa408dacad090a3dbc3b7. Źródło a11cc8e9980e8f3ed2e63b0873dfb8f77647e850 zgodne z końcem partii 6. Porównanie pełnego drzewa (nietruncated): 25/25 zgodnych pozycji obejmujących źródło, plan, 11 źródeł zależności/historycznych oraz 12 dokumentów standardów, planu globalnego, inwentaryzacji i rejestrów. Użyto poprzednio odczytanych niezmienionych standardów i zależności. Odrębny odczyt źródła: sekcje 1–5, 8, 10 (w.1–593, 761–843, 1017–1358); cztery dowody historyczne z sekcji 6, 7 i 9 wyłączone z ponownego 2+1 na podstawie partii 5–6.

| Jednostka | R3 | S3 | Kontrola w drugim odczycie |
|---|---|---|---|
| Kontekst rozdziału i podstawy tensora/płaskości | PASS | PASS | R przemienny z jedynką, moduły unitarne, R=0, funktor i typy |
| ap:lem:flat-injections | PASS | PASS | Dopełnienie do ilorazu V/f(U), prawostronna dokładność zapewnia pozostałe miejsca |
| ap:thm:flat-ideal-criterion | PASS | PASS | Z dowolnego tensora wydziela się skończony ideał; indukcja używa surjekcji L->I i rozszczepionej inkluzji R^(d-1)->R^d; dla nieskończonej bazy ograniczenie do skończonego nośnika; dla dowolnej inkluzji podniesienie do wolnego i odjęcie obrazu jądra nie zakłada płaskości z góry |
| Kontekst lokalizacji | PASS | PASS | S, M,N, kryterium zerowości i mapa lokalizowana |
| tw:lokalizacja-plaska | PASS | PASS | Niezależność obu reprezentacji, mnożenie przez u w równości tensorowej, addytywność, odwrotności, naturalność, S zawierające zero |
| ap:lem:flat-base-tensor | PASS | PASS | Działania A na pierwszym czynniku, dwuliniowość nad R oraz A, wzór odwrotności zgodny z ograniczeniem skalarów; naturalność w obu zmiennych |
| ap:thm:flat-base-change | PASS | PASS | Zmiana skalarów zachowuje płaskość, składanie korzysta z płaskości A oraz N i właściwego izomorfizmu tensorów |
| Kontekst ideałów pierwszych i maksymalnych | PASS | PASS | Właściwe ideały, lokalizacje i ich pierścienie |
| ap:lem:flat-local-zero | PASS | PASS | Maksymalny nad anihilatorem istnieje przez Zorna; niezerowy element nie znika w tej lokalizacji, przypadek R=0 |
| ap:thm:flat-local | PASS | PASS | Lokalna zmiana skalarów, zgodność tensorów i lokalizacja jądra, test wszystkich maksymalnych |
| ap:thm:flat-local-ring-map | PASS | PASS | Przeciwobraz pierwszy, niekoniecznie maksymalny; odwracalność phi(s), przeniesienie zbilansowania z R do R_p; test jądra jako A-modułu, przypadek A=0 |
| ap:def:faithfully-flat | PASS | PASS | Wierność na homomorfizmach, nie mylić z samym odbijaniem zera bez płaskości |
| ap:thm:faithful-flat-criteria | PASS | PASS | Wierność wykrywa identyczność zerową; iloraz tensorowy; cykliczny podmoduł R/Ann(l) i płaskość; faktoryzacja różnicy homomorfizmów. Zwrot o jednakowych obrazach oznacza równość homomorfizmów pod funktorem, jak w poprzedzającej definicji, nie równość podmodułów obrazów |
| Kontekst lokalnych pierścieni artinowskich | PASS | PASS | S niezerowy, m jedyny maksymalny, nilpotentność, kappa |
| ap:thm:flat-artin-local-free | PASS | PASS | Dowolna, także nieskończona baza; surjekcja v z nilpotentności bez Nakayamy dla nieskończonego modułu; Tor daje iniekcję redukcji jądra; nilpotentność kończy argument |
| Kontekst skończonej prezentacji i rzutowości | PASS | PASS | Definicje AP-05 i AA-16 zgodne, skończone rangi dopuszczają zero |
| ap:lem:fp-finite-kernel | PASS | PASS | A:R^b->R^n, B:R^n->R^b; oba podniesienia z surjekcji i wolności, pAd=0 oraz p(id-AB)=0; rozkład x w jądrze daje dwie skończenie generowane składowe |
| ap:thm:fp-flat-local-free | PASS | PASS | Pierwsze Nakayama dla M/N, skończona prezentacja zapewnia skończone generowanie K; Tor z płaskości M daje iniekcję redukcji K, baza daje izomorfizm, drugie Nakayama. Ranga 0 |
| ap:lem:fp-hom-localization | PASS | PASS | Wzór f/s dobrze określony także przy 0 w S, zgodność z działaniami; Hom(M,N) jako jądro prekompozycji d, skończone potęgi i dokładność lokalizacji; zgodność z wartościami na q(e_i) |
| Kontekst spektrum i lokalnej wolności | PASS | PASS | D(s), definicja Spec i podstawowe otwarte, ranga zależna od punktu, warunek na otoczeniu a nie jedynie w lokalizacji pierwszej |
| ap:thm:fp-flat-projective | PASS | PASS | 1=>2 lokalizacja prezentacji i płaskości; 2=>3 oba homomorfizmy schodzą przez Hom, skończone generatory pozwalają odwrócić wspólny mianownik; 3=>2 skończone pokrycie z ideału jednostkowego, zejście skończonego generowania M oraz K (jądro lokalnie składnik prosty), lokalizacja prezentacji; 2=>4 klasa identyczności w kojądrze Hom znika we wszystkich lokalizacjach, globalne rozszczepienie; 4=>1 id-hq daje skończoną prezentację, rzutowy płaski; R=0 rozliczony |

14/14 nowych/adaptowanych dowodów, jedna definicja i sześć zakresów kontekstu: drugi czysty odczyt bez koniecznych zmian. Cztery historyczne dowody ALG-18 i powiązane konteksty rozliczone w partiach 5–6, nie powtórzono ich odbioru. Łącznie 18/18 dowodów rozliczonych w stabilizacji, z czego 14 po dwóch czystych odczytach, 4 historyczne z udokumentowanym odbiorem. Brak nowych przykładów. R3/S3 osobno; formalny DK-01/DG-01 pozostaje otwarty do sceptycznego i technicznego odbioru.

Kontrola statyczna: 1358 wierszy, 20/20 unikatowych etykiet, 26/26 lokalnych wystąpień ref, 39 wystąpień atlasref do tych samych 28 fizycznych celów na zgodnych blobach, poprawne zagnieżdżenie środowisk. AP-05 nadal nieaktywny, fizyczne cele nie oznaczają produkcyjnego resolvera. Źródło niezmienione; zapis wyłącznie raportu i planu. Nie zmieniano aktywnych AA/ALG, rejestrów, manifestu ani aliasów; nie uruchamiano CI/PDF. Następnie AP-06: odrębny sceptyczny odbiór 14 nowych/adaptowanych dowodów i związanych jednostek, bez ponawiania historycznych odbiorów; następnie przygotowanie odbioru technicznego i migracji przy rozliczeniu AP-01–05.
