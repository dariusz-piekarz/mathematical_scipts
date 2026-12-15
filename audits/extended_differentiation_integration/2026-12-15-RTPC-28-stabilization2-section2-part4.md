# RTPC-28 — druga stabilizacja sekcji 2, partia 4 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section2-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: rtpc:cor:rnp-inheritance, ex:lipschitz-no-derivative15b i rtpc:ex:L1-no-RNP; trzy jednostki, jeden dowód, dwa przykłady.

- Dziedziczenie RNP — PASS: izomorfizm Banacha i jego odwrotność są ograniczone, złożenie z odwrotnością zachowuje lipschitzowskość, a przejście granicy ilorazów przez T daje pochodną w Z na tym samym zbiorze. Dla domkniętej podprzestrzeni ilorazy i ich granica należą do M, normy są zgodne, a zupełność M i charakteryzacja przez krzywe Lipschitza dają RNP.
- C([0,1];K) — PASS: krzywa t↦|t-·| jest izometryczna, ewaluacja w t daje |h|/h i wyklucza pochodną dwustronną. Niezależnie, prawostronna granica punktowa na obu stronach t miałaby wartości 1 i -1, co wyklucza ciągłość ewentualnej granicy w normie supremum. Przypadek zespolony poprawny.
- L1([0,1],lambda_1;K) — PASS: krzywa klas funkcji charakterystycznych jest 1-Lipschitzowska, różnica q_{h/2}-q_h ma normę dokładnie 1 dla dopuszczalnych h>0, więc brak nawet pochodnej prawostronnej w każdym punkcie wewnętrznym. Drugi argument: nu(A)=chi_A jest miarą wektorową przeliczalnie addytywną w normie, o wariacji dokładnie lambda_1; hipotetyczna gęstość Bochnera dawałaby różniczkowalność krzywej prawie wszędzie, sprzecznie z pierwszym argumentem. Tytuł precyzyjnie ogranicza kontrprzykład do L1 na przedziale Lebesgue'a (wcześniejsza korekta zachowana).

Trzy różne jawne cele odsyłaczy potwierdzono lokalnie: thm:rnp-lipschitz15b, ex:rnp-counterexample15b, thm:bochner-lebesgue-differentiation15b. Hipotezy zastosowań spełnione, bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: druga runda 17/36 jednostek, 14/27 dowodów, 3/5 przykładów. Dotychczas bez korekt w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 2, partia 5 — reprezentacja krzywych Lipschitza przy RNP, uwaga o twierdzeniu Rademachera i przykład rozkładu polarnego miary gradientu BV. Trzy jednostki, jeden dowód i jeden przykład. Bez ponawiania partii 1–4.
