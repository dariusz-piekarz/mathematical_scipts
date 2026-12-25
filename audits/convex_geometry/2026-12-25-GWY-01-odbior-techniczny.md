# GWY-01 — odbiór techniczny i formalny
Data: 25 XII 2026. Commit źródłowy `aee97a07ed93fe60fc5ed5c3adf18425ec167467`; blob rozdziału `9ca460fc914cab9ebd12d6ed934bf53664cde201`.
- Audyt merytoryczny: `audits/convex_geometry/2026-12-25-GWY-01-audyt.md`.
- Dedykowany workflow Convex geometry book: run 51751140291 SUCCESS. Zweryfikowany manifest GWY, sześć testów matematyczno-strukturalnych, dwa testy integracji, produkcyjny skład i spis treści.
- Canonical content index and reference checks: run 51751138631 SUCCESS. Lokalny odczyt Reader: wszystkie etykiety, oba odsyłacze kwalifikowane i ich rzeczywiści właściciele.
- GWY-PDF, artifact 17835122478, 9 stron, SHA-256 `35d378d1c05c3f7ade8bad53c4816af4a01a6cbb70a8fd1887801ae04b5cad34`. Obejrzano wszystkie 9 stron produkcyjnego PDF, rysunki, tytuł, spis treści, 7 pozycji w zakładkach, 13 linków. W logu brak overfull, niezdefiniowanych odsyłaczy i zwielokrotnionych miejsc docelowych.
- CI scope contract wykazał brak wyjątku w teście kontraktu dla nowej dedykowanej grupy GWY (51751138557). Nie dotyczy poprawności rozdziału/PDF/resolvera; uzupełniono test dokładnego dedykowanego workflow, bez uruchamiania zbędnych kompilacji pozostałych skryptów. Lokalny test strukturalnego pokrycia PASS. Ogólny pełny przebieg aplikacji poza odbiorem rozdziału pozostawał w toku.
Status: GWY-01 odebrany na powyższym blobie. Nie przekazujemy jeszcze cząstkowego PDF użytkownikowi (pierwszy kontrolny PDF po około 5 rozdziałach).
