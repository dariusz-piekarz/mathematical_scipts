# RTPC-28 — audyt naprawczy sekcji 4, partia 3 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja 2026-12-15-RTPC-28-section4-part2.md; bez ponawiania wcześniejszych partii. Blob wejściowy 44d378a9feddfbc620cd46fba15ed64805d4d74c, końcowy 1f0d51e74d4b77c4c0772afd84289ee9e0625506; commit 3a38821bf8af9b84a656346147f41b702947f83c.

- cor:dominated-parameter-derivatives15b: R3 — sprawdzono zastosowanie Newtona–Leibniza do krzywych Banacha z orientacją całki dla obu znaków przyrostu, oszacowanie reszty przez 2g_{K,j+1}, silną mierzalność przekrojów i mierzalność norm reszt. Ujednolicono argument wszystkich rzędów przez d_0=f i F_{A,j}; osobno rozliczono ciągłość całek pochodnych przez zbieżność zmajoryzowaną oraz indukcję. Nie dodano założenia wspólnej mierzalności na produkcie ani RNP.
- S3 — jawne kwantyfikatory dla s,v,j,K, wspólny zbiór wyjątkowy regularności, osobne zbiory wyjątkowe majorant dla K,j; punktowe reprezentanty majorant, parametry rzeczywiste, normy i rozróżnienie całek Riemanna i Bochnera. Uściślono odsyłacz do konkretnego twierdzenia Newtona–Leibniza w RTPC-21.

Jedna jednostka i jeden dowód. Lista etykiet, sekwencja znaczników środowisk i tekst poza jednostką niezmienione. Odczyt po zapisie potwierdził blob; thm:ftc-lcs15a potwierdzono w RTPC-21 (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3), thm:norm-parametric-differentiation15b lokalnie. Bez pełnego resolvera i CI/PDF.

Stan: 27/36 jednostek, 21/27 dowodów, 5/5 przykładów. R3/S3 naprawy, stabilizacja 0/2, DG-01 in_progress, E0, formalizacja otwarta.

**RTPC-28 — Następnie:** audyt naprawczy sekcji 4, partia 4 — różniczkowanie z jednostajną całkowalnością skalaryzacji, kryterium Vitaliego. Jeden wniosek i jeden dowód. Bez ponawiania wcześniejszych partii.
