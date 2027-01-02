# AZ1-44 — aktywacja (20.12.2026)

Baza i rodzic: `839e17fbe5a6b2f82dbae90d09032ac4a0b668f6`. Zakres: wyłącznie AZ I. Od sprawdzonej bazy `ce60c86c2dc980b5758fe50c5446977585141d70` 28 commitów dotyczących innych tomów i ilustracji (w tym HA-19); żadne wejście AZ I ani źródło właściciela nie zostało zmienione; aktualne rejestry M/E uwzględniają HA-19. Zachowano wszystkie niezwiązane zmiany. 

## Świadectwa

- Przygotowanie: 2026-12-20-AZ1-44-preparation.md.
- Audyt naprawczy: 2026-12-20-AZ1-44-repair.md.
- E3/DG-01: 2026-12-20-AZ1-44-E3-DG01.md, 12/12 jednostek, 9/9 dowodów, tekst ciągły 4/4 i wprowadzenie; direct E3 5/5 wskazanych fragmentów rachunkowych/porównawczych (0 samodzielnych środowisk przykładów).
- DK-01: 2026-12-20-AZ1-44-S3-R3.md, R3 i S3 osobno 12/12 PASS.
- Szkic `1912d1f1ed4128e910540541580b5a645e62a554` → aktywny blob `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865`. Zmieniono tylko pierwszy wiersz (komentarz); pozostałe bajty identyczne. Szkic zachowany do formalizacji.
- 14/14 właścicieli zgodnych z DK-01; statusy bez awansu:

| Źródło | Blob | M/E |
|---|---|---|
| `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex` | `0d5943891f4f73a96bde6b81d0f84c0c32684ed4` | verified/E3 |
| `chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex` | `364977f823fb630b0b4527625b960e003c1d8ba8` | verified/E3 |
| `chapters/pl/complex_analysis_i/09-analitycznosc.tex` | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | verified/E3 |
| `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex` | `d65646d3192f9a5a5396e7f7d8767c84af357ffe` | verified/E3 |
| `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex` | `7def7627e7a79fdd258e4a1ad5fe892fb37046a1` | verified/E3 |
| `chapters/pl/complex_analysis_i/25-odwzorowania-konforemne.tex` | `8e0d4ffef53e6a087cfc66c2c046a9a17f108344` | verified/E3 |
| `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified/E3 |
| `chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex` | `a929412e3ed8784163d6fd3101c468d518a836a3` | pending/E2 |
| `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex` | `f3b6b0a687891c507585dabd9738ef8acad83c7b` | pending/E0 |
| `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex` | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` | pending/E0 |
| `chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex` | `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4` | pending/E0 |
| `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex` | `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5` | pending/E0 |
| `chapters/pl/harmonic_analysis/12-transformacja-hilberta.tex` | `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` | verified/E3 |
| `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex` | `26aac2c4549fe31d13f05c34edeacf6ce1b0498b` | in_progress/E3 |

## Aktywacja i sprawdzenia

- Katalog, master, manifest AZ1 i cztery rejestry uzgodniono atomowo. 48/50 aktywnych; AZ1-44 na pozycji 44, AZ1-47–50 na pozycjach PDF 45–48. Identyfikatory i etykiety zachowane; kontrola AUX zaktualizowana.
- E0, in_progress, DK-01 PASS na zgodnym źródle; formalne E3/DG-01 i R/CI/PDF/S pozostają otwarte. AZ1-40 i jego odrębna formalizacja bez zmian.
- Regresja zakresowa `python tools/tests/test_complex_analysis_i_final_scope.py -v`: 3/3 PASS, rzeczywiste 48 aktywnych źródeł i 22 zewnętrzne źródła, przypięty parser i resolver, lokalne wycinki właściwych rejestrów (zgodność aktualnych pełnych wpisów AZ I potwierdzona przed zmianą). 17 etykiet, 37/37 kwalifikowanych do 31 celów, 12/12 lokalnych odsyłaczy AZ1-44; brak kolizji z innymi rozdziałami AZ I.
- `python tools/generate_measure_manifests.py --check --book AZ1`: PASS na izolowanym lokalnym commicie zawierającym rzeczywiste 48 źródeł i katalog, 48/48 SHA256 i rozmiarów zgodnych. SHA256 rozdziału: `1e11ebb76f3ac2472b2cbc6d563c4edc0df62ad4b1e6cc90781219f0f225d302`, 44230 bajtów.
- Terminologia: 0 trafień nietangenc/tangencjal w aktywnych źródłach; zachowano granice niestyczne.
- Produkcyjny CI/PDF i resolver jeszcze nieodebrane; oględziny PDF otwarte. Bez pełnego checkoutu i globalnej regresji. Bez ponawiania zakończonych audytów matematycznych.

**AZ1-44 — Następnie:** odbiór automatycznego zakresowego CI/PDF i resolvera oraz formalizacja na aktualnych wejściach; po odbiorze wycofanie nieaktywnej kopii szkicu.
