# AZ2-06 — izolowany odbiór techniczny i przekazanie centralne

31.12.2026. Właściciel AZ2-owner, baza `58479f5203df32f642030a3fc2c3a7d9eb90c8b8`, uzgodniony rodzic `5187078b8f7d87a87525c4bd06837edb489fdc1e`. Poprzedni commit merytoryczny DK-01 `2dd97c2d68ca4415a9683b6f7fe9b8f804f3398f`, raport `795edf173f5a14bed859fbe6c6e8fa011429a108`. Odczyt AGENTS, planu, standardów, instrukcji CI i rejestrów na bazie. Dwa równoległe commity TD4/DG (12 ścieżek) bez zmiany materiału oraz wejść AZ2. Bez ponawiania audytów matematycznych.

## Wejścia

37/37 blobów zgodnych z poprzednimi dowodami: 34 z AZ2-05, 2 dodatkowe bezpośrednie zależności ALG-15/KAT-29 oraz AZ2-06. 36 indeksowanych plików sprawdzono lokalnie według git hash-object (0 rozbieżności); kontekst AZ1-04 potwierdzono na GitHub. Źródła:

| Ścieżka | Blob |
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

Pięć rejestrów identycznych z DK-01 i AZ2-05, bez zmian w nich: books `925d616215bd86417931407b4f536afaaad1b4b0`; audit_registry `ba2333a74de7846134a74d11fcbec3871758ef71`; example_detail `460f6e641e184337270cfd9b6175ce4034ef5b58`; global_detail `4c7bf0251b6cb291c7b2f976c9388378bb322acd`; inventory `186f8d3ab9c3bf8d6a32973ad0fd0131d9c3b405`. AZ2 pozostaje szkicem nieaktywnym katalogowo.

## Master i skład

Nowy nieaktywny master `drafts/pl/complex_analysis_ii/az2-06-master.tex`, blob `886f00f45a0fe6e5a90b5f0f7afd4a5bd1b7abb1`. Wyprowadzony z AZ2-05 `9aafc189e64057f067f4472ed260eab3daa2f751`: zmieniono wyłącznie zakres w komentarzu i na stronie tytułowej oraz dodano wejście AZ2-06. Poprzednie mastery i sześć źródeł niezmienione. Blok listings zgodny z wzorcem AZ I `bb2f344208c1d5e9601bcd9da4e898fbf636b171` i kanonicznym stylem `272631f441b09f5b53048026970490ebcef0d39d`; sync_code_listings.py `a0fab30a63c06e500fb1336f0d22554b12dd4444` --check: 1 wzorzec, 0 stale. Terminologia i mapy: 6/6 plików, 0 naruszeń, self-test map PASS. 125/125 unikalnych etykiet, 61 lokalnych i 197 kwalifikowanych wystąpień.

- Dokładny master pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), format i konfiguracja z AZ2-05, jawne lokalne ścieżki Kpathsea: exit 1, brak polish.ldf. Brak standardowego PDF.
- Kopia diagnostyczna mastera `e6b5387a416a70dbcb04c4b7f1ce40634af6bb0d`, zmiana wyłącznie opcji Babel na polish,provide=*. 3 udane przebiegi, AUX/TOC/OUT stabilne w przebiegach 2 i 3, 125/125 etykiet AUX, brak duplikatów, niezdefiniowanych odsyłaczy, ostrzeżeń LaTeX/pakietów, przepełnień i brakujących znaków. PDF 74 strony A4, 725160 bajtów, lokalny SHA-256 `447543a08c31d12ea78949b48905e246c62e19cd5ad842967f69d4ede5fe4ba9`.
- Kontrola wszystkich 74 stron: brak „??”, bloków poza granicami stron i pustych stron. Spis treści wydłużył się o stronę, więc poprzedni zakres AZ2-01–05 (strony PDF 4–60) jest pikselowo identyczny z poprzednim PDF 3–59. Obejrzano nowe i zmienione strony 1–3 oraz 61–74 (17 stron); skład czytelny, brak przycięć i nałożeń. Trzecia strona zawiera dalszy ciąg spisu treści rozdziału 6; jego treść nie jest ucięta. Ostatnia strona kończy rozdział obydwoma przykładami i komentarzem. Łamanie języka polish używa l@english; finalne polskie reguły dzielenia nadal wymagają standardowego środowiska. Na wyraźne życzenie użytkownika udostępniono tę diagnostyczną, roboczą wersję PDF; nie jest to finalny produkcyjny PDF.

## Wykonawczy resolver — lokalnie

Na 36 przypiętych źródłach uruchomiono istniejący parser `a76c744dd6b87712e413e8616ec3b670b3817a69`, label_registry `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, included_labels `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`. Aktualny `application/config/ALIASY_PO_SCALENIACH.json` `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d`: sprawdzono 31 lokalnych i 6343 kwalifikowane aliasy względem 258 wystąpień; żaden nie dotyczy AZ2, zakresowa kopia aliasów pusta. Dwa uruchomienia indeksu SQLite na kanonicznych ścieżkach i kopiach z płaskimi ID (bez zmian kodu ani danych źródłowych).

| Rozdział | Kanoniczne ścieżki rozstrzygnięte | Braki | Kopia testowa z płaskim ID |
|---|---:|---:|---:|
| AZ2-01 | 37/37 | 0 | 37/37 |
| AZ2-02 | 37/45 | 8 | 45/45 |
| AZ2-03 | 32/48 | 16 | 48/48 |
| AZ2-04 | 37/49 | 12 | 49/49 |
| AZ2-05 | 28/43 | 15 | 43/43 |
| AZ2-06 | 21/36 | 15 | 36/36 |
| Razem | 192/258 | 66 | 258/258 |

Obie próby: 0 ostrzeżeń parsera; istniejąca poza AZ2 kolizja sec:moduly (ALG-04/TOP-03) i braki właścicieli poza wybranym zakresem powodują status CLI 2. Nie stanowią nowej regresji AZ2 ani globalnego PASS. Wszystkie 66 braków AZ2 mają poprawne kwalifikowane cele wewnętrzne, lecz parser nie rozpoznaje mapowania complex_analysis_ii→AZ2. Nowe braki AZ2-06 w wierszach 16,20,55,65,114,144,246,312,328,340,1388,1400,1403,1429,1461. Kopia diagnostyczna 61 resolved, 197 external_resolved, 0 missing/ambiguous dla AZ2. Nie proponowano zmiany nazw źródeł.

## CI, przekazanie

Na bieżącej bazie 330 workflow, brak dedykowanego AZ2. Router `tools/ci_scope_router.py` `ff3397ac670e23f2bf3b77d57265af50e6b509cb` nadal bez AZ2/complex_analysis_ii; ci-pdf-scope.yml `1c773cc3402ebee54ddbcc6c2e848e851ec07765` i atlas-content-validation.yml `79c62d4e259777bdbe315b7fd9df6cdbd4d5e295` zgodne z odbiorem AZ2-05. Brak możliwości uruchomienia dedykowanego zakresowego CI dla szkicu. Wspólny centralny bloker: aktywacja/routing/katalog, mapowanie parsera i testy kwalifikowanych odsyłaczy, zakresowe CI i finalna kompilacja z polskimi wzorcami dzielenia, wizualny odbiór produkcyjnego PDF i resolvera. Formalne rzeczywiste zależności ALG-04, ALG-15 i KAT-29 na aktualnych blobach pozostają otwarte. Nie nadawano formalnych statusów ani nie zmieniano wspólnej infrastruktury.

**AZ2-06 — lokalny odbiór dostępnego zakresu zakończony, przekazano centralnie; nie formalny PASS.** Zwalnia się przydział merytoryczny AZ2-06, nie zmieniać AZ2-01–06 do centralnego odbioru. **Następnie AZ2-07 — przygotowanie materiałowe według uzgodnionego planu, po inwentaryzacji istniejących źródeł i rozliczeniu właścicieli.**
