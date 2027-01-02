# RTPC-28 — trzeci przebieg stabilizacji, sekcja 5, partia 2 (15.12.2026)

Kontynuacja partii 1 w tym samym kroku wykonawczym. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: cor:sobolev-curve-estimate15b i thm:bochner-sobolev-banach-traces15b; dwie jednostki i dwa dowody.

- Oszacowania przyrostów — PASS: różnica reprezentanta na uporządkowanych końcach jest całką Bochnera pochodnej; norma ograniczona przez całkę normy. Hölder z funkcją charakterystyczną przedziału daje wykładnik 1−1/p, dla p=∞ stała Lipschitza jest normą istotnie ograniczonej pochodnej. Dla wszystkich p bezwzględna ciągłość z oszacowania sumy przyrostów po rozłącznych wnętrzach i bezwzględnej ciągłości całki skalarnej. Rozróżnienie bezwzględnej ciągłości bez RNP i reprezentacji W^{1,1}; przy RNP reprezentacja krzywej daje klasę W^{1,1}.
- Struktura liniowa i norma — PASS: liniowość tożsamości dystrybucyjnej i jednoznaczność pochodnej dają podprzestrzeń i operator liniowy; aksjomaty normy sumowej poprawne.
- Zupełność — PASS: ciąg Cauchy'ego w normie Sobolewa daje dwa ciągi Cauchy'ego w Lp, zbieżne do f,g dzięki zupełności przestrzeni Bochnera. Na skończonym przedziale oszacowanie L1 przez Lp (również p=1 i p=∞) pozwala przejść do granicy w całkach z ograniczonymi testami i ich pochodnymi. f'=g w sensie dystrybucyjnym, zbieżność obu składników daje zbieżność w normie Sobolewa.
- Operator reprezentanta i ślady — PASS: oszacowanie normy wartości przez normę w dowolnym punkcie i całkę normy pochodnej, uśrednienie względem s i Hölder dają L^{-1/p}||f||_p + L^{1−1/p}||f'||_p z konwencją 1/∞=0. Liniowość z jednoznaczności ciągłego reprezentanta, ślady jako złożenia z ograniczonymi ewaluacjami. Typy przestrzeni i norm poprawne.

Potwierdzono cztery jawne cele odsyłaczy: lokalne thm:bochner-sobolev15b, thm:ac-curve-representation15b, cor:sobolev-curve-estimate15b oraz RTPC-22 thm:bochner-lp-complete15b (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff), w tym hipotezy dla wszystkich p. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: trzeci przebieg 32/36 jednostek, 25/27 dowodów, 5/5 przykładów. Dotychczas bez korekt; czyste stabilizacje globalne 1/2, DG-01 in_progress, E0. Rejestry kanoniczne bez zmian.

**RTPC-28 — Następnie:** trzeci przebieg, sekcja 5, partie 3–4 łącznie — zerowy ślad początkowy, izomorfizmy z przestrzeniami Bochnera, rozszerzenie całki Pettisa na przestrzenie lokalnie wypukłe i uwaga zamykająca zakres teorii. Cztery jednostki i dwa dowody. Domknięcie drugiej czystej stabilizacji po pozytywnym odbiorze. Bez ponawiania sekcji 1–4 ani partii 1–2, pełnego resolvera i CI/PDF.
