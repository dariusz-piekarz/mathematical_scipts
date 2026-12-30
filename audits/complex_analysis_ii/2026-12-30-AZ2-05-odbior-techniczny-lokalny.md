# AZ2-05 — izolowany odbiór techniczny i przekazanie centralne

30.12.2026. Właściciel AZ2-owner, baza odczytu `182ac66e23898c0676a320224f57c87c9a64ccb3`, uzgodniony rodzic `182ac66e23898c0676a320224f57c87c9a64ccb3`. Poprzedni zapis S3/R3 (DK-01) `c8c53e65f193fb7565fb9e25f11930cb029d0166`, raport `d537f3ec4b18d50e131645cfc528c38765db63d6`. Odczyt aktualnego AGENTS.md, planu i standardów; porównano rzeczywiste bloby, bez ponawiania matematyki. Dwa równoległe commity ANI1/TG3 (8 ścieżek) nie naruszyły odbieranego zakresu.

## Wejścia i zachowanie dowodów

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
| `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex` | `6222a5802e34522ed653c221130382be4ec78243` |
| `chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex` | `eab47f367439aabfbadbf3b7351e2b7886b2ed31` |
| `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` |
| `chapters/pl/complex_analysis_i/13-szeregi-laurenta.tex` | `94b44aa8876513d99ccc90cfa6c2c690ad460a47` |
| `chapters/pl/algebraic_topology/31-minimalne-przypomnienie-geometrii-rozniczkowej.tex` | `a75ae46e624483e0dc596c4b51207bfda0f510ef` |
| `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` |

34/34 źródła zgodne z odbiorami AZ2-01–04 oraz DK-01 AZ2-05; w tym 14/14 jego bezpośrednich wejść i 5/5 szkiców AZ2. 33 indeksowane źródła sprawdzono lokalnie przez git hash-object (0 rozbieżności); AZ1-04, kontekstowe, sprawdzono na GitHub. 5/5 rejestrów i katalog zgodne blobowo z raportem DK-01:

- `catalog/books.json`: `925d616215bd86417931407b4f536afaaad1b4b0`
- `catalog/audit_registry.json`: `ba2333a74de7846134a74d11fcbec3871758ef71`
- `catalog/example_detail_audit.json`: `460f6e641e184337270cfd9b6175ce4034ef5b58`
- `catalog/global_detail_audit.json`: `4c7bf0251b6cb291c7b2f976c9388378bb322acd`
- `catalog/global_library_inventory.json`: `186f8d3ab9c3bf8d6a32973ad0fd0131d9c3b405`

AZ2 pozostaje nieaktywny katalogowo. ALG-04 `35888fbcc5b7415a0c06d763b76573ee37be49d3` zachowuje własność dowodu globalnego twierdzenia o residuach i otwarty formalny odbiór; nie duplikowano jego dowodu i nie modyfikowano tego źródła.

## Master, statyka i skład

Nowy nieaktywny master `drafts/pl/complex_analysis_ii/az2-05-master.tex`, blob `9aafc189e64057f067f4472ed260eab3daa2f751`, wyprowadzony z AZ2-04 `412c2e5f275641d4110702b9fa079927c437d156`; zmieniono wyłącznie komentarz, zakres na stronie tytułowej i dodano wejście AZ2-05. Wszystkie wcześniejsze mastery i źródła pozostają niezmienione. Blok listings zgodny z AZ I `bb2f344208c1d5e9601bcd9da4e898fbf636b171` i kanonicznym stylem `272631f441b09f5b53048026970490ebcef0d39d`, sync_code_listings.py `a0fab30a63c06e500fb1336f0d22554b12dd4444` --check: 1 wzorzec, 0 stale; blok nowego mastera identyczny. Terminologia i mapa: 5/5 plików, 0 naruszeń, self-test chart PASS. 98/98 unikalnych etykiet, 51 lokalnych i 171 kwalifikowanych wystąpień.

- Dokładny master pdfTeX 1.40.26 (TeX Live 2025/dev/Debian), lokalny format z AZ2-04. Po przywróceniu wyszukiwania zainstalowanych pakietów przez jawne ścieżki Kpathsea (brak aktualnej bazy ls-R w środowisku), exit 1: brak polish.ldf, Babel Unknown option 'polish'. Nie jest to błąd treści rozdziału. Brak standardowego PDF.
- Kopia diagnostyczna mastera `0b7e285d098525fe0cf6d83e133f131bd74ce596`, tylko opcja Babel polish,provide=*. Początkowa próba nie znalazła fontu lmbx12.pfb pomimo obecności w /usr/share/texmf; rozwiązano lokalnie ustawieniem T1FONTS bez zmian źródeł. Następnie 3 przebiegi exit 0. AUX/TOC/OUT stabilne w przebiegach 2 i 3, 98/98 etykiet AUX, brak duplikatów, 0 ostrzeżeń LaTeX/pakietów, overfull/underfull, niezdefiniowanych odsyłaczy i missing character. PDF 59 stron A4, 635998 bajtów, SHA-256 `7b150cae813e01087c5ba6c6808be9b9911d5899e62ddb60968a039503893cc5`.
- Kontrola tekstowa wszystkich 59 stron: 0 wystąpień „??”, 0 bloków przekraczających granice stron. Strony 3–46 pikselowo identyczne z wcześniej odebraną diagnostyczną kopią AZ2-04; obejrzano wszystkie 15 nowych i zmienionych stron 1–2, 47–59. Czytelny skład, wzory i spis treści, brak nałożeń i przycięć. Ostatnia strona zawiera końcowy fragment przykładu i podsumowanie (naturalny koniec rozdziału). Reguły dzielenia 'polish' ustawione na l@english; finalne polskie łamanie pozostaje do centralnej kontroli. Nie publikowano pomocniczego PDF.

## Wykonawczy resolver — lokalnie

Parser `a76c744dd6b87712e413e8616ec3b670b3817a69`, od poprzedniego `3a43fca7be623ccf96e61814b2cc9f2e2372795a` jedynie dodanie domen TL/TCN i mapowań elementary_number_theory/nonarchimedean_fields. Brak mapowania complex_analysis_ii→AZ2 oraz domeny AZ2. label_registry `15602aab36bc71cc1ec1e85424e1bc9868b57a6c`, included_labels `ec3a0b96a8ea6dfd3e685d00fd2ffd2b9d7c8ad5`, alias `6cdc221cac7ffb9335b03dbf96d68a25a1d39c3d` zgodne. 222/222 wystąpienia sprawdzono względem obu tablic aliasów; 0 dotyczących ich aliasów, izolowany zakres aliasów pusty.

Dwa odczyty SQLite na 33 rzeczywistych źródłach (5 AZ2 + 28 właścicieli); bez zmian treści i kodu produkcyjnego. 0 ostrzeżeń parsera; istniejąca kolizja niekwalifikowanej etykiety sec:moduly w ALG-04/TOP-03 poza AZ2, nie jest nową regresją. Braki zależności właścicieli poza wybranym zakresem nie są dowodem regresji. CLI index kończy się kodem 2 w obu odczytach ze względu na braki poza AZ2 i tę kolizję; nie jest to globalny PASS.

| Rozdział | Kanoniczne ścieżki (resolved + external_resolved) | Braki | Kopia testowa z płaskim ID |
|---|---:|---:|---:|
| AZ2-01 | 37/37 | 0 | 37/37 |
| AZ2-02 | 37/45 | 8 | 45/45 |
| AZ2-03 | 32/48 | 16 | 48/48 |
| AZ2-04 | 37/49 | 12 | 49/49 |
| AZ2-05 | 28/43 | 15 | 43/43 |
| Razem | 171/222 | 51 | 222/222 |

Wszystkie 51 braków to kwalifikowane odsyłacze wewnętrzne do wcześniejszych rozdziałów z powodu nierozpoznanego ID; 36 wcześniej udokumentowanych. W AZ2-05 wiersze 17, 28, 348, 456, 736, 740, 769, 880, 920, 941, 999, 1029, 1039, 1086, 1144. Pozostałe 28 odsyłaczy AZ2-05 rozstrzygnięte. Kopia diagnostyczna (nazwy AZ2-01--…, …, AZ2-05--…) daje 51 resolved, 171 external_resolved, 0 missing, 0 ambiguous dla AZ2. Nie proponowano zmiany nazw źródeł produkcyjnych.

## CI, przekazanie

330 plików workflow, brak dedykowanego AZ2; router `ff3397ac670e23f2bf3b77d57265af50e6b509cb` bez AZ2/complex_analysis_ii. ci-pdf-scope.yml `1c773cc3402ebee54ddbcc6c2e848e851ec07765` klasyfikuje zakres PDF, nie kompiluje tego szkicu; atlas-content-validation.yml `79c62d4e259777bdbe315b7fd9df6cdbd4d5e295` indeksuje aktywne chapters/pl. Nie uruchamiano niezwiązanego CI ani nie zmieniano wspólnej infrastruktury.

Centralny bloker produkcyjny AZ2 pozostaje: rejestracja i routing, mapowanie parsera z testem kwalifikowanych odsyłaczy, odpowiedni zakres CI i finalna kompilacja wraz z polish.ldf i polskimi regułami dzielenia, wizualny odbiór finalnego PDF i produkcyjnego resolvera. Dodatkowa otwarta rzeczywista zależność AZ2-05: formalny odbiór ALG-04 na wskazanym blobie. Nie nadawano formalnych statusów E3/DG-01/S3/R3/CI/PDF, nie zmieniano wspólnych rejestrów. Zachowano uzyskane dowody i istniejące etykiety.

**AZ2-05 — lokalny odbiór dostępnego zakresu zakończony, przekazano centralnie; nie formalny PASS.** Zwalnia się przydział merytoryczny AZ2-05; nie zmieniać AZ2-01–05 do centralnego odbioru. **Następnie AZ2-06 — przygotowanie materiałowe dzielników i holomorficznych wiązek liniowych według planu; rozliczyć istniejących właścicieli KAT i ALG.**
