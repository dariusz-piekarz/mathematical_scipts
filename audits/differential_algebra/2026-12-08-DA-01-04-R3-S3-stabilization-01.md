# DA-01–04 — pierwszy odczyt stabilizacyjny R3/S3 (z naprawami)

Odczyt zmienionych jednostek na 4cebb5b5ccec6f53cd8918acf97600d185721744, na gałęzi da-r3-s3-01-04-repair-20261208; źródłowy commit korekt 440af2b6d45b14626795c21f97446ea5417526aa, uzupełniony w tym zapisie o definicję N_0. Odczytano AGENTS, DK-01, plan i wpisy historyczne M/E dla 4 rozdziałów. Pełne pokrycie DK-01 i zgodność całego grafu zależności pozostają otwarte. Oceniono poniższe jednostki wraz z bezpośrednim otoczeniem; nie jest to ponowny pełny audyt rachunków.

| Jednostka | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| DA-01 wstęp sekcji o przestępnym dołączaniu | defekt | defekt | Dopisano konstrukcję D na K[t], regułę ilorazu i niezależność reprezentacji; jawne N_0 i współczynniki. |
| aa:lem:primitive-extension-constants | PASS lokalny | defekt | W dowodzie związano b∈K; współczynnik m r_m jest odwracalny w char 0, przypadek m=0 rozpatrzony. |
| aa:lem:exponential-extension-constants | PASS lokalny | defekt | Podano typy m,j,r_j w szeregu Laurenta; warunek m≠0 i u≠0 wystarcza w obu kierunkach. |
| aa:def:elementary-differential-extension | PASS lokalny | PASS lokalny | Wieża podciał, zakres j, r=0 oraz trzy kroki zgodne z definicją; brak nowych stałych osobnym warunkiem. |
| aa:prz:derivative-algebraic-sqrt | PASS lokalny | PASS lokalny | Nierozkładalność i niezerowość alpha uzasadniają iloraz, D przedłużone. |
| aa:prz:logarithmic-extension | PASS lokalny | defekt | Rozdzielono formalny generator i zarodek, zastąpiono błędne „poprzednie twierdzenie” odsyłaczem do śladu i normy. |
| aa:prz:elementary-automorphisms | PASS lokalny | PASS lokalny | Dwa osobne automorfizmy, stałe, odwrotności i grupy zgodne. |
| aa:prz:exponential-extension (nowe pokrycie) | PASS lokalny | defekt | Jawny generator nad K, przedłużenie D i punkt zarodka. |
| DA-02 da:st:differential-localization | PASS lokalny | PASS lokalny | Mianowniki niezerowe, niezależność reprezentanta, addytywność, Leibniz i jedyność zgodne. |
| da:ex:differential-ideal | PASS lokalny | defekt | Określono q', ideał I oraz kwantyfikację a. |
| DA-03 aa:def:liouville-polynomial-part | PASS lokalny | defekt | Niezerowy licznik dla Q≠0, konwencja deg 0, indeksy szeregu i przypadek R=0. |
| aa:lem:liouville-polynomial-parts | PASS lokalny | defekt | Wyjaśniono niezerowość i unormowanie p,q; deg 0 rozstrzyga zerowe pochodne. |
| aa:prz:liouville-norm-sqrt | PASS lokalny | PASS lokalny | D w K i L, stopień 2, norma i współczynnik 1/2 zgodne. |
| aa:prz:liouville-log-step | PASS lokalny | defekt | Nieskasowany jest wyraz t w DV, nie t² w V; poprawiono przedmiot wypowiedzi. |
| DA-04 aa:uw:hyperexponential-obstructions | PASS lokalny | PASS lokalny | t/x jest stałą spoza K_0, h=0 daje nową stałą; kontekst z definicji. |
| aa:tw:hyperexponential-criterion | PASS lokalny | PASS lokalny | Wszystkie hipotezy Liouville'a, porównanie współczynnika t, przypadek s=0; D oraz apostrof jawne. |
| aa:tw:gaussian-nonelementary | PASS lokalny | PASS lokalny | Kryterium z s=1, h=-2x; przeszkoda stopnia, potem lemat o wykładniczej wielomianu dla zarodka. |
| aa:prz:gaussian-erf-value | PASS lokalny | PASS lokalny | Dziedzina R, ciągłość podcałkowej, zbieżność ogona; rachunki historyczne zachowane. |
| aa:prz:sine-integral-dirichlet | PASS lokalny | defekt | Typy i warunki 0<delta<M przed różniczkowaniem. |
| aa:prz:li-ei-definitions | PASS lokalny | defekt | Nazwy lokalnie znormalizowane; jawna różnica od standardowej Ei. |
| DA-04 wstęp sekcji eliptycznej (nowe pokrycie) | PASS lokalny | defekt | Jawne x przestępne, y w rozszerzeniu algebraicznym i przedłużenie D przed użyciem. |
| aa:lem:elliptic-charts | PASS lokalny | PASS lokalny | Stopień 2, nierozkładalność, dwa punkty nad nieskończonością, współrzędne i sklejenie zgodne. |
| aa:tw:elliptic-integral-nonelementary | PASS lokalny w zakresie zmienionego sformułowania | PASS lokalny | C_K=C, y niezerowe, algebraiczny kontekst i zastosowanie Liouville'a; reszta dowodu nie była przedmiotem pełnego odczytu. |

Podsumowanie: 13 jednostek teorii i 10 przykładów, w tym 2 jednostki dodatkowego pokrycia. Lokalny odczyt bez koniecznej poprawki: 7/13 teorii i 4/10 przykładów. Odczyt z korektą: 6/13 teorii i 6/10 przykładów. Dla poprawianych jednostek nie zaliczać pierwszej stabilizacji. Oceny lokalne nie są formalnym odbiorem, zwłaszcza że pełna rewalidacja zależności i pozostałe jednostki rozdziałów nie zostały domknięte. Historyczne rachunki i statusy na starych blobach zachowane. Bez CI, bez odbioru PDF, bez aktualizacji manifestu i rejestrów globalnych. Etykiety zachowane; dodano celowany odsyłacz do istniejącego twierdzenia o śladzie i normie. DA-13 pozostaje odroczony; integracja z ITER6 otwarta.

Następnie: pierwszy czysty odczyt jednostek poprawionych w tym przebiegu, następnie druga stabilizacja jednostek z zachowanym czystym odczytem i sceptyczny odbiór przykładów po uzgodnieniu zależności. Pozostałe pokrycie R3/S3 uzupełniać oddzielnie.
