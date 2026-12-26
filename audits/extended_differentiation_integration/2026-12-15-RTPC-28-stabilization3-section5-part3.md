# RTPC-28 — trzeci przebieg stabilizacji, sekcja 5, partia 3 (15.12.2026)

Kontynuacja partii 2. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: cor:bochner-sobolev-zero-trace15b i rtpc:cor:sobolev-trace-isomorphism; dwa wnioski i dwa dowody.

- Zerowy ślad początkowy — PASS: jądro ciągłego operatora śladu jest domkniętą podprzestrzenią Banacha. Pierwotna Bochnera istnieje dla wszystkich t, niezależnie od reprezentanta i wartości na końcach, jest ciągła. Oszacowania ||G||∞≤L^{1−1/p}||g||p oraz ||G||p≤L||g||p poprawne także dla p=1 i p=∞. Przynależność klasy G do Lp wykazano przed zastosowaniem twierdzenia Sobolewa. Obie tożsamości odwrotności, liniowość i oszacowania norm operatorów D_a oraz J (odpowiednio 1 i L+1) poprawne.
- Rozkład przestrzeni Sobolewa — PASS: produkt z normą sumy jest przestrzenią Banacha. Operator T=(Tr_a,D) jest liniowy i ograniczony, odwrotność (c,g)↦c+Jg dobrze określona na klasach, obie tożsamości odwrotności poprawne. Oszacowanie L^{1/p}||c||+(L+1)||g||p uwzględnia p=∞. Oba zerowe ślady odpowiadają dokładnie warunkowi zerowej całki pochodnej; M_{a,b} i N są domkniętymi jądrami (lub przecięciem jąder) ciągłych operatorów. Ograniczenia D_a i J są wzajemnie odwrotnymi izomorfizmami.

Potwierdzono pięć jawnych celów odsyłaczy: lokalne thm:bochner-sobolev-banach-traces15b, thm:bochner-lebesgue-differentiation15b, thm:bochner-sobolev15b, cor:bochner-sobolev-zero-trace15b oraz RTPC-22 thm:bochner-lp-complete15b (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff). Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan po partii 3: 34/36 jednostek, 27/27 dowodów, 5/5 przykładów. Dotychczas bez korekt. Partia 4 objęta tym samym krokiem wykonawczym.
