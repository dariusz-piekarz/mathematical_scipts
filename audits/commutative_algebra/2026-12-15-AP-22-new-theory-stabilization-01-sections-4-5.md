# AP-22 — pierwsza stabilizacja nowej teorii sekcji 4–5

Data: 2026-12-15. Gałąź: ap-22-inactive-draft-2026-12-15.
Źródło: drafts/pl/commutative_algebra/22-rozniczki-kahlera-gladkosc-formalna-i-etale.tex, blob 9056bcfa587175f75a1a0d3e67db81a580462ee6.
Kontynuacja raportu sekcji 1–3, commit 76e3a89402601a1dce4211eb9785cebe94e9bcf3. Blob źródłowy bez zmian.

| Jednostka | Kontrola | Wynik |
|---|---|---|
| ap:def:standard-smooth | prezentacja względna, r≤n, jednostka w lokalizacji, pusty minor, warunek r=n w pewnej prezentacji; bez utożsamiania z globalną formalną gładkością | PASS |
| ap:st:standard-smooth-finite-presentation | dodanie zmiennej t i relacji ht−1; obie mapy zgodne na generatorach, niezależnie od dzielników zera | PASS |
| ap:tw:standard-smooth-differentials | prawostronna dokładność tensora, typy J^T,U,V,T; ker T=im J^T, surjekcja T, baza pozostałych różniczek; przypadki r=0 i r=n; bez nieuprawnionego założenia płaskości | PASS |
| ap:st:standard-smooth-base-change | izomorfizm algebr przez mapy wzajemnie odwrotne, zbilansowanie tensora, pochodne formalne komutują ze zmianą współczynników, jednostka pozostaje jednostką; bez płaskości R' | PASS |
| ap:st:standard-smooth-composition | skończone usuwanie mianowników, odwracalność obu czynników g i h, mapy wzajemnie odwrotne, blok trójkątny Jacobiego, wyznacznik det M_G · g^(sum d_i) · det M_F; także puste bloki | PASS |
| ap:def:formal-smooth-etale | kwantyfikacja po R-algebrach i ideałach nilpotentnych, trzy warunki podnoszenia; brak założenia skończonej prezentacji | PASS |
| ap:st:formal-square-zero-test | jądro J^k/J^(k+1), 2k≥k+1; osobna indukcja istnienia i jednoznaczności, N=1 | PASS |
| ap:cor:standard-formal-smooth | zgodność hipotez historycznego stwierdzenia podnoszenia z redukcją do kwadratu zerowego; bez ponownego audytu jego dowodu | PASS |
| ap:st:formal-lift-difference | działanie A na J przez C/J dobrze określone, różnica podniesień zeruje R, Leibniz dzięki J²=0, odwrotna konstrukcja zachowuje jedynkę, bijekcja Hom | PASS |
| ap:tw:formal-unramified-differentials | zanik Hom implikuje jednoznaczność o ile istnieje podniesienie; rozszerzenie rozszczepione A⊕Omega i dwa podniesienia identyczności; generowanie przez da; warunek formalnej étale = istnienie + jednoznaczność | PASS |
| ap:ex:zero-differentials-not-formally-smooth | R=k[t], A=R/(t), Omega=0 przez surjekcję; C=R/(t²), J=(t), t niezerowe w C; brak podniesienia jako R-algebry mimo skończonej prezentacji | PASS |

Sekcja 4: 5/5 jednostek, 4/4 nowe dowody. Sekcja 5: 6/6 nowych jednostek, 4/4 nowe dowody, 1/1 przykład. Historyczny ga:st:jacobian-lifting wyłączony z ponownego audytu dowodu; sprawdzono jedynie jego zastosowanie w nowym wniosku. Łącznie pierwsza stabilizacja rozdziału: 18/18 nowych jednostek, 12/12 nowych środowisk proof, 2/2 przykłady oraz argument jednoznaczności w sekcji 1.

Brak koniecznych poprawek matematycznych. Zastrzeżenie końcowe rozdziału o braku dowodu równoważności formalnej gładkości ze zwykłą gładkością przy skończonej prezentacji pozostaje zasadne; nie rozszerzano zakresu. Nie zmieniano źródła, nie uruchamiano resolvera, kompilacji, E3/DG-01 ani aktywacji. Status pierwszej stabilizacji: 1/2 całego nowego materiału. Następnie druga stabilizacja sekcji 1–3, a następnie 4–5, bez historycznych dowodów.
