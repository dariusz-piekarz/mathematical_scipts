# GWY-07–09 — ujednolicenie zapisu sumy rozłącznej
Data: 25 XII 2026. Ujednolicono cztery wystąpienia symbolu w trzech rozdziałach: GWY-07 (1), GWY-08 (1), GWY-09 (2). Używamy `\sqcup`, jak w definicji sumy rozłącznej w teorii mnogości (rozdział 27); w GWY-07 jawnie podano kanoniczną identyfikację sumy rozłącznej rozłącznych podzbiorów z ich zwykłą sumą w zbiorze indeksów. Nie ma zmiany tezy, dowodu, założeń, przykładów ani definicji podziału.

| Rozdział | Blob przed korektą | Blob po korekcie |
|---|---|---|
| GWY-07 | `cf98dab8d1201540e3be41f0f23b3b491c43224b` | `26a3f5f72fddb67f904d67f8676e587cba8aed63` |
| GWY-08 | `1d5f5254896caebebffb044a3cc703ed0e64dd89` | `ed1cbf0fcfc13c4cf8277e2a9495275560f9a763` |
| GWY-09 | `10268f4945ae2102c6ac7a3015cbd3095cbbda73` | `6551b9c84cfed2e8fe090f3ebb64e97f9179e33d` |

Audyt delty: wszystkie 4 wystąpienia sprawdzone kontekstowo; zbiory indeksów są rozłączne, a ich suma jest właściwym zbiorem indeksów. Dodatkowe zdanie w GWY-07 usuwa możliwość mylenia ich zwykłej sumy z sumą znakowaną. Odsyłacze i etykiety są niezmienione. Dodany test `test_disjoint_union_notation` wymaga `\sqcup`, wyklucza poprzedni zapis i sprawdza jawną rozłączność w GWY-07. 76/76 testów źródłowych oraz 14/14 integracji PASS. Poprzednie audyty merytoryczne i przykładowe zachowują ważność w niezmienionych fragmentach, nie powtarzamy pełnych odczytów. Odbiór techniczny zmienionych blobów wymaga zaktualizowanego składu i canonical CI.
