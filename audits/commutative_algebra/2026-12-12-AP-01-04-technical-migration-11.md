# AP-01–04 — projekt technicznej migracji, partia 11

AP-owner; odczyty ITER6, bez atomowej migawki całego drzewa. AGENTS 601eb2ded9c7e0ab844e288344be7981eaf09d8a, plan lokalny 0669084fbdf749c5ed65a516b175fc4b7b0a7c30, katalog 8e248f31673aa9ffb7aa38282324f31515f16a0e, inwentaryzacja 0a4bc78e7b6bb44695c7cc77bbfe466c63eafa4d; ponownie pobrano standardy, plan globalny, instrukcję pilotażu i CI, rejestry M 87a9ff54ed9a75b9f326e3fee97a17f8915e26d1, E 710e14a6cc2268ade62e34955c1e94792f014194, kanoniczny c59ec7e6ce07838a98f9dc180bd5e34a26bb1fc6. Nie przejmowano zakresów AA/ALG.

## 1. Aliasowanie
Konfiguracja ALIASY_PO_SCALENIACH.json pozostaje na blobie 34106c0b3626abc4658534b90c8f21454671bfa6 (3760 kwalifikowanych, 24 źródłowe). Porównano wszystkie klucze z mapą preflight: brak już istniejących kluczy kwalifikowanych dla 93 przenoszonych wystąpień i brak kwalifikowanych aliasów wskazujących te stare cele. Dokładnie pięć istniejących aliasów źródłowych DA wskazuje przenoszony materiał. Wszystkie cztery szkice zgodne z blobami partii 10; ponownie wyodrębniono 82 rzeczywiste kwalifikowane etykiety, bez braków i powtórzeń względem mapy.

[Nieaktywny projekt JSON](2026-12-12-AP-01-04-alias-proposal-11.json), commit 3641ab97364fec00ed209ee076305398f9821d70: 93 nowe kwalifikowane aliasy, 5 zamian istniejących aliasów źródłowych (before/after) i 5 nowych dla prefiksu AP-. Statycznie sprawdzono 93 unikatowe klucze, 82 cele, brak konfliktów kluczy z konfiguracją i brak łańcuchów do projektowanych celów. Po zastosowaniu bez innych zmian 3853 kwalifikowane i 29 źródłowych. Projekt nie jest wejściem produkcyjnego resolvera ani nowym rejestrem audytowym. Przed zastosowaniem sprawdzić bazowy blob i aktualną obecność fizycznych właścicieli.

label_registry.py 15602aab36bc71cc1ec1e85424e1bc9868b57a6c: dokładna kwalifikowana etykieta ma pierwszeństwo przed aliasem; alias źródłowy jest natomiast sprawdzany przed zwykłym lokalnym/globalnym wyszukiwaniem. Zatem nie stosować projektu przy pozostawieniu starych fizycznych właścicieli; alias źródłowy wymaga szczególnej kontroli, by nie zasłonił prawidłowej etykiety. Specjalne prefiksy xr-hyper są obecnie ograniczone do P1–P4, AP- nie ma automatycznej obsługi. Zachować stare AA- aliasy DA dla zgodności aplikacji, w pięciu fizycznych odsyłaczach proponuje się AP- i osobny import AP w masterze DA, nie usuwać importu AA. Decyzja o prefiksie jest projektem; nie zmieniono źródeł. Przed wdrożeniem sprawdzić aux i cykl kompilacyjny. Dla atlasref nie zakładać, że makro generujące tekst drugiego argumentu zapewnia rzeczywistą numerację PDF.

## 2. Rejestracja AP
latex_parser.py bfe27abc3acaa5838c376e548fe231c4cef4bab8: w PREFIX_DOMAINS dodać AP, w REPOSITORY_CATEGORIES commutative_algebra -> AP; bez tego module_id zwraca nazwę pliku zamiast AP-01 itd. Parser rozpoznaje kwalifikację AP-01 przez istniejący regex; nie trzeba poszerzać regexu. Dodać regresję dla czterech rzeczywistych ścieżek, domeny i etykiet w indeksie. Sprawdzić pozostałe mapy frontend/backend/config/importerów oraz generowane dane aplikacji w wykonawczym checkoutcie.

tools/generate_measure_manifests.py 9985962e49352bb866f02ce76e0952a36a865e83: dodać AP do choices i selected; generator pobiera bajty z git show HEAD:path, więc manifest generować z już zapisanych źródeł na gałęzi przygotowawczej i sprawdzić --check. Nie wpisywać skrótów z niezapisanego drzewa. Katalog książek nadal 35 pozycji bez AP. Przygotować master i kolejność AP-01..04, katalog, inwentaryzację, cztery rejestry, kolejkę i metadane; zachować statusy wyłącznie na podstawie pokrycia. Router CI odrzuca niezarejestrowane książki według aktualnej instrukcji CI: jawnie zarejestrować AP, zachować bramki AA/ALG/DA, dodać manifest i właściwą kompilację AP z kontekstem. Pełny odczyt workflow i konfiguracji jeszcze otwarty.

## 3. Testy — odczyt 15 plików
Pięć testów aplikacji plus wspólny fixture:
- test_api_qualified_migrations.py 5d54e0ff2b78c94921f6ecdb95bb22912e4bb016 — analogiczna regresja AP wszystkich 93 starych kwalifikowanych kluczy do rzeczywistych etykiet i entity_id; stale/duplicate/chained/missing fail closed, także 11 scalonych etykiet o zmienionej nazwie.
- test_label_registry.py 879c059d754caa3bfa106aa80c6cf60d5593e916 — w.60–72 aktualizować DA-10 do AP-02, testować także nowy AP- prefiks i brak przecieku zakresu DA-11; uogólnić na wszystkie 5 przypadków.
- test_abstract_algebra_geometry_category_graph.py 56cf216d8b9f909f92820d6886e30f3a7e5d7c8b — w.22–30 źródła i cele historycznych krawędzi trzeba rozliczyć po wycięciu; uwzględnić przeniesione źródła AP i zachowane krawędzie ALG/KAT; nie kasować testu.
- test_algebraic_geometry_graph.py 325c241e7a8c530a64cd86758c8a61e32f3e049a — rozliczyć oczekiwania wskazane w partii 1, nowe AP jako rzeczywiste cele, nie zmieniać oczekiwań nieprzenoszonych jednostek (np. DVR, snopy).
- test_included_labels.py 32bc78df3d3ee585d9c82bf85e44f4fb3469c146 — zachować regresje include, duplikatów i pochodzenia; obecny test nie dowodzi importów xr-hyper.
- canonical_migration_fixture.py f9b606132b467b421d791f42202e981b0ea19ce7 — canonical_owner(document) jest funkcją rozdziału, a AP dzieli AA-12 i AA-13 według etykiety. Nie dodawać prostego mapowania rozdziału AA-12→AP-02; rozliczyć pary (document,label) i faktyczne target_label niezależnie od starej etykiety. assert_reference_targets obecnie wyszukuje literal.split("::",1)[1], co jest błędne dla zmienionej nazwy; test musi sprawdzać jawny docelowy label. Nie utożsamiać expected alias z dowodem produkcyjnego rozwiązania.

Dziewięć testów/plików regresyjnych tools/tests:
| Plik | Blob | Wymaganie |
|---|---|---|
| test_abstract_algebra_ch12.py | 312109ea83300a1701353b5aeb19b78087e1c62b | 46 metod testowych; rozdzielić źródła AP-01/02/03 i zachować regresje |
| test_abstract_algebra_ch13.py | b7611aedc75da4c61a808ff3d40fd7254ba189d7 | 17 metod; zachować materiał AP-05/10 oczekujący w AA; rozliczyć 21 starych etykiet |
| test_abstract_algebra_ch14.py | 8ef0c91351fc3d67ebe34a696be3f8d999b4e683 | 25 metod; AP-04 i zależności w obrębie mastera AP |
| test_abstract_algebra_cross_aa09_12_43.py | 163a86bedff6f00e4a25249bc6e42cebda0802b4 | 9 metod; lokalizacja AP-02, DA, unikatowość i odsyłacze |
| test_abstract_algebra_cross_aa09_14.py | 47a0d3d04cdbec8cb455c82dd35b3c90c0bcd2e8 | sprawdzić konwencję 0∉S w kontekście właściwego wyniku, dodać 0∈S dla szerszej konstrukcji |
| test_abstract_algebra_cross_aa09_14_confirming.py | 9b92ff2a0b6229505707c23505f3218e6f9fbd0d | plik odczytany, zachować historyczną regresję; szczegółowy zakres wykonawczy otwarty |
| test_abstract_algebra_cross_aa12_17_23.py | 9f8027b949bc1d5a642210ffcfb5453fc997a1c4 | 6 metod; 82 historyczne etykiety i 37 ref, zachować kontrolę po rozdzieleniu właścicieli |
| test_abstract_algebra_cross_aa13_39.py | df7b83d8caefd6c4fedb45aa014ffa836cc2c319 | 8 metod; aa:def:noether-full i aa:tw:krull-localization-primes muszą działać przez bezpośrednie aliasy oraz pełne tezy |
| test_abstract_algebra_cross_aa14_16_18.py | 240fb8d919cb273a8afcfd9c32b3086cd5ea276b | 6 metod; AP-04, AA-16/18, Nakayama i tensor; rozliczyć 81 starych etykiet |

Liczniki metod są leksykalne, nie wykonane testy. Dwa pliki bez metod test_* nie zostały uznane za puste testy. Nie zmieniano testów ani nie uruchamiano CI. Konkretny zakres pozostałych importerów, testów i workflow wymaga aktualnego drzewa.

## 4. Kolejność wdrożenia
Najpierw uzgodnić właścicieli AA/ALG i dokładne fragmenty pozostające w AA-13/23 oraz ALG-00/01/04; zachować numery rozdziałów i nie usuwać wyników dalszych AP. Na gałęzi przygotowawczej w jednym spójnym stanie źródła AP + zmiany starych właścicieli + importy + katalog + konfiguracja aliasów + parser + testy + rejestry i CI. Manifesty generować z zapisanego kandydata i dopiero potem odebrać całość. Sprawdzić wszystkie cele, źródła i graf, brak duplikatów, preambuły i aux, regresje matematyczne, PDF i aplikację. Nie aktywować AP równolegle z dawnymi właścicielami. Bez ponawiania odebranych audytów niezmienionych jednostek. Pełne drzewo, produkcyjny resolver, wykonawcze testy i CI/PDF pozostają otwarte. Następnie uzgodnienie rzeczywistych granic i praw modyfikacji AA/ALG, kontrola ścieżek pozakatalogowych i pozostałych map rejestracji, przygotowanie kompletnego kandydata.
