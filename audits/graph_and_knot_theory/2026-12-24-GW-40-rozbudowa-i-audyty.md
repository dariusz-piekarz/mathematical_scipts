# GW-40 — algorytmy przepływowe, sieci warstwowe i granice dolne

Pełny ponowny audyt dotychczasowego rozdziału i rozbudowa: 13 dowodów, 7 przykładów, 8 sekcji, 3 rysunki statyczne.

## M1 i M2

1. Powiększenie: prosta ścieżka używa co najwyżej jednego z dwóch sprzężonych przejść oryginalnego łuku; pojemność i bilans zachowane, także przy osobnych identyfikatorach łuków równoległych.
2. Certyfikat: osiągalny zbiór S nie zawiera t. Każdy łuk wychodzący nasycony, wchodzący zerowy; właściwe znaki w identyczności przekrojowej. Wniosek dla rzeczywistych przepustowości przez zwartość niepustej skończenie wymiarowej przestrzeni przepływów i ciągłość wartości.
3. Rozkład całkowity: dodatnia wartość wymusza ścieżkę w nośniku; ograniczenie współczynnika przez pozostałą wartość zapobiega ujemnemu bilansowi przy cyklach przez s,t. Każdy krok kończy fazę lub zeruje krawędź; osobno rozkład cyrkulacji poprzez pierwszy powtórzony wierzchołek. Przepustowości 0/1 i ścieżki wyłącznie w D_+. Minimalny przekrój a dowolny zbiór niszczący osiągalność, oba kierunki nierówności.
4. Ford–Fulkerson: indukcja całkowitości, górna granica wypływu C_s, co najmniej jednostkowy wzrost; ostatnie nieudane wyszukiwanie uwzględnione, wymierne przez skalowanie. Niezależnie sprawdzone dwie naprzemienne ścieżki 2N razy. Ostrzeżenie o niewymiernych pojemnościach nie jest używane w dowodach.
5. Edmonds–Karp: najkrótszy nowy wierzchołek o zmniejszonej odległości, poprzednik, dwa przypadki (stare i nowo dodatnie sprzężone przejście); także odległość +∞. Powtórne nasycenie dokładnie tego samego rekordu wymaga użycia przejścia odwrotnego przy odległości większej o ≥2. O(nm) powiększeń także w rzeczywistej arytmetyce, pełny koszt uwzględnia m=0.
6. Dinic: warstwy o skończonych odległościach, nowe odwrotne przejścia prowadzą o warstwę w dół; brak ścieżek długości starego dystansu po przepływie blokującym. Ściśle rosnąca odległość t, ≤n−1 faz. Wskaźniki nie cofają się w fazie, pojemność warstwowa nie rośnie, ≤m udanych powiększeń po O(n), nieudane przejścia O(n+m). Koszt O(n²(m+1)), pamięć O(n+m). Odtworzenie przekroju BFS.
7. Nowa redukcja: ∂=wypływ−wpływ, x=f−ℓ, d=b−∂ℓ. Źródło pomocnicze zasila wierzchołki z d>0, ujście odbiera d<0. Równoważność obustronna przez nasycenie wszystkich nowych łuków; Q=0, graf pusty, łuki równoległe, bilanse ujemne, całkowitość. Warunek przekrojowy Hoffmana: konieczność z bilansu, wystarczalność z przekształcenia przepustowości każdego przekroju źródło–ujście i twierdzenia maxflow/mincut.
8. Sieć resztowa z granicami dolnymi: pojemność wstecz f−ℓ, w przód u−f. Zastosowanie cyrkulacji zachowuje granice i bilans; dla dowolnych dwóch rozwiązań dodatnia/ujemna część różnicy tworzą cyrkulację resztową. Jest to podstawa kolejnego rozdziału, bez powielania teorii kosztów.

Drugi przebieg M2 sprawdził niezależnie przypadki graniczne: zero łuków, przeciwne i równoległe łuki, prostość ścieżki, wartość 0 z dodatnią cyrkulacją, brak ścieżki, puste Q, ujemne bilanse i dodatnie dolne granice, dokładna arytmetyka wymierna. Potwierdzono poprawność 13 dowodów. Nie ma nieuzasadnionej zmiany orientacji, a w nowym modelu zadanego bilansu każda suma jest określona na zbiorze łuków/wierzchołków.

## DG-01 × 2, E3/R3/S3

We wszystkich dowodach typy danych: skończona sieć skierowana bez pętli, identyfikatory łuków, różne s,t, dokładna arytmetyka, dziedziny funkcji i bilansów. Doprecyzowano założenia algorytmów Edmondsa–Karpa i Dinica w ich sformułowaniach. Drugi przebieg: każda indukcja zakończenia, maksymalność, identyczność przez przekrój, formalne przejście z linii do nierówności, obie implikacje redukcji. Całki nie występują. R3: wszystkie istniejące etykiety, nowe etykiety i odsyłacze, konwencja f, b, d; S3: pełne nazwy algorytmów, język polski, bez błędnych skrótów. Ilustracje: wcześniejsze 2 statyczne i 3 interaktywne (gw_maxflow, gw_40_edmonds_karp, gw_40_dinic) zachowano przy istniejących kotwicach. Nowy statyczny rysunek przedstawia oryginalne przedziały i sieć pomocniczą.

E3: siedem przykładów — cyrkulacja s→t→s (wartość 1 mimo przepływu 2 na drodze), dwie drogi rozłączne, 2N powiększeń, korekta decyzji wstecz (wartość 2), przepływ 5 i przekrój 5, wykonalna cyrkulacja z dolną granicą 2, zmiana górnej granicy daje przekrój niedopuszczalny 2>1. Wszystkie zweryfikowane bez utożsamiania przepływu z pojemnością.

Niezależna enumeracja przepływów całkowitych w sieciach z granicami dolnymi: 6600 przypadków, 1723 wykonalne, 4877 niewykonalne; porównanie dwóch algorytmów maxflow i pełnego warunku przekrojowego. 5438 par dopuszczalnych przepływów o tym samym bilansie: różnica resztowa, zachowanie pojemności, bilans zero, dokładna rekonstrukcja. PASS. Historia: 1467 małych sieci, 1050 losowych (w tym przeciwne/równoległe łuki), 680 wymiernych, 7 harmonogramów 2N, 661 rozkładów i inwarianty EK/Dinic PASS.

Reader 46 źródeł, 979 etykiet, 796/796 odsyłaczy, zero błędów; strict i context_scan PASS. Lokalny skład 500 stron, 3526184 B, zero ostrzeżeń/overfull/underfull; obejrzano fizyczne strony 162–172 (nowy rysunek 171). Dedykowany odbiór zdalny następuje po commicie. Globalny PDF końcowy odrębnie.

## Odbiór techniczny na ITER6
Źródło b3f2f26c7268426ece4a6e0d6e665a89e6a2c473, blob bd9779335689ebea557ac2f6054963c526df330d. Dedicated CI 51640308212 models 159621066292: wszystkie trzy kroki (nowe modele, stare modele, strict) wykonane, PASS. Canonical 51640308037, notation 51640308048, language 51640308056, scope contract 51640308017, scoped routers 51640308340/51640308604 PASS.
