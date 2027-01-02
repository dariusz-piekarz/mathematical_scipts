# RTPC-28 — trzeci przebieg stabilizacji, sekcja 2, partia 4 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization3-section2-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: rtpc:cor:rnp-inheritance, ex:lipschitz-no-derivative15b i rtpc:ex:L1-no-RNP. Trzy jednostki, jeden dowód i dwa przykłady.

- Dziedziczenie RNP — PASS: izomorfizm przestrzeni Banacha przenosi krzywą Lipschitza przez ograniczoną odwrotność i pochodną normową przez ograniczony operator. Dla domkniętej podprzestrzeni ilorazy różnicowe i ich granica należą do tej podprzestrzeni, a norma jest odziedziczona; charakteryzacja RNP daje obie tezy.
- Kontrprzykład C([0,1];K) — PASS: krzywa modułów jest izometryczna, ewaluacja w punkcie t daje |h|/h, wykluczając pochodną dwustronną. Dla h>0 granice punktowe po obu stronach t mają przeciwne wartości, więc granica jednostajna byłaby nieciągła. Argument poprawny nad R i C.
- Kontrprzykład L¹([0,1],lambda_1;K) — PASS: właściwa przestrzeń z miarą Lebesgue'a wskazana również w tytule, rozróżnienie klas i przedstawicieli poprawne. Krzywa klas funkcji charakterystycznych jest izometryczna, norma różnicy q_{h/2}-q_h wynosi dokładnie 1 dla dopuszczalnych h>0, co wyklucza nawet prawostronną pochodną normową. Miara wektorowa A↦chi_A jest przeliczalnie addytywna w normie L1, jej wariacja jest dokładnie miarą Lebesgue'a. Hipotetyczna gęstość Bochnera reprezentowałaby krzywą jako całkę nieoznaczoną, sprzecznie z twierdzeniem o różniczkowaniu całki Bochnera.

Potwierdzono trzy różne lokalne cele odsyłaczy: thm:rnp-lipschitz15b, ex:rnp-counterexample15b i thm:bochner-lebesgue-differentiation15b, na tym samym blobie. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: trzeci przebieg 17/36 jednostek, 14/27 dowodów, 3/5 przykładów. Dotychczas bez korekt. Czyste stabilizacje globalne 1/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** trzeci przebieg, sekcja 2, partia 5 — reprezentacja całkowa krzywych Lipschitza w przestrzeniach z RNP, uwaga o twierdzeniu Rademachera oraz przykład gradientu funkcji BV i rozkładu polarnego. Trzy jednostki, jeden dowód i jeden przykład. Bez ponawiania sekcji 1 ani partii 1–4.
