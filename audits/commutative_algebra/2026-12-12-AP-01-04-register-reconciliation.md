# AP-01–04 — uzgodnienie rejestrów M/E i kanonicznego

AP-owner; migawka 1c7590576036cd0607077394d62561bfb0071188. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Przydział ograniczony według planu AP. Porównano 12/12 aktualnych blobów z inwentaryzacją i źródłami na przypiętym commicie. Raporty: audits/commutative_algebra/2026-12-12-AP-01-04-DK01-handoff-26.md, audits/commutative_algebra/2026-12-12-AP-01-04-context-review-entrypoint-32.md. Nie powtarzano odbiorów.

## AP

- AP-01: e3d64f8e2fcc48ece1747bbde75e5d6351a7048c; 7 proof, 13 etykiet; 3 przykładów (liczniki leksykalne zgodne z raportem 26). Lokalny odbiór zachowany, E2 / M in_progress, M/E linked, CI/PDF unknown.
- AP-02: 8e3db6109456cea2e30f50360be24672cff09d8e; 12 proof, 23 etykiet; 6 przykładów (liczniki leksykalne zgodne z raportem 26). Lokalny odbiór zachowany, E2 / M in_progress, M/E linked, CI/PDF unknown.
- AP-03: fab27aff85f00ad8f51f064afce1b47192234ec9; 12 proof, 21 etykiet; 6 przykładów (liczniki leksykalne zgodne z raportem 26). Lokalny odbiór zachowany, E2 / M in_progress, M/E linked, CI/PDF unknown.
- AP-04: 2b155a23e66525c6cdf9781efb5522801e7d97f2; 15 proof, 25 etykiet; 6 przykładów (liczniki leksykalne zgodne z raportem 26). Lokalny odbiór zachowany, E2 / M in_progress, M/E linked, CI/PDF unknown.

## Źródła AA/ALG

| Ścieżka | Historyczny E | Historyczny M | Aktualny blob |
|---|---|---|---|
| chapters/pl/abstract_algebra/12-pierwiastniki-idealow-i-lokalizacja-pierscieni.tex | 3b434de8c555b8ed7c86141e4f25947a94a77f74 | 3b434de8c555b8ed7c86141e4f25947a94a77f74 | 15080c3effc114752de7fa6c1ca6731122accef1 |
| chapters/pl/abstract_algebra/13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex | b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 | b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 | ca00bd4408ffab1bc6a388b72d408a49b68c25e4 |
| chapters/pl/abstract_algebra/14-pierscienie-artinowskie-lokalne-i-lemat-nakayamy.tex | 68b8a9a6a5e45767d19f72b2d3af2e955952ac21 | 68b8a9a6a5e45767d19f72b2d3af2e955952ac21 | 79a1dd7b9335f8816b7b66dc8fea54fa68d46dd9 |
| chapters/pl/abstract_algebra/23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex | 79c95c573b2abd7c75f2fc24011fa1b24451c5d8 | 79c95c573b2abd7c75f2fc24011fa1b24451c5d8 | d3e5481c2d059a98050ce6865a054faabd25100a |
| chapters/pl/abstract_algebra/24-calokowitosc-i-twierdzenia-o-idealach-pierwszych.tex | 5966b50b98f2de8ae8c857f15af6707a38968f8a | 5966b50b98f2de8ae8c857f15af6707a38968f8a | 49e3e0dcebe71906fce364886758af8818248e56 |
| chapters/pl/algebraic_geometry/00-teoria-pierscieni-od-arytmetyki-do-geometrii-rownan.tex | 5da4153f9802f312fe4c2dc03408e3f5863beace | 5da4153f9802f312fe4c2dc03408e3f5863beace | 8edd1c0f016ce5cd17b99ce75a495fc320f5c65f |
| chapters/pl/algebraic_geometry/01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex | 4ec44141b30fb14f5920038d2b1f2737068cef99 | 4ec44141b30fb14f5920038d2b1f2737068cef99 | da7675e758248f007579117ca24aac2ca5d0e860 |
| chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex | ae439f8c70f08db07b339bf94118b71202a7ca52 | ae439f8c70f08db07b339bf94118b71202a7ca52 | be9292f020830905dbe1733eb1735faa3c497120 |

Historyczne dowody i ich bloby pozostawiono; pending_source_blob wskazuje aktualne wejście. E2/M in_progress oznaczają formalny odbiór po migracji otwarty, nie anulowanie merytorycznych odbiorów przeniesionego materiału. W rejestrze kanonicznym historyczne obiekty CI/PDF/R zachowano w history; nie przypisano im nowych blobów. Pozostałe źródła i wpisy zachowano, nie wykonano globalnego odświeżenia. Bez uruchomienia produkcyjnego resolvera, walidatorów CLI, CI i PDF. Następnie walidacja zgodności rejestrów, manifestu, aliasów/importerów oraz odbiór techniczny na kandydacie.
