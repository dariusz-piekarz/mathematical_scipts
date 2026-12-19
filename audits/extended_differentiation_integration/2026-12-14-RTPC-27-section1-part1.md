# RTPC-27 — DK-01 sekcja 1, partia 1 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14, raport zakresu feabdb1bb4b5dc379154fea223eff30c88572a3e. Źródło wejściowe c7c6766226b77fee10c43a0bbd0960427d6725c8; pierwsza podsekcja znakowo identyczna z historycznym baseline 18e78f3fdd508ee3f2d7a1baaf78913f51e14b24. Plan globalny dokumentuje wcześniejszy odczyt lematu o bezwzględnej ciągłości i przykładu o stałym kierunku. Rachunki przykładu nie zostały ponownie wykonane. Commit naprawy cd3378e01faaf3bd6aeb528f62ce697b398644b9, blob 58247a91154efcf949191e41f6229d419ea9d82f potwierdzony ponownym odczytem.

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| def:vector-measure15b | PASS | PASS | Jawny ciąg indeksowany n≥1, norma i granica sum częściowych, skończona addytywność przez dopisanie pustych zbiorów. |
| def:vector-variation15b | PASS | PASS | Pełne dane (S,Σ), X i ciało; rodzina podziałów niepusta, supremum w rozszerzonej półprostej, dopuszczalne puste składniki. |
| prop:variation-measure15b | PASS | PASS | Dwie nierówności, osobno składnik o nieskończonej wariacji; dla skończonych wartości epsilon/N, zmiana kolejności nieujemnych szeregów, jawny typ podziału i indeksy. |
| rtpc:prop:variation-minimal | PASS | PASS | Jawny porządek punktowy miar i typy, wspólne ciało X,Y, A∈Σ; ciągłość operatora i addytywność obrazu. Osobny przypadek L=0 eliminuje 0·∞, uwzględniono nieskończoną wariację. |
| rtpc:lem:vector-variation-ac | PASS | PASS | Bezwzględna ciągłość w sensie zbiorów zerowych, pełne dane miary i ciała; monotoniczność μ, znikanie wszystkich składników podziału. |
| rtpc:ex:constant-direction-vector-measure | PASS | PASS | Jawny typ m i skończoność współczynników, przestrzeń Banacha i ciało, parametry i uzasadnienie bezwzględnej ciągłości; wcześniejszy rachunek zachowany bez powtórzenia. |

Odczyt naprawczy, nie stabilizacja. 6/60 jednostek (5/49 teorii), 3/39 dowodów, 1/11 przykładów; R3/S3 6/6 w bieżącym zakresie. 60/60 etykiet zachowanych i unikalnych, sekwencja i zagnieżdżenie środowisk zachowane, 2/2 różnych lokalnych celów odsyłaczy partii odnalezionych. Reszta rozdziału identyczna znakowo. Bez nowych wyników, zmian innych rozdziałów i CI/PDF. Formalne DG-01/E3 bez awansu.

**RTPC-27 — Następnie:** sekcja 1, partia 2 — miara generowana przez całkę Bochnera, równość wariacji z całką normy, przykład nieskończonej wariacji. Dwie jednostki, jeden dowód, jeden przykład; wykorzystać wcześniejszy dowód z RTPC-22 i rachunki RTPC-25/AF-15B, bez ponawiania partii 1.
