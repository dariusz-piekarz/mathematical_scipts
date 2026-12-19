# LIE-25 — pierwsza stabilizacja, część 3 (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`, commit źródła 7ff43b91d81f6ede64468016d23b2332a1672565, blob ea3399199936356d087948cc7cd398e89395a12d. Odrębny odczyt grupy 4 po rundzie naprawczej, wiersze 1677–2393 (717 wierszy), 9 dowodów, wszystkie definicje i tekst ciągły. Porównanie zakresu z blobem f5589b63835a269dea8b9bd0a8230c9f08805eb4 (commit cdc18afa816e0265048bacf84131c511290a7494) potwierdza zgodność treści. Nie zaliczono automatycznie odczytu naprawczego.

| Jednostka / zakres | R3 | S3 |
|---|---|---|
| 1677–1709, kontekst | PASS — injektywność na realizacji i transport funkcjonałów, bez symetryzowalności | PASS — rozdzielenie kopii h, generatorów i gradacji, ustalone ciało i zakres |
| 1710–1739, lie:def:kac-moody-root-space i uzasadnienie | PASS — wspólna przestrzeń własna jako przecięcie jąder, wykluczenie zera z korzeni i warunek niezerowości | PASS — lambda w h*, x w g, kwantyfikator po h, zbiór Delta i krotność |
| 1740–1832, lie:thm:kac-moody-root-decomposition | PASS — przeniesienie nawiasu przez pi na dobrze określonych przeciwobrazach, rozdzielenie różnych funkcjonałów w skończonym rozkładzie, przypadek lambda poza Q i lambda=0, skończone składowe, niezerowe generatory proste i transport przez inwolucję | PASS — typy reprezentantów, stopni i przestrzeni wag |
| 1833–1851, dodatnie i ujemne korzenie | PASS — rozłączność znaków poza zerem, symetria i odróżnienie od skończonego układu euklidesowego | PASS — Delta^+, Delta^-, korzenie proste, jawny zakres |
| 1852–1927, lie:thm:kac-moody-center | PASS — centralny element w wadze zero, komutowanie z generatorami wystarcza przez Jacobiego, surjekcja p z niezależności funkcjonałów, wymiar n-r, macierz p ograniczonego do U to A^T (nie A), równość jąder z wymiarów | PASS — n,r odziedziczone z wstępu, U i kolumna c określone, dziedzina i reguła p |
| 1928–1957, lie:def:kac-moody-weyl-group | PASS — s_i odwracalne z a_ii=2, grupa generowana w GL(h*) | PASS — dziedziny s_i,t_i, zmienne i działanie grupowe |
| 1958–2016, lie:prop:kac-moody-simple-reflections | PASS — obie inwolucje, zgodność parowania, hiperpłaszczyzna kowymiaru jeden i znak alpha_i, zachowanie Q w obie strony | PASS — indeksy, przestrzenie i automorfizm grupy addytywnej |
| 2017–2021, ograniczenie założeń | PASS — nie zakłada skończoności W ani dodatniej formy | PASS — odróżnia h* od Q |
| 2022–2076, lie:lem:kac-moody-locally-nilpotent | PASS — indukcja Pascala włącznie z m=0, dla m=p+q-1 jeden czynnik każdego nawiasu znika, zbiór lokalnie zerowanych elementów jest podalgebrą zawierającą X | PASS — algebra a, D i potęgi, p,q,m,k oraz X, lokalna zamiast globalnej nilpotentności |
| 2077–2149, lie:prop:kac-moody-local-exponential | PASS — skończone sumy dla każdego wektora, wspólne ograniczenie dla liniowości, grupowanie według k+l i dwumianowa reguła derywacji, odwrotność przez obliczenie w cyklicznej podprzestrzeni D-niezmienniczej, t=0 również objęte | PASS — t zespolony, argument x i dziedzina, brak topologii i normy |
| 2150–2198, lie:thm:kac-moody-simple-ad-nilpotent | PASS — sprawdzone potęgi na h,e_i,f_i oraz j różnym od i; wykładnik Serre'a dodatni, wniosek na całej algebrze z lematu o generatorach, transport przez omega | PASS — operatory na g, zbiór generatorów, p zależne od x |
| 2199–2309, lie:thm:kac-moody-weyl-automorphisms | PASS — trzy automorfizmy, znaki D(h_i),F(h_i),F(e_i), F^2(e_i) i rozwinięcie R_i(h_i)=-h_i; rozkład h na składową w jądrze alpha_i i wielokrotność h_i, działanie odwrotne na h, oba zawierania przestrzeni wag (także zerowych), brak potrzeby odwracalności A | PASS — D,F,R_i na g, kolejność złożeń, h,lambda i beta, wartości na całej realizacji |
| 2310–2335, lie:cor:kac-moody-weyl-invariance | PASS — niezerowość korzenia po odwracalnym odbiciu, izomorfizm przestrzeni wag, dowolne skończone słowo w generatorach i przypadek pustego słowa; nie zakłada działania W przez R_i na g | PASS — w w W(A), beta w Delta, rozróżnienie odbicia i automorfizmu realizującego |
| 2336–2349, lie:def:kac-moody-real-imaginary-roots | PASS — Delta_re zawarty w Delta dzięki poprzedniemu wnioskowi; dopełnienie | PASS — orbity korzeni prostych i zakres indeksów |
| 2350–2386, lie:cor:kac-moody-real-root-multiplicity | PASS — krotność jeden z krotności korzeni prostych, zachowanie obu podzbiorów przez bijekcje W i zmianę znaku, użycie s_i(alpha_i)=-alpha_i | PASS — beta, w, v i zakres działania |
| 2387–2393, uwaga końcowa | PASS — nie wyciąga nieuprawnionego wniosku o krotności korzeni urojonych ani skończoności Delta | PASS — rozróżnienie typów korzeni |

Wynik: czysty odczyt 16 jednostek i fragmentów oraz 9 dowodów, brak nowych koniecznych poprawek R3/S3 lub DG-01 w tym zakresie. Bez zmiany źródła i przykładów.

## Zależności i kontrola

Odczytano aktualny AGENTS.md, standardy, plan, inwentaryzację i rejestry M/E/kanoniczny. Pięć kontrolowanych zależności zgodnych z poprzednimi raportami:
- LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42 — skończony układ korzeni tylko jako kontrast definicji.
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c — centrum, derywacja, operator dołączony, algebraiczny argument dwumianowy; nie przeniesiono twierdzenia o zbieżności eksponenty skończenie wymiarowej.
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1.
- LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd — metoda rachunku odbić rozszerzona na całą realizację, nie zastosowanie lematu skończonego typu w szerszych hipotezach.
- LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 (szkic).

18/18 różnych celów ref grupy oraz 61/61 całego rozdziału w sześciu kontrolowanych plikach. 45 unikatowych etykiet lokalnych, stos środowisk LaTeX bez błędu. Kontrole na treści GitHub, bez wykonawczego checkoutu; ręczny wariant pilotażu, bez wykonania CLI (w tym sync_code_listings) i P2. Pełny resolver i skan archiwów otwarte, bez CI/PDF, aktywacji, zmian rejestrów i formalnych E3/DG-01/DK-01.

Pierwsza stabilizacja 4/5 grup, 24/30 dowodów, 2393/3468 wierszy, 47 jednostek i fragmentów łącznie. Pełne czyste rundy 0/2. Następnie pierwsza stabilizacja grupy 5 — typ skończony, afiniczny i nieokreślony, forma niezmiennicza, skończoność wymiaru i jądro macierzy afinicznej; kontrola styków i domknięcie rundy. Pokrycie planu materiałowego 25/27, odbiór matematyczny 24/27. Integracja LIE-18–24 odrębnie.
