# AT-28 — DK-01: sekcja 10 i końcowe przekazanie (14.12.2026)

Właściciel AT, przydział 7ef1dbf, gałąź repair/at-28-dk01-2026-12-13. Źródło: chapters/pl/algebraic_topology/28-szesc-operacji-snopowych-dualnosc-verdiera-i-cykle-specjalizac.tex. Baza ITER6 cd66d35c1221a85f5dbed46e0d93b0f7400d2383, blob 7f75cea7c624e2a44bee44a7596dfff718d6254c. Końcowy commit źródła e4b4809d428003c1ceb4cad22317632d4781fe3e, blob d730919b4c2da77983ea476674c5d8aa34ea2c62. AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c, DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e.

## Sekcja 10

Blob 959acf570ff2e4370b95551c5921f58d08ab2699 -> d730919b4c2da77983ea476674c5d8aa34ea2c62. Lokalny odczyt zmienionej sekcji; dodatkowe doprecyzowanie kontekstu analitycznego i terminologii etalnej sprawdzono w końcowym blobie.

| Jednostka | R3 | S3 | Naprawa |
|---|---|---|---|
| Schemat pojęciowy | PASS | PASS | Typy przeciwnych kierunków funktorów, kategorie, strzałki nie są morfizmami ani implikacjami, odrębny kontekst cykli. |
| Topologia klasyczna a étale | PASS | PASS | Zakres współczynników i odmienność hipotez. |
| Precyzja stosowania funktorów | PASS | PASS | Snop a kompleks, indeksy, odsyłacze do zmiany podstawy i dualności, obraz odwrotny modułów i tensor pochodny. |
| Status dowodów | PASS | PASS | Rozdzielenie wyników wyprowadzonych, przypadków szczególnych i niezależnych przyjmowanych twierdzeń. |

Cele thm:xvi-basechange i thm:xvi-duality-exchange występują jednoznacznie. Sekcje 1–9 znakowo niezmienione względem poprzedniego źródła. Zmieniono ostatni schemat TikZ; nie przeprowadzono kompilacji ani wizualnego odbioru.

## Rozliczenie całego rozdziału

| Zakres końcowego źródła | R3 | S3 | Raport |
|---|---|---|---|
| 1–245 | PASS | PASS | [Sekcje 1–2](2026-12-13-AT-28-DK01-sections-01-02.md) |
| 246–417 | PASS | PASS | [Sekcja 3, część 1](2026-12-14-AT-28-DK01-section-03-part-01.md) |
| 418–647 | PASS | PASS | [Sekcja 3, część 2](2026-12-14-AT-28-DK01-section-03-part-02.md) |
| 648–816 | PASS | PASS | [Sekcja 4](2026-12-14-AT-28-DK01-section-04.md) |
| 817–1026 | PASS | PASS | [Sekcja 5](2026-12-14-AT-28-DK01-section-05.md) |
| 1027–1121 | PASS | PASS | [Sekcja 6](2026-12-14-AT-28-DK01-section-06.md) |
| 1122–1314 | PASS | PASS | [Sekcja 7](2026-12-14-AT-28-DK01-section-07.md) |
| 1315–1518 | PASS | PASS | [Sekcja 8](2026-12-14-AT-28-DK01-section-08.md) |
| 1519–1780 | PASS | PASS | [Sekcja 9](2026-12-14-AT-28-DK01-section-09.md) |
| 1781–1879 | PASS | PASS | Niniejszy raport |

1879/1879 wierszy w konwencji split z wierszem końcowym, 10/10 sekcji, 14/14 dowodów, 9/9 przykładów; 14 etykiet zachowanych, środowiska zbilansowane statycznie. Wynik wynika z raportów jednostkowych i lokalnych odczytów, nie z liczników środowisk. Bez powtarzania stabilizacji, odbioru sceptycznego ani E3/DG-01. Zakres merytoryczny DK-01 PASS na podanym blobie. Właściciel zwalnia przydział merytoryczny AT-28 i przekazuje dokładny kandydat do centralnego odbioru.

## Proweniencja i bramki

Historyczny odbiór według ścieżki, nie zmiennego numeru: [dawny AT-27](2026-12-07-AT-27-technical-acceptance.md), blob raportowany 15298d86fdf559ffdc4be7a585cbbbab858287d7, rejestrowy reviewed_blob c7ded51b8376d1f26b5d405ecc21dd497eb07dd0. Raport potwierdza 10/10 sekcji, 14 dowodów 2+1 i 9/9 przykładów 1+1. Różnicy historycznych blobów nie utożsamiamy z nowym odbiorem. Zachowano historię i statusy M/E. [Globalny etap 57](2026-12-09-AT-global-consistency-57.md), CI 48354385117, commit 4b63bb0a6b5c9af26977a850baff53d731daf357, dotyczy wcześniejszych źródeł; artefakt 16309992358 nie jest aktualnym PDF.

Istotne sprawdzone źródłowo zależności: AT-23 b0386cb852ddd00675a53da312ac24b32cedaf8a; AT-24 b74964d9431599d1ecb099008f9256be9dcebc09 (część celów również na gałęzi naprawczej acccb5b1699d8d23e544bc06c8c8829a88368246); AT-26 6ccb8de7d7f04eb548a681f8b74a71efe6417dbd; DG-01 8a02c2470918ae2e6b8ed3adda11e00c2428d0bf. Uzgodnić aktualne wersje tych zależności na kandydacie integracyjnym.

Otwarte centralnie: uzgodnienie bazy ITER6 i proweniencji historycznych blobów, aktualny CI i PDF (w tym układ zmienionego diagramu sekcji 10), produkcyjny resolver (w tym nowy DG-01::wn:submersja-lokalnie), formalne rozliczenie rejestrów i scalenie. Nie wykonywano powtórnego uruchomienia niezmienionych listingów, ręcznego odbioru przeglądarkowego, niezależnej kontroli bibliografii ani walidatorów wykonawczych. Nie nadano PASS tym bramkom. Brak lokalnej kompilacji nie blokuje przekazania merytorycznego, ale blokuje deklarację odbioru technicznego. Bez powrotu do matematyki AT-28, o ile integracja nie ujawni konkretnego defektu.
