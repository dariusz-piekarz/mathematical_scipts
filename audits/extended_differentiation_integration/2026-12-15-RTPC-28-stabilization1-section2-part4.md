# RTPC-28 — pierwsza stabilizacja sekcji 2, partia 4 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja 2026-12-15-RTPC-28-stabilization1-section2-part3.md. Blob wejściowy 2bd8d2aec084298b8f70eee1e576cf68cda751b0, końcowy b3118b954d674197140c7889836bdbc89700bc57; commit d542ad588f2890c8f7b24255ec7806ca317ec489. Zakres: trzy jednostki, jeden dowód, dwa przykłady.

- rtpc:cor:rnp-inheritance — PASS bez zmian. Izomorfizmy przenoszą krzywe Lipschitza i pochodne normowe; domkniętość podprzestrzeni gwarantuje przynależność granicy ilorazów do tej podprzestrzeni, a norma jest odziedziczona.
- ex:lipschitz-no-derivative15b — PASS bez zmian. Dokładna stała Lipschitza 1, ewaluacja w punkcie t wyklucza pochodną dwustronną; granice punktowe po obu stronach s=t wykluczają zbieżność prawostronnych ilorazów w normie supremum, również nad C.
- rtpc:ex:L1-no-RNP — argumenty PASS bez zmian: odległości klas funkcji charakterystycznych, norma różnicy q_{h/2}-q_h równa 1, przeliczalna addytywność miary wektorowej, wariacja równa mierze Lebesgue'a i sprzeczność z różniczkowaniem całki Bochnera. Uściślono wyłącznie tytuł przykładu: dotyczy L1([0,1],lambda_1;K), nie dowolnej przestrzeni L1 (np. ell^1 ma RNP). Jednorazowy odbiór zmienionego tytułu po zapisie PASS. Partia nie jest odczytem bez zmian.

Trzy różne cele odsyłaczy (thm:rnp-lipschitz15b, ex:rnp-counterexample15b, thm:bochner-lebesgue-differentiation15b) potwierdzono lokalnie. Lista etykiet, sekwencja znaczników środowisk i tekst poza jednostkami niezmienione; odczyt po zapisie potwierdził blob. Bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 17/36 jednostek, 14/27 dowodów, 3/5 przykładów. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 2, partia 5 — reprezentacja krzywych Lipschitza przy RNP, uwaga o twierdzeniu Rademachera oraz przykład miary gradientowej BV. Trzy jednostki, jeden dowód i jeden przykład. Bez ponawiania partii 1–4.
