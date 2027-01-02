# AZ2-08 — przygotowanie materiałowe

01.01.2027, właściciel AZ2-owner, wyłączny przydział treści AZ2-08. Baza rozpoznania `82189d69177dd24ee567ee5e025f4a25c7c573d7`, uzgodniony rodzic `4a0f1f4fc14fe29c934d13096c976478fbddce55`. Odczyt AGENTS, planu globalnego, lokalnego i standardów DG-01/E3/DK-01/CI; plan lokalny `741f3f6afd57656be5de5652dbf07ad0e52be9fd`. Porównanie bazy i rodzica: trzy niezależne commity (13 ścieżek ANI3, DG4 i planu DG) bez zmiany wejść AZ2. Brak dotychczasowego przydziału AZ2-08 lub szkicu na sprawdzonych ścieżkach; nieaktywny katalogowo. Zachowano zakończone merytorycznie AZ2-01–07, w tym master i przekazanie z `b40abfa1d889d1fefc08c199eed9508fed636be5`.

## Rozpoznanie i właściciele

- AZ1-12, `az1:thm:local-dolbeault`: lokalna rozwiązywalność w mapie dla gładkiej formy typu (0,1), jądro holomorficzne; użycie składowe dla skończonej rangi, nie założenie globalnej surjektywności.
- TOP-24 (AT-24), `def:sheaf-v12`, `lem:stalk-exact-v12`, `def:sheaf-cohom-v12`, `def:at-fine-sheaf`, `thm:at-fine-compact-acyclic`: snopy, dokładność na źdźbłach, iniektywne rezolucje, snopy drobne i acykliczność względem Gamma_c. Na zwartym X wszystkie nośniki sekcji są zwarte, więc Gamma_c=Gamma jako funktory. W AT-24 dowód acykliczności miękkich względem zwartych oparty na jawnym cytowanym kontrakcie (Iversen/Holstein); zachowano ten kontrakt, nie utożsamiano drobności z wiotkością. TOP-09 (AT-09): podział jedności i Stokes, stosowane do zespolonych form przez liniowość.
- KAT-24, `cat:thm:acyclic-resolution`, `cat:thm:derived-les`: jawne dowody porównania naturalnego rezolucji acyklicznych i ciągów funktorów pochodnych. Aktualny formalny E3/DG-01 pozostaje otwarty; zgłoszenie centralne, nie nadano statusu. KAT-29 `3d8de4c42ba711ae30bfb99d222ecbb0c37b849d` E0/pending — kontekst formalizmu snopów i snopifikacji, bez nowej zależności dowodowej z tego rozdziału.
- AZ2-06: tensor, dualna, skręcenia dzielnikowe, lokalne bazy e/z i ze; AZ2-07: własny rozkład Hodge'a, adjoint, harmoniczni przedstawiciele i wymiar H^0(K_X)=g. Nie użyto RR, GAGA, twierdzenia Chowa ani zewnętrznej algebraicznej dualności.
- ALG-04 `tw:serre-hodge-dependent` ma dokładnie żądane parowanie `alpha wedge omega` i warunkowy dowód z przyjętymi Dolbeaultem i Hodge'em. Rozliczono istniejącą jednostkę, nie kopiowano jej dowodu: AZ2 ustala brakujące twierdzenie Dolbeaulta, używa jawnej formuły adjoint z AZ2-07, sprawdza sklejenie antyliniowego odwzorowania i dokładną stałą i normy. `lem:exact-point` dotyczy algebraicznej krzywej; tutaj użyto holomorficznej wiązki i kanonicznego włókna skręconego, bez wyboru identyfikacji z C. ALG-04 nie zmieniany. ALG-09 `42a0f16b2d96eb832c54069af7c4524b2b42ac0c` sekcja `sec:ga9-hodge` podaje ogólny Dolbeault jako wynik zewnętrzny; ALG-14 `5aa20bdc9769ea8718a03cf9e0032174356484ee`, `ga:st:scheme-cohomology-les`, `ga:thm:serre-duality-cited` dotyczą schematów; oba formalnie historyczne E3/verified, reviewed_blob różny od obecnego. Kontekst, nie wejścia dowodu.
- Przeszukano repozytorium (indeks domyślnej gałęzi: Dolbeault, dualność Serre, powierzchnie Riemanna); wyniki obejmują AZ1/AT/ALG, istniejące szkice i archiwa migracji ALG-04. Odczyt archiwalnych `sources/pl/commutative_algebra_migration_archive/ALG-04-before-AP-07-9e93329.tex` i `ALG-04-before-AP-06-be9292f.tex` (bloby `9e933296573b0d0bba354304302295250625f8bf` i `be9292f020830905dbe1733eb1735faa3c497120`): jednostka warunkowa Serre-Hodge identyczna z aktywnym ALG-04. Bez odnalezionego alternatywnego szkicu AZ2-08 w dostępnych wynikach. Wstępny plan historyczny AZ I/II przenosił tylko AZ1-51/52 do AZ2-01–04. Brak pełnego checkoutu wszystkich archiwalnych gałęzi; rozpoznanie ograniczone do dostępnego indeksu i wskazanych źródeł.

## Bloby bezpośrednie i stan formalny

11 źródeł z odsyłaczami (ALG-04 — wyłącznie rozliczenie właściciela, nie użyta jako przesłanka dowodu). Przypięto wszystkie.
| ID | Ścieżka | Blob | E/DG-01 na bazie |
|---|---|---|---|
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | lokalnie zakończony, produkcyjny odbiór otwarty |
| TOP-24 | `chapters/pl/algebraic_topology/24-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex` | `2dcf32c8c5cf2cb7550e73a66e3d37c92cdd6171` | E3 (blob zgodny) / verified (blob zgodny) |
| AZ2-06 | `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex` | `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6` | lokalnie zakończony, produkcyjny odbiór otwarty |
| AZ2-05 | `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` | lokalnie zakończony, produkcyjny odbiór otwarty |
| AZ2-07 | `drafts/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex` | `9a0ef185862d90db1beaf16532e38edccd06eb6c` | lokalnie zakończony, produkcyjny odbiór otwarty |
| AZ1-12 | `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex` | `d4158fe476e07f3252fc37b62875fd9324c8b03c` | E3 (blob zgodny) / verified (blob zgodny) |
| TOP-09 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` | E3 (blob zgodny) / verified (blob zgodny) |
| KAT-24 | `chapters/pl/category_theory/24-funktory-pochodne-ext-i-tor.tex` | `9cde627131db132316eaf3b358343638bbdfbed8` | E0 (brak zgodności bloba) / pending (brak zgodności bloba) |
| ALG-04 | `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` | E2 (brak zgodności bloba) / in_progress (brak zgodności bloba) |
| AZ2-04 | `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` | lokalnie zakończony, produkcyjny odbiór otwarty |
| AZ2-02 | `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex` | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` | lokalnie zakończony, produkcyjny odbiór otwarty |

Dodatkowo AZ2-03 `dc396852412749ddc98661b4a34f5a6705fe46c5` sprawdzony przy kontroli kolizji w AZ2-01–07, bez nowego odsyłacza. DG-01 `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` kontekst trywializacji, nieprzyjęta przesłanka. Wspólne rejestry: books `53c3817469ba4bc0cdd7b5e16b0a201644c6777c`; audit_registry `bc689346b361664d3ccb7ecf59e71f6d3db167fc`; example_detail `32b1a81dea4b441cc7fd189aa6a91a8864718740`; global_detail `7e8fc91d0255f65abb268b051c84e05d21835034`; inventory `c858799282643f8d164dd06ecd0007aab66664c0`. Bez ich modyfikacji i bez aktywacji AZ2.

## Wykonany materiał

Szkic `drafts/pl/complex_analysis_ii/08-kohomologia-dolbeaulta-i-dualnosc-serrea.tex`, blob `6711cea4aeeaa1aecd406f299f0579126bb0519a`, 973 wiersze.

1. Snopy przekrojów, lokalny operator dla skończonej rangi, dokładność na źdźbłach przez AZ1-12.
2. Drobność, acykliczność na zwartym X, naturalne porównanie Dolbeaulta i znikanie w stopniach ≥2; skończoność dla wiązek liniowych i długi ciąg dla dokładnego włóknistego ciągu wiązek. Skończonej rangi wersja porównania służy wyłącznie temu ciągowi; nie rozwijano ogólnej teorii Hodge'a dla wyższej rangi.
3. Parowanie całkowe z ewaluacją czynników wiązkowych, Stokes, dobre określenie i dwuliniowość.
4. Antyliniowa identyfikacja harmonicznych form ze snopem holomorficznych przekrojów K_X tensor L^vee; jawne sklejenie i formuła adjoint, znak dbar z wedge dz=2i dx wedge dy, parowanie i norma L2. Niezdegenerowanie obustronne, izomorfizmy dualne niezależne od metryk, wymiary H^0(O)=1 i H^1(O)=g.
5. Snop skupiony w punkcie, oba dokładne ciągi L(-p), L, L(p) z kanonicznymi włóknami, LES i znikanie przeszkody dla prostego bieguna. Jawna gładka odcięta forma beta, równoważność delta_+(v)=0 z [beta]=0 bez zakładania gładkiej podzielności przez z; nie nadano znaku utożsamieniu klas delta i beta. Pełne residua, przyrost Eulera i RR pozostają w AZ2-09.

1 definicja etykietowana, ponadto ustalenia i definicje w tekście; 13 etykietowanych wyników z 13 dowodami (6 stwierdzeń, 2 twierdzenia, 2 lematy, 3 wnioski), 5 sekcji. Bez nowych samodzielnych przykładów ani rysunków. Zgodnie z zatwierdzonym planem.

## Kontrole statyczne

20 unikalnych etykiet, brak kolizji z AZ2-01–07; 14/14 odsyłaczy lokalnych, 35/35 kwalifikowanych wystąpień (27 różnych celów, dokładnie jedna deklaracja w odpowiednim przypiętym źródle). Parser leksykalny 71 segmentów, 35185/35185 znaków, 0 diagnostyk, samokontrola 21/21. Terminologia i mapy: izolowany plik w ścieżce kanonicznej, 1/1 bez naruszeń, self-test map PASS. Skan standardów 0 kandydatów (wyrażenia dotyczące inkluzji snopów ujednolicone). Statyczne kontrole nie zastępują odbioru matematycznego ani technicznego; nie uruchamiano właściwego CI/PDF ani resolvera wykonawczego na tym etapie.

**Następnie: jeden pełny audyt naprawczy AZ2-08 na blobie `6711cea4aeeaa1aecd406f299f0579126bb0519a`.** Bez formalnego E3/DG-01/DK-01 i bez zmian już odebranych zakresów. Centralny odbiór AZ2-01–07 nadal oczekuje na bramki wymienione w poprzednim przekazaniu.
