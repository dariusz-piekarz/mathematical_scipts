# AZ1-40 — aktywacja teorii Nevanlinny

18.12.2026. Baza audytów i przygotowania aktywacji `d78c11dea2e71630d16db5f5c866fef41724a570`; rodzic zapisu `89cb8c28b2f1065ee89d63a803ca29f95f8c6ee1`. Powrót do planu 50 rozdziałów, aktywacja pozycji 40 po AZ1-39. Materiał: cztery sekcje, 14 jednostek formalnych, 10 dowodów, 0 samodzielnych przykładów. R3 i S3 po 14/14, DG-01 merytorycznie 14/14 i 10/10; E3 zaprotokołowany także dla pustego zakresu przykładów. Raporty: `2026-12-18-AZ1-40-repair.md`, `2026-12-18-AZ1-40-e3-dg01.md`, `2026-12-18-AZ1-40-s3-r3.md`.

Audytowany szkic `dd1e3c527b54a10bcb571c424cbfdd2e430eb48a` przeniesiono do aktywnego źródła `f9cfb45a748e312fc99c3c55d35b78397a701f82` (43986 bajtów, SHA-256 `0a7cda3761e68769f54dde555de442388be1a1c2873e49ce406bb2cc7a75c566`). Zmieniono wyłącznie pierwszy komentarz; reszta bajt w bajt zgodna ze szkicem, który pozostaje wyłączony z mastera jako świadectwo do formalnego odbioru. Łańcuch E3: `dfd97921cfbb4af5ce280a54a1a9b17af023b461` → `dd1e3c527b54a10bcb571c424cbfdd2e430eb48a` (DK-01) → aktywny blob (bez zmian merytorycznych).

## Rozliczenie właścicieli
| ID | Aktualny blob zgodny z DK-01 |
|---|---|
| AZ1-02 | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` |
| AZ1-15 | `3069de24d94968db4b7f016c192c1badbea7f516` |
| AZ1-21 | `7def7627e7a79fdd258e4a1ad5fe892fb37046a1` |
| AZ1-37 | `e8d4fdfb483b4feb7833b5ef88b1ee69b1172503` |
| AZ1-38 | `027731538aa77ff1f88fa6b10207f5f4f4e926a8` |
| AZ1-39 | `f9ee9a566032da0733c0aef6d6e67468fa59861e` |

## Odbiór aktywacji
- Master, katalog, manifest i cztery rejestry: 44 pozycje, niezmienione identyfikatory AZ1-01–39,47–50. Nowy AZ1-40 ma pozycję 40, AZ1-47–50 mają pozycje 41–44.
- Regresja zakresu `tools/tests/test_complex_analysis_i_final_scope.py -v`: trzy testy PASS na izolowanym zestawie z 44 rzeczywistych źródeł AZ I, sześciu zewnętrznych właścicieli wymaganych przez test, aktualnym parserem i wycinkami czterech rejestrów (tylko AZ I). Sprawdzono ostateczny zakres, numerację, zgodność kopii audytowej, unikatowość etykiet, odsyłacze (AZ1-40: 19 etykiet, 17 atlasref, 20 lokalnych), kolejność rejestrów. Nie zastępuje produkcyjnego resolvera.
- `python tools/generate_measure_manifests.py --check --book AZ1` PASS na tym samym lokalnym zestawie zatwierdzonym w izolowanym Git; wszystkie 44 rekordy odpowiadają bajtom źródeł.
- W dedykowanym workflow dopasowano testy numeracji AUX i nazwę artefaktu. Zwykły push zmienionego zakresu; bez osobnego uruchamiania PDF.
- Równoległy przyrost HA-07 od bazy to raport, źródło HA-07, plan HA i dwa wspólne rejestry. Wiersze AZ I identyczne; zaktualizowano je na najnowszym rodzicu, zachowując cudze zmiany. Nie zmieniono żadnego wcześniejszego źródła AZ I ani innych skryptów.

## Otwarte bramki
Odebrać rzeczywisty CI/PDF i resolver dla nowego zakresu 44/50; skontrolować nowe strony AZ1-40 oraz przesunięcie numeracji AZ1-47–50. Formalne E3, DG-01, CI, PDF, R i S AZ1-40 mają pozostać otwarte do odbioru. Wcześniejsze dowody odbiorów 43 rozdziałów zachowują historyczny zakres. Po technicznym potwierdzeniu formalizacja i wycofanie zachowanej kopii szkicu, następnie dalsze rozdziały AZ1-41–46; globalny S po domknięciu 50. Bez ponawiania audytów merytorycznych.
