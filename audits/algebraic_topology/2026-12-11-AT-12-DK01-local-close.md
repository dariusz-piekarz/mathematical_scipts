# AT-12 — zbiorczy lokalny odbiór DK-01

Aktualny blob 66fc5774640b0e98dd7d554b8dc5bb312d1ca092, wejście 03bd99fb987a4d1eefe9e3a6c61f87223bffe903. Wszystkie dziewięć raportów cząstkowych odczytano z repozytorium. Łańcuch blobów jest ciągły; porównano znakowo każdy odebrany zakres z aktualnym źródłem (bez ponownego audytu treści). Zakresy łącznie pokrywają 1–3122 wierszy bez luk i nakładania.

| Raport | Wiersze aktualnego źródła | Blob odbiorczy | Zgodność |
|---|---|---|---|
| [sections-01-03](2026-12-11-AT-12-DK01-sections-01-03.md) | 1–299 | 2c5a8a5f3d6db3921bd8e38b65a1a6a0013c7eed | PASS |
| [sections-04-05](2026-12-11-AT-12-DK01-sections-04-05.md) | 300–713 | 90e81c70e2049cac7aa728aea539c1705834565b | PASS |
| [section-06-part-01](2026-12-11-AT-12-DK01-section-06-part-01.md) | 714–1146 | 470da285639b254fad35f8ec473c0d852e08eeea | PASS |
| [section-06-part-02](2026-12-11-AT-12-DK01-section-06-part-02.md) | 1147–1571 | e159ad946c81170588119f5d943235e8c0907b86 | PASS |
| [section-06-part-03](2026-12-11-AT-12-DK01-section-06-part-03.md) | 1572–1992 | 1d3ff468a9e1becec9befff369a8b3532c5ca557 | PASS |
| [section-07](2026-12-11-AT-12-DK01-section-07.md) | 1993–2347 | 234a38332b519859ab4e1b84177e074be58ba044 | PASS |
| [sections-08-09](2026-12-11-AT-12-DK01-sections-08-09.md) | 2348–2532 | 992a46bbb17ac9bbcbe6adee886dc01c8d45e131 | PASS |
| [section-10](2026-12-11-AT-12-DK01-section-10.md) | 2533–2984 | ed876b6806a7e06e6ac0589bba5181c77b9af929 | PASS |
| [sections-11-12](2026-12-11-AT-12-DK01-sections-11-12.md) | 2985–3122 | 66fc5774640b0e98dd7d554b8dc5bb312d1ca092 | PASS |

12/12 sekcji, 3122/3122 wierszy, 9/9 zakresów zgodnych. 17 etykiet, 16 środowisk proof, 6 przykładów. Sekwencja środowisk merytorycznych zgodna z historycznym blobem f8fdd984472672acf3456c02b2ee6504941e8d9c; żadnej utraconej etykiety historycznej. Łącznie 238 grup doprecyzowań R3/S3 według raportów. Historyczne E3/DG-01 zachowane; nie nadajemy nowych formalnych statusów ani nie powtarzamy audytów. Globalny lokalny DK-01 AT: 13/37. Otwarte: formalne uzgodnienie rejestrów, archiwa, pełny resolver, walidatory wykonawcze, bieżące CI/PDF. Następnie AT-13, rozpoznanie zakresu i pierwsza partia DK-01.
