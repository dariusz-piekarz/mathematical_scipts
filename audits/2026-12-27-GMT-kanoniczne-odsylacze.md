# Korekta odsyłaczy po migracji GMT

75 odsyłaczy w 23 rozdziałach, 29 par stary–nowy. Każdy cel sprawdzono w rzeczywistym pliku i potwierdzono istniejącym aliasem kwalifikowanym. Zmieniono wyłącznie kod modułu i odpowiadający mu opis odsyłacza; etykiety, treść matematyczna i aliasy historyczne zachowane.

- `GMT-02::it:cor:stieltjes-signed-integrability` → `GMT-03::it:cor:stieltjes-signed-integrability` (1).
- `GMT-02::it:thm:stieltjes-generator-decomposition` → `GMT-03::it:thm:stieltjes-generator-decomposition` (1).
- `GMT-02::thm:cdf-derivative-25` → `GMT-03::thm:cdf-derivative-25` (6).
- `GMT-02::thm:relative-radon-25` → `GMT-03::thm:relative-radon-25` (1).
- `GMT-03::cor:hausdorff-singletons-auditVI` → `GMT-04::cor:hausdorff-singletons-auditVI` (1).
- `GMT-03::def:hausdorff-measure-26` → `GMT-04::def:hausdorff-measure-26` (1).
- `GMT-03::it:cor:hausdorff-affine-integration` → `GMT-04::it:cor:hausdorff-affine-integration` (1).
- `GMT-03::lem:hausdorff-threshold-26` → `GMT-05::lem:hausdorff-threshold-26` (1).
- `GMT-03::rem:hausdorff-convention-26` → `GMT-04::rem:hausdorff-convention-26` (2).
- `GMT-03::thm:hausdorff-borel-26` → `GMT-04::thm:hausdorff-borel-26` (3).
- `GMT-03::thm:hausdorff-calibration-26` → `GMT-04::thm:hausdorff-calibration-26` (6).
- `GMT-03::thm:hausdorff-line-26` → `GMT-04::thm:hausdorff-line-26` (3).
- `GMT-03::thm:hausdorff-lipschitz-26` → `GMT-04::thm:hausdorff-lipschitz-26` (9).
- `GMT-05::cor:coarea-level-28` → `GMT-11::cor:coarea-level-28` (1).
- `GMT-05::def:k-jacobian-28` → `GMT-10::def:k-jacobian-28` (2).
- `GMT-05::def:multiplicity-28` → `GMT-10::def:multiplicity-28` (1).
- `GMT-05::lem:c1-general-area-28` → `GMT-10::lem:c1-general-area-28` (2).
- `GMT-05::thm:graph-area-28` → `GMT-10::thm:graph-area-28` (1).
- `GMT-05::thm:immersion-area-28` → `GMT-10::thm:immersion-area-28` (4).
- `GMT-05::thm:lipschitz-area-coarea-28` → `GMT-11::thm:lipschitz-area-coarea-28` (8).
- `GMT-05::thm:rademacher-28` → `GMT-08::thm:rademacher-28` (6).
- `GMT-06::cor:BV-directional-translation-29` → `GMT-17::cor:BV-directional-translation-29` (1).
- `GMT-06::def:BV-variation-29` → `GMT-16::def:BV-variation-29` (1).
- `GMT-06::def:finite-perimeter-29` → `GMT-18::def:finite-perimeter-29` (2).
- `GMT-06::lem:BV-smooth-29` → `GMT-16::lem:BV-smooth-29` (1).
- `GMT-06::lem:dg-relative-isoperimetric` → `GMT-20::lem:dg-relative-isoperimetric` (4).
- `GMT-06::thm:BV-measure-29` → `GMT-16::thm:BV-measure-29` (1).
- `GMT-06::thm:de-giorgi-structure-29` → `GMT-20::thm:de-giorgi-structure-29` (3).
- `GMT-06::thm:gauss-green-BV-29` → `GMT-19::thm:gauss-green-BV-29` (1).

Regresje lokalne: test integracji RTPC 14/14 oraz GWY 30/30 (w tym 8 aliasów historycznych) PASS po ujednoliceniu oczekiwanych współczesnych identyfikatorów. Odbiór produkcyjny oczekuje.
