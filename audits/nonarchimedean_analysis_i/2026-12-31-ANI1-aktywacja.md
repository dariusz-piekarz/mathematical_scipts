# ANI1 — aktywacja i lokalny preflight techniczny

Aktywacja 39 źródeł: ANI1-00 (wprowadzenie) i ANI1-01–38. Kopie kanoniczne i robocze bajtowo identyczne; w 23/28 usunięto jedynie końcową pustą linię, na co wskazuje odrębna rewalidacja techniczna i uaktualnione bloby globalnej macierzy. Treść, kolejność i etykiety zachowane. ANI1-00 ma osobny raport.

- Master: books/pl/nonarchimedean_analysis_i.tex, 39 uporządkowanych wejść, odrębna preambuła ANI1 z globalnym listingiem.
- Katalog, manifest SHA256 (generator obsługuje ANI1), identyfikacja ANI1 w Readerze, generator projektu LaTeX, zakresowy routing i dedykowany workflow. Nie zmieniono dotychczasowych rozdziałów innych tomów.
- Test struktury 2/2, Reader 3/3 (1198/1198 odsyłaczy rozwiązuje dokładne cele, unikalne ID i etykiety), TCN Reader 3/3, routing 23/23, synchronizacja 138 preambuł — bez rozbieżności. Wstępny test uruchomiony przez nieprawidłową ścieżkę importów unittest nie był zaliczony; właściwe wejście python tools/test_ci_routing.py potwierdziło 23/23.
- Wymagane produkcyjne CI i PDF jeszcze niepotwierdzone. Nie wpisujemy formalnego E3/DG-01 do rejestrów na podstawie wyłącznie preflightu.

Kandydat 7cc6ce93972957f87effef95ae74dc1460e8a1c0: lokalnie 38/38 regresji PASS i manifest --check PASS. Workflow ANI1 52945508971: struktura 2/2 i Reader 3/3 zaliczone, następnie błąd brakującej zależności SymPy w ANI1-24. Kompilacja TeX nie została uruchomiona w tym przebiegu. Naprawa: instalacja sympy==1.14.0, odpowiadająca wersji zweryfikowanej w lokalnych 38 regresjach. Nie osłabiono żadnej bramki ani nie zmieniono źródeł matematycznych.
