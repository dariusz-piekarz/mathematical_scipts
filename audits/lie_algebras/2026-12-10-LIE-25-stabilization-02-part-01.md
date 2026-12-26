# LIE-25 — druga stabilizacja, część 1 (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`, commit źródła 7ff43b91d81f6ede64468016d23b2332a1672565, blob ea3399199936356d087948cc7cd398e89395a12d. Odrębny odczyt grup 1–2 po zapisaniu domknięcia pierwszej rundy (plan commit 6e4deccd126a604c40bb05d46c7499e031aa40b0). Zakres 1–984, 9 dowodów, wszystkie definicje i tekst ciągły. Nie zaliczono automatycznie pierwszego odczytu.

| Jednostka / zakres | R3 | S3 |
|---|---|---|
| 1–31, wstęp | PASS — GCM dowolnego dodatniego stopnia, brak symetryzowalności i nierozkładalności | PASS — C,n,I,A,r i dziedzina odwzorowania macierzy |
| 32–60, lie:def:cartan-realization | PASS — dwie niezależne rodziny, wymiar i warunki zgodności izomorfizmu | PASS — przestrzeń h, funkcjonały w h*, indeksy i typ T |
| 61–65, motywacja minimalności | PASS — zapowiada dolne ograniczenie, nie zakłada go | PASS — jednoznaczne odniesienie do realizacji |
| 66–115, lie:lem:cartan-realization-dimension | PASS — macierz ograniczenia A (nie A^T), n-r jako wymiar jądra, anihilator o wymiarze m-n, inkluzja daje dolną granicę | PASS — U,L,R,U*, baza dualna i U^circ oraz m określone |
| 116–172, lie:thm:cartan-realization-exists | PASS — dopełnienie przestrzeni wierszy zapewnia niezależność kolumn, k=0 uwzględnione, współrzędne funkcjonałów i niezależność, minimalność z lematu | PASS — k,B,M, h, baza i kolumna współczynników |
| 173–269, lie:thm:cartan-realization-unique | PASS — p,p' surjektywne przez niezależność funkcjonałów, p' T_0=p na U; macierz ograniczenia p jest A^T, jądra w U/U'; podniesienia dopełnienia dają bazy obu przestrzeni, także k=0; T zachowuje oba rodzaje danych | PASS — p,p',U,U',T_0,W,D,d_s,z_s,T z określonymi typami |
| 270–280, uwaga | PASS — istnienie izomorfizmu odróżnione od jednoznaczności, dla pełnego rzędu wymuszony na bazie | PASS — zakres r=n i r<n |
| 281–320, lie:def:kac-moody-root-lattice i komentarz | PASS — wysokość dobrze określona, Z^n izomorficzna z Q, monoid zawiera zero i znaki przecinają się w zerze | PASS — Q w h*, Q_+, N_0, ht i -Q_+ |
| 321–336, kontekst | PASS — nie utożsamia jeszcze obrazu h z h, nie nakłada relacji Serre'a | PASS — dziedziczenie A,I, realizacji i Q, nieskończony wymiar dopuszczony |
| 337–379, lie:def:kac-moody-preliminary | PASS — wolna algebra na V, ideał czterech rodzin relacji, iloraz bez zakładania niezerowości klas | PASS — V^±, formalne generatory, q i iota, delta Kroneckera |
| 381–393, komentarz | PASS — przecięcie niepustej rodziny ideałów, niezależność od bazy h | PASS — zakres odsyłacza do relacji Serre'a |
| 394–475, lie:prop:kac-moody-preliminary-universal | PASS — dane wyznaczają mapę liniową i homomorfizm, jądro zawiera J, faktoryzacja; jednorodność również dla i≠j, delta_ij=0, stopnie z addytywnej grupy Q | PASS — H,E_i,F_i,rho, baza X, gradacja i zakres stopni |
| 476–520, lie:prop:kac-moody-sign-involution | PASS — sprawdzono wszystkie cztery rodziny, znak w nawiasie mieszanym i omega^2=id, równość składowych z dwóch zawierań | PASS — typ automorfizmu i wartości na generatorach |
| 521–532, kontekst podalgebr | PASS — najmniejsze podalgebry i abelowość obrazu, transport przez omega | PASS — n^± i H_0 jako obraz, bez założenia zanurzenia |
| 533–650, lie:thm:kac-moody-preliminary-triangular | PASS — indukcja dla H_0 i generatorów dodatnich na ujemnych nawiasach; normalizator S zamknięty przez Jacobiego; S zawiera generatory, rozłączność nośników daje sumę prostą i wszystkie składowe | PASS — długość nawiasu, S,N, stopnie i zakres użycia metody skończonej |
| 651–658, przejście | PASS — rozkład dotyczy obrazu, dalszy dowód injektywności niezależny | PASS — wskazane cele konstrukcji |
| 659–794, lie:thm:kac-moody-preliminary-tensor-module | PASS — rekurencja na jednoznacznym rozkładzie słów, usuwanie jednej litery, wszystkie komutatory na bazie, liniowość H i rozszerzenie, bez relacji Serre'a | PASS — W,T(W), lambda, nu, operatory na T(W), przypadek słowa pustego |
| 795–896, lie:thm:kac-moody-preliminary-free-parts i utożsamienie | PASS — funkcjonały oddzielają h, lewe mnożenie wierne z wartości na 1, zgodność homomorfizmu przez generator, transport z V^- i omega; utożsamienie po dowodzie | PASS — L_a, phi, przestrzenie V^±, W i T(W)^-, zachowanie funkcjonałów |
| 897–984, lie:cor:kac-moody-preliminary-weights | PASS — indukcja Jacobiego i rozpinanie składowych, rozdzielenie wag daje odwrotne zawieranie; wolna część i wielostopnie odpowiadają jednoznacznie stopniom Q, wymiar ograniczony przez n^m, proste generatory niezerowe, znak przez omega | PASS — beta,gamma,m,m_i i przestrzenie tensorowe określone |

Wynik: czysty drugi odczyt 19 jednostek i fragmentów oraz 9 dowodów, bez koniecznych nowych poprawek R3/S3 lub DG-01 w tym zakresie. Źródło niezmienione.

Pięć kontrolowanych zależności zgodnych z pierwszą rundą: LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42, LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1, LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd, LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 (szkic). LIE-07 użyty jako metoda, nie przeniesienie tezy skończonej do dowolnej GCM; LIE-24: wolność, gradacja i jednorodne prezentacje. 20/20 różnych celów ref partii, 61/61 całego rozdziału w kontrolowanych plikach, 45 unikatowych etykiet, stos środowisk PASS. Brak wykonawczego checkoutu; ręczny odczyt, nie CLI/P2, pełny resolver, skan archiwów i CI/PDF otwarte. Bez aktywacji i zmian formalnych rejestrów.

Druga stabilizacja: 2/5 grup, 9/30 dowodów, 984/3468 wierszy. Pełne czyste rundy 1/2. Następnie odrębny drugi odczyt grupy 3 — jednorodność ideałów, iloraz i relacje Serre'a. Pokrycie materiałowe 25/27, odbiór matematyczny 24/27.
