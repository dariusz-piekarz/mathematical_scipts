# RTPC-28 — pierwsza stabilizacja sekcji 5, partia 3 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section5-part2.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: cor:bochner-sobolev-zero-trace15b i rtpc:cor:sobolev-trace-isomorphism, dwie jednostki i dwa dowody.

- Zerowy ślad początkowy — PASS: jądro ograniczonego operatora śladu jest domknięte, więc zupełne w normie odziedziczonej. Pierwotna Bochnera G jest niezależna od reprezentanta g i wartości końcowych; ciągłość i oszacowanie supremum przez L^{1-1/p} razy normę g w Lp, następnie oszacowanie normy Lp pierwotnej przez L razy normę g (również p=1,∞). Dopiero po ustaleniu przynależności klasy G do Lp stosuje się twierdzenie o reprezentacji Sobolewa. Obie tożsamości odwrotności, liniowość i oszacowania ||D_a f||≤||f||_{W^{1,p}}, ||Jg||≤(L+1)||g||_{Lp} poprawne.
- Rozkład przestrzeni Sobolewa — PASS: produkt X×Lp z normą sumy jest zupełny, T=(Tr_a,D) jest liniowy i ograniczony. Stała funkcja ma ślad c i pochodną zero; c+Jg daje obie tożsamości odwrotności. Oszacowanie normy odwrotności uwzględnia L^{1/p} dla klasy stałej, także p=∞.
- Oba ślady — PASS: przy Tr_a=0 drugi ślad jest dokładnie całką pochodnej po całym przedziale. M_{a,b} jest przecięciem dwóch domkniętych jąder, N jest jądrem ograniczonego operatora całkowania z oszacowaniem L^{1-1/p}. Ograniczenia D_a i J są wzajemnie odwrotne oraz ograniczone względem norm odziedziczonych. Brak dodatkowego założenia RNP jest uzasadniony przez użycie g z przestrzeni Bochnera.

Pięć różnych jawnych celów odsyłaczy potwierdzono: lokalne thm:bochner-sobolev-banach-traces15b, thm:bochner-lebesgue-differentiation15b, thm:bochner-sobolev15b, cor:bochner-sobolev-zero-trace15b oraz thm:bochner-lp-complete15b w RTPC-22 (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff). Bez zmian, pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 34/36 jednostek, 27/27 dowodów, 5/5 przykładów. Sekcje 1–4 odebrane. Partia 3 sekcji 5 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 5, partia 4 — rozszerzenie całki Pettisa na przestrzenie lokalnie wypukłe i końcowa uwaga o zakresie rozdziału. Dwie uwagi. Bez ponawiania partii 1–3.
