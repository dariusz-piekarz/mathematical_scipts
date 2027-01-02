# GMT-24 — weryfikacja produkcji, oczekiwanie na ponowną bramkę aplikacji

Źródło produkcyjne `941aa3010d74ab8cb10abeb483faafa1d84691a7`.
Dokładny blob rozdziału: `ef1d98688cfa1311d38496404fb556660c8bfb63`.

- ME/GMT global 51994249364 SUCCESS, canonical 51994249370 SUCCESS,
  notation 51994249307 SUCCESS, router 1/3 51994249484 SUCCESS,
  bezpośrednia bramka GMT12–24 51994249319 SUCCESS.
- Artefakt 17930385930, exact head; ZIP SHA-256
  `9112fbe1fb7356f5137d3e1b7081c22d2821808ca91ed6d9febdfb9729d0f10b`
  zweryfikowany; PDF SHA-256
  `4c265559d11e9cd831b97a97ab1fa1f21ca4608543a00adb2c7636e12ac23200`,
  221 stron, 945 odsyłaczy (935 wewnętrznych, 0 niedziałających,
  287 w indeksie), 148 zakładek. Brak pustych stron i tekstu poza stroną,
  przepełnień i nierozwiązanych etykiet w logu. Wszystkie fizyczne strony
  209–215 GMT24 wyrenderowano i przejrzano. Brak literalnego qquad.
- Lokalny preflight 0, produkcyjne PDF i log sprawdzone niezależnie.

## Niezaliczone testy aplikacji
Run 51994249303, Linux job 160759632092 i Windows job 160759632113,
oba zakończone błędem dokładnie dwóch testów:
`test_differential_geometry_graph_granularity.test_exact_endpoints_in_every_graph_projection`
i `test_differential_geometry_reference_coverage.test_all_existing_dg_reading_links_resolve`.
Dotyczyły istniejącego odsyłacza DG-15
`ME-28::thm:coarea-manifolds-28`. Etykieta rzeczywiście należy
do GMT-11 (po wcześniejszym podziale GMT-10/11) i istniejący alias
qualified target jest poprawny; testy przyjmowały za właściciela
całego historycznego ME-28 — GMT-10. Rozszerzono niezależny
fixture oczekiwanego właściciela o konkretne dwie etykiety koobszaru
i przełączono obie regresje DG na istniejący label-aware
`expected_owner`. Nie zmieniano ani źródła DG, ani aliasu,
ani matematyki GMT-24. Zachowano wszystkie asercje
dotyczące celów, etykiet i projekcji grafu.
Lokalna powtórka obu testów DG i testu pozostałych odsyłaczy ME/GMT:
3/3 PASS. Ostateczny odbiór GMT-24 po ponownej produkcyjnej
bramce aplikacji. Poprzedni pełny PDF jest zweryfikowany dla
niezmienionego bloba, lecz całego CI nie opisujemy jako PASS.
