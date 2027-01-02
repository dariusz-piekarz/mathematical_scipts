# AZ2-07 — izolowany odbiór techniczny i przekazanie centralne

01.01.2027. Właściciel AZ2-owner, baza odbioru `2475994f38594d6ac80c40dabe87e59eaf355a2f`, uzgodniony rodzic `4c2eb276e866c0b2e81b0a5a593643e465dbb2b8`. Ostatni commit merytoryczny DK-01 `9b47b6aa8a0b3fbf709b56c993164539220c0459`, raport `705ede4f15566c712d3af8f27fbe4718567fe929`. Odczyt AGENTS, obowiązujących standardów, planu, instrukcji CI i rejestrów na bazie. Porównanie bazy z rodzicem wykazuje sześć równoległych commitów (21 ścieżek ANI3 oraz planów); żadna nie dotyczy wejść AZ2. Bez powtarzania audytów matematycznych.

## Wejścia i korekta techniczna

43/43 źródła zgodne z dowodami: 37 z AZ2-06, pięć nowych zależności (AZ1-19 i PDE-09/10/11/15), AZ2-07. 42/42 indeksowane kopie po korekcie zgodne blobowo z tabelą; źródło kontekstowe AZ1-04 potwierdzono na GitHub. AZ2-07 przed korektą `12a3949ea36e82fd03fd87120d9b948382367c4a`, po korekcie `9a0ef185862d90db1beaf16532e38edccd06eb6c`. Wyłącznie dwie zamiany nagłówków: §7.4 „Operator Dolbeaulta dla holomorficznej wiązki liniowej”, §7.5 „Oszacowania, regularność i rozkład dla operatora Dolbeaulta”. Zastąpiono matematyczne zapisy operatora w tytułach jego równoważną nazwą, ponieważ hyperref zgłaszał pięć ostrzeżeń w PDF bookmarks; kontekst L pozostaje jawny w §7.4–5. Definicje, dowody, tekst ciągły, etykiety, odsyłacze i numeracja identyczne. Jednorazowe sprawdzenie delty i jej równoważności; brak zmiany zakresu matematycznego. Parser leksykalny 73 segmenty, 68074/68074 znaków, 0 diagnostyk, self-test 21/21. 24/24 etykiety, 26 lokalnych i 34 kwalifikowane odsyłacze AZ2-07 niezmienione.

| Ścieżka | Blob końcowy |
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
| `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex` | `6222a5802e34522ed653c221130382be4ec78243` |
| `chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex` | `eab47f367439aabfbadbf3b7351e2b7886b2ed31` |
| `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` |
| `chapters/pl/complex_analysis_i/13-szeregi-laurenta.tex` | `94b44aa8876513d99ccc90cfa6c2c690ad460a47` |
| `chapters/pl/algebraic_topology/31-minimalne-przypomnienie-geometrii-rozniczkowej.tex` | `a75ae46e624483e0dc596c4b51207bfda0f510ef` |
| `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` |
| `chapters/pl/algebraic_geometry/15-dywizory-weila-i-cartiera-grupy-picarda.tex` | `2e68046d3f47c900c3c7ab23dee497b2e112a64d` |
| `chapters/pl/category_theory/29-presnopy-snopy-i-topologie-grothendiecka.tex` | `3d8de4c42ba711ae30bfb99d222ecbb0c37b849d` |
| `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex` | `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6` |
| `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex` | `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf` |
| `chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex` | `0fb2754a2a64fb4d228723b5bdc815123e985af9` |
| `chapters/pl/partial_differential_equations/10-zanurzenia-i-zwartosc-sobolewa.tex` | `94e2a05753f97a2f6d78ffa770c3fb9256e25b73` |
| `chapters/pl/partial_differential_equations/11-metody-wariacyjne-i-twierdzenie-laxa-milgrama.tex` | `01f8fd1a5bbd18375fb399d50c3dbf0692009bf8` |
| `chapters/pl/partial_differential_equations/15-regularnosc-sobolewa-rozwiazan-eliptycznych.tex` | `a6c756e96986936c2b1ad8071a3bba96c4f778ac` |
| `drafts/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex` | `9a0ef185862d90db1beaf16532e38edccd06eb6c` |

Pięć rejestrów na bazie, bez zmian do rodzica: books `53c3817469ba4bc0cdd7b5e16b0a201644c6777c`; audit_registry `bc689346b361664d3ccb7ecf59e71f6d3db167fc`; example_detail `32b1a81dea4b441cc7fd189aa6a91a8864718740`; global_detail `7e8fc91d0255f65abb268b051c84e05d21835034`; inventory `c858799282643f8d164dd06ecd0007aab66664c0`. AZ2 nadal nieaktywny katalogowo. Rejestry niezmieniane.

## Master i skład

Nowy nieaktywny master `drafts/pl/complex_analysis_ii/az2-07-master.tex`, blob `dea93674b197f967419f66a2f41f3ab1af0e99dd`. Wyprowadzony z izolowanego mastera AZ2-06 `886f00f45a0fe6e5a90b5f0f7afd4a5bd1b7abb1`: zmieniono zakres w komentarzu i na stronie tytułowej, dodano jedno wejście AZ2-07. Poprzednie mastery i AZ2-01–06 pozostają bez zmian. Blok listings zgodny z kanonicznym stylem, sync_code_listings.py --check: 1 wzorzec, 0 stale; terminologia i mapy 7/7 plików, 0 naruszeń, self-test map PASS.

- Dokładny master pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), jawne lokalne ścieżki Kpathsea: exit 1, brak polish.ldf. Nie ma produkcyjnego PDF.
- Kopia diagnostyczna mastera `5d66333b95ebf57b1c017bb69bd14f948ed2de5b` (tylko opcja Babel polish,provide=*). Po korekcie nagłówków trzy udane przebiegi, stabilny AUX/TOC/OUT między przebiegami 2 i 3. 149/149 unikalnych etykiet AUX, 87 lokalnych i 231 kwalifikowanych wystąpień odsyłaczy. Brak ostrzeżeń LaTeX/pakietów, niezdefiniowanych odsyłaczy, przepełnień i brakujących znaków.
- PDF 90 stron A4, 846993 bajty, SHA-256 lokalnej kopii `084d29eda95334051366d936bf8c38ea1a31d9cca6c48b38e9256db46fa3d063`. Kontrola wszystkich 90 stron: brak „??”, bloków poza granicami stron i pustych stron; 72 strony (2, 4–74) identyczne pikselowo z poprzednim PDF, 18 nowych i zmienionych (1, 3, 75–90) obejrzano na arkuszach kontrolnych, brak widocznych przycięć i nałożeń. Rozdział 7 ma 16 stron, kończy się harmonicznymi przedstawicielami kohomologii operatora.
- Wariant diagnostyczny korzysta z l@english; finalne polskie wzorce dzielenia wymagają właściwego środowiska. Roboczy PDF przekazano użytkownikowi i zapisano w bibliotece (identyfikator `libfile_2b26230de960819195c30a2b6dd5c285`); nie jest finalnym odbiorem produkcyjnym. Suma kontrolna dotyczy lokalnej wersji.

## Resolver wykonawczy lokalnie

Na 42 przypiętych źródłach uruchomiono istniejący parser `2ecf6cb90d5dfd66fb7e49cfee3bb0be25f87afa`, label_registry `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, included_labels `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`. Aktualny ALIASY_PO_SCALENIACH.json `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d`: 31 lokalnych i 6343 kwalifikowane aliasy, brak aliasów dla AZ2 w zbadanym zakresie; kopia zakresowa pusta. Dwa indeksowania na kanonicznych ścieżkach i kopii z płaskimi ID (diagnostyka bez zmiany kodu lub treści).

| Rozdział | Kanoniczny resolver | Braki | Kopia testowa z płaskim ID |
|---|---:|---:|---:|
| AZ2-01 | 37/37 | 0 | 37/37 |
| AZ2-02 | 37/45 | 8 | 45/45 |
| AZ2-03 | 32/48 | 16 | 48/48 |
| AZ2-04 | 37/49 | 12 | 49/49 |
| AZ2-05 | 28/43 | 15 | 43/43 |
| AZ2-06 | 21/36 | 15 | 36/36 |
| AZ2-07 | 48/60 | 12 | 60/60 |
| Razem | 240/318 | 78 | 318/318 |

Obie próby: 0 ostrzeżeń parsera; istniejąca poza AZ2 kolizja sec:moduly (ALG-04/TOP-03) i braki właścicieli poza wybranym zakresem powodują status CLI 2. Brak formalnego globalnego PASS. Wszystkie 78 braków AZ2 wynikają z nierozpoznawania complex_analysis_ii→AZ2 w kanonicznym parserze; odsyłacze AZ2-07 dotyczą AZ2-01/04/05, wiersze 20, 23, 25, 863, 892, 920, 922, 931, 935, 960, 1008, 1013. Kopia diagnostyczna 87 resolved, 231 external_resolved, 0 missing/ambiguous dla AZ2. Nie zmieniano nazw źródeł.

## CI, przekazanie

Router `tools/ci_scope_router.py` `af33d8c8556a627fca63e0d7e97c363fc7061247` bez AZ2/complex_analysis_ii; ci-pdf-scope.yml `1c773cc3402ebee54ddbcc6c2e848e851ec07765` i atlas-content-validation.yml `79c62d4e259777bdbe315b7fd9df6cdbd4d5e295` zgodne z poprzednim odbiorem. Brak obsługi zakresowej AZ2; nie uruchomiono formalnego CI dla szkicu. Centralny bloker: aktywacja/routing/katalog, mapowanie parsera i testy kwalifikowanych odsyłaczy, zakresowe CI i finalna kompilacja z polskimi wzorcami dzielenia, wizualny odbiór produkcyjnego PDF i resolvera. Formalny odbiór ALG-04/15 i KAT-29 na aktualnych wejściach pozostaje otwarty; dla nowych zależności PDE/AZ1 sprawdzono bloby i cele, nie nadano ani nie potwierdzono tu formalnych statusów. Bez zmian infrastruktury, rejestrów i formalnych statusów.

**AZ2-07 — merytorycznie zakończony, lokalny odbiór dostępnego zakresu wykonany; oczekuje na centralny odbiór produkcyjny.** Zwalnia się przydział merytoryczny AZ2-07; zachować AZ2-01–07 bez zmian do centralnego odbioru. **Następnie: AZ2-08 — przygotowanie materiałowe według uzgodnionego planu, po inwentaryzacji istniejących źródeł i rozliczeniu właścicieli.**
