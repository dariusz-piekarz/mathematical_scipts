# LIE-24 — sceptyczny odbiór teorii (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex`, blob 3734c30e487ae00a694d1b50faf1248debc34ab4, commit źródłowy 8dcfed796aed67129901ebfe644142ec93f7ff1d. Dwa czyste odczyty udokumentowano w cf78ed207f5df45f115de96cf51ac4a5137825fc i 7305026536bf8cc5dcdb4b8c3814c3fb196d43a5. Odrębny sceptyczny odczyt na zgodnym źródle i zależnościach: wszystkie 5 grup, 27 jednostek formalnych, 19 dowodów, tekst ciągły. Przeanalizowano hipotezy, możliwe kontrprzykłady, kolejność logiczną, szczegółowość i R3/S3. Brak koniecznych napraw. Ścieżka teorii 2+1 domknięta na poziomie merytorycznym; nie jest to recenzja ludzka ani formalny awans rejestrów produkcyjnych.

| Jednostka | Wiersz początku | R3 | S3 | Próba podważenia / rozstrzygnięcie |
|---|---:|---|---|---|
| lie:def:graded-lie | 29 | PASS | PASS | Próba monoidu nieskracalnego: zlewanie indeksów sumy nie narusza jednoznaczności składowych wektora. Warunek alternowania i zero każdego stopnia jawne. |
| lie:def:graded-lie-map | 64 | PASS | PASS | Homomorfizm zerowy zachowuje stopnie; nie wymaga się, by obraz niezerowy miał ten sam stopień po ewentualnym wyzerowaniu. Typy i kontekst wspólnego M,K poprawne. |
| lie:def:graded-lie-ideal | 74 | PASS | PASS | Ideał może mieć składowe niebędące ideałami; definicja żąda tylko rozkładu jako podprzestrzeni. Warunek na nawias poprawny. |
| lie:lem:graded-ideal-components | 86 | PASS | PASS | Skończoność rozkładu jest niezbędna i podana; w obu kierunkach nie zakłada się żadnej własności monoidu poza kontekstem. |
| lie:thm:graded-lie-quotient | 111 | PASS | PASS | Nawet gdy q zeruje całą składową, suma obrazów jest prosta dzięki jednorodności jądra. Jedyność gradacji z surjektywności, nie z injektywności. |
| lie:thm:graded-ideal-generated | 174 | PASS | PASS | Dowolnie wielki zbiór S: każda kombinacja i każdy nawias są skończone. Iterowanie od zewnątrz wystarcza do domknięcia ideału, również przy charakterystyce 2. Pusty S uwzględniony. |
| lie:def:free-lie | 269 | PASS | PASS | Uniwersalność nie zakłada w definicji ani injektywności, ani generowania; nie ma błędnego założenia konkluzji. |
| lie:lem:free-lie-uniqueness | 283 | PASS | PASS | Izomorfizm otrzymany z dwóch własności uniwersalnych, a nie z założonej injektywności j. Zgodność z generatorami jest właściwą kategorią jednoznaczności. |
| lie:thm:free-lie-tensor | 332 | PASS | PASS | PBW działa dla dowolnego K i wymiaru; F trafia w obraz iota tylko na L(V), co wystarcza do odwrotności. Nie zakłada się surjektywności iota na całą obwiednią. |
| lie:def:free-lie-set | 406 | PASS | PASS | K^(X) jest sumą prostą kopii K, nie pełnym iloczynem; nośnik i e_x jawne. Dla X pustego definicja sensowna. |
| lie:cor:free-lie-set-universal | 421 | PASS | PASS | Liniowe przedłużenie dowolnej funkcji X→h nie wymaga jej skończonego nośnika, bo argument z K^(X) ma skończony nośnik. Pusta dziedzina daje jedyny homomorfizm. |
| lie:thm:free-lie-enveloping | 460 | PASS | PASS | Phi i Psi uzyskuje się z różnych własności uniwersalnych; sprawdzenie złożeń na generatorach jest uprawnione i nie wymaga wcześniejszego izomorfizmu. |
| lie:thm:free-lie-length | 505 | PASS | PASS | Stopień zero w T(V) nie wchodzi do L(V) przez generowanie V. Zerowy nawias może mieć różne deklarowane długości, co nie narusza rozkładu ani dowodu. Skończony wymiar tylko dla konkluzji wymiarowej. |
| lie:thm:free-lie-multigrading | 559 | PASS | PASS | Nieskończony X dopuszczony; każdy tensor i każda kombinacja skończone. Funkcjonały współrzędnościowe dają bazę niezależnie od PBW. Stopień funkcji zerowej poprawny. |
| lie:def:word-lex-order | 671 | PASS | PASS | Prefiks krótszy jest mniejszy, ale nie wolno w ogólności dopisywać różnych końców; tekst ogranicza ten krok do pierwszej różnej pozycji. Dopełnienie symbolem bot daje przechodniość. |
| lie:def:lyndon-word | 776 | PASS | PASS | Niepusty w i wszystkie właściwe niepuste sufiksy; wyklucza np. powtórzenie jednej litery o długości >1. Pusta rodzina i jednoelementowy alfabet nie dają sprzeczności. |
| lie:lem:lyndon-concatenation | 787 | PASS | PASS | Przypadek u prefiksu v wykorzystuje v<t z Lyndona, nie nieuprawnioną monotoniczność prawego mnożenia. Podział sufiksów na u i v jest wyczerpujący. |
| lie:thm:lyndon-factorization | 830 | PASS | PASS | Minimalny sufiks może być całym słowem, co poprawnie rozstrzyga bazę. Nierówność l_k<v wykluczona przez l_kv jako sufiks. Jedyność z ostatniego czynnika i skracania słowa. |
| lie:thm:lyndon-standard-factorization | 902 | PASS | PASS | Minimalny właściwy sufiks ma mniejszą długość; próby k≥2 i l_k≥v dają odrębne sprzeczności. Nie zakłada się wcześniej twierdzenia o bazie Lyndona. |
| lie:def:lyndon-bracketing | 967 | PASS | PASS | Rekurencja zawsze schodzi po długości i obejmuje wszystkie słowa Lyndona; brak dzielenia w ciele. Pusty alfabet jawny. |
| lie:lem:lyndon-triangular | 991 | PASS | PASS | Rozwinięcia z jednakową długością bloków i współczynnikiem 1; pierwszy zmieniony blok zwiększa słowo. W drugim iloczynie vu>uv, zatem charakterystyka 2 nie kasuje wyrazu w. |
| lie:cor:lyndon-independent | 1071 | PASS | PASS | Minimum istnieje w skończonym nośniku także gdy cały porządek leksykograficzny nie jest dobrym porządkiem; dowód niezależności nie wymaga jednolitego stopnia. |
| lie:thm:lyndon-tensor-products | 1098 | PASS | PASS | Każdy wybór innego bloku daje większe słowo przez równość długości; skończone X^n zapewnia zstępujące rozpinanie. Nie używa się wzoru wymiarowego wolnej algebry. |
| lie:thm:lyndon-basis | 1191 | PASS | PASS | PBW stosowane do uzupełnionej bazy, nie do rodziny jeszcze nieudowodnionej jako baza. Odwrócony porządek dopuszczalny. Dodatkowy wektor dawałby oddzielny jednomian PBW, sprzeczny z rozpinaniem. Stopień zero i pusta baza poprawne. |
| lie:thm:witt-product | 1358 | PASS | PASS | Iloczyn nieskończony nie wymaga analitycznej zbieżności: do stopnia m liczą się tylko n≤m i skończenie wiele wykładników. d=0 i pusty iloczyn obsłużone. |
| lie:thm:witt-dimension | 1446 | PASS | PASS | Przejście do formalnej pochodnej nie traci współczynnika stopnia N, bo mnoży się przez t. Odwrotność zachowuje zgodność do N. Odwrócenie Möbiusa odbywa się w Q, nie w K, więc p|n nie jest wyjątkiem. |
| lie:thm:homogeneous-lie-presentation | 1654 | PASS | PASS | D nie musi być injektywne; przegrupowanie składowych po włóknach zachowuje sumę prostą. Relacje zerowane przez F wymuszają I⊂ker F; jednorodność i stopnie nie zależą od skończoności X ani R. |

## Tekst ciągły

| Zakres | R3 | S3 | Kontrola sceptyczna |
|---|---|---|---|
| 1–258 | PASS | PASS | Alternowanie nad dowolnym K; brak założenia skracalności monoidu. Filtracja z gradacji N0 jest rosnąca i wyczerpująca przez skończony nośnik. |
| 259–658 | PASS | PASS | Własności uniwersalne i typy T(V), U(h), A^-; wcześniejsza konstrukcja Serre'a tylko w jej zakresie, nie przenosi antysymetrii do char 2. Filtracja PBW liczy czynniki z L(V), a przeniesiona gradacja argumenty z V. |
| 659–953 | PASS | PASS | Porządek i przypadek właściwego prefiksu, dopełnienie, wielostopień i zanurzenie słów; pusty alfabet. |
| 954–1319 | PASS | PASS | Rekurencja, trójkątność, skończoność składowych i PBW bez kolistego liczenia wymiarów. |
| 1320–1591 | PASS | PASS | Współczynnikowe działania formalne, dzielenie w Q, przypadki d=0 i d=1. |
| 1592–1765 | PASS | PASS | X jako zbiór formalnych generatorów, E jako baza, D i włókna stopni. Relacje mogą zerować generatory. Puste zbiory i zakres odwołania do Serre'a. |

## Dodatkowa ograniczona diagnostyka kombinatoryczna

W sesji wykonano niezależny skończony test w JavaScript: alfabet {0,...,d-1}, d=0,1,2,3; długości 0–7. Definicję Lyndona testowano przez wszystkie właściwe niepuste sufiksy; faktoryzację obliczano rekurencyjnie przez najmniejszy niepusty sufiks; standardowy rozkład przez najmniejszy właściwy sufiks; rozwinięcia nawiasów przez mnożenie słów i odejmowanie komutatorów nad Z. Liczono współczynniki całkowite oraz sprawdzano wielostopnie. Wynik: 3544 przypadki faktoryzacji i uporządkowanych iloczynów (zliczenia osobno dla każdego d), 550 przypadków nawiasów Lyndona, 544 standardowe rozkłady, 1040 par u<v o łącznej długości ≤7, 28 porównań liczności słów Lyndona ze wzorem Witta (d=0..3,n=1..7). Zero niezgodności. Współczynnik wiodący 1 nad Z pozostaje 1 po redukcji modulo dowolnej liczby pierwszej. Test ograniczony, nie formalizacja ani pełny walidator; nie zastępuje odczytu dowodów. Nie dodano przykładów do rozdziału.

## Zależności i rozliczenie

9/9 bezpośrednich zależności zgodnych z oboma odczytami: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a, AL-01 c23cdc57f12d5737669fab1ef4cbd558e4bd9424, AL-10 4914539f93225e5a5af56eb6e6d122787408a420, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, AA-15 19bf1b22781d3e440d7963e5824959e8530512a3, TG-10 462033d9e6ffebe738c4367e6ad4f1e801824e26, TR-03 e5b1265c3025b297b1531df5a8dcdbb91837c40e. 34 etykiety, 19 proof, 62 wystąpienia ref, 34 różne cele ref + 3 atlasref. Wszystkie cele znalezione w źródłach; stos środowisk zrównoważony. LIE-18 pozostaje zależnością szkicową oczekującą na integrację; nie twierdzimy, że odsyłacz jest już rozwiązany w produkcyjnym PDF. 

Merytoryczny odbiór teorii 2+1 i R3/S3: 27/27; brak przykładów w środowiskach i brak nowych samodzielnych przykładów. Formalne rozliczenie inwentaryzacji E3, DK-01 i DG-01 w rejestrach, aktywacja, pełny resolver, skan archiwów, CI/PDF/P2 pozostają otwarte. Bez zmian źródła i rejestrów produkcyjnych. Lokalny plan: 24/27 napisanych i 24/27 odebranych matematycznie w sensie ścieżki teorii 2+1. Nie mylić z liczbą formalnych DG-01 ani z aktywnym skryptem.

Następnie formalne rozliczenie R3/S3, DK-01/DG-01 i inwentaryzacja E3 bez powtarzania odebranych dowodów; równolegle niezależny przegląd materiałowy LIE-25 (algebry Kaca–Moody'ego) bez oczekiwania na odbiór techniczny LIE-18–24.
