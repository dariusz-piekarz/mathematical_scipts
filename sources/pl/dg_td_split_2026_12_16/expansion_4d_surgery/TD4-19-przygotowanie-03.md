# TD4-19 — przygotowanie, część 3 (2026-12-20)

Baza merytoryczna: `a516680ec9cdb075b7eddd7aaca7f4d6ce65b2ed`. Integracja: `568b2044bdb633f969cccd7f482404444112e355`.
Źródło przed: `efd2e25096211cc5b842d68d6323ea43f2fb8a8f`; po: `0a455c20e201abd2ddcd53147c35cc1e60e0f070`.

## Zakres
- Diagram trisekcji, oznaczenia i orientacja, odtworzenie i jednoznaczność pogrubienia szkieletu z domknięciem przez Laudenbacha–Poénaru.
- Uchwytowa realizacja (1, k₁, g−k₂, k₃, 1), ograniczenie liczby generatorów π₁, homologia przy kᵢ=0.
- Istnienie, stabilizacja elementarna i zrównoważona, stabilna jednoznaczność, równoważność diagramowa.
- Przykłady S⁴, CP² i S²×S²: odpowiednio sektorowy model sfery, trzy mapy afiniczne i explicit podział kwadratu wysokości z przeniesieniem rury. Dla ostatniego konkretne narysowane krzywe pozostają odesłaniem do rys. 6 w źródle Gay–Kirby; nie zastępowano geometrii listą klas homologicznych.
- Rozgraniczenie diagramu brzegu, pełnego diagramu uchwytowego i trisekcji.

## Źródła zewnętrzne
1. D. T. Gay, R. Kirby, *Trisecting 4-manifolds*, https://arxiv.org/abs/1205.1565 (tw. 4, tw. 11, wn. 12, §2, rys. 4–6).
2. J. Meier, T. Schirmer, A. Zupan, *Classification of trisections and the Generalized Property R Conjecture*, https://arxiv.org/abs/1507.06561 (def. 3.7, tw. 3.10, lemat 4.6).
Wejścia głębokie są oznaczone jako przytoczone, nie jako udowodnione w skrypcie. Wzór Eulera potwierdzono sumą alternującą liczb uchwytów.

## Kontrola źródłowa
- 2022 wiersze, 37 jednostek, 18 dowodów, 4 przykłady, 10 sekcji; delta 547 wierszy, 12 jednostek, 4 dowody.
- 48/48 etykiet unikatowych, 50/50 lokalnych odsyłaczy rozwiązywalnych w źródle, 18/18 wystąpień kwalifikowanych, 15 różnych celów, bez nowych odsyłaczy kwalifikowanych.
- Zgodne stosy środowisk i nawiasów; poprzednie źródło zachowano jako dokładny prefiks.
- Delta ITER6 od bazy obejmuje wyłącznie równoległe zmiany AZ/HA i ich rejestry, bez zmiany 13 przypiętych zależności TD4-19 ani jego źródła i planu.
- Uzgodniono nieaktualne pole statusu TD4-17 w liście items z istniejącym statusem draft_td4_17: lokalne odbiory merytoryczne i techniczny ukończone; aktywacja, produkcja i formalizacja nadal otwarte. Bez ponawiania odbioru.

Nie wykonano formalnego audytu, kompilacji, produkcyjnego resolvera ani aktywacji. Następnie jeden audyt naprawczy TD4-19.
