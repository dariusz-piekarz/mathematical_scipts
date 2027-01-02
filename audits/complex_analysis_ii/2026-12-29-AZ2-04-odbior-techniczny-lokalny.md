# AZ2-04 — izolowany odbiór techniczny i przekazanie centralne

29.12.2026. Właściciel AZ2-owner, baza `96205ba1e14c64374f1fd961daf136f0fd22fe66`, uzgodniony rodzic `b06b7c4fa007b6d5c0fefb06f6cca5a2ec097b58`. Ostatni zapis DK-01 `b9f640755a67eb5d5b1392d325fceabd071ad11f` (22/22 równoległych commitów RP4 do bazy odczytu, bez zmian wejść AZ2). Odczytano AGENTS.md, plan lokalny i instrukcję pilotażu, porównano przypięte źródła, rejestry i narzędzia. Bez ponawiania matematyki i bez zmian treści AZ2-01–04 ani statusów formalnych.

## Zakres i wejścia

| Źródło | Blob |
|---|---|
| `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` |
| `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` | `99a844b81bb8d224104e155350ca3988dcb67e85` |
| `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` |
| `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex` | `6a7235de1819226b60878f91af8cbda40b2aefe2` |
| `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` |
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` |
| `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex` | `83e42709cd35b5bf7ae58f3d12383da12ad61dbe` |
| `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` |
| `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex` | `4cd515ed574a6b4398244d5c9714148058ee8d03` |
| `chapters/pl/complex_analysis_i/32-przedluzanie-analityczne.tex` | `abfa9578f951373863ff1da15a8992cc4c457990` |
| `chapters/pl/complex_analysis_i/49-funkcje-eliptyczne.tex` | `a24382cf2861046fcac04b0dc930eadebf22a2a4` |
| `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex` | `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` |
| `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex` | `bc3ba7305313760b748ffdee78bf08c1ce6b0532` |
| `chapters/pl/general_topology/07-zwartosc.tex` | `022c8d566dbd24d5f536e9b3008e39aff04cc497` |
| `chapters/pl/general_topology/09-aksjomaty-przeliczalnosci.tex` | `b045f24731d6f59e89c6bdc44f3478d3c1f7ff0a` |
| `chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex` | `dde8ad26b80227af2527d142bc1c42bb00f629a4` |
| `chapters/pl/algebraic_topology/02-podstawy-algebry-abstrakcyjnej-grupy-pierscienie-i-moduly.tex` | `251d08b192459f5ffda32a23121a8062f26c78b0` |
| `chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex` | `0d9e32a21c87f5f4e3d8f76cef84a17d073f427b` |
| `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex` | `48b0cbe63af983517b750df1fcc5d74f3963be95` |
| `chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex` | `b804bb787655339604ffc691a851e3fb10d7ae54` |
| `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` |
| `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` |
| `chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex` | `035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d` |
| `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` |
| `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex` | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` |
| `drafts/pl/complex_analysis_ii/03-nakrycia-monodromia-i-powierzchnie-funkcji-wielowartosciowych.tex` | `dc396852412749ddc98661b4a34f5a6705fe46c5` |
| `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` |

14/14 bezpośrednich wejść AZ2-04 bez zmian względem DK-01, wszystkie wejścia AZ2-01–03 z poprzedniego przekazania bez zmian (AZ1-04 kontekstowe, nie indeksowane w izolowanym teście). Cztery źródła AZ2 zgodne z odbiorami: AZ2-04 `ed05976fdabbfd842228586c1fa5730edad4fbf7` (1160 wierszy), poprzednie trzy bez naruszenia przekazania. Wszystkie 27 indeksowanych plików sprawdzono przez git hash-object (0 rozbieżności); 28. źródło AZ1-04 sprawdzono przez SHA z GitHub. Nie nadawano statusów właścicielom.

Rejestry i katalog identyczne blobowo z raportem DK-01:
- `catalog/audit_registry.json`: `23b25d16a1cd03a233ccdf3ba511d3c663f6c671`
- `catalog/example_detail_audit.json`: `09811bd5213b1c6004046a51223dfdcf741f413e`
- `catalog/global_detail_audit.json`: `773af796f42d75b80e8cce75c0ee269d8543cf03`
- `catalog/global_library_inventory.json`: `ee4fbf6a02c8bfc670338f9e4f5de3094e2e7959`
- `catalog/books.json`: `ab9450bb3ec211d00de9f22e50aea5c83ac3edef`
AZ2 pozostaje nieaktywny. Zachowano wszystkie ograniczenia wcześniej udokumentowane, w tym ALG-04 wyłącznie jako porównanie w AZ2-04.

## Izolowany master, statyka i skład

Nowy nieaktywny master `drafts/pl/complex_analysis_ii/az2-04-master.tex` (`412c2e5f275641d4110702b9fa079927c437d156`) wyprowadzony z AZ2-03 `6405be4a1b9680127e956ce4c8e5bc8c05bd67dc`: zmiana wyłącznie komentarza, zakresu na stronie tytułowej i dodanie wejścia AZ2-04. Bez zmian preambuły i wcześniejszych masterów. Blok listings identyczny ze wzorcem AZ I `bb2f344208c1d5e9601bcd9da4e898fbf636b171` i kanonicznym stylem `272631f441b09f5b53048026970490ebcef0d39d`; sync_code_listings.py (`a0fab30a63c06e500fb1336f0d22554b12dd4444`) --check: 1 wzorzec, 0 stale, osobne porównanie bloku kandydata PASS.
Terminologia `12e51cec5a3c92ce2e97c7751606dbd6dde02162`, chart/mapa `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`: 4/4 pliki, 0 naruszeń, self-test chart PASS. 78 unikalnych etykiet, 51 lokalnych i 128 kwalifikowanych wystąpień (90 celów), zgodne z indeksowaniem poniżej.

- Dokładny master pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), wykorzystano lokalny format i konfigurację z AZ2-03. Exit 1: brak polish.ldf, Babel Unknown option 'polish', babel.sty:4138. Brak standardowego PDF; nie usterka rozdziału.
- Diagnostyczna kopia mastera `10c40b3b6f5f3f289921fc05f95ec2cd83e3b32c`, zmiana wyłącznie opcji Babel na polish,provide=*. Trzy przebiegi exit 0. AUX/TOC/OUT stabilne w przebiegach 2 i 3, 78/78 etykiet AUX, brak duplikatów, 0 ostrzeżeń, overfull/underfull, niezdefiniowanych odsyłaczy i missing character. PDF 46 stron A4, 546506 bajtów, SHA-256 `f5341b8584c43fb857e5952520a49f2dbd6988bb54fd9c71162f1ee0ef2f83b7`. Kontrola tekstowa wszystkich stron: 0 wystąpień „??”, 0 bloków przekraczających granice stron. Względem poprawnego diagnostycznego AZ2-03, strony 3–34 pikselowo identyczne; obejrzano wszystkie nowe/zmienione strony 1–2, 35–46. Spis treści, numeracja i wzory czytelne, bez nałożeń/przycięć; tekst i definicje przechodzą naturalnie przez granice stron. W logu reguły dzielenia 'polish' ustawione na l@english. Ostateczne polskie łamanie pozostaje do odbioru centralnego. Nie publikowano pomocniczego PDF.

## Wykonawczy resolver — lokalnie

Parser `3a43fca7be623ccf96e61814b2cc9f2e2372795a`, label_registry `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, included_labels `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`. Porównanie z wersją AZ2-03 `42192b77936d7fcea62adfb209c6342631f08cf2`: wyłącznie dodanie domeny GOM i mapowania o_minimal_geometry→GOM, bez wpływu na AZ2. Nadal brak complex_analysis_ii→AZ2 w REPOSITORY_CATEGORIES i domeny AZ2 w PREFIX_DOMAINS. Alias `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d`: sprawdzono wszystkie 179 wystąpień AZ2 względem tablic label_aliases i qualified_label_aliases, 0 dotyczących ich aliasów, izolowany zakres aliasów pusty.

Dwa odczyty SQLite na 27 rzeczywistych źródłach (4 AZ2 + 23 właścicieli). Nie jest to indeks całej biblioteki: braki właścicieli poza wybranym zakresem nie są klasyfikowane jako regresje. 0 ostrzeżeń parsera w kanonicznym odczycie.

| Rozdział | Kanoniczne ścieżki (resolved + external_resolved) | Braki | Kopia testowa z płaskim ID |
|---|---:|---:|---:|
| AZ2-01 | 37/37 | 0 | 37/37 |
| AZ2-02 | 37/45 | 8 | 45/45 |
| AZ2-03 | 32/48 | 16 | 48/48 |
| AZ2-04 | 37/49 | 12 | 49/49 |
| Razem | 143/179 | 36 | 179/179 |

Wszystkie 36 braków to kwalifikowane odsyłacze wewnątrz tomu do wcześniejszych rozdziałów, 24 uprzednio znane; w AZ2-04 wiersze 20,23,514,517,520,640,651,671,760,836,1068,1091 z powodu zwracania nazwy pliku zamiast uzgodnionego ID przez module_id. Pozostałe odsyłacze AZ2-04: 27 zewnętrznych + 10 lokalnych, 37/37. Kopia diagnostyczna z obsługiwanymi nazwami AZ2-01--…, AZ2-02--…, AZ2-03--…, AZ2-04--… (bez modyfikacji treści i kodu): 51 resolved, 128 external_resolved, 0 missing i 0 ambiguous dla AZ2. Nie proponowano zmiany nazw źródeł produkcyjnych.

## CI, przekazanie

326 plików workflow, brak dedykowanego AZ2. Wspólny ci-pdf-scope.yml `1c773cc3402ebee54ddbcc6c2e848e851ec07765` jedynie klasyfikuje zakres PDF i nie jest samodzielną kompilacją szkicu. Router `11f1fa67aa84ea85d6c1cd91d9add4c2e9c3a97a` nie zawiera AZ2 ani complex_analysis_ii. Atlas-content-validation.yml `79c62d4e259777bdbe315b7fd9df6cdbd4d5e295` indeksuje aktywne rozdziały chapters/pl; AZ I ch01 `456abf3b20816911b5863fa292a52a6350c7d527` nie obejmuje AZ II. Nie uruchomiono niezwiązanego CI ani nie zmieniono wspólnych narzędzi.

Centralny bloker pozostaje jeden złożony zakres produkcyjny: rejestracja i routing AZ2, mapowanie parsera (w tym testy odsyłaczy wewnątrz AZ2), właściwy zakres CI, finalna kompilacja z polish.ldf i polskimi regułami dzielenia, wizualny odbiór finalnego PDF i produkcyjny resolver. Zmiany wspólne należą do koordynatora centralnego. Nie nadano formalnego PASS E3/DG-01/S3/R3/CI/PDF; nie zmieniono wspólnych rejestrów i katalogu. Zachowano wyniki merytoryczne, dowody i istniejące etykiety.

Przed zapisem `96205ba1e14c64374f1fd961daf136f0fd22fe66` → `b06b7c4fa007b6d5c0fefb06f6cca5a2ec097b58`: 1 równoległy commit RP4 (3 ścieżki, bez kolizji z wejściami i przydziałem AZ2). Zachowano wszystkie równoległe zmiany.

**AZ2-04 — lokalny odbiór dostępnego zakresu zakończony, przekazanie centralne; nie formalny PASS.** Zwalnia się przydział merytoryczny AZ2-04, pozostawiając AZ2-01–04 bez zmian do centralnego odbioru. **AZ2-05 — Następnie: przygotowanie materiałowe różniczek, całek, okresów i residuów, rozliczenie wcześniejszego właściciela ALG-04 bez powielania jego dowodu.**
