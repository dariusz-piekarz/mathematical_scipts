# AZ1-45 — odbiór techniczny i formalizacja (21.12.2026)

Kandydat techniczny: `acacc14ad3a00d688f30d7a0dc061e4a27f3a8ea`. Rodzic zapisu rejestrów: `76f30a61ad9dc96ee6bb3a4dd25b8d109948e3cc`. Aktywny rozdział `chapters/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex`, blob `d54d87f30457db5167f630e0f0b9bee11414b60a`. Zachowano wszystkie świadectwa przygotowania, naprawczego, E3/DG-01 i R3/S3 oraz jednorazową rewalidację wyłącznie korekty typograficznej z raportu 2026-12-21-AZ1-45-layout-repair.md. Bez ponawiania matematyki.

## Odbiór techniczny

- 50806104750 PASS (job 156792546426): 39 zestawów, 90/90 testów PASS, shared-listings i scope PASS, trzy przebiegi LaTeX i stabilne AUX/TOC; zakresowe manifest/migracje 50806105046 PASS.
- 50806104751 (job 156792363734): 816 dokumentów, 19963 etykiety, 0 nierozwiązanych, 0 niejednoznacznych i 0 kolizji wewnątrz skryptu; 4375 external_resolved, 163 alias_resolved, 3 included_resolved, 25421 resolved; 4409/4409 odsyłaczy czytelniczych. AZ1-45: 19 międzydziałowych i 17 wewnątrzdziałowych krawędzi grafu; lokalna kontrola 36/36 kwalifikowanych i 36/36 lokalnych wystąpień. Globalny workflow FAIL przez 4 wystąpienia terminologii w archiwalnym DG/TD; odbiór wyłącznie referencji AZ I.
- 655 stron fizycznych; AZ1-45 drukowane 591–610 (fizyczne 600–619), oględziny 20/20 oraz stron sąsiednich 590 i 611. Artefakt 17440228211, SHA256 PDF b25004f49d74e7851449c03026041828bc8ad6c13ebe5a3f85210a66bd0c40ca. Brak overfull, brakujących znaków, niezdefiniowanych lub wielokrotnie zdefiniowanych odsyłaczy; AUX/TOC stabilne. Poprawione definicje 45.4.1 i 45.5.1 obejrzane osobno. Ostatnia strona 610 krótka, z pełnym zakończeniem przykładu i akapitem zamykającym.
- ZIP PDF SHA256 `5a5b552598eeeeff7bff3c8ffc0ae6fa8747f95495180a308d3cdecdafb0fc9d`; ZIP resolvera (artefakt 17440845462) SHA256 `a73ab6011a67d0f7dd215bb925617c41c6a0f167c02d6d72ec526a6c2fffe25a`. AUX/TOC pass 2 i 3 identyczne; pozycje PDF 44–49: 580, 591, 611, 618, 630, 638. Obejrzano render 22 stron (20 rozdziału i 2 sąsiednie), sprawdzono położenie bloków i brak znaków zastępczych. Nie oglądano pozostałych 633 stron.
- Scope PDF 17439318148: wyłącznie complex_analysis_i, zamknięcie 49 rozdziałów i master, brak nieklasyfikowanych ścieżek, reference_required=true.
- Pozostałe bramki kandydata: terminologia polska, mapa, gradacja/najwyższa waga i zwartość ciągowa PASS. Globalne usterki niepowiązane: nieaktualny manifest AL (50806105053), globalna diagnostyka (50806104674) 12 kandydatów REVIEW w HA-02/09/18/19/20/21, oraz cztery wystąpienia „karcie” w archiwalnym DG/TD (workflow referencji). Brak nowego globalnego PASS; nie uruchamiano ręcznie zbędnych kompilacji. Wcześniejsze otwarte kwestie AA/AG/HA-DT są odrębne; nie przypisuje się im wyniku tego przebiegu.
- Uzgodniono deltę od kandydata: HA-23 (partia DK-01, jego źródło, raport, rejestry M/E, plan) oraz DG4-15 (E3/DG-01 i DK-01, źródło, raporty i plan ekspansji); żaden plik źródłowy AZ I, właściciel, katalog, manifest, master, parser ani workflow AZ I niezmieniony. Pełne wpisy M/E AZ1-45 i 12/12 właścicieli równe wpisom kandydata. Lokalna kontrola 83 blobów źródeł, mastera, parsera, rejestru katalogowego, manifestu i testów zgodna z aktualnym drzewem.

## Formalizacja

- DG-01: 22/22 jednostki, 15/15 dowodów, tekst ciągły wprowadzenie i §1–5. E3: 2/2 przykłady oraz rachunki w tekście; zachowano direct review na `73b301c70255786ed555785510f8152201930335`. DK-01: R3 22/22, S3 22/22, tekst ciągły 6/6 każdego; lokalna rewalidacja DK-01 i późniejszego złamania dwóch wzorów zachowuje zgodność dowodów. Formalnie DG-01 verified, E3, DK-01 pass na aktualnym blobie.
- Cztery rejestry: tylko rekord AZ1-45, R/CI/PDF pass, M/E linked, S unknown do globalnego odbioru. 12/12 właścicieli bez awansu:
  - `chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex`: `914b21362f0cc1b3822691baf806bf04dae1104e` (in_progress/E3).
  - `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex`: `26aac2c4549fe31d13f05c34edeacf6ce1b0498b` (in_progress/E3).
  - `chapters/pl/operator_theory/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex`: `65e93a6044b9e9cc12d3bd745c14f79d609b7f0f` (in_progress/E3).
  - `chapters/pl/linear_algebra/16-macierze-dodatnie-i-rachunek-blokowy.tex`: `fe3437900b1899f83fad97659bd94cd43aece2bc` (verified/E3).
  - `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559` (verified/E3).
  - `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex`: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` (verified/E3).
  - `chapters/pl/complex_analysis_i/17-zasada-argumentu.tex`: `aa153a8726c57a1bdf4af6525a0ca5960f13293b` (verified/E3).
  - `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex`: `39f3eac7553a2c262bbd8e58e89503203e320c42` (verified/E3).
  - `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex`: `1e646c4b27adfb1de2d23f45969f8b704c361a0d` (verified/E3).
  - `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex`: `e8d4fdfb483b4feb7833b5ef88b1ee69b1172503` (verified/E3).
  - `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`: `4211c95875af495a0bc03592668b238388a3c468` (verified/E3).
  - `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex`: `53b676f0db93df56b9e1a286131d7201f0709a43` (verified/E3).
- LA-16: historyczny reviewed blob `77860af906f2b48f5d744d6cc52e762af83f8611` nadal do uzgodnienia przez LA/centralę; cztery użyte wyniki rozliczono na rzeczywistym źródle w audycie naprawczym. Nie zmieniano statusów LA/OP.
- Nieaktywny szkic `bd2a9f4ceee2f2b96ee044b0dc4ad04eb17b66b8` wycofano po porównaniu bajtów poza komentarzem pierwszego wiersza, zachowany w historii. Regresja zakresu 3/3 PASS z usuniętą kopią, na izolowanym zestawie z AZ I i 25 zewnętrznymi źródłami; nie zmienia się wejść kompilacji. Nie ponawiano CI/PDF. 49/50 aktywnych; AZ1-40 ma odrębną otwartą formalizację.

**AZ1-46 — Następnie:** rozpoznanie materiału zaawansowanej teorii H-infinity: miary i zanurzenie Carlesona, interpolacja nieskończona, twierdzenie o koronie, właściciele i zależności AZ1-42–45; przygotowanie zgodnie z uzgodnionym planem.
