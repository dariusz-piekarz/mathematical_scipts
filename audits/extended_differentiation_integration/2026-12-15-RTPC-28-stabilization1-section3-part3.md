# RTPC-28 — pierwsza stabilizacja sekcji 3, partia 3 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section3-part2.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: rtpc:thm:weakstar-ac-representation, jedno twierdzenie i jeden dowód.

- Wariacja krzywej — PASS: użyto wyłącznie części argumentu thm:ac-curve-representation15b poprzedzającej zastosowanie RNP. V jest skończona, niemalejąca i bezwzględnie ciągła, jej przyrost jest wariacją na podprzedziale. Nieujemny mierzalny przedstawiciel w=V' jest całkowalny.
- Konstrukcja gęstości — PASS: przeliczalna gęsta podprzestrzeń nad Q lub Q+iQ; jeden mierzalny zbiór wyjątkowy N0 dla pochodnych ewaluacji i V', z końcami przedziału. Liniowość granic, oszacowanie przez V'(t)||y||, jednoznaczne ciągłe przedłużenie na Y, liniowość nad pełnym ciałem K przez gęstość skalarów; h(t)=0 na N0.
- Mierzalność i reprezentacja — PASS: ewaluacje na przeliczalnej podprzestrzeni są mierzalnymi granicami ilorazów różnicowych z przyrostami 1/n, pozostałe przez przybliżanie wektorów. Norma jest supremum po przeliczalnym gęstym ciągu z kuli jednostkowej; ||h||≤w. Istnienie całki Gelfanda i skalarna reprezentacja na D, następnie na całym Y przez ciągłość obu funkcjonałów.
- Pochodna i jednoznaczność — PASS: prop:weakstar-primitive-derivative15b daje wspólny zbiór wyjątkowy; dla drugiej gęstości stosuje się odrębny zbiór z jej własną majorantą. Hausdorffowość sigma(Y',Y) zapewnia równość wartości poza sumą zbiorów.
- Dokładna wariacja — PASS: nierówność z oszacowania normy całki po komórkach podziału, odwrotna z ||h||≤V' i skalarnego Newtona–Leibniza. Wszystkie podprzedziały, także u=v. Brak założenia RNP Y' i brak wnioskowania o pochodnej normowej.

Dwa jawne cele odsyłaczy (thm:ac-curve-representation15b, prop:weakstar-primitive-derivative15b) potwierdzono lokalnie wraz z zakresem używanych hipotez. Dwie zależności niejawne: rtpc:thm:ac-lebesgue w RTPC-03 (8e17a40b15e2d5a461a8f089388c51553dfbc8e2) i def:gelfand15b w RTPC-26 (e1ffa1d80de8b2ad35a55ed10821a7b672377bc7). Brak zmian, bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 24/36 jednostek, 18/27 dowodów, 5/5 przykładów. Sekcje 1–3 odebrane. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 4, partia 1 — różniczkowanie skalaryzacji całek z parametrem (Dunford, Pettis, Gelfand). Jedno twierdzenie i jeden dowód. Bez ponawiania sekcji 1–3.
