# AZ1-45 — aktywacja (21.12.2026)

Baza i rodzic: `01c86e6f01ef09cacadee5f45b6909f7f58f9c41`. Od `0c6125cc234a0b3457ae281c23dffeea4a8e8953` jeden niezwiązany commit DG4-15; zachowany bez zmian. Zakres wyłącznie AZ I. Szkic `f0ebe50490f944fd1eea6a2eff41479be45e8640` → aktywny blob `81f566bd2e34cd502b2d4226056d9bfb9c802933`: zmieniono wyłącznie pierwszy wiersz (komentarz), reszta źródła bajt w bajt identyczna. Szkic zachowany do formalizacji. SHA256 aktywnego źródła `d1df781e847ebdb628b22971ae2172597edaff9d58a8b2dc77902bd7d89052c7`, 76383 bajty.

## Świadectwa
- Audyt naprawczy: `audits/complex_analysis_i/2026-12-21-AZ1-45-repair.md`.
- E3/DG-01 merytoryczny: `audits/complex_analysis_i/2026-12-21-AZ1-45-E3-DG01.md`, 22/22 jednostki, 15/15 dowodów, 2/2 przykłady i obliczenia w tekście; direct E3 na blobie `73b301c70255786ed555785510f8152201930335`.
- DK-01: `audits/complex_analysis_i/2026-12-21-AZ1-45-S3-R3.md`, 22/22 R3 i 22/22 S3, tekst 6/6 każdego kryterium; odczyt tylko delty, zachowano dowody E3/DG-01. Aktywacja nie modyfikuje treści.
- 12/12 właścicieli zgodnych z ostatnim audytem, bez awansu ich statusów:

| Ścieżka | Blob | M/E |
|---|---|---|
| `chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex` | `914b21362f0cc1b3822691baf806bf04dae1104e` | in_progress/E3 |
| `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex` | `26aac2c4549fe31d13f05c34edeacf6ce1b0498b` | in_progress/E3 |
| `chapters/pl/operator_theory/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex` | `65e93a6044b9e9cc12d3bd745c14f79d609b7f0f` | in_progress/E3 |
| `chapters/pl/linear_algebra/16-macierze-dodatnie-i-rachunek-blokowy.tex` | `fe3437900b1899f83fad97659bd94cd43aece2bc` | verified/E3 |
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | verified/E3 |
| `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` | verified/E3 |
| `chapters/pl/complex_analysis_i/17-zasada-argumentu.tex` | `aa153a8726c57a1bdf4af6525a0ca5960f13293b` | verified/E3 |
| `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex` | `39f3eac7553a2c262bbd8e58e89503203e320c42` | verified/E3 |
| `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex` | `1e646c4b27adfb1de2d23f45969f8b704c361a0d` | verified/E3 |
| `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex` | `e8d4fdfb483b4feb7833b5ef88b1ee69b1172503` | verified/E3 |
| `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified/E3 |
| `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex` | `53b676f0db93df56b9e1a286131d7201f0709a43` | verified/E3 |

LA-16: historyczny reviewed blob `77860af906f2b48f5d744d6cc52e762af83f8611` pozostaje odmienny od aktualnego, cztery użyte wyniki rozliczono na rzeczywistym źródle w audycie naprawczym. Formalne uzgodnienie rejestru jest zadaniem właściciela LA/centrali. Nie ponawiano żadnego audytu matematycznego.

## Aktywacja i technika
- Master, katalog, manifest i cztery rejestry uzgodnione atomowo; 49/50 rozdziałów aktywnych. AZ1-45 na pozycji 45, AZ1-47–50 na pozycjach PDF 46–49, identyfikatory źródłowe i etykiety zachowane. Zaktualizowano regresję final_scope i testy numeracji AUX oraz nazwę artefaktu AZ I.
- DG-01 in_progress, E0 (formalnie), DK-01 pass na zgodnym źródle; R/CI/PDF/S i formalne DG-01/E3 otwarte. Zachowano wszystkie historyczne wpisy pozostałych rozdziałów, wyjąwszy przesunięcie display_order dla AZ1-47–50.
- `python tools/tests/test_complex_analysis_i_final_scope.py -v`: 3/3 PASS. 49 aktywnych źródeł i 25 rzeczywistych zewnętrznych, parser i resolver zgodne z drzewem. 28 etykiet, 36/36 kwalifikowanych, 24 unikalne cele, 36/36 lokalnych, brak kolizji w AZ I. Izolowane lokalne kopie rejestrów zawierały pełne aktualne wpisy AZ I, bez modyfikacji innych skryptów.
- `python tools/generate_measure_manifests.py --check --book AZ1`: PASS na izolowanym lokalnym commicie zawierającym 49 źródeł i aktualny katalog.
- Produkcyjny CI/PDF i resolver jeszcze nieodebrane; oględziny PDF otwarte. Nie uruchomiono zbędnych kompilacji pozostałych skryptów ani ręcznego globalnego resolvera. Aktywacja uruchamia istniejące automatyczne bramki. Statusów technicznych nie nadano.

**Następnie:** AZ1-45 — odbiór automatycznego zakresowego CI/PDF, manifestu i resolvera oraz formalizacja na aktualnych wejściach; po odbiorze wycofanie nieaktywnej kopii szkicu.
