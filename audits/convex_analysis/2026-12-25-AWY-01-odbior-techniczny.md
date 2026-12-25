# AWY-01 — odbiór techniczny

Data: 2026-12-25. Źródło: `chapters/pl/convex_analysis/01-funkcje-wypukle-i-dziedzina-efektywna.tex`.
Blob `ad223be039e19349917142e86b8a89c8e9b342ce`, SHA-256 `1376b596c1d372a9ed0927a4bf9d741ac943647a06feec520a4e92d4b242fe51`.
Commit produkcyjny `7552dbeea80d4572193dd02db37bd2e362be1147`, tree `332869b279aba22b645b740eb95afc398b3df73b`.
- Audyt źródłowy `2026-12-25-AWY-01-audyt.md`.
- Convex analysis book 51787250734 SUCCESS, Canonical content index and reference checks 51787250859 SUCCESS, CI scope contract (no PDF) 51787250840 SUCCESS; Mathematical library application checks 51787250806 SUCCESS.
- 7/7 testów źródłowych, 2/2 integracyjnych; 43/43 testów routingu i zakresu CI.
- AWY-PDF 17848464145, 7 stron, 5 zakładek, 7 linków, ZIP SHA-256 dea354169b17b944c0f88b1e31fda7086a399125bd00e63b55aac63d7fe4de32, PDF SHA-256 4932e84d4fafb064035a3c0ebce34448e6fb247e45553ae93207bca5965e529d.
- Ogląd rzeczywistych stron 1–7, w tym tytuł, spis treści, wszystkie wzory i wykres; brak przepełnień i nierozwiązanych odsyłaczy w logu końcowym.

Uzupełnienie zakresu CI: współdzielone wejścia uruchomiły także starszy niezależny workflow Algebra split regression validation (51787250963). Jego krok AA-GLOBAL canonical book and audit-coverage gate zakończył się błędem twardego założenia testu `assert len(chapters)==72` dla obecnych 26 rozdziałów AA. W commitach AWY nie zmieniono książki AA ani tego testu; produkcyjny AWY, canonical i scope contract pozostały PASS. Nie przypisujemy sukcesu niezależnemu workflow ani nie zmieniamy skryptu AA w ramach zakresu AWY.
