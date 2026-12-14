# AZ1-33 — audyt naprawczy sekcji 3 (14.12.2026)

Zakres: sekcja 3 wraz z tekstem ciągłym, cztery jednostki formalne, trzy dowody. Źródło drafts/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex. Blob wejściowy de556bb7d6051ac065a1f419f5b2a9f25c2328e9; po naprawach 0915002fb22156df4162cf691fcd7ab78685c12e, commity bd05f36a97862df1e903b0d8e6ba42a911c210d5 oraz fa70ce513f2506ed82dab2fae33024be64ba16b6. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e. Odczyt semantyczny API bez checkoutu wykonawczego.

| Jednostka | R3 po naprawie | S3 po naprawie | Kontrola |
|---|---|---|---|
| az1:def:holomorphic-linear-system | PASS | PASS | Jawny typ kolumn, funkcji macierzowej i pochodnej; jednorodność na V, odpowiadający układ jednorodny, odwracalność punktowa i równanie macierzowe. |
| az1:thm:local-fundamental-matrix | PASS | PASS | Jawne n,G,A,a,r i kwantyfikator istnienia promienia; F na G×C^n, dane (a,e_j), skończone minimum promieni, ciągłość wyznacznika i normalizacja; identyczność składowych na spójnym kole, jednoznaczność v i Y. |
| az1:prop:fundamental-matrix-change | PASS | PASS | Jawny n,G,A,V,Y,Z, ten sam układ i spójność V. K=M(V), charakterystyka zero, D:K→K, L=K, A ograniczone do V, U=Y odwracalna, równanie DU=AU; odsyłacze do ciała i pochodnej z AZ1-15. Holomorficzna odwrotność, reguła iloczynu, stałość i jednoznaczność C. Bez ponawiania algebraicznego dowodu DA-05. |
| az1:thm:ode-variation-constants | PASS | PASS | Jawny r>0, typ Y oraz rozwiązania, także f=0, g i H z typami. Odcinek pozostaje w kole, ciągłość i holomorficzność przekrojów, całka z parametrem współrzędnie, jawny rachunek H'=g i H(a)=0 (również z=a), podstawienie do równania i normalizacja, jednoznaczność z pochodnej Y^{-1}w. |

Tekst ciągły: typy i indeksy współczynników, norma macierzowa i nierówność z normą wektorową; bez rozszerzenia zakresu i przykładów. Po zapisie odczytano aktualny blob; porównanie potwierdza identyczny prefiks sekcji 1–2 oraz sufiks sekcji 4–5 względem wejścia. Odczyt naprawczy nie jest stabilizacją 2+1.

Zależności na poziomie kontraktów: DA-05 e640b1cef04d507838f25f5bc575cd2e753b734a (definicja fundamentalnej, wzór Abela z rozszerzeniem różniczkowym); AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (identyczność); AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe (całka z parametrem); AZ1-15 3069de24d94968db4b7f016c192c1badbea7f516 (ciało meromorficznych i pochodna). 6/6 kwalifikowanych wystąpień do 6 różnych celów w 4 źródłach. Statyka całego szkicu: 25/25 etykiet unikatowych, 35/35 lokalnych ref/eqref z celem, zgodny stos środowisk. Bez produkcyjnego resolvera i CI/PDF.

Stan: odczyt naprawczy 8/18 jednostek formalnych, 6/14 dowodów, 3/5 sekcji wraz z tekstem ciągłym. Pozostałe 10 jednostek, 8 dowodów, 2 sekcje. Stabilizacja 2+1 0%. DK-01 całego rozdziału, pełna kwerenda właścicieli/archiwów, resolver, CI/PDF, aktywacja i formalne odbiory otwarte. Bez zmian ITER6 i PR #61.

AZ1-33 — Następnie: audyt naprawczy R3/S3 sekcji 4 — rozwiązania na kole, przedłużanie wzdłuż dróg, jednoznaczność na obszarze jednospójnym, transport i monodromia. Bez ponawiania sekcji 1–3.
