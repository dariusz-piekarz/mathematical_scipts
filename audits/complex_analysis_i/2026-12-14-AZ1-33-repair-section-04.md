# AZ1-33 — audyt naprawczy sekcji 4 (14.12.2026)

Zakres: sekcja 4 wraz z tekstem ciągłym, pięć jednostek formalnych, cztery dowody. Źródło drafts/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex. Blob wejściowy 0915002fb22156df4162cf691fcd7ab78685c12e, po naprawach 36a7a257414d41400b0e6c66eeecf8b3cc9c1ad9, commity 0f68aaf3ef26430d7520243ee6a9e79b0659907c i 20427e2ca6a7e16ac6e79c94c4eb6eb24b8caa4e. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e. Odczyt semantyczny API bez checkoutu wykonawczego.

| Jednostka | R3 po naprawie | S3 po naprawie | Kontrola |
|---|---|---|---|
| az1:lem:linear-ode-disk | PASS | PASS | Jawne n,r i typy rozwiązań oraz iteratów; odcinek w zwartym kole, ciągłość całki i holomorficzność wewnątrz; oszacowanie silniowe, M=0, zbieżność jednostajna, Weierstrass, przejście do granicy, pochodna całki, lokalna jednoznaczność i identyczność współrzędnych. |
| az1:thm:linear-ode-continuation | PASS | PASS | Ustalone dane i kiełek rozwiązania. Zwarty ślad w G, jednolity promień także dla G=C, skończony podział z j<N, konstrukcja u_0,...,u_{N-1}, zgodność kiełków i lokalni reprezentanci w wewnętrznych punktach podziału i na końcach. Jednoznaczność i niezmienniczość homotopijna na mocy AZ1-32. |
| az1:cor:linear-ode-simply-connected | PASS | PASS | Jawne dane, jednospójność topologiczna i typ rozwiązania. Hipotezy monodromii współrzędnie, identyczność na G; dla f=0 normalizacja Y, argument z jednoznacznością w c wyklucza osobliwość Y(c), jednoznaczność kolumn. |
| az1:def:linear-ode-monodromy | PASS | PASS | Typy G,A,a,b, drogi ciągłej, v i transportu; jawne istnienie i jednoznaczność kiełka oraz przedłużenia; odwrócenie i składanie z formułą parametryzacji, grupa podstawowa przy ustalonej bazie. |
| az1:prop:linear-ode-monodromy | PASS | PASS | Jawne końce i typy dróg; liniowość przez sumy i mnożenie kiełków, składanie w kolejności P_beta P_alpha, odwrotność po odwróceniu drogi, stała droga, niezmienniczość homotopijna, dobrze określona rho([gamma])=P_bar gamma i mnożenie w odpowiedniej kolejności. |

Tekst ciągły: kiełek rozwiązania określony przy ustalonych danych układu, wartość niezależna od reprezentanta, notacja [u]_c i jednoznaczność kiełka dla danej wartości. Bez nowych przykładów i rozszerzenia zakresu. Po zapisie odczytano aktualny blob; prefiks sekcji 1–3 i sufiks sekcji 5 identyczne względem wejścia. Odczyt naprawczy nie jest stabilizacją 2+1.

Zależności na poziomie kontraktów: AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe (całka z parametrem, Weierstrass); AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (identyczność); AZ1-32 abfa9578f951373863ff1da15a8992cc4c457990 (definicja przedłużenia, jednoznaczność, homotopia, monodromia, operacje); TOP-04 2f9c415001ae94d1a5b61d542f3aa7733f178f40 (grupa podstawowa, konwencja składania). 11 wystąpień kwalifikowanych, 9 różnych celów w 4 źródłach. Statyka całego szkicu: 25/25 etykiet unikatowych, 40/40 lokalnych ref/eqref z celem, zgodny stos środowisk. Produkcyjny resolver i CI/PDF nieuruchomione.

Stan: odczyt naprawczy 13/18 jednostek formalnych, 10/14 dowodów, 4/5 sekcji wraz z tekstem ciągłym. Pozostałe 5 jednostek i 4 dowody sekcji 5. Stabilizacja 2+1 0%. DK-01 całego rozdziału, pełna kwerenda właścicieli/archiwów, resolver, CI/PDF, aktywacja i formalne odbiory otwarte. Bez zmian ITER6 i PR #61.

AZ1-33 — Następnie: audyt naprawczy R3/S3 sekcji 5 — punkty osobliwe, metoda Frobeniusa, przypadki nierezonansowy i rezonansowy, lokalna monodromia (pięć jednostek i cztery dowody). Bez ponawiania sekcji 1–4.
