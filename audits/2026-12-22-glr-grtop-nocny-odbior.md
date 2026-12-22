# Nocny przegląd grup Liego i grup topologicznych — 21/22 XII 2026

**Baza:** ITER6, `58e6e93d7d530469bf45086e56a6c2a813b7edb6`. Odczyty wykonano na 28 przypiętych źródłach. W trakcie odczytu nocnego nie zmieniono produkcji ani centralnych rejestrów. Kandydat integracji zawiera naprawy odtworzone z przypiętej podstawy: 21 zmienionych plików, wszystkie 28 wynikowych blobów po aplikacji patcha identyczne z lokalnie zweryfikowanymi plikami. Inwentarz pomocniczy z odczytu lokalnego identyfikuje jednostki i deltę; nie jest konkurencyjnym rejestrem formalnych statusów.

## Zakres odbioru

| Typ | GLR-01–14 (w tym 7.4) | GRTOP-01–14 |
|---|---|---|
| Odczyt naprawczy matematyki | 14/14 rozdziałów, drugi odczyt 7.4, 9, 12, 14 | 14/14 rozdziałów, dodatkowy odczyt 5–7 i 9–11 |
| R3 (hipotezy i sensowność) | 90 bloków definicji, twierdzeń, lematów, stwierdzeń, wniosków; bez fałszywej tezy z powodu brakującej hipotezy | 139 takich bloków; poza lukami uzasadnień i typów bez fałszywej tezy |
| S3 (typy, notacja, kontekst) | odczyt rozdziałów i bloków, 9 plików z poprawkami | odczyt rozdziałów i bloków, 12 plików z poprawkami |
| DG-01 (ciągłość dowodów, zależności) | odczyt głównych dowodów, uzupełnienia w 1, 7, 9, 12, 14 | odczyt głównych dowodów, m.in. 4, 5, 7, 10, 13, 14 |
| E3 (przykłady i obliczenia) | osobne kontrole krat A2 i U(2), 192 dokładne faktoryzacje w SL(3,R), widmo ad H w su(2,1) oraz weryfikacja przykładów w odczycie | osobne kontrole jednostajności, cykli permutacji, redukcji reszt, miar afinicznych, dualności i O(2); dodatkowo pozostałe zasadnicze przykłady w odczycie |
| Polszczyzna | odczyt, poprawki, 0 trafień skanera leksykalnego | odczyt, poprawki, 0 trafień skanera leksykalnego |
| Spójność między tomami | potwierdzono konwencje modularności, nakrycia, ilorazy i działania | potwierdzono tę samą konwencję |
| Odbiór techniczny lokalny | 196/196 odsyłaczy źródłowych, 85 stron, 209/209 linków wewnętrznych PDF | 334/334 odsyłaczy źródłowych, 101 stron, 378/378 linków wewnętrznych PDF |

Inwentarz zawiera 90/139 formalnych bloków twierdzeniowych i definicyjnych, 80/114 środowisk dowodowych oraz 23/42 środowiska przykładów. Liczby są **inwentarzem**, nie dowodem pełnego formalnego pokrycia. Odczyt nie uprawnia do awansowania wszystkich jednostek w rejestrze bez oddzielnego protokołu per jednostka, zweryfikowanego produkcyjnego CI i uzgodnienia z właścicielem.

## Najważniejsze defekty i lokalne naprawy

### Grupy Liego
- **GLR-09, glr:ex:pi1-kraty-a2-u2:** niespójny czynnik 2π w współrzędnych pierwiastków. Zapisano \(H=i\,\mathrm{diag}(x)\), okresy przez \(\exp(2\pi H)\), wyprowadzono \([H,E_{ij}]=i(x_i-x_j)E_{ij}\), bez zmiany końcowych grup podstawowych. Doprecyzowano identyfikację funkcjonału z wektorem i rzut kraty na część centralną.
- **GLR-07, §7.4:** jawne typy obu działań infinitezymalnych w przykładzie okręgu, generator jądra nakrycia; przenoszenie nawiasu pól związanych z odwzorowaniem przez regułę łańcuchową. Także definicja całkowania algebry przed twierdzeniem Liego III.
- **GLR-12, glr:thm:krata-unimodularnosc:** ciągłość funkcji log Δ na ilorazie, a zatem borelowskość pasów; regularność podniesionej miary z dokładnego twierdzenia ME-20; odpowiednie użycie wcześniej dowiedzionych faktów o mierze Haara. 
- **GLR-14, glr:thm:paraboliczne-komora i glr:thm:bruhat-rzeczywisty:** typ dyfeomorfizmu ilorazów, definicja komory, normalizacja w SL3, domkniętość czynników w G, jeden składnik wagowy stałej prostej, jądro Ad i skończoność centrum SU(2,1). Ponowne sprawdzenie argumentu od granicy do topologii komórki i składowych P_J.
- GLR-01 regularność okręgu; GLR-05 rozkład przestrzeni stycznej i dziedzina przekroju; GLR-06,10,11 niezręczności językowe; GLR-12 zapis domknięcia półotwartego sześcianu.

### Grupy topologiczne
- **GRTOP-05, grtop:lem:uzupelnienie-jednostajne:** projekcja do metryki jednej pseudometryki nie musi być topologicznym odwzorowaniem ilorazowym dla wyjściowej topologii. Kontrprzykład: dyskretna R z dopuszczalnymi relacjami metryki zwykłej. Zastąpiono przez naturalną surjekcję na klasy; poprawność konstrukcji uzupełnienia pozostaje.
- **GRTOP-04:** pełne uzasadnienie alternatywy ultrafiltru, wprost z niepustości skończonych przecięć i maksymalności.
- **GRTOP-07:** zakres V∈N dla funkcji pokrycia, norma na K×L w dowodzie Fubiniego, n w formule modułu automorfizmu, zbiór borelowski przy sklejaniu miary, doprecyzowania oznaczeń w przykładach.
- **GRTOP-09:** typ Φ, domkniętość obrazu całej dziedziny, poprawa zdania o zwartości T.
- **GRTOP-10:** przypadek pustego łańcucha w zastosowaniu lematu Zorna, zachowanie działań przez złożenie zgodnych charakterów, brakujący rachunek K+K przy podgrupie dyskretnej; ujednolicono termin generowana przez zbiór zwarty.
- **GRTOP-13:** graf Cayleya–Abelsa niepusty, jawny wybór U zwartej otwartej z twierdzenia van Dantziga, doprecyzowanie G; wzory zapewniające zachowanie relacji równoważności ciągów Cauchy'ego i przedłużeń działań w Q_p.
- **GRTOP-14:** sprecyzowanie podgrupy G_0, wymagania przeliczalnej bazy i typów projekcji na ilorazy.
- GRTOP-02,03,06,08,12: korekty typów, prostsze sformułowania, jawna lokalna zwartość G° przed użyciem wyniku.

## Odbiór i dalsze kroki

- Działają wszystkie lokalnie rozwiązane odsyłacze obu tomów (530/530). Zewnętrznych linków internetowych w PDF nie testowano po sieci; nie są to odsyłacze Reader do źródeł Atlasu.
- PDF GLR 85 stron bez błędów i ostrzeżeń; GRTOP 101 stron, wyłącznie dwie odziedziczone uwagi Underfull dotyczące tabeli indeksu Haara. Indeks wizualnie czytelny, bez kolizji. Ogląd zmian składu i czterech wcześniejszych ilustracji nie ujawnił uszkodzeń. 
- Pakiet zawiera tylko źródła i dowody lokalne. Należy uzgodnić faktyczny centralny stan E3/DG-01, R3/S3 i rejestrów na hashach kandydatów oraz przeprowadzić izolowany odbiór produkcyjny. Historycznych wyników i niezmienionych jednostek nie należy resetować ani powtórnie przeglądać bez uzasadnienia.
- Nie wykonywano nocą globalnego CI innych skryptów ani scalenia.

### Faktyczny stan centralnych rejestrów na przypiętej podstawie

- Katalog books.json zawiera 14+14 rozdziałów obu tomów.
- GLR nie występuje jeszcze w trzech rejestrach: audit_registry.json, global_detail_audit.json, example_detail_audit.json.
- GRTOP figuruje w global_detail_audit.json jako pending w 14/14 rozdziałów, a w example_detail_audit.json jako E0 w 14/14. W audit_registry.json M/E podłączono dla GRTOP-07, pozostałe wpisy obu rodzajów mają unknown.
- Jest to brak rozliczenia formalnego, nie dowód braku wcześniejszych audytów. Zachować istniejące raporty merytoryczne, zweryfikować ich bloby i uzupełnić tylko faktyczne rozbieżności centralnie.

### Rozliczenie historycznych świadectw przed nocnym pakietem (07:00)

- PR #84 GRTOP 01–14, #86 GLR 01–14 i #87 GLR 7.4 są rzeczywiście scalone. Dla #87 commit scalający to dokładnie przypięty ITER6. 
- Odczytano na przypiętej podstawie 20 osobnych dokumentów E3/DG-01 i S3/R3 GLR-01–10 oraz 26 analogicznych dokumentów GRTOP-01–14 (13 i 14 wspólnie). Żaden z tych 46 dokumentów nie zawiera wprost obecnych blobów z przypiętej podstawy. To dokumenty wcześniejszych wersji, a nie brak historii odczytów. W PR #86 nie było osobnych dokumentów o tych nazwach dla GLR-11–14; są dokumenty wspólnego odbioru GLR-01–13 i kandydata GLR-01–14. Nie stwierdzamy braku wcześniejszych audytów na tej podstawie.
- Raport GLR-07 §7.4 z PR #87 wprost wskazuje zgodny obecny blob fe9d6c8ab7bbd11b6c9e42b0460e56883a3dc0ff, obejmuje audyt naprawczy, E3/DG-01, R3/S3 i lokalny PDF/Reader. Ten dowód ma być zachowany i uzupełniony jednorazowym odbiorem rzeczywistej delty nocnej, a nie powtórzeniem niezmienionego zakresu.
- Przy PR #84 na head 09a9fefc870a186373d1d44a8d06525daf9c9628 potwierdzono sukces 50861480885 (migracja miary Haara) i pozostałe widoczne historyczne kontrole. Dla #86 na head 4ff28d9f0f065244fa87979f5b084c4176cfb3ff produkcyjny Lie groups book 50902831220 przeszedł. Dla #87 na head b12dda3256ed3555fa38dfabc6866d04be369424 przeszedł Lie groups book 50903620719. To wyniki poprzednich zmian, nie obecnego lokalnego patcha.
- Zmiana treści przez tę noc nadal czeka na centralne rozliczenie na własnych blobach, w tym uzupełnienie formalnych rejestrów i odbiór techniczny zmienionego zakresu.

## Bloby źródeł kandydata

| Plik | Przed | Po |
|---|---|---|
| chapters/pl/lie_groups/01-grupy-liego-i-podstawowe-grupy-macierzowe.tex | d20341e4966ecfae714cda865aba909716e3f601 | 192c5ed3594d26a50f100fd219cd72a08ffe5e60 |
| chapters/pl/lie_groups/05-dzialania-gladkie-i-przestrzenie-jednorodne.tex | 6b78ade9ead933e2673855019725a4be45c9345f | 66c6657de7ee43d34834aff585619a56667b93f0 |
| chapters/pl/lie_groups/06-nakrycia-grupowe-i-ilorazy-centralne.tex | d3581f70698cee83418ee114e9e3dafeafbd7c85 | c090488a13227022be41213d9d651c3101732e22 |
| chapters/pl/lie_groups/07-calkowanie-homomorfizmow-i-algebr-liego.tex | fe9d6c8ab7bbd11b6c9e42b0460e56883a3dc0ff | fcfb998d6c0adf7107f450ecebe14ef621e700a6 |
| chapters/pl/lie_groups/09-zwarte-grupy-liego-maksymalne-torusy-i-grupa-weyla.tex | 13dd9a30580b7d531884240038ac876816253f93 | 1ef1998725c2d85d3abd1a7d3bf414ac4103b113 |
| chapters/pl/lie_groups/10-rozklady-polarne-cartana-i-iwasawy.tex | d4b59798214c12b2eba3b868b4d1edbd43d93ca9 | 0406c673e2f5901d7aef439883fadd1e31d0b820 |
| chapters/pl/lie_groups/11-izotropia-i-metryki-niezmiennicze.tex | 26cd371d6a9e73293d6ddc7d0c9de5971c01ed3f | ef4305d99f983a9b89ffb1dd187779667333c5ba |
| chapters/pl/lie_groups/12-podgrupy-dyskretne-i-kraty.tex | cfd0661a96fa990b7c8a99b744e29c97e5957f33 | 85bcbdc50d4127cb59f9e8333c765e484b858893 |
| chapters/pl/lie_groups/14-podgrupy-paraboliczne-flagi-i-rozklad-bruhata.tex | 2a374a167eef913c111284705b816897ac24fd0d | b224629fdd8b6b4ebcc4d29f1d4be6d26bc55b95 |
| chapters/pl/topological_groups/02-topologia-grup-przy-jedynce.tex | 2016fdcdd2927194420eacbaf9c33362fb2da5fb | ee8d19331f3919505484b0b33dded265ecf82543 |
| chapters/pl/topological_groups/03-przestrzenie-warstw-i-ilorazy.tex | 060685e12865f1456ce97d3d7a55c10b4b358967 | ad516207ce7f98ac8cb5cb9327cd1286a25a2b2c |
| chapters/pl/topological_groups/04-zwartosc-i-spojnosc.tex | 04bc246d876df89062a765526f045e398cf22d72 | 8d6c69ca86b4bedf22b2dd918794dada92340e63 |
| chapters/pl/topological_groups/05-struktury-jednostajne-i-zupelnosc.tex | 6e132cd7a4576d308e9f4b8b59322aad264602d6 | 86d4f3c31a020297318f9dcb94094adf7837f111 |
| chapters/pl/topological_groups/06-grupy-lokalnie-zwarte-i-proskonczone.tex | 914b81d5e595dad88e6aff62144edf0920a1c824 | 4816b2c06dc4cc39a916b116cd51c02077293671 |
| chapters/pl/topological_groups/07-miara-haara-na-grupach-lokalnie-zwartych.tex | fc52ea0ef030f5cab5c19cecef16e51dd9878d68 | 684640ea1399da54fb178ceb6956d671bb927b24 |
| chapters/pl/topological_groups/08-rozszerzenia-i-iloczyny-polproste.tex | 4791bb5c737019a10abcd8e98b04e75aca4d1ae3 | 3b7c1067a743c9e8c277c3f59d09ae6de6483775 |
| chapters/pl/topological_groups/09-dzialania-wlasciwe-i-przestrzenie-orbit.tex | 669269715004fcc6a36b514063ac56247add2dc0 | 2bac46a9beb90c145e5321e2c63623a0f9e7b40c |
| chapters/pl/topological_groups/10-charaktery-i-dualnosc-grup-abelowych.tex | 95a91c397d7eaca96e6ad9ed7c775eb518dc1e5a | 477a2fffafe0944c192c8f8882dbce06a19112ee |
| chapters/pl/topological_groups/12-struktura-grup-lokalnie-zwartych.tex | c171fe0b0c5238bf67fc4db2be874ac352dc4024 | bd5e8c3896fc4a56c5988683d6ecde9b0e49bbb0 |
| chapters/pl/topological_groups/13-grupy-calkowicie-niespojne-i-grafy-cayleya-abelsa.tex | 3cb6a676b076311d03e80990873980151f5023ea | b40e158d614c28a16fd391686a18eceedda845e9 |
| chapters/pl/topological_groups/14-skladowa-spojna-i-ilorazy-liego.tex | cf24a70921becb9887d71d94cab8d4836cd163e6 | bc4bbcb9dadb1f7cffdab52746faf40b9674116f |
