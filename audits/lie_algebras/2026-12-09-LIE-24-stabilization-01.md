# LIE-24 — pierwsza czysta stabilizacja (09.12.2026)

Właściciel: LIE-owner. Odrębny pełny odczyt po audycie naprawczym na blobie 3734c30e487ae00a694d1b50faf1248debc34ab4 (commit źródłowy 8dcfed796aed67129901ebfe644142ec93f7ff1d). Źródło `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex` pozostaje bez zmian. Odczyt wszystkich 5 grup (1765 wierszy z końcowym znakiem nowej linii), 27 jednostek formalnych, 19 dowodów oraz tekstu ciągłego. Wynik pierwszego odczytu stabilizacyjnego: czysty; nie wykryto nowej koniecznej poprawki. Oceniono poprawność, hipotezy, szczegółowość argumentów, notację, terminologię, R3/S3 oraz cele odsyłaczy. Nie zalicza to drugiego odczytu ani sceptycznego odbioru.

| Jednostka | Wiersz początku | R3 | S3 | Uzasadnienie odczytu |
|---|---:|---|---|---|
| lie:def:graded-lie | 29 | PASS | PASS | Monoid dowolny, warunek sumy prostej i skończony nośnik, zero w każdej składowej; typ nawiasu i ciała we wstępie. |
| lie:def:graded-lie-map | 64 | PASS | PASS | Wspólne K i M z kontekstu sekcji, liniowość, zachowanie nawiasu i stopni. |
| lie:def:graded-lie-ideal | 74 | PASS | PASS | Podprzestrzeń stabilna względem nawiasu z g; jednorodność przez przecięcia. |
| lie:lem:graded-ideal-components | 86 | PASS | PASS | Obie implikacje przez jednoznaczność składowych; poprawiony kwantyfikowany warunek dla skończonego F i z_m. |
| lie:thm:graded-lie-quotient | 111 | PASS | PASS | Surjekcja, podniesienie skończonej relacji, jednorodność ideału i zerowanie składowych, nawias, jedyność, izomorfizm przestrzeni. |
| lie:thm:graded-ideal-generated | 174 | PASS | PASS | Istnienie najmniejszego ideału przez W, indukcja dla iterowanych nawiasów, domknięcie na nawias z dowolnym a, zero i pusty S; poprawiony zapis bez niejawnego [a,W]. |
| lie:def:free-lie | 269 | PASS | PASS | Własność uniwersalna kwantyfikuje h oraz liniowe f, bez zbędnych założeń o j. |
| lie:lem:free-lie-uniqueness | 283 | PASS | PASS | Dwa homomorfizmy i identyczności wynikające z jedyności, zgodność z j. |
| lie:thm:free-lie-tensor | 332 | PASS | PASS | Minimalna podalgebra istnieje; przeciwobraz i(h) pod F zawiera V, PBW daje odwrotność na obrazie; równość homomorfizmów na generujących elementach daje jedyność. |
| lie:def:free-lie-set | 406 | PASS | PASS | Typ X, K^(X) i skończony nośnik jawne; baza e_x, funkcja k_X. |
| lie:cor:free-lie-set-universal | 421 | PASS | PASS | Liniowe przedłużenie z bazy jest jedyne; własność uniwersalna L, przypadek pustego X. |
| lie:thm:free-lie-enveloping | 460 | PASS | PASS | Dwie własności uniwersalne, zgodność na V i L, złożenia identycznościowe, zachowanie jedynki. |
| lie:thm:free-lie-length | 505 | PASS | PASS | Iterowane nawiasy rozpinają L, długości dodają się; poprawka rozpinania L_n przez nawiasy długości n jest uzasadniona przez porównanie składowych, n=0 i V=0. |
| lie:thm:free-lie-multigrading | 559 | PASS | PASS | Monoid wielostopni, jawny nośnik; baza tensorowa bez użycia wniosku PBW, rozkład i dodawanie stopni; poprawione rozpinanie każdej składowej przez nawiasy o ustalonym wielostopniu. |
| lie:def:word-lex-order | 671 | PASS | PASS | Monoid słów, puste słowo, prefiks/sufiks i porządek; poprawione relacje odwrotne, pełny zakres. |
| lie:def:lyndon-word | 776 | PASS | PASS | Właściwe niepuste sufiksy, słowa jednoliterowe; dla pustego alfabetu brak słów Lyndona. |
| lie:lem:lyndon-concatenation | 787 | PASS | PASS | Porównanie uv<v osobno dla prefiksu; uv<vu z v<vu; pełne rozróżnienie pozycji sufiksu. |
| lie:thm:lyndon-factorization | 830 | PASS | PASS | Istnienie z minimalnego sufiksu i indukcji; jednoznaczność ostatniego czynnika i skracania; pusta lista. |
| lie:thm:lyndon-standard-factorization | 902 | PASS | PASS | Minimalny właściwy sufiks Lyndona; faktoryzacja prefiksu i obie sprzeczności, długości umożliwiają rekurencję. |
| lie:def:lyndon-bracketing | 967 | PASS | PASS | Jawna dziedzina w regule, standardowy rozkład jednoznaczny, krótsze czynniki; pusta funkcja. |
| lie:lem:lyndon-triangular | 991 | PASS | PASS | Oba iloczyny: zachowanie wielostopnia i długości, porównania na pierwszej różnej pozycji, uv<vu; współczynnik 1 także w charakterystyce 2. |
| lie:cor:lyndon-independent | 1071 | PASS | PASS | Najmniejszy indeks skończonego nośnika; współczynnik niezerowy nie może się skasować. |
| lie:thm:lyndon-tensor-products | 1098 | PASS | PASS | Jawne k i l_i, P_w oraz przypadek pusty; pierwszy zmieniony czynnik, zstępujące rozpinanie i niezależność; jawne współczynniki lambda_i. |
| lie:thm:lyndon-basis | 1191 | PASS | PASS | Uzupełnienia w skończonych L_n, baza B bez powtórzeń, poprawiony porządek przed użyciem; PBW dla porządku liniowego, nie dobrego; przez Phi iloczyny rozpinają i wykluczają dodatkowy wektor; bazy składowych. |
| lie:thm:witt-product | 1358 | PASS | PASS | Szereg wymiarów i faktoryzacje kodujące wykładniki, skończoność wkładów, stabilizacja współczynników i d=0. |
| lie:thm:witt-dimension | 1446 | PASS | PASS | Reguła iloczynu i odwrotności formalnej, typy F,G,H i N; zgodność obciętych współczynników po tF' i odwróceniu, poprawne odwrócenie Möbiusa w Q, dowolne K. |
| lie:thm:homogeneous-lie-presentation | 1654 | PASS | PASS | Poprawione przeindeksowanie X i E, jednorodność ideału, uniwersalność ilorazu, dobrze określona mapa przez q, zachowanie stopni z rozpinania jednorodnymi nawiasami. |

## Tekst ciągły — pełne zakresy aktualnego źródła

| Zakres | R3 | S3 | Kontrola |
|---|---|---|---|
| 1–258 | PASS | PASS | Wstęp, zakres K, nawias, monoid, homomorfizmy i ideały; filtracja z jawnej gradacji N0, skończony nośnik, dodawanie stopni. |
| 259–658 | PASS | PASS | T(V), A^-, U(h), kanoniczne iota; porównanie z wcześniejszą konstrukcją Serre'a tylko w jej zakresie, alternowanie w dowolnej charakterystyce; jawna Phi i gradacja przeniesiona na U(L). |
| 659–953 | PASS | PASS | W(X) i porządek, dopełnienie symbolem bot, trzy własności porządku, wielostopień i zanurzenie słów do bazy tensorowej; puste przypadki. |
| 954–1319 | PASS | PASS | Kontekst skończonego X, rekurencja i poprawność b, rozpinanie baz bez kołowego użycia wzoru Witta; kolejność PBW. |
| 1320–1591 | PASS | PASS | R[[t]], działania współczynnikowe, szereg wymiarów, d=0/1 i arytmetyka w Q. |
| 1592–1765 | PASS | PASS | Formalne X i baza E, bijekcja X→E, monoidy funkcji o skończonym nośniku, D i przegrupowanie składowych, puste X i R, zgodność z prezentacją Serre'a. |

## Zależności i kontrola statyczna

Porównano 9/9 bezpośrednich zależności z raportem naprawczym: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a, AL-01 c23cdc57f12d5737669fab1ef4cbd558e4bd9424, AL-10 4914539f93225e5a5af56eb6e6d122787408a420, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, AA-15 19bf1b22781d3e440d7963e5824959e8530512a3, TG-10 462033d9e6ffebe738c4367e6ad4f1e801824e26, TR-03 e5b1265c3025b297b1531df5a8dcdbb91837c40e. Odczytano sformułowania wykorzystywanych wyników. Szczególnie: LIE-02 definiuje nawias alternujący nad dowolnym K; LIE-07 przypisuje stopnie alpha_i,-alpha_i,0 i jednorodne relacje; LIE-18 PBW wymaga liniowego porządku bazy, a nie dobrego; AL-01 stosowalne w każdej skończonej składowej, AL-10/11 dowolne wymiary, TG-10 suma po dodatnich dzielnikach, TR-03 odsyłacz tematyczny. Bez zmian zależności.

34 różne etykiety, 19 proof, 62 wystąpienia ref, 34 różne cele ref i 3 kwalifikowane atlasref; wszystkie 37 celów zweryfikowane źródłowo, zrównoważony stos środowisk. Kontrola statyczna nie zastępuje odczytu matematycznego ani pełnego resolvera. Brak CI/PDF/P2 i lokalnych walidatorów, brak formalnego awansu DK-01/DG-01/E3 i zmian manifestów lub rejestrów produkcyjnych; pełny skan archiwów pozostaje otwarty. Brak przykładów w bieżącym szkicu; nie dodano nowych. Pierwsza stabilizacja 27/27; druga i sceptyczny odbiór 0/27. Pokrycie 24/27 napisanych, 23/27 odebranych matematycznie.

Następnie druga niezależna stabilizacja całego LIE-24 na zgodnym blobie, później sceptyczny odbiór. Integracja LIE-18–23 pozostaje osobnym zadaniem.
