# RTPC-28 — pierwsza stabilizacja sekcji 5, partia 4 i domknięcie rundy (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section5-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: rem:lcs-pettis15b i końcowa uwaga o zakresie teorii; dwie jednostki bez odrębnych dowodów.

- Rozszerzenie Pettisa — PASS: jawna przestrzeń lokalnie wypukła Hausdorffa i jej ciągły dual, całkowalność wszystkich skalaryzacji oraz reprezentacja dla każdego zbioru mierzalnego. Rozdzielanie punktów daje jednoznaczność. Przemienność z ciągłym operatorem liniowym wynika z kompozycji funkcjonałów, bez założenia zupełności przestrzeni docelowej.
- Kontrprzykład — PASS: c_0(N;K), miara atomowa 2^{-n}, wartości 2^n e_n i całka Dunforda odpowiadająca ciągowi stałemu 1. Zgodność z RTPC-25; sama zupełność nie wystarcza do całkowalności Pettisa.
- Porównanie z Riemannem — PASS: zupełność ciągowa i ciągłość na zwartym przedziale zapewniają całkę Riemanna. Funktorialność oraz zgodność całek skalarnych dają reprezentację na całym przedziale. Nie wnioskuje się bez dodatkowych przesłanek o reprezentacji na wszystkich mierzalnych podzbiorach.
- Zakres teorii — PASS: poprawne rozróżnienie pięciu pojęć całkowalności, pochodnej dystrybucyjnej i punktowej słabej; zastrzeżenie dotyczące ogólnych przestrzeni liniowo-topologicznych bez lokalnej wypukłości jest poprawne.

Trzy jawne cele odsyłaczy potwierdzono: ex:dunford-not-pettis15b w RTPC-25 (blob 88cbd3ebd86ad248036ba46e53c5c93a6ec53868), thm:riemann-existence15a i thm:riemann-functorial15a w RTPC-21 (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3). Bez zmian, pełnego resolvera i CI/PDF.

Domknięcie pierwszej rundy: 36/36 jednostek, 27/27 dowodów i 5/5 przykładów odebranych. Pierwsza runda zawierała lokalne korekty w sekcji 1 (commit bcb8be6c160aadad5ad202bc37511a36029b090d) i sekcji 2 partia 4 (commit d542ad588f2890c8f7b24255ec7806ca317ec489), odebrane po zapisie. Runda jest zakończona jako przegląd z korektami, nie jako pełny przebieg bez zmian. Nie zalicza się jej do dwóch czystych przebiegów. Licznik czystych globalnych stabilizacji 0/2; DG-01 in_progress, E0. Rejestry formalne pozostają otwarte; raport nie jest ich aktualizacją.

**RTPC-28 — Następnie:** druga runda stabilizacji, sekcja 1 — niezależny odczyt definicji RNP, kryterium podziałowego, przypadków Hilberta i ell^1 oraz kontrprzykładu C([0,1]). Siedem jednostek, sześć dowodów i jeden przykład. Bez ponawiania audytu naprawczego.
