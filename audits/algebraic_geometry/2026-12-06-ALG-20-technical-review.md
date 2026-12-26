# ALG-20 — częściowy odbiór techniczny

06.12.2026. Blob kanoniczny `858838fd5b94ac132e5f94320e3febdce69ae0d0`; integracja `9e4129f128fc5e9b095d897b80e115082a7a3963`.

- Dedykowany CI ALG-20 47689655102 PASS (etykiety, zależności, kompilacja tomu II, końcowy log). Globalny CI ALG 47689654511 PASS; bramka notacyjna 47689654661, terminologia 47689654507 i listingi 47689654645 PASS.
- Artefakt 16004483035: PDF 365 stron, SHA-256 `ee83694ce4aa12b8b2d3fc0c4c242f73ac9eb0742d40a35f104fb9f4a90b56ce`. ALG-20 zajmuje strony pliku 255–365 (111 stron, drukowane 250–360). Obejrzano wszystkie 111 stron na sześciu arkuszach kontaktowych; brak widocznych kolizji, urwanych fragmentów i pustych stron. Log: jeden underfull w ALG-15, jeden overfull 0,54266 pt w ALG-16; brak ostrzeżeń undefined, multiply defined, missing character, duplicate destination oraz błędów LaTeX w przeszukanym logu. Kontrola układu, nie ponowny odczyt matematyczny.
- CI aplikacji 47689654886 CANCELLED bez jobów. Nowszy przebieg 47689865529 rozpoczęty; wynik grafu niepotwierdzony.
- CI przekrojowe AT–DG–AG 47689654501 FAIL: test_overlap_metrics_track_unique_content_not_just_name_collisions, 0.249 nie większe od 0.4. Job kompilacji AG-00–10 PASS. Przyczyny metryki jeszcze nie ustalono; nie zmieniano testu ani progu.
- Przygotowano manifesty obu tomów ALG z bajtów źródeł Git, według formatu istniejącego generatora; dodano wybory ALG i ALG-II oraz dedykowaną kontrolę --check. Weryfikacja CI manifestów oczekuje. Nie zmieniano źródeł matematycznych ani dotychczasowych bramek. Formalne E3/DG-01 pozostają otwarte do ustalenia grafu i pozostałych blokad technicznych.

## Aktualizacja wyników

- Run 47690287999 PASS: oba manifesty zgodne z generatorem --check (ALG 11 rozdziałów, ALG-II 10 rozdziałów).
- Run 47689865529, job 146209843944: `test_algebraic_geometry_graph.AlgebraicGeometryGraphTest.test_exact_reading_edges` OK. Pełna suita: 1419 testów, 41 failures, 12 skipped. Zidentyfikowane niepowodzenia dotyczą AT, DG, ich zależności i standardu terminologicznego, nie dedykowanej regresji ALG. Test metryki Jaccarda sprawdza pary AT-09/DG-10 oraz AT-11/DG-17, a nie ALG-20; błąd testu geometry_cross_volume_links dotyczy TOP-13::LA-29::def:lin29-grass-taut (właściciel LA-22). Nie zmieniano tych testów ani cudzych źródeł. Pełny odbiór i formalne statusy pozostają otwarte; zakres ALG ma pozytywny odbiór techniczny celowany.
