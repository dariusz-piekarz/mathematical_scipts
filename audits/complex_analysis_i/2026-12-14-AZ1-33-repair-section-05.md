# AZ1-33 — audyt naprawczy sekcji 5 (14.12.2026)

Zakres: sekcja 5 wraz z tekstem ciągłym, pięć jednostek formalnych, cztery dowody. Źródło drafts/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex. Blob wejściowy 36a7a257414d41400b0e6c66eeecf8b3cc9c1ad9, po naprawach 8d514a070e4a61465d24e600a228d005ce9a0bf4, commit d1dff5aa19d20c19fba81ed21194d27b8aed49ec. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e. Odczyt semantyczny API bez checkoutu wykonawczego.

| Jednostka | R3 po naprawie | S3 po naprawie | Kontrola |
|---|---|---|---|
| az1:def:ode-regular-singular | PASS | PASS | Jawny skończony promień, dziedzina współczynników i rozwiązania, rozłączne przypadki punktu zwyczajnego, regularnego i nieregularnego; przesunięcie współrzędnej z jawnymi funkcjami. |
| az1:thm:frobenius-series | PASS | PASS | Typy p,q,rho, warunek braku zer mianownika, równoważność równania dla phi przez identyczność, rekurencja i przypadek k=0, oszacowania Cauchy'ego z domkniętym kołem w dziedzinie, dolne ograniczenie mianownika, indukcja ograniczoności b_k, zbieżność na każdym mniejszym kole, różniczkowanie i jednoznaczność. |
| az1:cor:frobenius-nonresonant | PASS | PASS | Jawne dane i pierwiastki, warunek nierezonansowy dla obu, Wrońskian niezerowy w c, typ kolumn i równoważność układu, niezależność oraz rozpinanie przez lokalną jednoznaczność i identyczność na spójnym S_R. |
| az1:thm:frobenius-resonant | PASS | PASS | Jawne uporządkowanie pierwiastków i rozkład I, m=0 oraz m>=1, brak zer phi, funkcja pierwotna B, H(0)=1, skończona część ujemna i zbieżna część dodatnia F, pochodna F, redukcja rzędu i Wrońskian, normalizacje psi i C, baza rozwiązań. |
| az1:cor:frobenius-monodromy | PASS | PASS | Jawne dane, porządek pierwiastków, typ S_a i operatora T_gamma, izomorfizm przez dane początkowe i baza kiełków. Przedłużenie wzdłuż dodatniej pętli, lokalna gałąź L_t i zbieżność szeregu, pochodna 1/z, exp(L_t)=z, zgodność kiełków i przyrost 2pi i. Obie macierze, przypadek podwójnego pierwiastka, wymiar jądra, rozróżnienie operatora transportu i odwrotnej reprezentacji. |

Tekst ciągły: p,q jako jednoznaczne przedłużenia, przestrzeń rozwiązań, współczynniki Taylora, spójność S_r, główny logarytm, typ wielomianu indykcyjnego, porównanie konwencji monodromii w bazie danych początkowych; bez rozszerzenia zakresu i przykładów. Po zapisie odczytano aktualny blob; prefiks sekcji 1–4 identyczny względem wejścia. Odczyt naprawczy nie jest stabilizacją 2+1.

Zależności na poziomie kontraktów: AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2 (główna gałąź logarytmu i pochodna); AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8 (nierówności Cauchy'ego); AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (identyczność). 4/4 kwalifikowanych wystąpień do 4 celów w 3 źródłach. Statyka całego szkicu: 25/25 etykiet unikatowych, 45/45 lokalnych ref/eqref z celem, zgodny stos środowisk. Produkcyjny resolver i CI/PDF nieuruchomione.

Stan: odczyt naprawczy 18/18 jednostek formalnych, 14/14 dowodów, 5/5 sekcji wraz z tekstem ciągłym. Stabilizacja 2+1 0%. Formalny DK-01 i odbiór rozdziału, pełna kwerenda właścicieli/archiwów, resolver, CI/PDF i aktywacja pozostają otwarte. Bez zmian ITER6 i PR #61.

AZ1-33 — Następnie: pierwsza stabilizacja sekcji 1–2 (cztery jednostki i trzy dowody), potem sekcje 3–5. Bez ponawiania audytu naprawczego.
