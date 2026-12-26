# LIE-20 — konstrukcja, partia 04 (09.12.2026)

Właściciel LIE-owner. Szkic drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex, commit c6b9bb9046b34257e5b5e02d91ad39274323a27d, blob 5f0a5d0e46da7539af24ebc5b54379e7d9ddc283. Ukończono sekcję 5. Sekcje 1–4 zachowano (poza aktualizacją komentarza nagłówkowego).

## Nowe jednostki

- lie:lem:levi-nilpotent-operators: n=[g,r] jest ideałem nilpotentnym, a iloczyn d operatorów dołączonych elementów n jest zerowy dla d=dim g>0. Dowód po rozszerzeniu skalarów do domknięcia algebraicznego: twierdzenie Liego dla reprezentacji dołączonej radykału, funkcjonały diagonalne, formalny automorfizm exp(t ad_x), niezmienniczość wielomianu charakterystycznego i zanikanie funkcjonałów na [g,r]. Zejście do K przez macierze. Nie zakłada się r_L=rad(g_L).
- lie:lem:nilpotent-derivation-exp: skończony eksponent nilpotentnej derywacji jest automorfizmem, z odwrotnością exp(-D). Dowód algebraiczny przez wzór dwumianowy i regułę derywacji.
- lie:lem:levi-exp-product: dla Lie-podalgebry nilpotentnej algebry łącznej operatorów iloczyn dwóch eksponentów jest eksponentem elementu tej podalgebry. Dowód przez skończony logarytm P(t), pochodną logarytmiczną, odwrócenie wielomianu operatorowego o wyrazie stałym 1 i indukcję po współczynnikach. Nie przyjęto bez dowodu zbieżności BCH ani zamkniętości eksponentów; brak zależności od teorii grup Liego.
- lie:thm:levi-malcev-conjugacy: dowolne podalgebry Leviego s1, s2 są sprzężone przez pojedynczy exp(ad_z) dla z w [g,r]. Dowód indukcyjny: przejście do ilorazu przez niezerowy abelowy ideał, podniesienie sprzężenia, różnica homomorficznych przekrojów jako 1-kocykl, Whitehead I nad K, wybór m w [s1',a] przez Weyla, skończona korekta exp(ad_{-m}), złożenie eksponentów w jeden. Przypadki zerowy, półprosty i rozwiązalny jawne. Rozróżniono sprzężoność i dosłowną jednoznaczność.

R3/S3 uwzględniono przy pisaniu, bez odrębnego odbioru. Nie dodano przykładów. Kontrola statyczna przed zapisem: 5 sekcji, 17 dowodów, 23 unikalne etykiety, 48/48 różnych celów ref/eqref znalezionych, zbilansowane środowiska; odczyt po zapisie potwierdził blob. Zależności: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-03 62c47b460862349d6fae32fa07697839883cb791, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, szkic LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b. Wszystkie zgodne z przeglądem materiałowym. Bez P2, globalnego resolvera, CI/PDF, formalnych awansów i aktywacji; pełny skan historii Git pozostaje otwarty.

Następnie sekcja 6: synteza zależności i domknięcie konstrukcji. Potem pełny audyt naprawczy teorii i kontrola R3/S3 wszystkich jednostek. Integracja LIE-18–19 niezależna.
