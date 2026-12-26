# RTPC-18/21/22/24/25 — formalny odbiór delty 17.12.2026

Odbiór po skróconej procedurze zgodnie z AGENTS z 16.12.2026. Pełne wcześniejsze świadectwa zachowane; odczyt autorski delty (nie niezależna recenzja). Dwa raporty matematyczne:
- `2026-12-16-RTPC-21-vector-riemann-short-review.md` — 8/8 jednostek DG-01, R3 i S3 osobno, 2/2 nowych przykładów E3.
- `2026-12-17-RTPC-18-22-24-25-vector-integrals-short-review.md` — 5/5 jednostek DG-01, R3 i S3 osobno, jedno nowe zastosowanie przykładu; bez powtarzania odebranych rachunków. Zmiana tekstowa RTPC-22 w commicie a6a6b123 przywraca równoważny literał równości (regresja AF15B), bez zmiany dowodu.

## Zakres oraz dowody

| RTPC | Blob aktualny | Jednostki formalne / teoria / dowody / oznaczone przykłady (odbiór historyczny + delta) | Strony fizyczne PDF |
|---|---|---:|---|
| 18 | `f5d619226eaf83139d5eae9de725d6500c5d79a3` | 36 / 29 / 24 / 7 | 199–223 |
| 21 | `cf64a482ceadb4563db927eb0dbaedfe10a66cd9` | 29 / 23 / 20 / 6 | 245–259 |
| 22 | `5ce6320cc7a77d961ce59fbb95db85068c971e4a` | 23 / 21 / 12 / 2 | 260–276 |
| 24 | `fdea30f2a18d0b41396a99baf4d2eb64b8e92fa2` | 8 / 7 / 5 / 1 | 288–293 |
| 25 | `08414738f52a850b2edf4ca78fed99d9cd5b16d4` | 18 / 14 / 11 / 4 | 294–304 |

Liczby jednostek formalnych pozostają zgodne z faktycznymi środowiskami; RTPC-18 i RTPC-22 dodatkowo mają objęte odbiorem zmienione akapity (nie zwiększamy z tego powodu liczników środowisk), RTPC-21 dwa nowe przykłady przyjęto zgodnie z nową procedurą, nie przypisując im historycznego sceptycznego odczytu. DK-01: zachowane dowody + nowe 13/13 R3 i 13/13 S3 w delcie.

## Odbiór techniczny

- Produkcyjne wejście `a6a6b1231c4df47107a860e6e092c1a7a054b071`. [CI/PDF 50001084257](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50001084257), job 154127306812, completed/success; workflow-only ref `80fcf70472c29255044ba3eb14db9955fdb7dd3a`; rzeczywiści producenci AUX: AM1/FA/ME, zamknięty cykl wzajemnych AUX (porównanie etykiet przed i po odświeżeniu identyczne). Bez zbędnych kompilacji.
- [Artefakt 17092215644](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50001084257/artifacts/17092215644): ZIP SHA256 `e1f178c4ef42a7a8c2e75b37206b80835edf19d797762e6b9817dcdd26087c54`, 13/13 sum plików zgodnych. PDF: 410 stron A4, SHA256 `db6ceb72c0af742394fa6de08c6fa1e8edfde27a3f9158714135be6221935103`, ekstrakcja 410/410 niepustych, 0 znaków zastępczych, 0 dosłownych ??; 74/74 fizycznych stron zmienionych rozdziałów obejrzano na planszach poglądowych, bez zauważonych defektów składu. Końcowe logi: wszystkie cztery kompilacje bez blokad referencji, wielokrotnych etykiet, overfull i brakujących znaków; kontrola notacji całek PASS. 
- 111/111 śledzonych wejść FLS zgodnych w odniesieniu do produkcji (delta po przypięciu do `7ee9c434ef4ab719bed18843f68b53d5d0c71c19` ma 14 ścieżek, żadna nie jest wejściem FLS). Porównano dokładne bloby pięciu rozdziałów. 
- [AF15B 50000874279](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50000874279) 41/41 i [IT 50000874265](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50000874265) 199/199. 
- [Resolver 50000874177](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50000874177): krok odsyłaczy PASS, 29349/29349 rozpoznanych, 0 nierozpoznanych, 0 niejednoznacznych, 0 kolizji wewnętrznych na przypiętej podstawie. Sam workflow failure wyłącznie na terminologii w archiwalnym DG (cztery wystąpienia, właściciel DG/TD), oddzielny błąd routingu AM1 50000874231 dotyczy przypisania testu KH historycznej migracji (właściciel centralnego CI). Nie utożsamiać scoped R/CI/PDF RTPC z globalnym PASS ani nie powtarzać zaakceptowanych kontroli. Szczegóły w `2026-12-17-RTPC-technical-delta-regressions.md`.

## Zależności

57 istniejących wpisów zależności: 51 identycznych i 6 zaktualizowanych (wyłącznie RTPC w obrębie niniejszej odebranej delty). Sprawdzono 25 odrębnych jawnych relacji rozdział→etykieta celu między pięcioma zmienionymi rozdziałami: 19 niezmienionych deklaracji/etykiet, 4 użycia uogólnionych wyników RTPC-21 (ograniczoność, funktorialność — zgodne z dowodem i raportem naprawczym), 2 nowe jawne cele (kontrprzykład normy i podstawa Dunforda, rozliczone w raportach delty). To kontrola jawnych relacji w zmienionej partii, nie pełny graf niejawny. Nowe zależności zweryfikowane względem drzewa produkcyjnego:
- RTPC-18: `chapters/pl/mathematical_analysis_ii/15-pochodna-frecheta-i-rozniczka-zupelna.tex` — `50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac`.
- RTPC-21: `chapters/pl/mathematical_analysis_ii/28-calka-riemanna.tex` — `3a0c89487cef8963a2ab2fb60c91025ce3761465`; `chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex` — `5909ede35bd1d0a5aede12c5c994003fd69d88a2`.
- RTPC-22: `chapters/pl/mathematical_analysis_ii/28-calka-riemanna.tex` — `3a0c89487cef8963a2ab2fb60c91025ce3761465`.
- RTPC-24: `chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex` — `cf64a482ceadb4563db927eb0dbaedfe10a66cd9`.
- RTPC-25: `chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex` — `5909ede35bd1d0a5aede12c5c994003fd69d88a2`.

Formalizacja wyłącznie pięciu bieżących blobów w czterech rejestrach; snapshoty historyczne i niezmienione wpisy zachowane. Odbiór R dotyczy rozpoznania odsyłaczy, nie pełnej spójności matematycznej. Globalny S pozostaje otwarty do rozliczenia przechodnich zależności dowodowych i późniejszego rozpoznania dalszych istotnych luk rachunku Banacha. Bez ponawiania poprzednich odbiorów.
