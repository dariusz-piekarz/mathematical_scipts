# AZ2-08 — izolowany odbiór techniczny i przekazanie centralne

02.01.2027. Właściciel AZ2-owner, baza `fb087b2390bdaaeac1fb50499b8ecf2a2eb8ba18`, rodzic `00ae79e0d96075b394af096c1a1c83869346a1bf`; równoległe zapisy 2 commitów (8 ścieżek), bez zmian zweryfikowanych wejść AZ2. Ostatni zapis DK-01 `670a66c5bc2c8eecc52c1b8977f6a1095914ee43`; źródło AZ2-08 `2380683cf4a70ef3147f0462c9c49e01d8389e8c` niezmienione. Plan `90d8757d791e4d5da801aae6e829d63ba9a5351b` wskazuje odbiór techniczny jako następny krok. Odczyt AGENTS, planu, standardów, instrukcji CI i metadanych rejestrów na bazie. Bez ponawiania audytu naprawczego, E3/DG-01, S3/R3 i rachunków SymPy na niezmienionym zakresie. Porównanie do ostatniego zapisu wykazuje równoległe commity; weryfikacja rzeczywistych wejść poniżej. Bez nadpisywania ich.

## Wejścia i rewalidacja delty

47/47 źródeł z poprzedniego izolowanego odbioru i nowych wejść AZ2-08 potwierdzone na aktualnym przypiętym refie, 47/47 kopii zgodnych blobowo z refem. Względem dotychczasowych dowodów 38/47 blobów identycznych, dziewięć zmienionych w AZ1. Odczyt pełnych różnic między starym a nowym blobem każdego z dziewięciu plików: AZ1-03 poprawiono określenie obszarów i jawnie uzasadniono drogowo spójną strukturę E oraz F=iE (odcinki do osi urojonej i zera), bez zmiany używanych gałęzi; AZ1-05/06/09/10/12 — doprecyzowanie nazwy konwencji dotyczącej zbiorów otwartych i obszarów, bez zawężenia U, w 06 także ogólniejsze zbiory otwarte przy zachowaniu hipotez Greena; AZ1-09 dodatkowo tytuł wniosku Taylora; AZ1-10 precyzja warunku spójności; AZ1-14 — obszar nakłuty, AZ1-30 — ustalony obszar W_j, AZ1-32 — obszar/koło określenia elementu. Nie zmieniono etykiet, hipotez ani konkluzji wykorzystywanych wyników. Szczególnie AZ1-12: zmiana jednego nagłówka, podany lokalny lemat Dolbeaulta, jego hipotezy i dowód identyczne. Nie otwierano wcześniejszych odbiorów AZ2. Nie nadajemy formalnych statusów zmienionym rozdziałom AZ1.

| Źródło | Blob końcowy | Zgodność z dowodami |
|---|---|---|
| `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` | zgodny |
| `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` | zgodny |
| `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` | `99a844b81bb8d224104e155350ca3988dcb67e85` | zgodny |
| `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` | zgodny |
| `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex` | `298e8cddc6dcceb909a433f2b3ee1dd834da04ec` | zmiana względem `6a7235de1819226b60878f91af8cbda40b2aefe2` |
| `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` | `059e3ade09bfe6f1c89a98e166491d271a61fd65` | zgodny |
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `bd1e4bf0547019172a602b98cb4b65be2e7d4469` | zmiana względem `a4d65eb2a4b36b2d7c34be313b291b8da818c559` |
| `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex` | `dc36dc4095092f1dc49824a1b536535687af13e5` | zmiana względem `83e42709cd35b5bf7ae58f3d12383da12ad61dbe` |
| `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` | zgodny |
| `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex` | `2ec23d06f2ba8c97bb479b4c89ed200d8298c035` | zmiana względem `4cd515ed574a6b4398244d5c9714148058ee8d03` |
| `chapters/pl/complex_analysis_i/32-przedluzanie-analityczne.tex` | `4cca27c4d72cee4755b6a5fe5d423c528de0e8f3` | zmiana względem `abfa9578f951373863ff1da15a8992cc4c457990` |
| `chapters/pl/complex_analysis_i/49-funkcje-eliptyczne.tex` | `a24382cf2861046fcac04b0dc930eadebf22a2a4` | zgodny |
| `chapters/pl/differential_geometry_and_topology/01-rozmaitosci-rozniczkowe.tex` | `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` | zgodny |
| `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex` | `bc3ba7305313760b748ffdee78bf08c1ce6b0532` | zgodny |
| `chapters/pl/general_topology/07-zwartosc.tex` | `022c8d566dbd24d5f536e9b3008e39aff04cc497` | zgodny |
| `chapters/pl/general_topology/09-aksjomaty-przeliczalnosci.tex` | `b045f24731d6f59e89c6bdc44f3478d3c1f7ff0a` | zgodny |
| `chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex` | `dde8ad26b80227af2527d142bc1c42bb00f629a4` | zgodny |
| `chapters/pl/algebraic_topology/02-podstawy-algebry-abstrakcyjnej-grupy-pierscienie-i-moduly.tex` | `251d08b192459f5ffda32a23121a8062f26c78b0` | zgodny |
| `chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex` | `0d9e32a21c87f5f4e3d8f76cef84a17d073f427b` | zgodny |
| `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex` | `48b0cbe63af983517b750df1fcc5d74f3963be95` | zgodny |
| `chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex` | `b804bb787655339604ffc691a851e3fb10d7ae54` | zgodny |
| `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` | zgodny |
| `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` | zgodny |
| `chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex` | `035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d` | zgodny |
| `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | zgodny |
| `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex` | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` | zgodny |
| `drafts/pl/complex_analysis_ii/03-nakrycia-monodromia-i-powierzchnie-funkcji-wielowartosciowych.tex` | `dc396852412749ddc98661b4a34f5a6705fe46c5` | zgodny |
| `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` | zgodny |
| `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex` | `47a0c184ee592c8e6bfe8aa9763f2f5382143583` | zmiana względem `6222a5802e34522ed653c221130382be4ec78243` |
| `chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex` | `0189cb94f567feaad01eb28aeaa81d59a0f4589d` | zmiana względem `eab47f367439aabfbadbf3b7351e2b7886b2ed31` |
| `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `218b573b94ee927721893e651f1bd7c4fae64675` | zmiana względem `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` |
| `chapters/pl/complex_analysis_i/13-szeregi-laurenta.tex` | `94b44aa8876513d99ccc90cfa6c2c690ad460a47` | zgodny |
| `chapters/pl/algebraic_topology/31-minimalne-przypomnienie-geometrii-rozniczkowej.tex` | `a75ae46e624483e0dc596c4b51207bfda0f510ef` | zgodny |
| `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` | zgodny |
| `chapters/pl/algebraic_geometry/15-dywizory-weila-i-cartiera-grupy-picarda.tex` | `2e68046d3f47c900c3c7ab23dee497b2e112a64d` | zgodny |
| `chapters/pl/category_theory/29-presnopy-snopy-i-topologie-grothendiecka.tex` | `3d8de4c42ba711ae30bfb99d222ecbb0c37b849d` | zgodny |
| `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex` | `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6` | zgodny |
| `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex` | `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf` | zgodny |
| `chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex` | `0fb2754a2a64fb4d228723b5bdc815123e985af9` | zgodny |
| `chapters/pl/partial_differential_equations/10-zanurzenia-i-zwartosc-sobolewa.tex` | `94e2a05753f97a2f6d78ffa770c3fb9256e25b73` | zgodny |
| `chapters/pl/partial_differential_equations/11-metody-wariacyjne-i-twierdzenie-laxa-milgrama.tex` | `01f8fd1a5bbd18375fb399d50c3dbf0692009bf8` | zgodny |
| `chapters/pl/partial_differential_equations/15-regularnosc-sobolewa-rozwiazan-eliptycznych.tex` | `a6c756e96986936c2b1ad8071a3bba96c4f778ac` | zgodny |
| `drafts/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex` | `9a0ef185862d90db1beaf16532e38edccd06eb6c` | zgodny |
| `drafts/pl/complex_analysis_ii/08-kohomologia-dolbeaulta-i-dualnosc-serrea.tex` | `2380683cf4a70ef3147f0462c9c49e01d8389e8c` | zgodny |
| `chapters/pl/algebraic_topology/24-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex` | `2dcf32c8c5cf2cb7550e73a66e3d37c92cdd6171` | zgodny |
| `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex` | `95f5b3651e5454b8752c33b1decb8da5afd0cf73` | zmiana względem `d4158fe476e07f3252fc37b62875fd9324c8b03c` |
| `chapters/pl/category_theory/24-funktory-pochodne-ext-i-tor.tex` | `9cde627131db132316eaf3b358343638bbdfbed8` | zgodny |

## Master i skład

Nowy nieaktywny master `drafts/pl/complex_analysis_ii/az2-08-master.tex`, blob `f89b41f0b1b78ba5ec8cabe800f47a95cdac7b16`, wyprowadzony z AZ2-07-master `dea93674b197f967419f66a2f41f3ab1af0e99dd`: zakres w komentarzu i stronie tytułowej, jedno wejście AZ2-08. Nie zmieniono żadnego rozdziału AZ2 ani poprzedniego mastera. Lokalne kontrole na 8 rozdziałach i masterze: check_terminology 9/9, 0 naruszeń; check_chart_terminology 9/9, 0 naruszeń, self-test PASS; sync_code_listings --check 1/1 preambuła aktualna. Sprawdzono zgodność blobów trzech skryptów i kanonicznego bloku listings z refem.

Wykorzystano zachowane lokalne dowody składu AZ2-08 wykonane 01.01.2027, dowody z katalogu az2-08-tech. Zweryfikowano byte-for-byte identyczność mastera i blobów 8 źródeł z aktualnymi wejściami. Brak zmian rzeczywistego zakresu kompilacji, dlatego nie ponawiano udanych przebiegów. Master dokładny: pdfTeX 1.40.26, exit 1, brak polish.ldf. Diagnostyczny master `c3c74473eb2abe46449ac8adcfbd645f933dbd38` (jedyna zmiana: opcja Babel polish,provide=*); 3 przebiegi udane, stabilne AUX/TOC/OUT między 2–3. 169 deklaracji newlabel w AUX. Brak niezdefiniowanych odsyłaczy, ostrzeżeń pakietów, przepełnień i brakujących znaków; dwie niedopełnione linie (underfull hbox, badness 1038 i 2181, źródło 203–208 oraz 1109–1124), nie blokują odczytu. Wariant diagnostyczny korzysta z l@english, nie zastępuje polskiego łamania produkcyjnego.

PDF 103 strony A4, lokalnie 928793 bajty, SHA256 `eb9a634cbf371dd263224ef0fb7a5c4ffd236bd50ba2ff019c7687ae3539941e`. Kontrola wszystkich 103 stron: brak pustych stron, „??” i bloków poza granicą strony. 88 stron pikselowo identycznych z AZ2-01–07 w renderze 0,65; 15 zmienionych lub nowych (1, 3, 91–103) obejrzano na dwóch arkuszach kontrolnych, bez widocznych nałożeń/przycięć; rozdział 8 ma 13 stron PDF. Zapisano roboczy PDF użytkownika w bibliotece: `libfile_00e1c404223c8191a629ced80de48c4b`. Suma i rozmiar dotyczą lokalnego pliku; zapis biblioteczny potwierdzony, nie wykonano ponownego odczytu jego bajtów.

## Resolver wykonawczy lokalny

Aktualny parser `adcfc3c3fde1ad977bae5107db4fb5cb607e5323` (zmieniony od poprzedniego odbioru), label_registry `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, included_labels `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`. Aktualny ALIASY_PO_SCALENIACH.json `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d` nie zawiera AZ2; kopia zakresowa pusta. Uruchomiono istniejący parser na 47 źródłach w dwóch wariantach: kopia z numeracją kanoniczną (szkice przeniesione wyłącznie w lokalnej kopii do chapters/pl) oraz diagnostyczna kopia z płaskimi identyfikatorami AZ2-XX. Nie zmieniano parsera ani aliasów produkcyjnych.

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
| Razem | 280/379 | 99 | 379/379 |

0 diagnostyk parsera w obu próbach; brak niejednoznacznych odsyłaczy AZ2. W kopii testowej 106 resolved, 273 external_resolved. W AZ2-08 19 lokalnych, 42 kwalifikowane odsyłacze (21 braków przy kanonicznym ID), wszystkie cele istnieją w kopii. Nierozpoznawanie complex_analysis_ii→AZ2 w kanonicznym parserze nadal powoduje wszystkie 99 braków AZ2; poza zakresem AZ2 istnieje kolizja sec:moduly (ALG-04/TOP-03) i braki właścicieli, oba indeksowania zakończyły się kodem CLI 2 (nie formalny PASS). Nie uruchomiono globalnego resolvera.

## CI, przekazanie

Router `13457e8a1d4c1240ac27e911a5eb8d47a85e1da8` nie zawiera mapowania AZ2. Workflows ci-pdf-scope.yml `1c773cc3402ebee54ddbcc6c2e848e851ec07765` oraz atlas-content-validation.yml `79c62d4e259777bdbe315b7fd9df6cdbd4d5e295`; books `3a45ff8b182a4fe141d103b0eeeafc2e42f8a480` bez aktywnego AZ2. Wspólne rejestry: audit_registry `11c229b5ff54b25e0fd491c8105caf8d674e1ed0`, example_detail `ce55fc444630afe7145b315fc5c38037eb05ddb4`, global_detail `e503a6b16e6a547319c6e9bfba1cfc8c1ff54552`, inventory `20919729172baf6a204920b53b6918c74510e538`. Bez modyfikacji rejestrów, żadnego formalnego awansu. Poprzednio wskazany brak formalnego odbioru KAT-24 i zależności ALG/KAT nie rozliczony tu ponownie. Nie uruchomiono niewłaściwego workflow.

**AZ2-08 — merytorycznie zakończony, lokalny odbiór dostępnego zakresu wykonany; oczekuje na centralny odbiór produkcyjny.** Centralna blokada dla AZ2-01–08: mapowanie parsera i testy kwalifikowanych odsyłaczy, aktywacja/routing/katalog, zakresowe CI i finalna kompilacja z polskimi wzorcami dzielenia oraz odbiór PDF, formalne rozliczenie rzeczywistych zależności. Zwolniono przydział merytoryczny AZ2-08. Nie zmieniać AZ2-01–08 podczas centralnego odbioru.

**AZ2-09 — Następnie: przygotowanie materiałowe twierdzenia Riemanna–Rocha i zadanych części głównych według istniejącego planu, po inwentaryzacji właścicieli i źródeł.**
