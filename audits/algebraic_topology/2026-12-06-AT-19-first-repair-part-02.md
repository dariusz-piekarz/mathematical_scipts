# AT-19 — pierwszy audyt naprawczy, część 2 (2026-12-06)

Wejście 3227cdfc23b9ef09015127d34c7fe21b298037ba; wyjście ef0e183548186c2c3ee2dcd252f37d9eb556b3cf (c7e6519). Pokrycie odczytem dowodów 6/6; nie jest to czysty odbiór ani E3/DG-01. Stabilizacja 0/2.

- Definicja lokalnego stopnia przez homologię względną i zredukowaną homologię sfery, w tym S^0 i wzór różnicy znaków. Addytywność wyprowadzono przez wycięcie i lokalne klasy orientacji. Homotopia w jednym układzie współrzędnych nie wymaga izolowalności zer w chwilach pośrednich. Doprecyzowano hipotezy tej wersji.
- Niezależność od mapy: jawny wzór całkowy na E(x), kontrola normy i odwracalności macierzy w homotopii; dwa czynniki znaku wyznacznika i funktorialność lokalnej homologii. Nie wymaga się, by zmiana mapy przenosiła kulę na kulę.
- Formuła Lefschetza–Hopfa: jawna transwersalność grafu i diagonalnej, przypadki puste i niespójne. Wykorzystano wcześniejsze twierdzenia AT-11 o systemie orientacji, dualności ze skręconymi współczynnikami i klasie Thoma. Rozwinięto rozkład produktu z systemami rzędu jeden, konstrukcję skręconej klasy Thoma, lokalną ewaluację z kontrolą kolejności normalna–styczna, wzór klasy diagonalnej, ślad i lokalne stopnie. Współczynniki w pierwszym czynniku zapewniają, że cofnięcie przez graf daje system orientacji M bez dodatkowej hipotezy o f. Nie przyjmujemy już całej formuły dla nieorientowalnych jako nieudowodnionego wyniku zewnętrznego. W następnym odczycie szczególnie zweryfikować zgodność ewaluacji z dualnością względną oraz znaki w produkcie.
- Zachowano wszystkie 7 etykiet, 5 przykładów, 2 schematy i listing bez zmian. Kontrola zagnieżdżenia środowisk PASS. Zweryfikowano 10 celów ref/eqref w wcześniejszych rozdziałach:
- chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex 2370b297ad4a2e0351d371fddbe26125bbf408d0
- chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex 739627de81c28127018f6d79883524c405fc19b5
- chapters/pl/algebraic_topology/18-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328

CI na c7e6519 podczas kontroli:
- Algebraic topology GLOBAL audit TOP-00..TOP-30 47648141298 failure
- Mathematical notation and terminology gate 47648141283 success
- Algebraic topology chapters 19-20 TeX audit 47648141297 in_progress

Pozostałe: kanoniczne źródło twierdzenia ANR, E3 pięciu przykładów, kontrola dwóch schematów (w tym położenie zaznaczonego przecięcia) i wykonanie listingu. Odbiór PDF oraz pełna stabilizacja otwarte. Nie zmieniano innych rozdziałów.
