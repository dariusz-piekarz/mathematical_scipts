# RTPC-28 — druga stabilizacja sekcji 4, partia 3 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section4-part2.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: cor:dominated-parameter-derivatives15b, jeden wniosek i jeden dowód.

- Hipotezy — PASS: m≥1, parametr rzeczywisty, całkowalność Bochnera wszystkich przekrojów f i d_j, wspólny zbiór wyjątkowy N dla klasy C^m i identyfikacji pochodnych dla wszystkich parametrów. Lokalne majoranty na zwartych przedziałach K, zbiory wyjątkowe niezależne od v∈K; skończona suma zbiorów zerowych dla ustalonego K i wszystkich rzędów.
- Różniczkowanie — PASS: d_0=f, F_{A,j} zdefiniowane dla wszystkich j od 0 do m. Zastosowanie Newtona–Leibniza do C¹-krzywej o wartościach w Banachu na przedziale o końcach u,u+tau, poprawna orientacja dla obu znaków przyrostu. Oszacowanie przez |tau|g_{K,j+1} i następnie reszty przez 2g_{K,j+1}; zbieżność punktowa reszt do zera poza wspólnym zbiorem. Mierzalność norm reszt wynika z silnej mierzalności przekrojów i zupełności miary. Zastosowanie poprzedniego twierdzenia daje F'_{A,j}(u)=F_{A,j+1}(u) dla j<m.
- Ciągłość wyższych pochodnych — PASS: dla j=1,...,m i dowolnego ciągu v_n→u ogon mieści się w K, normy różnic przekrojów zbiegają do zera i są zmajoryzowane przez 2g_{K,j}. Zbieżność zmajoryzowana i oszacowanie normy całki dają ciągłość wszystkich F_{A,j}, w tym najwyższej pochodnej. Indukcja po rzędzie i ciągłość F_A z różniczkowalności dają klasę C^m; nie wymaga się odrębnej majoranty dla f.

Potwierdzono dwa jawne cele odsyłaczy: thm:ftc-lcs15a w RTPC-21 (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3), z właściwymi hipotezami klasy C¹ i zupełności ciągowej przestrzeni, oraz lokalne thm:norm-parametric-differentiation15b odebrane w poprzedniej partii. Brak zmian źródła, pełnego resolvera i CI/PDF.

Stan: druga runda 27/36 jednostek, 21/27 dowodów, 5/5 przykładów. Dotychczas bez korekt w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 4, partia 4 — różniczkowanie przy jednostajnej całkowalności skalaryzacji i jednostajnej zbieżności według miary (Vitali). Jeden wniosek i jeden dowód. Bez ponawiania partii 1–3.
