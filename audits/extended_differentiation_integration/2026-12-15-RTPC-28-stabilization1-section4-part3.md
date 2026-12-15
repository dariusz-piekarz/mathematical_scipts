# RTPC-28 — pierwsza stabilizacja sekcji 4, partia 3 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section4-part2.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: cor:dominated-parameter-derivatives15b, jeden wniosek i jeden dowód.

- Hipotezy — PASS: parametr rzeczywisty, m≥1, wszystkie przekroje f i d_j całkowalne w sensie Bochnera, jeden zbiór wyjątkowy dla klasy C^m i identyfikacji wszystkich pochodnych, lokalne majoranty na zwartych przedziałach wraz ze zbiorami wyjątkowymi niezależnymi od parametru. Dla ustalonego u można wybrać K z u we wnętrzu; skończona suma zbiorów wyjątkowych zachowuje miarę zero.
- Różniczkowanie — PASS: d_0=f, dla 0≤j<m krzywa d_j(s,·) jest C¹ poza zbiorem wyjątkowym. Newton–Leibniz w przestrzeni Banacha z orientacją całki Riemanna daje oszacowanie przyrostu przez |tau|g_{K,j+1}. Reszta ilorazu względem d_{j+1}(s,u) ma normę ograniczoną przez 2g_{K,j+1} i dąży do zera. Silna mierzalność przekrojów i zupełność miary zapewniają mierzalność norm reszt. Zastosowanie twierdzenia o różniczkowaniu w normie jest poprawne dla każdego A i j.
- Ciągłość i indukcja — PASS: dla j=1,…,m ciągłość d_j(s,·) daje zbieżność punktową różnic, a majoranta 2g_{K,j} umożliwia zbieżność zmajoryzowaną. Kryterium ciągowe daje ciągłość F_{A,j}; tożsamości F'_{A,j}=F_{A,j+1} i indukcja zapewniają wszystkie pochodne, w tym najwyższą. Ciągłość F_A wynika z różniczkowalności; nie potrzeba osobnej majoranty f na K. Całki Riemanna po parametrze i Bochnera po S nie zostały utożsamione.

Dwa jawne cele odsyłaczy potwierdzono: thm:ftc-lcs15a w RTPC-21 (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3), z hipotezami spełnionymi przez Banacha i krzywą C¹, oraz lokalne thm:norm-parametric-differentiation15b, odebrane w poprzedniej partii. Brak zmian, bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 27/36 jednostek, 21/27 dowodów, 5/5 przykładów. Sekcje 1–3 odebrane. Partia 3 sekcji 4 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 4, partia 4 — różniczkowanie z jednostajną całkowalnością skalaryzacji (kryterium Vitaliego) dla Dunforda, Pettisa, Birkhoffa i Gelfanda. Jeden wniosek i jeden dowód. Bez ponawiania partii 1–3.
