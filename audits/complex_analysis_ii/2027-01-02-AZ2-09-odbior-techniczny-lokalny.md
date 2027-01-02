# AZ2-09 — izolowany odbiór techniczny i przekazanie centralne

02.01.2027. Właściciel AZ2-owner, baza `2e09999f255e3f993e9693247cbb4bbc5786532c`, rodzic `2e09999f255e3f993e9693247cbb4bbc5786532c`; ostatni zapis DK-01 `2263ebcb7593dba3750ab426d1e8a0f2b270d305`. AZ2-09 `099228d4e71df23931e223c2a73e7c41ebce3d97` niezmieniony. Plan `fa23b1aa709ede8408fe9aae0ae627f681ccd494` wskazuje odbiór techniczny jako następny krok. Odczyt AGENTS, planu, standardów, instrukcji CI i metadanych rejestrów na bazie. Bez ponawiania audytu naprawczego, E3/DG-01, S3/R3 i rachunków SymPy na niezmienionym zakresie. Nie zmieniano AZ2-01–09.

## Wejścia i rewalidacja delty

49/49 źródeł: 47 z wcześniejszego odbioru AZ2-08 i dwa nowe wejścia z DK-01 (AZ2-09 i AZ1-37). Wszystkie 49 blobów na przypiętej bazie identyczne z dowodami, wszystkie 49 lokalnych kopii zweryfikowane przez git hash-object. Poprzednie dowody zachowano bez ponawiania odczytów. Przy weryfikacji rodzica zachować rzeczywiste bloby, nie nadpisywać równoległych zmian.

| Źródło repozytorium | Blob |
|---|---|
| `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` |
| `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` | `99a844b81bb8d224104e155350ca3988dcb67e85` |
| `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` |
| `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex` | `298e8cddc6dcceb909a433f2b3ee1dd834da04ec` |
| `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` |
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `bd1e4bf0547019172a602b98cb4b65be2e7d4469` |
| `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex` | `dc36dc4095092f1dc49824a1b536535687af13e5` |
| `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` |
| `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex` | `2ec23d06f2ba8c97bb479b4c89ed200d8298c035` |
| `chapters/pl/complex_analysis_i/32-przedluzanie-analityczne.tex` | `4cca27c4d72cee4755b6a5fe5d423c528de0e8f3` |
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
| `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex` | `47a0c184ee592c8e6bfe8aa9763f2f5382143583` |
| `chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex` | `0189cb94f567feaad01eb28aeaa81d59a0f4589d` |
| `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `218b573b94ee927721893e651f1bd7c4fae64675` |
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
| `drafts/pl/complex_analysis_ii/08-kohomologia-dolbeaulta-i-dualnosc-serrea.tex` | `2380683cf4a70ef3147f0462c9c49e01d8389e8c` |
| `chapters/pl/algebraic_topology/24-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex` | `2dcf32c8c5cf2cb7550e73a66e3d37c92cdd6171` |
| `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex` | `95f5b3651e5454b8752c33b1decb8da5afd0cf73` |
| `chapters/pl/category_theory/24-funktory-pochodne-ext-i-tor.tex` | `9cde627131db132316eaf3b358343638bbdfbed8` |
| `drafts/pl/complex_analysis_ii/09-twierdzenie-riemanna-rocha-i-zadane-czesci-glowne.tex` | `099228d4e71df23931e223c2a73e7c41ebce3d97` |
| `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex` | `dec4d18fa0481201c25546b3aa5d6a9d85193087` |

## Master i skład

Nowy nieaktywny master `drafts/pl/complex_analysis_ii/az2-09-master.tex`, blob `1f20b9e4ad75e344867949395e58f231f46fecba`, wyprowadzony z AZ2-08-master `f89b41f0b1b78ba5ec8cabe800f47a95cdac7b16`: dwa określenia zakresu 01–09 i jedno wejście AZ2-09, pozostała treść identyczna. Nie zmieniono wcześniejszego mastera ani źródła żadnego rozdziału. Lokalnie 10/10 plików (9 rozdziałów i master): 0 naruszeń terminologii i map, self-test map PASS, self-test standardów PASS, izolowane standardy 0 kandydatów, check listings 1/1 preambuła aktualna. Zweryfikowane hashami narzędzia: `12e51cec5a3c92ce2e97c7751606dbd6dde02162`, `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`, `c5ad8265c6a759780b7f42447ea257a9c890bf1f`, `a0fab30a63c06e500fb1336f0d22554b12dd4444`, listings `272631f441b09f5b53048026970490ebcef0d39d`.

pdfTeX 1.40.26, format i konfiguracja poprzedniego izolowanego odbioru AZ2-08. Dokładny master exit 1 przez brak polish.ldf, bez zmian w źródłach ani osłabiania bramek. Kopia diagnostyczna `4ec88970221ecf924a7709d49ad47dff9a488762` (jedyna zmiana Babel: polish,provide=*), 3 udane przebiegi, stabilne AUX/TOC/OUT między 2–3. 193/193 unikatowych etykiet w źródłach, 193 deklaracje newlabel w AUX. Żadnych niezdefiniowanych odsyłaczy, ostrzeżeń pakietów, przepełnień i brakujących znaków; dwie wcześniejsze niedopełnione linie (badness 1038, 2181, źródło AZ2-08 203–208 oraz 1109–1124), bez nowego ostrzeżenia w AZ2-09. Wariant diagnostyczny nie zastępuje produkcyjnego polskiego dzielenia wyrazów.

**PDF roboczy:** 115 stron A4, 1004165 bajtów lokalnego oryginału, SHA256 `278b91219234c7ff08ceb476ac73791e511368170b47398f3fe2651a9fab5754`. 101/103 stron poprzedniego PDF identycznych pikselowo (render 0,65). Wszystkie 14 zmienionych/nowych stron (1, 3, 104–115) obejrzano na czterech arkuszach kontrolnych, bez widocznych nałożeń/przycięć; 115/115 stron bez pustych stron, „??” lub tekstu poza granicą strony. AZ2-09 ma 12 stron PDF, rozdział rozpoczyna się na stronie drukowanej 101. Spis treści i nagłówki zgodne.

Zapis w bibliotece: `libfile_215ec420513081919b8ddd9054bae1de`, wersja 0. Zweryfikowano również pobrany zapis (115 stron, 1137478 bajtów, SHA256 `de316f190904d223ebffb3908a5bf0681d4e7e8825b7fe8be10fbea573af794c`): bajty inne niż w oryginale, lecz 115/115 stron identycznych tekstowo, pikselowo w renderze 0,65 i wymiarowo, identyczny spis treści oraz po 173 odnośniki. Nie przypisujemy bibliotecznemu zapisowi hashu lokalnego oryginału.

## Resolver wykonawczy lokalny

Parser `7b827f7e44b51bdd61951fb87b3fd0d433aaf5b6`, label_registry `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, included_labels `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`. ALIASY_PO_SCALENIACH.json `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d` bez AZ2, kopia zakresowa pusta. Uruchomiono istniejący parser na 49 źródłach w dwóch wariantach: kopia z numeracją kanoniczną (szkice przeniesione wyłącznie w lokalnej kopii do chapters/pl) oraz diagnostyczna kopia z płaskimi identyfikatorami AZ2-XX. Nie zmieniano kodu parsera ani wspólnych aliasów.

| Rozdział | Kanoniczny resolver | Braki | Kopia testowa z płaskim ID |
|---|---:|---:|---:|
| AZ2-01 | 37/37 | 0 | 37/37 |
| AZ2-02 | 37/45 | 8 | 45/45 |
| AZ2-03 | 32/48 | 16 | 48/48 |
| AZ2-04 | 37/49 | 12 | 49/49 |
| AZ2-05 | 28/43 | 15 | 43/43 |
| AZ2-06 | 21/36 | 15 | 36/36 |
| AZ2-07 | 48/60 | 12 | 60/60 |
| AZ2-08 | 40/61 | 21 | 61/61 |
| AZ2-09 | 22/66 | 44 | 66/66 |
| Razem | 302/445 | 143 | 445/445 |

0 diagnostyk parsera w obu próbach; brak niejednoznacznych odsyłaczy AZ2. W kopii testowej 122 resolved i 323 external_resolved. AZ2-09: 16 lokalnych i 50 kwalifikowanych, w tym 44 nierozpoznane wewnętrzne kwalifikowane w kanonicznym ID; wszystkie cele istnieją w kopii testowej. Wszystkie 143 braki AZ2 wyłącznie przez istniejący brak mapowania complex_analysis_ii→AZ2. Poza zakresem AZ2 istnieje kolizja sec:moduly (ALG-04/TOP-03) i braki właścicieli nieobjętych kopią. Oba indeksowania exit 2, nie formalny PASS; globalnego resolvera nie uruchamiano.

## CI, przekazanie

Workflow ci-pdf-scope.yml `1c773cc3402ebee54ddbcc6c2e848e851ec07765` i atlas-content-validation.yml `79c62d4e259777bdbe315b7fd9df6cdbd4d5e295`; tools/ci_pdf_scope.py `5a6e2377031c25d56310598209dccf426f1aba61` oraz books `adbe1e96485b72fa369d2964abbd3b86ae21b369` bez aktywnego AZ2 i właściwego mapowania/routingu. Rejestry odczytane na bazie: audit_registry `3db8039d869cc6cc4295705387be9a12fcc12bb2`, example_detail `84006d61b58ca8f4b25a49e58d48876c9996cf8a`, global_detail `5f20ec99745b93f07833d41e6eca91e1e567237e`, inventory `12ef4db8ff2e73289f0c03c3c52d4c9baf2c0008`. Nie modyfikowano wspólnych rejestrów ani nie nadawano formalnych statusów, nie uruchamiano niewłaściwego workflow.

**AZ2-09 — merytorycznie zakończony, lokalny odbiór dostępnego zakresu wykonany; oczekuje na centralny odbiór produkcyjny.** Blokady centralne AZ2-01–09: mapowanie parsera i testy kwalifikowanych odsyłaczy, aktywacja/routing/katalog, zakresowe CI i finalna kompilacja z polskimi wzorcami dzielenia oraz odbiór PDF, formalne rozliczenie rzeczywistych zależności (w tym ALG-04). Zwolniono przydział merytoryczny AZ2-09. Nie zmieniać odebranych wejść przy przekazaniu.

**AZ2-10 — Następnie:** przygotowanie materiałowe funkcji meromorficznych, zanurzeń rzutowych i algebraizacji zgodnie z uzgodnionym planem, z rozliczeniem właścicieli ALG-03/04/09 i AZ1-15/49, bez dublowania twierdzenia Chowa/GAGA.
