# GWY-07–09 — ujednolicenie zapisu sumy rozłącznej
Data: 25 XII 2026. Ujednolicono cztery wystąpienia symbolu w trzech rozdziałach: GWY-07 (1), GWY-08 (1), GWY-09 (2). Używamy `\sqcup`, jak w definicji sumy rozłącznej w teorii mnogości (rozdział 27); w GWY-07 jawnie podano kanoniczną identyfikację sumy rozłącznej rozłącznych podzbiorów z ich zwykłą sumą w zbiorze indeksów. Nie ma zmiany tezy, dowodu, założeń, przykładów ani definicji podziału.

| Rozdział | Blob przed korektą | Blob po korekcie |
|---|---|---|
| GWY-07 | `cf98dab8d1201540e3be41f0f23b3b491c43224b` | `b7975eedfed3e60c44fea5590aad838d35b21c91` |
| GWY-08 | `1d5f5254896caebebffb044a3cc703ed0e64dd89` | `d0dace1952fd3ff17a7b220904792a9c78ab5423` |
| GWY-09 | `10268f4945ae2102c6ac7a3015cbd3095cbbda73` | `4e23a7aae1779e306fb170183875cc99694b2b4a` |

Audyt delty: wszystkie 4 wystąpienia sprawdzone kontekstowo; zbiory indeksów są rozłączne, a ich suma jest właściwym zbiorem indeksów. Dodatkowe zdanie w GWY-07 usuwa możliwość mylenia ich zwykłej sumy z sumą znakowaną. Odsyłacze i etykiety są niezmienione. Dodany test `test_disjoint_union_notation` wymaga `\sqcup`, wyklucza poprzedni zapis i sprawdza jawną rozłączność w GWY-07. 76/76 testów źródłowych oraz 14/14 integracji PASS. Poprzednie audyty merytoryczne i przykładowe zachowują ważność w niezmienionych fragmentach, nie powtarzamy pełnych odczytów. Odbiór techniczny zmienionych blobów wymaga zaktualizowanego składu i canonical CI.

CI pierwszej korekty (51766426544) wykazał złączenie nazwy polecenia z kolejną literą (`\sqcupJ`); wprowadzono separator po `\sqcup`, dołożono test regresji wykluczający przyklejone litery. Matematyka bez zmian. Canonical 51766426622 PASS. Odbiór techniczny poprawionych blobów oczekuje.

Odbiór techniczny końcowej delty: commit `be6ea9642119d2a4b97a348041fdd4cb7a16d785`, dedicated 51766911117 SUCCESS, canonical 51766911140 SUCCESS. GWY-PDF artifact 17841320943, 92 strony, SHA-256 `91caf0fa916003ab2e03ea93c7f48a6229b13c8e54e49cae6382f3d47326a249`; sprawdzono skorygowane strony 51, 54 i 61, na wszystkich poprawny symbol \sqcup i prawidłowe separatory. Log czysty. Zasięg zmian wyłącznie notacyjny; poprzednie dowody i przykłady niezmienione. Formalny odbiór delty zakończony.
