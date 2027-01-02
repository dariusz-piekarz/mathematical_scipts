# LIE-27 — pierwsza stabilizacja, grupa 3/5, partia 3 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex, aktualny blob d1908e9063fc7c8652a1a3df3fc2eab8e9e37877 bez zmian. Odrębny odczyt wierszy 2397–2937 (541 wierszy, 5 dowodów), według zakresu repair-03c. Aktualne standardy i rejestry odczytano w zakresie zadania.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 2397–2423, A, U_A, waga deformowana | PASS | PASS | Splot współczynników, wyraz stały i jądro tA, centralne rozszerzenie skalarów, typ funkcjonału. |
| 2424–2556, deformacja: moduł | PASS | PASS | Rozkład PBW prawych modułów, reprezentacja b+ na A, zbilansowanie obu map tensorowych, wolność, odwracalna różnica wag i redukcja bazy. |
| 2424–2556, deformacja: forma | PASS | PASS | Ewaluacja, najwyższy współczynnik, oba reprezentanty, prawa strona ideału tau(I), kontrawariantność, ortogonalność przez jednostkę i redukcja wpisów. |
| 2558–2582, filtracja | PASS | PASS | Podmoduły A i U_A, monotoniczność, redukcja przez izomorfizm, j=0. |
| 2584–2656, wartościowanie | PASS | PASS | Odwracalność szeregów z niezerowym wyrazem stałym, addytywność wartościowania, wybór minimalnego pivota, eliminacja nad A, niezależne zmiany baz, redukcja i zliczanie, N=0. |
| 2658–2760, wzór Jantzena: radykał | PASS | PASS | Surjektywność redukcji, równoważność warunków, M^1=R. |
| 2658–2760, wzór Jantzena: współczynniki i koniec filtracji | PASS | PASS | Ortogonalny rozkład, dodatnia rho(h_alpha), niezerowość wyznacznika, rząd zera 0 lub 1, partycja Kostanta, dowolna waga zespolona, globalne ograniczenie długości łańcucha, stabilizacja w zerze. |
| 2762–2868, silne powiązanie: charaktery proste | PASS | PASS | Maksymalna waga w skończonym nośniku kombinacji, niezależność, nieujemne krotności i ich niezależność od szeregu, równoważność dodatniej krotności i prostego podilorazu. |
| 2762–2868, silne powiązanie: indukcja | PASS | PASS | Regularność lambda+rho, różne proste ilorazy, dodatnia krotność po obu stronach wzoru Jantzena, znak odbicia, ścisły spadek parametru, podstawa i przechodniość. |
| 2870–2909, kryterium zanurzeń | PASS | PASS | Wystarczalność z wcześniejszego istnienia, ograniczenie Hom, konieczność z prostego podilorazu obrazu, brak użycia BGG. |
| 2911–2937, zakres i złożenia | PASS | PASS | Zakres półprostej algebry nad C, niezerowość złożenia zanurzeń, jednoznaczność skalara, rozróżnienie od dokładności i zgodności znaków BGG. |

Nie wykryto defektów wymagających naprawy. 24/24 różnych ref/eqref, 19 lokalnych, 5 zewnętrznych. Odczytano sformułowania 5 bezpośrednich zewnętrznych celów; porównano 4/4 bloby z repair-03c (LIE-17 jest zależnością poprzez funkcję partycji). Zależności:

- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: 9bc75d67cb910f72920df49aa20a638275be8075
- chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965
- chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex: e568b6d885c1c6ec65603f7f79d3b70ffd549618
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a

Kontrola statyczna JS: 56 unikatowych etykiet, 50 dowodów całości, 5 dowodów partii, 5565 wierszy, stos środowisk i bilans klamer partii PASS. Pierwsza stabilizacja grupy 3 zakończona: 16/16 dowodów i trzy partie; grupa 3 obejmuje 1048–2937. Pierwsza stabilizacja całości: 3/5 grup, 26/50 dowodów, pokrycie do wiersza 2937. Pełne rundy nadal 0/2. Bez aktywacji i zmian formalnych rejestrów; resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie pierwsza stabilizacja grupy 4, partia 1: względny kompleks indukowany, jego różniczki i dokładność, według aktualnych granic repair-04a.
