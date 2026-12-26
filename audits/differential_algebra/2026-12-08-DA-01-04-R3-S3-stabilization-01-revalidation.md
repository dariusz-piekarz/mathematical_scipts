# DA-01–04 — rewalidacja pierwszego odczytu i dodatkowe pokrycie DA-01

Odczyt na bdcdecff002902e530d0cf6c7b949264f31f32ca; aktualizacja źródła DA-01 w 9dd83f764c4a0e309e6be7cbe59c7e75cf77cfd5. Odczytano aktualny AGENTS, DK-01, plan lokalny, raport pierwszej stabilizacji oraz migawki rejestrów i inwentaryzacji. Gałąź przygotowawcza; nie przyznano formalnego PASS. Źródła po naprawach: 01: c1730fa42c3a41d93a09b827f6537632b4498308; 02: 77b10e4da0f2489fe19942f9def6588e5922ad5a; 03: 45dbbb33fb3f204d5ca88c4f416226550cf99e45; 04: a05895f544ecd04220ee6bd3e0de4f0fd9c250dd.

## Pierwszy czysty odczyt 12 jednostek poprawionych w poprzednim przebiegu

| Jednostka | R3 | S3 | Podstawa |
|---|---|---|---|
| DA-01 wstęp o przestępnym dołączaniu | PASS lokalny | PASS lokalny | D na wielomianach i ilorazach; równość krzyżowa zapewnia niezależność reprezentacji, przypadek n=0 i wariant wykładniczy. |
| aa:lem:primitive-extension-constants | PASS lokalny | PASS lokalny | b jawnie w K, m=0 wyeliminowane, m r_m niezerowe w char 0, porównanie dwóch współczynników. |
| aa:lem:exponential-extension-constants | PASS lokalny | PASS lokalny | m,j całkowite, r_j∈K, h∈K, m≠0; wzór dotyczy także ujemnych potęg. |
| aa:prz:logarithmic-extension | PASS lokalny | PASS lokalny | formalne dołączenie oraz zarodek w niezerowym punkcie, ślad dla skończonego rozszerzenia i sprzeczność z resztą. |
| aa:prz:exponential-extension | PASS lokalny | PASS lokalny | generator nad K, derywacja, zarodek w x_0, niezerowa norma i ślad jedynki równy stopniowi. |
| DA-02 da:ex:differential-ideal | PASS lokalny | PASS lokalny | ustalono R,D,q oraz q', I i kwantyfikację a,n; x² nie daje ideału radykalnego. |
| DA-03 aa:def:liouville-polynomial-part | PASS lokalny | PASS lokalny | podział z resztą, właściwe funkcje wymierne, jawne indeksy, R=0 i konwencja stopnia. |
| aa:lem:liouville-polynomial-parts | PASS lokalny | PASS lokalny | unormowane niezerowe p,q, również stałe, kontrola stopni dla obu typów D. |
| aa:prz:liouville-log-step | PASS lokalny | PASS lokalny | porównanie współczynnika t w DV, a nie t² w V; poprawne zastosowanie kryterium braku stałych. |
| DA-04 aa:prz:sine-integral-dirichlet | PASS lokalny | PASS lokalny | 0<delta<M, ε>0, dominacja na przedziale, ogony jednostajne także dla ε=0. |
| aa:prz:li-ei-definitions | PASS lokalny | PASS lokalny | jawna lokalna normalizacja funkcji pierwotnych i zakresy definicji, nie utożsamia się ze standardową Ei. |
| DA-04 wstęp sekcji eliptycznej | PASS lokalny | PASS lokalny | x przestępny, y algebraiczny niezerowy, D przedłużone; kryterium przestępne nie ma zastosowania. |

W tym odczycie 6/6 teorii i 6/6 przykładów bez nowych koniecznych korekt w tych jednostkach. Wcześniejszy lokalnie czysty zakres: 7/13 teorii i 4/10 przykładów. Razem lokalne pokrycie pierwszego odczytu 13/13 i 10/10 w pierwotnej partii, z zastrzeżeniem rewalidacji zależności po nowych poprawkach DA-01. Nie jest to pełne DK-01, nie awansowano formalnych statusów. Czyste odczyty odnoszą się do wskazanego stanu przed dodatkowymi naprawami.

## Dodatkowy odczyt DA-01 — zakres poza pierwotną partią

| Jednostka / zakres (wiersze w bdcdecf) | R3 | S3 | Wynik |
|---|---|---|---|
| wstęp 8–15 | PASS | defekt | określono rolę f,F,D. |
| aa:def:differential-field 19–30 | PASS lokalny | PASS lokalny | dziedzina, addytywność, Leibniz, zbiór stałych; dowód podciała bezpośrednio potem. |
| aa:st:differential-field-rules 32–60 | PASS lokalny | defekt | rozdzielono kwantyfikację dla a dowolnego i niezerowego, zdefiniowano K^×. |
| aa:prz:differential-rational-field 62–81 | defekt uzasadnienia istnienia | defekt | dopisano konstrukcję formalnej pochodnej i przedłużenie, x przestępny, apostrof. |
| aa:prz:zero-derivation-and-positive-characteristic 83–95 | PASS lokalny | defekt | p pierwsza, derywacja w dodatniej charakterystyce jako szersza konwencja, alpha w domknięciu i dziedzina przedłużenia. |
| aa:def:differential-extension 97–110 | PASS lokalny | PASS lokalny | rozszerzenie i homomorfizm nad K, warunek stałych. |
| tekst 112–115 | PASS lokalny | defekt | L/K różniczkowe, f∈L. |
| aa:tw:algebraic-derivation-extension 119–181 | PASS lokalny | defekt | jawna formalna pochodna m_alpha względem T. |
| da:st:algebraic-extension-constants 183–201 | PASS lokalny | PASS lokalny | wielomian minimalny, stopień po różniczkowaniu współczynników, rozdzielczość. |
| aa:cor:algebraic-constants 203–217 | PASS lokalny | PASS lokalny | algebraiczna domkniętość C i inkluzje. |
| aa:prz:algebraic-new-constants 234–245 | PASS lokalny | PASS lokalny | Q(i)(x) algebraiczne nad Q(x), stałe z przykładu funkcji wymiernych. |
| wstęp 249–252 | PASS lokalny | PASS lokalny | zakres bazy transcendencji. |
| da:tw:transcendence-basis-derivation 254–306 | PASS lokalny | defekt | delta:K[B]→L i reguła Leibniza względem zanurzenia, formalne pochodne, p^delta i p', v∈E. |
| da:prz:transcendence-basis-derivation 308–323 | PASS lokalny | PASS lokalny | oba wybory D, t-x przestępny, pola stałych. |
| aa:tw:differential-trace-norm 327–373 | PASS lokalny | defekt | wybór domknięcia K zawierającego L. |
| aa:prz:differential-quadratic-trace-norm 375–389 | PASS lokalny | PASS lokalny | jawne dziedziczenie danych poprzedniego przykładu. |
| aa:prz:new-constant-obstruction 506–516 | PASS lokalny | defekt | K, D, generator i przedłużenie na K(t). |
| aa:uw:elementary-versus-liouvillian 620–637 | PASS lokalny | defekt | wskazano wieżę, j, theta_j, u,a. |
| podsumowanie 668–673 | PASS lokalny | PASS lokalny | opis zakresu, bez nowej konstrukcji. |

17 lokalnych zamian tylko w DA-01; zachowano etykiety, dodano odsyłacz do istniejącej definicji. W nowym zakresie jednostki naprawione wymagają odpowiedniej stabilizacji 2+1 lub 1+1. Nie powtarzano historycznych rachunków. Zmiany w twierdzeniu o bazie transcendencji oraz w przykładzie ciała funkcji wymiernych wymagają uzgodnienia zależnych jednostek przed zaliczeniem całego rozdziału. DA-02–04 poza pierwotną partią wymagają dalszego pokrycia. Nie uruchamiano CI, nie kompilowano PDF, nie aktualizowano manifestu ani rejestrów globalnych; integracja z ITER6 i techniczny DA-13 nadal otwarte.

Następnie: stabilizacja nowych napraw DA-01 i uzgodnienie zależności pierwotnego zakresu, potem dodatkowe pokrycie DA-02.
