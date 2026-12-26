# RTPC-28 — druga stabilizacja sekcji 5, partia 3 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section5-part2.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: cor:bochner-sobolev-zero-trace15b i rtpc:cor:sobolev-trace-isomorphism; dwie jednostki i dwa dowody.

- Zerowy ślad początkowy — PASS: domknięte jądro ograniczonego operatora śladu jest przestrzenią Banacha. Pierwotna Bochnera G niezależna od reprezentanta i wartości na końcach, ciągła, z normą supremum ograniczoną przez L^{1-1/p}||g||_p. Oszacowanie ||G||_p≤L||g||_p obejmuje p=1 i p=∞. Przynależność klasy pierwotnej do L^p uzasadniona przed zastosowaniem twierdzenia o reprezentacji Sobolewa. Oba złożenia D_a J i J D_a są tożsamościami na właściwych przestrzeniach. Ograniczenia norm D_a przez 1 i J przez L+1 poprawne.
- Rozkład przestrzeni Sobolewa — PASS: przestrzeń produktu z normą sumy jest zupełna; liniowość i ograniczoność T=(Tr_a, pochodna) wynikają z poprzednich twierdzeń. Klasa funkcji stałej c ma ślad c i pochodną zero. Oba złożenia z odwrotnością (c,g)↦c+Jg sprawdzone. Oszacowanie normy odwrotności przez L^{1/p}||c||+(L+1)||g||_p obejmuje wszystkie p.
- Oba ślady — PASS: przy zerowym śladzie początkowym drugi ślad znika dokładnie wtedy, gdy całka Bochnera pochodnej po całym przedziale jest zerowa. M_{a,b} jest przecięciem dwóch domkniętych jąder, N jądrem ograniczonego operatora całkowania L^p→X. Ograniczenia D_a i J są wzajemnie odwrotne, liniowe i ograniczone w normach odziedziczonych.

Potwierdzono pięć różnych jawnych celów odsyłaczy: lokalne thm:bochner-sobolev-banach-traces15b, thm:bochner-lebesgue-differentiation15b, thm:bochner-sobolev15b i cor:bochner-sobolev-zero-trace15b oraz thm:bochner-lp-complete15b w RTPC-22 (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff). Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: druga runda 34/36 jednostek, 27/27 dowodów, 5/5 przykładów. Dotychczas bez korekt w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 5, partia 4 — rozszerzenie całki Pettisa na przestrzenie lokalnie wypukłe i uwaga zamykająca zakres rozdziału. Dwie uwagi bez osobnych dowodów. Bez ponawiania partii 1–3.
