# AZ1-41 — przygotowanie materiału

18.12.2026. Przydział właściciela AZ I wyłącznie do `drafts/pl/complex_analysis_i/41-przestrzen-funkcji-holomorficznych.tex`, lokalnego planu i raportów. Baza odczytu `cb592e9d7eed2739114e677a728c9a0b79e7e9f3`; przed zapisem `6f084af491235220e46bd8b7eced77ab6d48eab2`. Zmiana między bazami dotyczy HA-09, rejestrów HA i planu HA; brak ingerencji w źródła AZ I, plan i zależności AZ1-41. Nowy szkic `dafb54ab0486359e53f398d73446e81423c44365` (nieaktywny, 44/50 aktywnych rozdziałów).

## Zakres uzgodniony i właściciele

Zakres planu AZ1-41: przestrzeń O(U), topologia zbieżności jednostajnej na zwartych, Fréchet, operatory. Nie kopiujemy dowodów twierdzenia Weierstrassa (AZ1-11), Montela (AZ1-27), topologii zwarto-otwartej i metryzacji (GT-18), ogólnej teorii seminorm (FA-05). Zastosowania tych wyników w nowym kontekście rozliczono w dowodach warunkami lokalnej zwartości, wyczerpania, rozdzielania punktów, zupełności i ciągłości. Sprawdzono kontrakty przywołanych twierdzeń w źródłach.

| Właściciel | Blob przypiętego źródła | DG-01 w rejestrze M | E w rejestrze |
|---|---|---|---|
| AZ1-02 | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` | verified (zgodny blob) | E3 (zgodny blob) |
| AZ1-05 | `6222a5802e34522ed653c221130382be4ec78243` | verified (zgodny blob) | E3 (zgodny blob) |
| AZ1-08 | `364977f823fb630b0b4527625b960e003c1d8ba8` | verified (zgodny blob) | E3 (zgodny blob) |
| AZ1-09 | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | verified (zgodny blob) | E3 (zgodny blob) |
| AZ1-11 | `d65646d3192f9a5a5396e7f7d8767c84af357ffe` | verified (zgodny blob) | E3 (zgodny blob) |
| AZ1-27 | `36f80c73dc9607692892084528bd825f78ac022e` | verified (zgodny blob) | E3 (zgodny blob) |
| GT-18 | `763d3fc7d3cd54aebbed88657e7de20f9310ee48` | pending | E0 |
| FA-05 | `f2036e58a51c604c23a2a0d144770ba030181445` | pending | E0 |

GT-18 i FA-05: zweryfikowano rzeczywiste sformułowania i hipotezy używanych wyników, nie nadajemy brakujących statusów formalnych ich właścicielom. Pozostałe źródła zgodne z odbiorami na aktualnych blobach. Kwerenda 27/27 bieżących plików TeX w archive/pl i docs/pl/complex_analysis_materials (wyszukiwanie przestrzeni funkcji holomorficznych, Frécheta, O(Ω)): brak konkurencyjnego wyniku dotyczącego O(U) jako przestrzeni Frécheta. Kwerenda ograniczona do obecnych archiwów, nie pełnej historii innych gałęzi.

## Jednostki przygotowane (10 formalnych, 9 dowodów)

| Sekcja | Jednostki (etykiety) |
|---|---|
| 1 — Topologia i zupełność | az1:def:holomorphic-compact-seminorms; az1:prop:holomorphic-space-topology; az1:thm:holomorphic-space-frechet |
| 2 — Działania i operatory | az1:prop:holomorphic-space-multiplication; az1:thm:holomorphic-space-differentiation; az1:prop:holomorphic-space-evaluations; az1:prop:holomorphic-space-pullback; az1:prop:holomorphic-space-integration-functional |
| 3 — Ograniczoność i zwartość | az1:thm:holomorphic-space-bounded-compact; az1:cor:holomorphic-space-nonnormable |

Zastosowano wspólny kontekst otwartego niepustego U bez wymogu spójności, konwencję seminormy zerowej dla pustego zwartego zbioru, przypadek U=C przy wyborze promienia, drogę stałą w oszacowaniu całki. Dowód braku zgodnej normy wykorzystuje wielomiany rosnące w punkcie o większym module niż maksimum na zwartym zbiorze kontrolnym; nie wymaga dodatkowego twierdzenia funkcyjnego. Brak nowych samodzielnych przykładów. Przygotowanie nie stanowi audytu naprawczego ani formalnego E3/DG-01/S3/R3.

## Statyka i technika

14 unikatowych etykiet, 23/23 atlasref i 5/5 lokalnych odsyłaczy sprawdzone statycznie względem rzeczywistych źródeł. Zagnieżdżenie środowisk bez błędów; liczby klamer zgodne. Izolowany check_math_standards.py --self-test PASS i skaner źródła 0 kandydatów REVIEW/ERROR. Brak pełnego checkoutu i produkcyjnego resolvera; bez uruchamiania PDF lub kosztownego CI dla szkicu. Master, katalog aktywny i rejestry innych rozdziałów pozostawiono bez zmian.

## AZ1-40 — zachowany odbiór techniczny i granica

Na aktywnym blobie `7f0ebcda62968505b099e7c7400d096fb353bb57` CI po korekcie składu [50249928875](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50249928875) PASS, 595 stron, artefakt 17206071341; manifest 50249928835 PASS. Log resolvera 50249928807: 0 unresolved, 0 ambiguous, 0 same-script collisions; globalny FAIL wyłącznie z powodu niezależnej archiwalnej terminologii DG/TD. Nie uruchomiono ponownie CI i nie ponowiono matematyki. Zgodnie z poleceniem przejścia do AZ1-41 nie blokujemy przygotowania nowego szkicu; kontrola wizualna PDF AZ1-40 i końcowa formalizacja czterech rejestrów pozostają otwarte. Nie deklarujemy formalnego E3/DG-01 ani PDF PASS AZ1-40 bez dowodu oględzin.

**AZ1-41 — Następnie:** jeden audyt naprawczy 10 jednostek, 9 dowodów i trzech sekcji tekstu ciągłego; potem wspólny E3/DG-01 oraz wspólny S3/R3. Bez ponawiania AZ1-40.
