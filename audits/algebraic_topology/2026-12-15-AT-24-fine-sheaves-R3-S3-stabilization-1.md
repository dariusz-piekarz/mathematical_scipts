# AT-24 — snopy drobne: R3/S3 i stabilizacja 1/2

Zakres: trzy jednostki w sekcji 6, 122 nowe wiersze (993–1114) względem ITER6 6dae83f44bc1094fd057d9fd7d6200a408b5babf. Źródło po korekcie: commit a7276320f368b4f433083f68fe067c4e7ba2b440, blob e5d25840efb1679698a7ee43c82dcb95636c9549. Po usunięciu nowego bloku źródło jest identyczne bajtowo w odczycie UTF-8 z przypiętym ITER6. Nie ponawiano 213 wcześniej rozliczonych fragmentów.

| Jednostka | R3/S3 | Stabilizacja 1 |
|---|---|---|
| def:at-fine-sheaf | PASS | PASS |
| thm:at-fine-compact-acyclic (1 dowód) | PASS | PASS |
| prz:at-fine-forms (uzasadnienie) | PASS | PASS |

R3/S3: sześć lokalnych doprecyzowań: trzy użycia u_j(W_j), kanoniczny izomorfizm źdźbeł, typ ograniczenia sekcji globalnej, lokalna zwartość i parazwartość rozmaitości. Definicja: nośnik domknięty, podporządkowanie i lokalna skończoność sumy. Dowód: przypadek pustego K, lokalne reprezentanty snopu odwrotnego obrazu, skończone pokrycie z X\\K, zerowanie poza nośnikiem, sklejanie, identyfikacja kiełków i surjektywność ograniczenia. Acykliczność korzysta jawnie z istniejącego twierdzenia sekcji 4, nie zakłada iniektywności ani nie wymaga orientowalności. Przykład: grupowanie lokalnie skończonego podziału jedności zachowuje domkniętość sumy nośników i podporządkowanie; mnożenie form jest R-liniowe i naturalne względem ograniczeń.

Pierwsza stabilizacja na przypiętym źródle po korekcie: sprawdzone przypadki K pustego i K=X (jeżeli X zwarta), punkty poza W_j, zgodność typów, suma na źdźbłach, lokalna skończoność po grupowaniu, zerowy snop form dla q>dim M. Trzy etykiety unikatowe w rozdziale, środowiska domknięte. Istniejący dowód de Rhama pozostaje niezmieniony. Przyjęty wynik c-soft z sekcji 4 wykorzystano bez ponawiania historycznej matematyki lub osobnej weryfikacji bibliograficznej.

Otwarte: stabilizacja 2/2, sceptyczny odbiór, formalizacja nowych jednostek oraz właściwy odbiór techniczny i integracja. Nie uruchamiano ręcznie CI/PDF/resolvera i nie nadawano im PASS.
