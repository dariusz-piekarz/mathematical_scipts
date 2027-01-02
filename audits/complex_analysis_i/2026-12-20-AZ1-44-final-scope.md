# AZ1-44 — odbiór techniczny i formalizacja (20.12.2026)

Kandydat techniczny: `5e30df69ed4f1645b1edabd2091d70824ae6a7ac`. Rodzic zapisu rejestrów: `3bb8ccd302c001ac669a6f78794abd6dac2f5f90`. Aktywny rozdział `chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex`, blob `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865`; zachowano dowody przygotowania, naprawczego, E3/DG-01 i S3/R3 z raportu 2026-12-20-AZ1-44-activation.md. Bez ponawiania matematyki.

## Odbiór techniczny

- 50665084794 PASS (job 156336534030): 39 zestawów, 90/90 testów PASS, listingi, trzy przebiegi LaTeX i stabilne AUX/TOC; zakresowe manifest/migracje 50665084803 PASS; routing 3/3 PASS.
- 50665084776 (job 156336339417), 815 dokumentów, 19935 etykiet, 0 nierozwiązanych, 0 niejednoznacznych i 0 kolizji wewnątrz skryptu; 4339 external_resolved, 163 alias_resolved, 3 included_resolved, 25328 resolved. AZ1-44: 21 międzydziałowych i 16 wewnątrzdziałowych, 0 nierozwiązanych. Globalny workflow FAIL przez 4 wystąpienia terminologii w archiwalnym DG/TD; odbiór wyłącznie referencji AZ I.
- 635 stron fizycznych; AZ1-44 drukowane 580–590 (fizyczne 589–599), oględziny 11/11 oraz strony sąsiednie 579 i 591. Artefakt 17382042428, SHA256 PDF 117f490e04b1e840476474f06a2a3ed53b4d13b7b92c766166669e6ff06c6727. Brak overfull, brakujących znaków, nieokreślonych lub wielokrotnych odsyłaczy; AUX/TOC stabilne. Ostatnia strona 590 krótka, ale z pełnym zakończeniem dowodu i akapitem zamykającym; bez utraty treści.
- ZIP PDF SHA256 `1ff6cec32f99311c91f0a390902ee0baf53f3bdd0e83d491e25c6c29fe8d0a24` i ZIP resolvera SHA256 `fe9f37854d8034e952ad7aeababdb0a1abc4e0f6bb2ae3e8a47f284741cc2e42` zgodne z metadanymi. AUX/TOC pass 2 i 3 identyczne; pozycje AUX 43–48 potwierdzone. Obejrzano render wszystkich stron 580–590 oraz 579 i 591; wszystkie bloki tekstu w obszarze strony, 0 znaków zastępczych. Nie oglądano całych 635 stron; wcześniejszych odbiorów nie ponawiano.
- Scope PDF 17382096655: wyłącznie complex_analysis_i, zamknięcie 48 rozdziałów i master, brak nieklasyfikowanych ścieżek, reference_required=true. Brak dodatkowego CI/PDF.
- Globalne usterki odrębne: HA/DT (50665085011), manifesty AG (50665084873), AL/TS (50665084821), AA (50665084760), 5 kandydatów REVIEW w HA-02, HA-09, HA-18, HA-19 (50665084935), 4 wystąpienia „karcie” w dwóch archiwalnych plikach Donaldsona. Workflow pełnej aplikacji 50665084764 jeszcze w toku w chwili odczytu. Nie nadano globalnego PASS; w tym odbiorze nie modyfikowano niezwiązanych skryptów ani aplikacji. Globalne S nadal otwarte.
- Uzgodnienie delty kandydata z rodzicem: HA-19 (źródło, plan, raport i dwa rejestry) oraz ilustracje Lambert/Gauss w AZ1-50 (wyłącznie aplikacja, test i raport; bez zmian źródeł TeX); brak zmian AZ I, rzeczywistych czternastu właścicieli, mastera, manifestu i narzędzi wykonawczych. Pełne aktualne zmienione rejestry odczytano ponownie i zachowano zmiany HA; rekordy AZ I i właścicieli bez zmian od kandydata.

## Formalizacja

- E3: 5/5 wskazanych fragmentów rachunkowych/porównawczych, 0 samodzielnych środowisk; bezpośrednio sprawdzony tekst ciągły. DG-01: 12/12 jednostek, 9/9 dowodów, tekst ciągły 4/4 sekcji i wprowadzenie, formalnie verified; DK-01 R3 i S3 po 12/12. Zachowano oryginalne odczyty i świadectwa.
- Cztery rejestry: tylko rekord AZ1-44; R/CI/PDF pass, M/E linked, S unknown do końcowego globalnego S. Nie promowano właścicieli. 14/14 aktualnych właścicieli:
  - `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4` (verified/E3).
  - `chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex`: `364977f823fb630b0b4527625b960e003c1d8ba8` (verified/E3).
  - `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559` (verified/E3).
  - `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe` (verified/E3).
  - `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex`: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1` (verified/E3).
  - `chapters/pl/complex_analysis_i/25-odwzorowania-konforemne.tex`: `8e0d4ffef53e6a087cfc66c2c046a9a17f108344` (verified/E3).
  - `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`: `4211c95875af495a0bc03592668b238388a3c468` (verified/E3).
  - `chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex`: `a929412e3ed8784163d6fd3101c468d518a836a3` (pending/E2).
  - `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex`: `f3b6b0a687891c507585dabd9738ef8acad83c7b` (pending/E0).
  - `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex`: `f19810777ce1c0780a1ccb53636b76199a9ffa0f` (pending/E0).
  - `chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex`: `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4` (pending/E0).
  - `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex`: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5` (pending/E0).
  - `chapters/pl/harmonic_analysis/12-transformacja-hilberta.tex`: `ff9c0e93d56aaa70b3604f38ebf1938aca05177b` (verified/E3).
  - `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex`: `26aac2c4549fe31d13f05c34edeacf6ce1b0498b` (in_progress/E3).
- Wycofanie nieaktywnego szkicu `1912d1f1ed4128e910540541580b5a645e62a554` po formalnym odbiorze; zachowany w historii. Regresja 3/3 PASS na izolowanym zestawie z usuniętą kopią. Aktywny blob i wejścia kompilacji niezmienione; bez ponownego CI/PDF.
- AZ1-40: osobna otwarta formalizacja i wcześniejsze oględziny. Aktywny zakres nadal 48/50.

**AZ1-45 — Następnie:** rozpoznanie materiału interpolacji holomorficznej, klasy Schura, rekurencji Schura, twierdzenia Nevanlinny–Picka, ekstremalności i parametryzacji, wielokrotności, Carathéodory'ego–Fejéra i wersji macierzowej; rozliczenie rzeczywistych właścicieli OP oraz AZ I.
