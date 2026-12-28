# AZ2-02 — izolowany odbiór techniczny i przekazanie centralne

28.12.2026. Właściciel AZ2-owner. Baza `948d4ebb2f2b6af65d8c706145b69365850c0c93`, uzgodniony rodzic `f2d45e5fd473e15b2e45569b592f66e0d17bfc7f`.
Źródło AZ2-02: `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex`, blob `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` (957 wierszy), zgodny z DK-01 na `2162a1ff7e78ade4c55c6030faa6e603344b34c5`. AZ2-01: `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` `e792f462da2ac7adbf29e8196e36826fc8cae4a3` (699 wierszy), bez zmiany przekazanego wcześniej źródła. Raporty merytoryczne zachowują moc na podanych wejściach. Nie powtarzano audytów matematycznych.

## Zakres i master

Nowy nieaktywny kandydat `drafts/pl/complex_analysis_ii/az2-02-master.tex`, blob `27b96adc41d523fd3104abddc155e855cbb43dc1`: źródło poprzedniego izolowanego mastera AZ2-01 `0cc2ce85e9897f3bf3dfd4f2d3b5d85a369acfac`, zmieniono jedynie zakres w komentarzu i na stronie tytułowej oraz dodano wejście AZ2-02 po AZ2-01. Preambuła zgodna z wybranym wzorcem AZ I `books/pl/complex_analysis_i.tex` `bb2f344208c1d5e9601bcd9da4e898fbf636b171`. Blok listings zgodny znakowo z `latex/pl/code-listings.tex` `272631f441b09f5b53048026970490ebcef0d39d`; `sync_code_listings.py --check` na lokalnej kopii rzeczywistej książki wzorcowej 1/1, stale 0, plus bezpośrednia kontrola bloku kandydata. Nie modyfikowano mastera AZ2-01 ani źródeł rozdziałów. Standardowe makro atlasref zachowuje opis tekstowy i nie zastępuje aplikacyjnego resolvera.

## Przypięte zależności obu rozdziałów

| ID | Ścieżka | Rzeczywisty blob | Stan względem poprzednich raportów |
|---|---|---|---|
| ALG-04 | `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` | zgodny |
| AT-04 | `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` | zgodny |
| AZ1-01 | `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` | `99a844b81bb8d224104e155350ca3988dcb67e85` | zgodny |
| AZ1-02 | `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` | zgodny |
| AZ1-04 | `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` | zgodny |
| AZ1-09 | `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | zgodny |
| AZ1-49 | `chapters/pl/complex_analysis_i/49-funkcje-eliptyczne.tex` | `a24382cf2861046fcac04b0dc930eadebf22a2a4` | zgodny |
| DG-01 | `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex` | `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` | zgodny |
| GT-05 | `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex` | `bc3ba7305313760b748ffdee78bf08c1ce6b0532` | delta kontekstu AZ2-01, poprzedni `462acd8f3e1e350478d921429118ec19ac7f4ca8` |
| GT-07 | `chapters/pl/general_topology/07-zwartosc.tex` | `022c8d566dbd24d5f536e9b3008e39aff04cc497` | zgodny |
| GT-09 | `chapters/pl/general_topology/09-aksjomaty-przeliczalnosci.tex` | `b045f24731d6f59e89c6bdc44f3478d3c1f7ff0a` | delta kontekstu AZ2-01, poprzedni `f483271af93842198c094c95f73a68584e835215` |
| AZ1-15 | `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` | zgodny |
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | zgodny |
| AM1-19 | `chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex` | `dde8ad26b80227af2527d142bc1c42bb00f629a4` | zgodny |
| AZ1-14 | `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex` | `83e42709cd35b5bf7ae58f3d12383da12ad61dbe` | zgodny |
| AZ1-30 | `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex` | `4cd515ed574a6b4398244d5c9714148058ee8d03` | zgodny |

8/8 bezpośrednich wejść AZ2-02 zgodnych z DK-01. Z 12 wejść kontekstowych AZ2-01 trzy rozdziały GT zmieniono od jego przekazania:
- GT-05: `def:topog-t0-t1-t2` zmienia zapis kwantyfikatora z „dla każdych x≠y” na „dla każdych x,y∈X z x≠y”; znaczenie T_2 i dowodzone własności niezmienione; sprawdzony dokładny fragment, nie cały rozdział.
- GT-09: `def:topog-druga-przeliczalnosc` identyczna znakowo. `ex:topog-przeliczalna-baza-euklidesowa` jawnie dodaje n∈N i określenie normy euklidesowej; konstrukcja, rachunek i wniosek bez zmiany, stosowalność do C=R² zachowana. Nie powtarzano przykładu.
- GT-07: brak kwalifikowanego wystąpienia w samym AZ2-01; na używanych w AZ2-02 twierdzeniach o trwałości zwartości i zwartych podzbiorach przestrzeni Hausdorffa lokalna rewalidacja wykonana już w E3/DG-01 AZ2-02, ten sam nowy blob. Zmiany innych jednostek nie naruszają kontraktu zwartego zbioru używanego w AZ II. Wszystkie trzy aktualne wpisy GT E3/verified oraz inventory odpowiadają rzeczywistym źródłom.
- Inne zależności niezmienione. Historyczne rozbieżności inventory ALG-04 `e21bc360346f01fa53ff216487b6ef694849feb3` i AT-04 `eb4d962024b86989c7e160b49131c2ff0c53524a` (rzeczywiste bloby powyżej) pozostają zgłoszone centralnie. ALG-04 E2/in_progress dla historycznego bloba i DG-01 E0/pending — użyto rozliczonych kontraktów z przygotowania AZ2-01; AM1-19 E3/verified na historycznym blobie `86d78d009448c7fd734a7bd1c85c22112aa5c95a`, sprawdzony aktualny kontrakt już w przygotowaniu AZ2-02. Nie awansowano statusów właścicieli.

Katalog/rejestry: `catalog/books.json` `7a27bc84868f5fc951e9cdffbc29ba4beb6fc09c`; `catalog/audit_registry.json` `c14efa782ed4045dd658a9874639cf51fe4db996`; `catalog/example_detail_audit.json` `3dae9a7df8b8e54d6125c5dc513690476a794cba`; `catalog/global_detail_audit.json` `510062f6b8f9d2eba420e087b6141416ae907bc7`; `catalog/global_library_inventory.json` `4a722b476acf7c62ebc217e6d657a20a0137cd54`. AZ II nadal nieaktywna książka.

## Kontrole statyczne i kompilacja

- 39/39 etykiet unikalnych w obu źródłach, 29/29 odsyłaczy lokalnych (12+17), 53/53 kwalifikowanych wystąpień (25+28), 39 różnych kwalifikowanych celów o jednoznacznych deklaracjach. 8 wystąpień AZ2-02→AZ2-01. Obie bramki terminologiczne na 2 przypiętych plikach bez naruszeń.
- Standardowy master: pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), wykorzystano lokalny format z odbioru AZ2-01. Początkowa próba nie znalazła book.cls z powodu lokalnych niekompletnych baz plików TeX. Po ustawieniu TEXMF na istniejące rzeczywiste katalogi i TEXFONTMAPS na lokalną konfigurację, dokładny master kończy działanie w babel.sty:4138: brak polish.ldf, Unknown option 'polish'. Nie jest to błąd tekstu rozdziału. Brak standardowego PDF.
- Oddzielna kompilacja diagnostyczna: niepublikowana kopia mastera ze zmianą tylko opcji Babel na `polish,provide=*`, blob `f965db59933eee7735c6a95ed48355303681d0d3`. Oba źródła zachowały dokładne bloby. Trzy udane przebiegi, AUX/TOC/OUT identyczne po 2. i 3. przebiegu, AUX zawiera 39/39 właściwych etykiet, brak duplikatów. Ostatni log: 0 ostrzeżeń, overfull/underfull, niezdefiniowanych odsyłaczy i missing character. Kompilacja diagnostyczna: 20 stron A4, 362678 bajtów, SHA-256 `e32524104acfd5fbfef1de957665fa0b008f3cc09425fa997052df93316580e1`. Obejrzano render 20/20 stron (5 zestawień po 4), w tym komplet AZ2-02 i poprawną numerację rozdziału 2, tytuły i spis treści; bez widocznego przycięcia i nałożenia. Ekstrakcja: 0 bloków poza granicami stron, 0 znaków „??”. Reguły dzielenia wierszy dla języka polskiego pochodzą z angielskiego (jawnie w logu: Hyphen rules for 'polish' set to l@english), zatem nie jest to finalny PDF ani formalny odbiór. Nie publikowano pomocniczego artefaktu.

## Wykonawczy test resolvera — odkryta blokada aktywacji

W odróżnieniu od poprzedniego odbioru wykonano rzeczywisty lokalny test kodu `application/backend/latex_parser.py` `926365d1874a7cba4137f69fcdbcbae39ae07712`, `label_registry.py` `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, `included_labels.py` `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`. Izolowana niepublikowana baza SQLite: dwa rozdziały AZ II i 13 rzeczywistych zewnętrznych właścicieli odsyłaczy; wszystkie 15 blobów potwierdzone git hash-object. Kod niezmieniony. Aktualny `application/config/ALIASY_PO_SCALENIACH.json` `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d`: żaden z 39 kwalifikowanych celów nie wymaga aliasu migracyjnego, brak aliasów źródłowych AZ2-01/02; dla izolowanego przebiegu zapisano odpowiedni pusty zakres aliasów (nie zmieniano wersji produkcyjnej).

1. **Rzeczywiste przewidywane ścieżki kanoniczne** w lokalnym drzewie chapters/pl/complex_analysis_ii/01-…,02-…: wykonanie parsera i resolvera dało AZ2-01 37/37, AZ2-02 37/45, łącznie 74/82. Osiem braków: wszystkie kwalifikowane wystąpienia AZ2-02 odsyłające do AZ2-01, wiersze 9,20,25,30,38,373,414,923. Przyczyna: w `REPOSITORY_CATEGORIES` parsera jest complex_analysis_i→AZ1, nie ma complex_analysis_ii→AZ2; `module_id` zwraca nazwę pliku zamiast uzgodnionego identyfikatora. To blokada techniczna integracji, nie brak deklaracji etykiet.
2. **Lokalna próba diagnostyczna z obsługiwanym płaskim schematem identyfikatorów** (nazwy AZ2-01--powierzchnie-riemanna.tex i AZ2-02--odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex, wyłącznie w kopii testowej; rzeczywiste bloby bez zmian). Ten sam niezmieniony parser, ta sama baza wejść i docelowych etykiet: AZ2-01 12 resolved +25 external_resolved =37/37; AZ2-02 17 resolved +28 external_resolved =45/45, w tym 8/8 do AZ2-01. Łącznie 82/82, 0 missing, 0 ambiguous dla obu kandydatów; 18+21 wystąpień etykiet. Pozostałe źródła stanowią kontekst, nie nadano im odbioru. Nie jest to produkcyjne indeksowanie pełnej biblioteki ani zgoda na zmianę nazw rozdziałów.

**Minimalna zidentyfikowana naprawa centralna:** w parserze dodać mapowanie kategorii complex_analysis_ii→AZ2, odpowiednią nazwę domeny dla AZ2 i test kanonicznych ścieżek/kwalifikowanego odsyłacza AZ2-02→AZ2-01; dopiero w centralnie uzgodnionym kandydacie przeprowadzić integrację książki (katalog, manifesty, routing, preambuły) oraz właściwy pełny indeks/resolver na rzeczywistych ścieżkach. Nie zmieniano wspólnego parsera, aliasów ani infrastruktury w ramach przydziału merytorycznego AZ2.

## CI, przekazanie i następny krok

Sprawdzono aktualną listę 318 plików workflow: brak dedykowanego AZ2; `complex-analysis-i-ch01.yml` dotyczy AZ I, `atlas-content-validation.yml` indeksuje aktywne chapters/pl, nie aktualny szkic drafts/pl. Brak bezpiecznej istniejącej bramki obejmującej standardową kompilację i kanoniczne indeksowanie tego kandydata. Nie uruchomiono niezwiązanego CI ani nie zmieniono współdzielonego routingu.

**AZ2-02 — dostępny odbiór lokalny zakończony, przekazanie centralne; nie formalny PASS.** Zakończono lokalne kontrole, zidentyfikowano reprodukowalną blokadę resolvera i potwierdzono poprawność etykiet przez izolowaną próbę. Otwarte bramki centralne: właściwy zakresowy CI z kompletnym TeX (polish.ldf i polskie reguły dzielenia), finalny PDF i kontrola, mapowanie parsera AZ2 i katalogowy kandydat, produkcyjny resolver oraz formalizacja zgodnych statusów. Zachować oba źródła bez zmian; nie powtarzać audytów merytorycznych bez delty. Nie aktywowano książki; nie publikowano PDF i nie nadano formalnego E3/DG-01. Właściciel AZ2-owner zwalnia przydział merytoryczny AZ2-02.

Uzgodnienie zapisu: `948d4ebb2f2b6af65d8c706145b69365850c0c93` → `f2d45e5fd473e15b2e45569b592f66e0d17bfc7f`, trzy równoległe commity DT (znacznik CI, korekta składu DT-17 i raport, router/test routingu). Źródła AZ2, jego zależności merytoryczne, parser/resolver, preambuły i rejestry bez zmian. Odczyt delty `tools/ci_scope_router.py` `9bdf56c632f53a223b0bb964913a2caca5b15303` → `8ea8d4cff36d94d841910cda396c5554169b3690` i `tools/test_ci_routing.py` `61df25a199c032c6e077bcd9ff5121699800a6b1` → `1285d54b64d4818faa862273f561aa372e65dc78`: jedynie nowe przypisanie workflow distribution-theory-book do DT i test jego wąskiego zakresu; bez routingu AZ II. Zachowano wszystkie zmiany DT.

**Następnie: AZ2-03 — rozpoznanie materiałowe nakryć, monodromii i powierzchni funkcji wielowartościowych, przy przypiętych AZ2-01 i AZ2-02, bez modyfikowania przekazanych wejść.**

Dalsze uzgodnienie przed zapisem: `f2d45e5fd473e15b2e45569b592f66e0d17bfc7f` → `e1eccc0cd8389101dffd434e7502db42d287ab8e`, dwa równoległe commity DT-01–03 i archiwalnych kandydatów DG4/TD4 (GW). Bez kolizji z wejściami, centralnym parserem AZ2, rejestrami, planem AZ II i masterem. Rzeczywisty rodzic zapisu `e1eccc0cd8389101dffd434e7502db42d287ab8e`. Zachowano wszystkie równoległe zmiany.
