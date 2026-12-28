# AZ2-03 — izolowany odbiór techniczny i przekazanie centralne

28.12.2026. Właściciel AZ2-owner, baza `f35d009520c5f1149a56dde96e6d06baac82fa2d`. Ostatni zapis DK-01 `bed300803683859a2baca1fa320da4dfd6545d5d`; od tego zapisu jeden równoległy commit DG (4 ścieżki archiwalne), bez zmian źródeł AZ2 i jego bezpośrednich wejść. Odczytano plan, AGENTS.md i instrukcję pilotażu, zachowano dowody merytoryczne, bez ich ponawiania.

## Zakres
- AZ2-01: `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex`, blob `e792f462da2ac7adbf29e8196e36826fc8cae4a3`.
- AZ2-02: `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex`, blob `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3`.
- AZ2-03: `drafts/pl/complex_analysis_ii/03-nakrycia-monodromia-i-powierzchnie-funkcji-wielowartosciowych.tex`, blob `dc396852412749ddc98661b4a34f5a6705fe46c5`.
AZ2-01/02 zachowują poprzednie przekazanie; AZ2-03 zgodny z DK-01, 1281 wierszy. Żaden rozdział nie jest modyfikowany.

Nowy izolowany, nieaktywny master `drafts/pl/complex_analysis_ii/az2-03-master.tex`, blob `6405be4a1b9680127e956ce4c8e5bc8c05bd67dc`, z istniejącego mastera AZ2-01–02 `27b96adc41d523fd3104abddc155e855cbb43dc1`: zmiana wyłącznie komentarza i zakresu na stronie tytułowej, dodanie wejścia AZ2-03. Preambuła i blok listings bez zmian, zgodnie ze wzorcem AZ I `bb2f344208c1d5e9601bcd9da4e898fbf636b171` oraz kanonicznym `latex/pl/code-listings.tex` `272631f441b09f5b53048026970490ebcef0d39d`. Kontrola sync_code_listings.py --check: wzorzec 1/1, stale 0, blok kandydata identyczny ze wzorcem. Nie edytowano żadnego istniejącego mastera.

## Zależności

Wszystkie 7/7 bezpośrednich wejść AZ2-03 oraz kontekst AZ2-01/02 na blobach zgodnych z poprzednimi dowodami. Poniżej wejścia zewnętrzne (także AZ1-04, kontekstowe z raportu AZ2-02, nieobecne w bieżącym izolowanym indeksie, bo brak kwalifikowanego wystąpienia):

| Ścieżka | Blob | Stan |
|---|---|---|
| `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` | zgodny |
| `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` | zgodny |
| `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` | `99a844b81bb8d224104e155350ca3988dcb67e85` | zgodny |
| `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` | zgodny |
| `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex` | `6a7235de1819226b60878f91af8cbda40b2aefe2` | zgodny |
| `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` | zgodny |
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | zgodny |
| `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex` | `83e42709cd35b5bf7ae58f3d12383da12ad61dbe` | zgodny |
| `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` | zgodny |
| `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex` | `4cd515ed574a6b4398244d5c9714148058ee8d03` | zgodny |
| `chapters/pl/complex_analysis_i/32-przedluzanie-analityczne.tex` | `abfa9578f951373863ff1da15a8992cc4c457990` | zgodny |
| `chapters/pl/complex_analysis_i/49-funkcje-eliptyczne.tex` | `a24382cf2861046fcac04b0dc930eadebf22a2a4` | zgodny |
| `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex` | `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` | zgodny |
| `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex` | `bc3ba7305313760b748ffdee78bf08c1ce6b0532` | zgodny |
| `chapters/pl/general_topology/07-zwartosc.tex` | `022c8d566dbd24d5f536e9b3008e39aff04cc497` | zgodny |
| `chapters/pl/general_topology/09-aksjomaty-przeliczalnosci.tex` | `b045f24731d6f59e89c6bdc44f3478d3c1f7ff0a` | zgodny |
| `chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex` | `dde8ad26b80227af2527d142bc1c42bb00f629a4` | zgodny |

Katalog i rejestry: `catalog/books.json` `e781a5f975062cead3864ef5768c4626f0290df5`; `catalog/audit_registry.json` `6835552429d1e0000765f58b4d85fb699e3980a8`; `catalog/example_detail_audit.json` `c6d4ab7196bfd40e799a6f57c03cfea0043d217e`; `catalog/global_detail_audit.json` `4e9d1527d04851147564e71ef60d82a583726090`; `catalog/global_library_inventory.json` `091a8848d8366c8d3830be9ea002f812210623b2`. Dokładnie zgodne z rewalidacją rejestrów DK-01 na ITER6; AZ II nadal nie występuje jako aktywna książka. Historyczne ograniczenia TOP-04 (S in_progress/R unknown), AM1-19 (E/DG na starszym blobie), ALG-04/DG-01 oraz pozostałe wymienione w poprzednim przekazaniu AZ2-02 pozostają bez zmian. Nie nadawano statusów właścicielom.

## Lokalna statyka i skład

64/64 unikalne etykiety, 41/41 lokalnych odsyłaczy oraz 89 kwalifikowanych wystąpień (65 różnych celów). Wykonawcze potwierdzenie deklaracji poniżej. Kontrole terminologii na kopii roboczej trzech przypiętych źródeł pod chapters/pl/complex_analysis_ii: obie 3/3 pliki, 0 naruszeń. Bloby walidatorów: `check_terminology.py` `12e51cec5a3c92ce2e97c7751606dbd6dde02162`, `check_chart_terminology.py` `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`, `sync_code_listings.py` `a0fab30a63c06e500fb1336f0d22554b12dd4444`.

- Dokładny master pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), format i lokalne konfiguracje z odbioru AZ2-02, TEXMF/TEXFONTMAPS na rzeczywistych katalogach. Exit 1: babel.sty:4138, brak polish.ldf, Unknown option 'polish'. Nie jest to błąd rozdziału AZ2-03; nie ma standardowego PDF.
- Oddzielna kompilacja diagnostyczna, zmieniono tylko opcję Babel na `polish,provide=*` w kopii mastera `fa9284f046116d25edeb1da6789026f2302a22c0`. Trzy przebiegi bez błędów; AUX/TOC/OUT identyczne po 2 i 3. AUX: 64/64 etykiet, brak duplikatów. Ostatni log: 0 Warning, overfull/underfull, niezdefiniowanych odsyłaczy i missing character. PDF 34 strony A4, 462418 bajtów, SHA-256 `883c0f88efc49bd795073e5cbcbd86110da070b8ad27abad4bb2245b6e2bce8b`. Żaden blok tekstu nie wykracza poza granice stron, 0 znaków „??”. Obejrzano render nowych/zmienionych stron 1–2, 21–34; strony 3–20 są pikselowo identyczne z wcześniej obejrzanym renderem AZ2-02. Tytuły, spis treści, numeracja i wzory czytelne, brak widocznych nałożeń/przycięć. Ostatni przykład zaczyna się jednym wierszem na str. 33 i przechodzi na str. 34; zweryfikować łamanie na finalnym polskim składzie, nie modyfikować źródła na podstawie diagnostycznego dzielenia wierszy. Jawne w logu: Hyphen rules for 'polish' set to l@english, więc pomocniczy PDF nie zastępuje formalnego odbioru. Nie publikowano go.

## Wykonawczy resolver — lokalny test na aktualnym kodzie

`application/backend/latex_parser.py` `42192b77936d7fcea62adfb209c6342631f08cf2`, `label_registry.py` `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, `included_labels.py` `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`. Porównanie parsera ze stanem AZ2-02 `926365d1874a7cba4137f69fcdbcbae39ae07712`: jedyne zmiany są mapowaniami RGA; brak wpływu na AZ2, nadal brak complex_analysis_ii→AZ2. Aktualny plik aliasów `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d`: sprawdzono 89 kwalifikowanych wystąpień i aliasy źródłowe AZ2-01–03, 0 dotyczących ich aliasów. Pusty zakres aliasów izolowanego testu, żadnej zmiany wersji produkcyjnej.

Lokalne bazy SQLite z rzeczywistych źródeł: trzy AZ2 + 16 właścicieli, 19/19 blobów sprawdzonych przez git hash-object; kod identyczny z przypiętym. Dwa testy, nie indeks całej biblioteki.

| Rozdział | Kanoniczne ścieżki (resolved + external_resolved) | Braki | Test diagnostyczny z obsługiwanym płaskim ID |
|---|---:|---:|---:|
| AZ2-01 | 37/37 | 0 | 37/37 |
| AZ2-02 | 37/45 | 8 | 45/45 |
| AZ2-03 | 32/48 | 16 | 48/48 |
| Razem | 106/130 | 24 | 130/130 |

Na kanonicznych ścieżkach module_id zwraca nazwę pliku zamiast uzgodnionego identyfikatora AZ2-0j. Wszystkie 24 braki to kwalifikowane odsyłacze wewnątrz AZ II: poprzednio ustalone 8 z AZ2-02 do AZ2-01; 16 w AZ2-03 (wiersze 19,22,24,124,138,497,502,503,504,543,546,547,558,745,757,1067). Pozostałe odsyłacze AZ2-03 do zewnętrznych właścicieli i lokalne: 20 + 12 = 32/32. Zgodne z poprzednio zgłoszoną blokadą. W kopii testowej z nazwami AZ2-01--…, AZ2-02--…, AZ2-03--… (obsługiwany format identyfikatora) bez zmian kodu ani zawartości: 41 resolved i 89 external_resolved, 0 missing, 0 ambiguous dla AZ II, 64 etykiety; w AZ2-03 12 resolved +36 external_resolved, w tym 16/16 wewnątrz tomu. Nie proponuje się zmiany nazw źródeł ani nie nadaje formalnego PASS.

**Centralny bloker:** brak mapowania complex_analysis_ii→AZ2 i nazwy domeny AZ2. W centralnym kandydacie dodać te wpisy i test module_id oraz kwalifikowanych odsyłaczy AZ2-02→AZ2-01 i AZ2-03→AZ2-01/02, a następnie katalog, preambuły, routing i rzeczywisty indeks produkcyjny. Zachować istniejące etykiety; żadnego globalnego audytu ponownie z samej zmiany HEAD.

## CI, przekazanie

320 plików workflow, brak dedykowanego AZ2. `atlas-content-validation.yml` `79c62d4e259777bdbe315b7fd9df6cdbd4d5e295` indeksuje aktywne chapters/pl; `complex-analysis-i-ch01.yml` `456abf3b20816911b5863fa292a52a6350c7d527` dotyczy AZ I, router `7a32eb32d46e2681e8140451af72e019300e7fa9` nadal nie ma AZ II, testy routingu `22cc267abc5d0df5b8bbe64fac85d9c93797bfd8`. Nie uruchomiono niezwiązanego CI ani nie zmieniono wspólnych narzędzi.

**AZ2-03 — lokalny odbiór dostępnego zakresu zakończony, przekazanie centralne; nie formalny PASS.** Znane otwarte bramki: dedykowany routing i zakresowy CI z kompletnym TeX (polish.ldf i polskie reguły dzielenia), finalny PDF i kontrola, mapowanie parsera AZ2, aktywacja katalogowa oraz produkcyjny resolver. Właściciel AZ2-owner zwalnia przydział merytoryczny AZ2-03; bez zmian AZ2-01/02/03, wspólnych rejestrów i katalogu. Zachować E3/DG-01 i R3/S3 merytoryczne, bez fikcyjnego awansu formalnego.

**AZ2-04 — Następnie:** przygotowanie materiałowe następnego rozdziału zgodnie z uzgodnionym planem, bez powtarzania odebranych zakresów.
