# RTPC-28 — pierwsza stabilizacja sekcji 2, partia 5 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja 2026-12-15-RTPC-28-stabilization1-section2-part4.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: trzy jednostki, jeden dowód, jeden przykład.

- rtpc:cor:rnp-lipschitz-representation — PASS. Afiniczna zmiana zmiennej z dodatnim współczynnikiem b-a, poprawny czynnik w ilorazie różnicowym, zachowanie zbiorów zerowych, zastosowanie lematu Newtona–Leibniza, silna mierzalność g, ograniczenie L∞ i wzór dla wszystkich t, również t=a oraz L=0.
- rtpc:rem:rademacher-rnp — PASS. Rozróżniono różniczkowalność Frécheta w skończonym wymiarze i pochodną normową krzywej o wartościach w Banachu. Hipotezy Rademachera zgodne z GMT-05. Skalarne miary x'∘m mają wariację ograniczoną przez ||x'|| |m|, a istnienie ich gęstości nie zapewnia gęstości Bochnera; kontrprzykład dotyczy konkretnej przestrzeni L1([0,1]).
- rtpc:ex:BV-gradient-polar — PASS. Skończoność miary gradientowej, dominacja wariacją, RNP w R^n, wzór na wariację całki Bochnera i jednoznaczność skalarnej gęstości dają normę 1 |Du|-p.w., również w przypadku miary zerowej. Rozliczono lokalizację BV_loc na V o zwartym domknięciu, przypadek C¹ przy zachowaniu założenia BV, znak w całkowaniu przez części, wzór strukturalny De Giorgiego i osobliwość względem miary Lebesgue'a (także n=1). Właściciel GMT-06 rozróżnia miarę lokalnie skończoną i skończoną; lokalne zastosowanie nie wymaga skończoności globalnej.

Wszystkich 13 różnych celów odsyłaczy potwierdzono: sześć lokalnych, jeden w RTPC-22 (rtpc:cor:bochner-arbitrary-variation), jeden w GMT-05 (thm:rademacher-28, blob bf445bdd77cf1d3951cd06b8b33250650338dfb0), pięć w GMT-06 (def:BV-variation-29, thm:BV-measure-29, lem:BV-smooth-29, def:finite-perimeter-29, thm:de-giorgi-structure-29; blob 6f599e2d588b8eb4f5ae35d629d424528a034d63). Odczyt źródła potwierdził niezmieniony blob. Nie uruchamiano pełnego resolvera ani CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 20/36 jednostek, 15/27 dowodów, 4/5 przykładów. Sekcje 1–2 odebrane (z lokalnymi korektami odnotowanymi w poprzednich raportach). Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 3, partia 1 — pochodne skalarne całek nieoznaczonych i przykład braku wspólnego zbioru wyjątkowego. Dwie jednostki, jeden dowód i jeden przykład. Bez ponawiania sekcji 1–2.
