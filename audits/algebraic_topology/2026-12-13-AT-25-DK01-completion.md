# AT-25 — domknięcie lokalnego DK-01 (13.12.2026)

Przydział właściciela AT, gałąź repair/at-25-dk01-2026-12-13. Końcowy commit e8101932686b681df58b9a06e344c45cc9ef25f0, blob 467e2b6d050c3d1eb1ce73702e177f67fc17f0b7; wejście sekcji 12–13 fbcc4624b9e0c4ee2a6d5eac78d6af3c668ded1c. Historyczny odbiór E3/DG-01: audits/algebraic_topology/2026-12-07-AT-24-technical-acceptance.md (numer historyczny). Nie ponawiano odbioru.

| Jednostka sekcji 12–13 | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Podsumowanie teorii łańcuchowej | PASS | PASS | Ciało, odmiana, triangulacja, perwersyjność, stopnie, łańcuchy skończone, warunek zwartości w porównaniu. |
| Kompleks przecięcia i kohomologia | PASS | PASS | Normalizacja i typy, rozróżnienie nośników. |
| Obraz prosty kompleksu przecięcia | PASS | PASS | Typy kategorii i morfizmu, wymiar dziedziny, brak automatycznej perwersyjności i półprostoty. |
| Granice teorii i status twierdzeń | PASS | PASS | Wyraźny zakres twierdzeń przyjętych, bez utożsamiania teorii koherentnej i etalnej. |
| Odsyłacze porównawcze AT-28 | PASS | PASS | Obie etykiety i treść sprawdzone; dowód zmiany podstawy tylko dla projekcji ze skończonym dyskretnym włóknem, wymiana obrazów korzysta z przyjętego wzoru projekcji. |

Pokrycie po zapisanym odczycie: 2510/2510 wierszy, 13/13 sekcji, 10/10 środowisk proof (w tym statusy twierdzeń), 9/9 środowisk przykładów. Sekcje 1–11 zachowane znakowo. 26/26 etykiet zachowane; 63 wystąpienia ref/eqref/atlasref, w tym 15 zewnętrznych. Cele źródłowo odnalezione w AT-03/05/24/28; nie jest to wykonawczy resolver. Zagnieżdżenie środowisk poprawne. Nie wykryto dawnych form kiełek/kopiełek/łodyga w prostym skanie słów. Bloby zależności na gałęzi: AT-03 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b; AT-05 48b0cbe63af983517b750df1fcc5d74f3963be95; AT-11 86ce39eb155ae126f3da4c4a03d806e0618a2f0a; AT-24 b74964d9431599d1ecb099008f9256be9dcebc09; AT-28 7f75cea7c624e2a44bee44a7596dfff718d6254c; GA-16 9a550408185710ac8361c158683d2cd7cbcfe3c4. Raport sekcji 8 dodatkowo sprawdzał kandydata PR #40 (acccb5b1699d8d23e544bc06c8c8829a88368246); PR pozostaje niescalony. Nie ponawiano AT-24.

## Otwarte bramki

- Statyczny odczyt 21 wybranych dosłownych wzorców z application/tests/test_topology_chapters_23_24.py: 7 obecnych, 14 nieobecnych w AT-25 po doprecyzowaniach. Nie jest to wynik wykonania testów. Konieczne uzgodnienie znaczenia tych asercji bez ich osłabienia, wspólnie z PR #40. Testu nie zmieniono.
- Workflow algebraic-topology-audit-ch23-24.yml kompiluje AT-01–25, a ch25-26 AT-01–27; pełny master obejmuje także AT-28. Krótsze konteksty wymagają sprawdzenia domknięcia; nie przypisano im PASS. Globalny workflow algebraic-topology-global-audit.yml kompiluje pełny master. Wyzwalacze znacznika na push nie obejmują gałęzi naprawczej; dostępny konektor nie udostępnia ręcznego workflow_dispatch.
- Próba atomowego zapisu czterech rejestrów zakończyła się błędem transportowym HTTP/2; HEAD po sprawdzeniu nie zmienił się. Uzgodnienie rejestrów pozostaje otwarte do potwierdzonego zapisu.
- CI, PDF, wykonawcze walidatory, pełny resolver, archiwa i integracja otwarte. Historyczne E3/DG-01 zachowane. Nie nadano nowych formalnych statusów.

Punkt wznowienia: uzgodnić rejestry, bazę i PR #40/#38, ujednolicić testy regresji, przekazać przypięty kandydat do odbioru centralnego; nie powtarzać matematyki.

Uzupełnienie: po nieudanej próbie dużego zapisu zbiorczego utworzono oddzielnie cztery bloby i atomowo uzgodniono rejestry w commicie `8181ba673df5e8c1d9781c9515f1e046df33eaca`. Lokalny DK-01 zapisany, historyczne E3/DG-01 zachowane. CI/PDF i pozostałe bramki niezaliczone formalnie. Następnie uzgodnienie kandydata z aktualną bazą i PR #38/#40, aktualizacja regresji bez osłabienia asercji i przekazanie do odbioru centralnego; bez ponawiania matematyki.
