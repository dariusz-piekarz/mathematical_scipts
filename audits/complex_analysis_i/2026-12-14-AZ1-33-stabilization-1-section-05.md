# AZ1-33 — pierwsza stabilizacja sekcji 5 (14.12.2026)

Zakres: sekcja 5 wraz z tekstem ciągłym, pięć jednostek formalnych i cztery dowody. Źródło drafts/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex, blob wejściowy 8d514a070e4a61465d24e600a228d005ce9a0bf4, punkt wznowienia 848878d138df5edc8e38d553975bbc41bc3e05c3. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e. Odrębny pierwszy czysty odczyt.

| Jednostka | R3 | S3 | Stabilizacja I | Kontrola |
|---|---|---|---|---|
| az1:def:ode-regular-singular | PASS | PASS | PASS | Typy i dziedziny współczynników i rozwiązań, rozłączne przypadki klasyfikacji, przesunięcie środka. Jednoznaczne przedłużenia p,q, spójność S_r i gałąź logarytmu. |
| az1:thm:frobenius-series | PASS | PASS | PASS | Równanie dla phi, porównanie współczynników z k=0, niezerowy mianownik. Nierówności Cauchy'ego, dodatnie c dla wszystkich k, majoranta b_k z szeregiem geometrycznym, indukcja ograniczoności i dowolny promień mniejszy od R. Różniczkowanie i mnożenie szeregów, jednoznaczność. Usunięto dwuznaczne określenie rzeczywiste rozwiązanie. |
| az1:cor:frobenius-nonresonant | PASS | PASS | PASS | Brak rezonansu dla obu pierwiastków, znak i wykładnik Wrońskianu, niezerowość przy dostatecznie małym dodatnim c, równoważny układ pierwszego rzędu, niezależność i rozpinanie przez lokalną jednoznaczność i identyczność. |
| az1:thm:frobenius-resonant | PASS | PASS | PASS | I(rho_1+k)=k(k+m); niezerowa phi, pierwotna B, H bez zer, szereg F z częścią skończoną i częścią potęgową, pochodna F, redukcja rzędu, normalizacje psi i C, niezerowy Wrońskian. Uzupełniono uzasadnienie, że przy m>=1 stała C może być zerem: dla stałych p,q rekurencja daje phi=1, B=0, H=1 i h_m=0. |
| az1:cor:frobenius-monodromy | PASS | PASS | PASS | Izomorfizm kiełków przez dane początkowe, baza, liniowość transportu. Jednolity promień kół, lokalne logarytmy z szeregu, pochodna i wartość środkowa, zgodność kiełków i przyrost 2pi i. Macierze kolumnowe w obu przypadkach, jądro dla podwójnego pierwiastka, konwencja odwrotnej reprezentacji. |

Naprawy stabilizacyjne: commit f1212fb25009d9cf8cb4629e803c23c7010f2d3e, blob końcowy 7b86f853e9d3e47082502f424063390d88ebaff8. Odczyt po zapisie potwierdził dokładnie dwie opisane zmiany. Lokalna rewalidacja: holomorficzność rozwiązania wynika z iloczynu gałęzi potęgi i phi; dla stałych p,q wszystkie współczynniki p_j,q_j z j>=1 są zerowe, zatem a_k=0 dla k>=1, B=0 i H=1. Przy m>=1 h_m=0. Pozostałe sekcje i pozostałe fragmenty sekcji 5 identyczne. Bez nowych formalnych przykładów.

Zależności: AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2 (logarytm główny i pochodna), AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8 (nierówności Cauchy'ego), AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (identyczność). 4/4 wystąpień kwalifikowanych, 4 cele w 3 źródłach sprawdzone na poziomie kontraktów. Statyka całego szkicu: 25/25 etykiet unikatowych, 45/45 lokalnych ref/eqref, zgodne środowiska. Odczyt API bez checkoutu wykonawczego, nie produkcyjny resolver ani CI/PDF.

Stan: audyt naprawczy i stabilizacja I 18/18 jednostek, 14/14 dowodów, 5/5 sekcji. Poprzednie odczyty I sekcji 1–4 zachowują ważność dzięki identyczności fragmentów. Stabilizacja II i sceptyczna 0%. Formalny DK-01, właściciele/archiwa, resolver, CI/PDF i aktywacja pozostają otwarte. Bez zmian ITER6 i PR #61.

AZ1-33 — Następnie: druga stabilizacja sekcji 1–2 (cztery jednostki i trzy dowody), potem sekcje 3–5. Bez ponawiania zakończonego audytu naprawczego i pierwszej stabilizacji.
