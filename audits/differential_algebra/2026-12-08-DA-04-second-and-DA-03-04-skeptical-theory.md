# DA-04 — drugi czysty odczyt; DA-03–04 — sceptyczny odbiór teorii

Stan odczytu e1492091dd5ee4463dfb05f6bd9bc77ecae8adf3; gałąź da-r3-s3-01-04-repair-20261208. Bloby: 01: 514cb2133ee72baa5a64d9fa89b1173a8512949a; 02: d6e54d234be6b40d971b64cdc09662ce69fe6ed6; 03: 0c384503e9fa064088a23385c84a22a188a3118b; 04: b9becc9072d02e0b0c46b2510b1955f412fc8df1. Odczytano AGENTS, DK-01, plan i rejestry. Porównano rozdziały na ITER6 49f43777722c5c68619196711d0df115abe3cc8c: wszystkie cztery DA zachowały wyjściowe bloby; zależności AA-09/11/12 i TG-01/04 zgodne z poprzednimi dowodami. Nie zmieniano TeX.

## DA-04 — drugi czysty odczyt ostatnich sześciu jednostek

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| aa:lem:exp-polynomial-constant-field | PASS lokalny | PASS lokalny | p niestały, rozkład funkcji wymiernej, norma i zerowa część wielomianowa |
| aa:tw:hyperexponential-criterion | PASS lokalny | PASS lokalny | postać Liouville'a, N=0, współczynnik r, przestępność t |
| aa:tw:laurent-hyperexp-criterion | PASS lokalny | PASS lokalny | k dodatnie i ujemne, w=t^-1, zachowanie ciała i stałych, s_0 |
| aa:lem:elliptic-charts | PASS lokalny | PASS lokalny | nierozkładalność, trzy typy współrzędnych, niestały x i zanurzenia K |
| aa:tw:elliptic-integral-nonelementary | PASS lokalny | PASS lokalny | typy, eliminacja części dokładnej i logarytmicznej, przypadki puste |
| aa:uw:elliptic-residue-warning | PASS lokalny | PASS lokalny | całkowite rzędy i liniowo niezależna baza nad Q |

6/6 bez zmian na tym samym blobie co poprzedni czysty odczyt. Łącznie 20/20 jednostek teorii DA-04 po drugiej stabilizacji.

## DA-03 — odrębny sceptyczny odbiór

Odczyt całego pliku na blobie 0c384503e9fa064088a23385c84a22a188a3118b, odrębny od rewalidacji. Zależności DA-01 zachowują wcześniej odebrany blob; hipotezy sprawdzono przy użyciu.

| Jednostka | R3 | S3 | Próba sceptyczna |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | zakres kryterium, nie twierdzenie o dowolnych pierwotnych |
| aa:def:liouville-form | PASS lokalny | PASS lokalny | n=0, niezerowe u_j, c_j w ciele stałych |
| tekst o lokalnych logarytmach | PASS lokalny | PASS lokalny | wspólny dysk bez biegunów i zer; brak nowych stałych pozostaje osobnym warunkiem |
| aa:def:liouville-polynomial-part i uzasadnienie | PASS lokalny | PASS lokalny | dowolne ciało F, t przestępne, Q=0, jednoznaczność i F-liniowość |
| aa:lem:liouville-polynomial-parts | PASS lokalny | PASS lokalny | a=0, h=0, d=0, moniczność, DQ może być zerowe |
| aa:uw:liouville-negative-powers | PASS lokalny | PASS lokalny | ujemne wykładniki dla h≠0; ograniczenie do części wielomianowej |
| wstęp schodzenia | PASS lokalny | PASS lokalny | trzy dopuszczalne typy rozszerzeń |
| aa:lem:liouville-algebraic-descent | PASS lokalny | PASS lokalny | nie wymaga normalności ani C_L=C_F, ale c_j∈C_F; ślad, norma, d odwracalne |
| aa:lem:liouville-log-descent | PASS lokalny | PASS lokalny | m=0,1,≥2; rząd nieobecny, gdy P=0; C_L=C_F kluczowe |
| aa:lem:liouville-exp-descent | PASS lokalny | PASS lokalny | p_k t^k niezerowe dla p_k≠0, k>0, A stałe |
| aa:tw:liouville-elementary-integration | PASS lokalny | PASS lokalny | wieża pusta, krok trywialny, pokrywające się typy generatorów, zgodność stałych |
| aa:uw:liouville-scope | PASS lokalny | PASS lokalny | brak domkniętości algebraicznej C nie znosi warunku braku nowych stałych |
| tekst końcowy | PASS lokalny | PASS lokalny | kryterium strukturalne nie jest samo algorytmem |

13/13 bez zmian. W szczególności sprawdzono, że ślad i normę stosuje się do skończonych rozszerzeń algebraicznych, a w kroku przestępnym nie przyjmuje się istnienia dowolnej pierwotnej. Lokalny odbiór teorii 2+1 DA-03 zakończony.

## DA-04 — odrębny sceptyczny odbiór

Odczyt całego pliku (1080 wierszy) na blobie b9becc9072d02e0b0c46b2510b1955f412fc8df1, po odrębnej rewalidacji sześciu jednostek. Zależności DA-01/03: ślad i norma, stałe, definicja elementarności, postać Liouville'a, części wielomianowe. W szczególności aktualny lemat DA-03 obejmuje zerowe części logarytmiczne.

| Jednostka | R3 | S3 | Próba sceptyczna |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | f∈K, brak nowych stałych, zakres twierdzenia Liouville'a |
| lokalna interpretacja | PASS lokalny | PASS lokalny | punkt regularny, gałęzie lokalne, ciało bazowe zawiera C |
| aa:def:hyperexponential | PASS lokalny | PASS lokalny | t≠0, L/F, przestępność i stałe jako dodatkowe hipotezy kryteriów |
| aa:lem:exp-polynomial-constant-field | PASS lokalny | PASS lokalny | p niestały, p'≠0, u stałe, norma niezerowa, dowolny punkt |
| aa:uw:hyperexponential-obstructions | PASS lokalny | PASS lokalny | h=0 i h=1/x, przypadek t algebraiczny |
| aa:tw:hyperexponential-criterion | PASS lokalny | PASS lokalny | s=0, N=0, r=0, wyłącznie części wielomianowe |
| aa:tw:laurent-hyperexp-criterion | PASS lokalny | PASS lokalny | S puste, k=0, k<0, w=t^-1, addytywność części dokładnej |
| aa:lem:simple-pole-obstruction | PASS lokalny | PASS lokalny | h regularne, r regularne lub biegunowe, brak kasowania najwyższej potęgi |
| aa:lem:polynomial-degree-obstruction | PASS lokalny | PASS lokalny | r=0 i s≠0, d=0, stopień h≥1 |
| aa:uw:pole-obstruction-edge | PASS lokalny | PASS lokalny | regularność h nie jest zbędna |
| aa:tw:gaussian-nonelementary | PASS lokalny | PASS lokalny | t przestępne, s=1, stopnie, przejście do zarodków |
| aa:tw:sine-integral-nonelementary | PASS lokalny | PASS lokalny | sin x/x regularne w 0, t i t^-1 zależne, przeszkoda w równaniu wymiernym |
| aa:tw:logarithmic-integral-nonelementary | PASS lokalny | PASS lokalny | I bez osobliwości, log I bez zera, składanie z exp |
| wstęp eliptyczny | PASS lokalny | PASS lokalny | y≠0 jako element ciała, algebraiczność wyłącza kryterium przestępne |
| aa:lem:elliptic-charts | PASS lokalny | PASS lokalny | dwa punkty w nieskończoności, rozgałęzienie rzędu 2, niestałość x i zanurzenia do lokalnych zarodków |
| aa:lem:elliptic-no-poles | PASS lokalny | PASS lokalny | rozdzielenie A i By przez inwolucję, brak biegunów przy rozgałęzieniu i w nieskończoności |
| aa:lem:elliptic-regular-form | PASS lokalny | PASS lokalny | w każdej z trzech współrzędnych współczynnik holomorficzny i niezerowy |
| aa:tw:elliptic-integral-nonelementary | PASS lokalny | PASS lokalny | dv ma wyższy biegun niż dlog, N=0, niezależność bazy nad Q, całkowite wykładniki U_nu, lokalna realizacja |
| aa:uw:elliptic-residue-warning | PASS lokalny | PASS lokalny | zerowe residua same nie wystarczają |
| podsumowanie | PASS lokalny | PASS lokalny | odrębność obu przeszkód |

20/20 bez zmian. Wszystkie 63 jednostki teorii DA-01–04 mają lokalną ścieżkę 2+1 udokumentowaną w kolejnych raportach. Przykłady odczytano kontekstowo, nie zaliczano odrębnego odbioru 1+1. Kolejka przykładów obejmuje 10+6+6+5=27 środowisk; należy potwierdzić pokrycie na aktualnych źródłach i historyczne dowody rachunków, w tym zgłoszoną korektę przypadku zerowej pochodnej logarytmicznej w DA-01. Nie powtarzano historycznych rachunków. Nie nadano formalnych statusów DK-01/E3/DG-01. Dalsza rewalidacja zależności, manifest, CI/PDF, rejestry, integracja i DA-13 pozostają otwarte.
