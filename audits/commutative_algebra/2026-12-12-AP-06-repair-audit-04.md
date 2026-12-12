# AP-06 — domknięcie szkicu i pierwszy pełny audyt naprawczy, partia 4

AP-owner; zakres wyłącznie nieaktywny szkic AP-06. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan fad9f33ff28762d9d24991df0c232148380472b4. Punkt wejścia e44ab79489b27d0444a58c1268d774da6b7bc6c7, blob bdb4c66489809b274944a92d3327a1a88d5ade63. Domknięcie treści 89e9c51f1664c1c2ed8de6bf04fcef7d5b8e9106, blob a3cad982f5365603f6ddeb6866acd0120cadbcc3; naprawy da80c865f8f2a39e586d78e107bbd501982e51f0, końcowa korekta f1dec115c5ed645307f80e2151a2cf8a846c2f29, aktualny blob 8335ec6694b85d449d76106f438585b8cec51a03.

## Pokrycie i decyzja

Odczytano pełne drzewo katalogowe na migawce e44ab794, rejestr tematów, inwentaryzację, plan lokalny i globalny. Rozpoznanie źródłowe ukierunkowane na AA-09/16/17/18, ALG-00/04/12/13/18/22/23, KAT-23/24, AT-03, AP-01/02/04/05, archiwa AA-13 i ALG-04, wraz z wcześniejszym rozpoznaniem ALG-17. Trzy zapytania indeksu GitHub (skończenie prezentowany + płaski; finite presentation + flat; lokalnie wolny + rzutowy) nie zwróciły trafień; indeks obejmuje domyślną gałąź i nie jest dowodem braku w całej bibliotece. Nie wykonano pełnego tekstowego skanu wszystkich źródeł i archiwów. ALG-22 w.877–879 przytacza skończenie prezentowany moduł lokalnie wolny jako skończenie generowany rzutowy bez pełnego dowodu; ALG-23 w.511–512 używa przejścia od składnika prostego do rzutowości i lokalnej wolności. ALG-04 zawiera uwagę o lokalnej płaskości. AA-16 pozostaje właścicielem ogólnej teorii modułów rzutowych, AA-18 ogólnej definicji płaskości i implikacji rzutowy => płaski, AP-05 skończonych prezentacji. W przejrzanym materiale nie znaleziono pełnego dowodu całej równoważności. AP-06 przygotowuje pełny algebraiczny rdzeń; ostateczną deduplikację i przełączenie odsyłaczy rozliczyć przed migracją, bez zmian aktywnych źródeł w tej partii.

## Odczyt naprawczy

Odczytano kolejno 10 sekcji, 18 dowodów, wszystkie 19 oznaczone jednostki teoretyczne (18 z dowodem i jedna definicja) oraz akapity wprowadzające. Poniżej status odczytu naprawczego: OK oznacza brak wykrytego defektu w tym odczycie, N oznacza wykrytą i naprawioną lukę (nie jest to czysty odczyt stabilizacyjny). R3 i S3 rozdzielone.

| Jednostka | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| Kontekst rozdziału, płaskość i tensor | OK | OK | pierścień zerowy, moduły unitarne, typy tensorów, prawostronna dokładność |
| ap:lem:flat-injections | OK | OK | uzupełnienie iniekcji do krótkiego ciągu |
| ap:thm:flat-ideal-criterion | OK | OK | przejście od ideałów skończonych do dowolnych, indukcja dla skończonego wolnego i skończony nośnik, podniesienie do wolnego |
| Kontekst lokalizacji | OK | N | jawne typy M,N oraz dziedzina i przeciwdziedzina zlokalizowanego homomorfizmu |
| tw:lokalizacja-plaska | OK | OK | dobrze określona odwrotność, naturalność, przypadek 0 w S |
| ap:lem:flat-base-tensor | OK | N | działanie lewostronne zamiast notacji prawego działania na U |
| ap:thm:flat-base-change | OK | OK | oba kierunki zmiany pierścienia i składania, naturalność |
| Kontekst lokalizacji w ideałach | OK | OK | R_p i M_p, ideały maksymalne pierwsze |
| ap:lem:flat-local-zero | OK | N | suma mnogościowa zamiast zakazanej terminologii |
| ap:thm:flat-local | OK | OK | lokalizacja jądra i test przy wszystkich maksymalnych |
| ap:thm:flat-local-ring-map | OK | OK | przeciwobraz pierwszy, dobrze określone R_p->A_q, A=0 |
| ap:def:faithfully-flat | OK | OK | wierność jako iniektywność na zbiorach homomorfizmów |
| ap:thm:faithful-flat-criteria | OK | OK | anihilator elementu, faktoryzacja różnicy, pierścień zerowy |
| Kontekst PID | OK | N | jawny odsyłacz AA-17 i konstrukcja ciała ułamków przez lokalizację |
| ga:thm:family-pid-flat | OK | N | jawne kwantyfikatory r,m; dowód historyczny bez zmian |
| Kontekst kompleksów i Tor | OK | OK | typy stopni, różniczki, kohomologia, tensor kompleksu |
| ga:lem:family-flat-complex | N | N | n całkowite >=0, reguła naturalnego homomorfizmu, brzeg n=0 i q=n oraz typ iniekcji; zachowana etykieta |
| Kontekst lokalnego pierścienia artinowskiego | OK | OK | nilpotentność jedynego ideału maksymalnego |
| ap:thm:flat-artin-local-free | OK | OK | dowolna baza, surjekcja bez skończonego generowania, Tor i nilpotentność jądra |
| Kontekst R_1 oraz R_n | OK | N | jawny izomorfizm dla n=1 |
| ga:thm:family-dual-flat | OK | OK | dobrze określony izomorfizm, generowanie i niezależność bez ograniczenia rangi |
| ga:thm:family-higher-flat | OK | OK | anihilatory t^j, najmniejszy wykładnik przy niezerowej równości, przypadek pustej bazy |
| Kontekst prezentacji i rzutowości | OK | OK | odsyłacze AP-05/AA-16 i pełne warunki |
| ap:lem:fp-finite-kernel | OK | OK | jawne podniesienia A,B i generatory ker p; zerowe rangi |
| ap:thm:fp-flat-local-free | OK | OK | dwukrotna Nakayama, skończone generowanie jądra, zanik Tor, ranga 0 |
| ap:lem:fp-hom-localization | OK | OK | lokalizacja jądra między skończonymi potęgami, naturalny wzór |
| Kontekst spektrum i lokalnej wolności | OK | N | jawna definicja Spec przed pierwszym użyciem w tym kontekście, D(s) i zależność rangi od punktu |
| ap:thm:fp-flat-projective | N | N | wzmocniono warunek lokalnej wolności: bez założenia skończonej prezentacji; dowód skończonego pokrycia, zejście skończonego generowania M oraz ker q, lokalizacja Hom i globalne rozszczepienie; typ b |

Łącznie 28 zakresów odczytu (19 oznaczonych jednostek oraz 9 akapitów/kontekstów). Naprawy R3/S3 zapisane w źródle; brak nadania formalnego DK-01. Odczyt naprawczy nie jest pierwszą czystą stabilizacją. W nowym materiale zachować procedurę 2+1; dla udokumentowanych wcześniejszych odbiorów ALG-18 nie powtarzać niezmienionych dowodów, zmienione sformułowania i argument kompleksu wymagają lokalnej rewalidacji według właściwego zakresu wcześniejszych odbiorów i AGENTS §5.1. Nie zmieniano aktywnego ALG-18.

## Kontrole i bloby

1326 wierszy, 20 etykiet w tym rozdziałowa, 18 proof, 0 nowych przykładów; 26/26 lokalnych wystąpień ref, 28/28 różnych fizycznych celów atlasref w 10 źródłach (39 wystąpień). Sprawdzono zagnieżdżenie środowisk i unikatowość etykiet wewnątrz szkicu. AP-05 cel istnieje fizycznie w nieaktywnym szkicu, nie jest to dowód dostępności w produkcyjnym resolverze.

Zależności: AA-09 8942c64cfaeb7bff5570e19f5d1052242afff12d; AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07; AA-17 23424638c09ec72769121d685ce96903039d85da; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; AP-01 e3d64f8e2fcc48ece1747bbde75e5d6351a7048c; AP-02 8e3db6109456cea2e30f50360be24672cff09d8e; AP-04 2b155a23e66525c6cdf9781efb5522801e7d97f2; AP-05 9b05af4047daade14e3c5a890155e852d4085e8a; KAT-24 9cde627131db132316eaf3b358343638bbdfbed8; ALG-22 eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31; źródło historyczne ALG-18 974c9e0b9f9134f498789319f0b907cd36e4335d.

Rejestry DG-01, E3, kanoniczny, manifest AP odczytane: brak aktywnego AP-06. Wpisy historyczne ALG-18 odnoszą się do zgodnego blobu 974c9e0b. Nie modyfikowano rejestrów aktywnego materiału, manifestu, aliasów ani mastera. Brak CI/PDF i produkcyjnego resolvera zgodnie z kolejnością §6 AGENTS; pełny tekstowy skan importerów pozostaje do przygotowania migracji. Następnie pierwsza czysta stabilizacja AP-06 oraz lokalne uzgodnienie zmienionych historycznych jednostek, kontrola semantyczna zależności i otwartych statusów; kolejne czyste odczyty zgodnie z procedurą. Bez aktywacji przed formalnym odbiorem i integracją AP-01–05.
