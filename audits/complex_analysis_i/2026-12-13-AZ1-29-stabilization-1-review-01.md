# AZ1-29 — pierwsza stabilizacja, partia 1: sekcje 1–2

13.12.2026. Przydział AZ I; gałąź az1-29-boundary-2026-12-13. Przypięty commit 783faab7f0503526c9b672e1592a8552fb264bbf, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob fc102c20998ce0b7408077fa4008fea15b5f1ce0. Wiersze 1–793, 10 jednostek, 9 dowodów, tekst ciągły. Porównanie z faf6e07e7c76e60e024acffe00df494a6e8c3664 wykazało identyczność bajtową całego zakresu po audycie naprawczym. Odczytano AGENTS.md (763afaeca98643e8f8aed77158cfb218cd010b2c), aktualny plan i potwierdzono zgodne bloby standardów oraz rejestrów i inwentaryzacji.

| Jednostka | R3 | S3 | Wynik odczytu dowodu |
|---|---|---|---|
| az1:lem:holomorphic-gluing-diameter | PASS | PASS | Przesunięcie trójkątów o t<m/2 pozostaje w otwartej półczęści D, zwarty pas przesunięć i ciągłość jednostajna, kontrola długości brzegu, rozkład wypukłych wielokątów i znoszenie całek; Morera stosowalna. |
| az1:thm:schwarz-reflection | PASS | PASS | Sklejenie na względnie domkniętych zbiorach, zgodność na I, iloraz różnicowy po sprzężeniu, symetria w trzech przypadkach, jednoznaczność na spójnym dysku. |
| az1:cor:schwarz-reflection-affine-lines | PASS | PASS | Normalizacje jednostkowymi alfa i beta zachowują dziedzinę i prostą, wzór odbicia z alfa² i beta², argument f należy do U_+, jednoznaczność. |
| az1:def:jordan-domain | PASS | PASS | Ciągła iniekcja okręgu, homeomorfizm na obraz, ograniczona składowa istnieje i jest jedyna z przytoczonego twierdzenia; nie zakłada regularności brzegu. |
| az1:lem:jordan-closed-disk-model | PASS* | PASS | Obrazy obu składowych, zwartość obrazu domkniętego dysku, właściwość składowej zewnętrznej, brzeg, homotopia z ustalonym punktem bazowym; zależność zewnętrzna Jordana–Schoenfliesa jawna. |
| az1:lem:disk-outside-boundary-cap | PASS | PASS | Obrót do xi=1, łuk w kierunku ujemnej półosi nie zmniejsza odległości od 1, odcinek do 0, przypadek z=0. |
| az1:lem:small-boundary-arcs | PASS | PASS | Dyfeomorfizm rzeczywisty i wyznacznik |f'|², skończona całka pola, borelowskość b i mierzalność L, Cauchy–Schwarz, biegunowe i Tonelli, sprzeczność z rozbieżnością całki dr/r, rekurencja promieni, jeden łuk i ograniczenie średnicy. |
| az1:thm:jordan-continuous-extension | PASS | PASS | Homeomorfizm g, mała średnica obrazu łuku, ucieczka punktów do brzegu, zewnętrzna czapka zawierająca g(0), inkluzja małej czapki, zstępujące zwarte domknięcia, granica brzegowa i jej położenie, ciągłość po brzegu i surjekcja. |
| az1:lem:jordan-boundary-fibers | PASS | PASS | Niepuste wypukłe A_n, spójne przeciwobrazy i zstępujące zwarte domknięcia, spójność przecięcia przez rozdzielenie, obie inkluzje włókna. |
| az1:thm:caratheodory-jordan | PASS | PASS | Niejednopunktowe włókno zawiera łuk (homeomorfizm okręgu bez punktu z R), Cayley i odbicie, zasada identyczności wyklucza stałość na łuku; zwarta bijekcja, ogólny przypadek przez Riemanna i złożenie. |

* PASS lokalnego odczytu przy jawnie przyjętym twierdzeniu Jordana–Schoenfliesa. Kwerenda właściciela wyniku i archiwów nie jest zakończona; nie zastępuje to globalnego rozliczenia zależności. Nie stwierdzono konieczności poprawek; źródła nie zmieniano. Odczyt nie oznacza formalnego PASS DK-01, E3/DG-01.

## Zależności i kontrola statyczna
10/10 wystąpień atlasref do 7 celów, porównano rzeczywiste kontrakty oraz wszystkie 5 blobów z raportem naprawczym 01:
- AZ1-06 eab47f367439aabfbadbf3b7351e2b7886b2ed31: cauchy-goursat-triangle.
- AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8: morera.
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559: identity-principle.
- AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271: riemann-mapping.
- AM2-30 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb: multiple-change, multiple-polar, multiple-tonelli.
Wszystkie bloby identyczne. Cały rozdział: 50 etykiet, wszystkie unikatowe; stos środowisk bez błędów; wszystkie lokalne ref/eqref mają cele. Odczyt ręczny API, bez checkoutu i produkcyjnego resolvera. CI/PDF nie uruchamiano.

## Punkt wznowienia
Pierwsza stabilizacja 10/44 jednostek, 9/35 dowodów, 2/5 pełnych sekcji. Następnie sekcja 3 partia 1 od crosscut do prime-chain-equivalence włącznie (9 jednostek, 6 dowodów). Druga stabilizacja, sceptyczny odbiór, kwerenda archiwalna, DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
