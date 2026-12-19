# LIE-25 — pierwsza stabilizacja, część 4 i domknięcie rundy (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`, commit źródła 7ff43b91d81f6ede64468016d23b2332a1672565, blob ea3399199936356d087948cc7cd398e89395a12d. Odrębny odczyt grupy 5 po rundzie naprawczej, wiersze 2394–3468 (1075 wierszy), 6 dowodów, wszystkie definicje i tekst ciągły. Ten sam blob co w końcowym raporcie naprawczym. Nie zaliczono automatycznie odczytu naprawczego.

| Jednostka / zakres | R3 | S3 |
|---|---|---|
| 2394–2431, kontekst | PASS — hipotezy symetryzowalności i nierozkładalności nie narzucone całej sekcji, symetria zer zapewnia graf nieskierowany | PASS — A,n,r,I,g,Q,Delta,D i graf określone, zakres lokalnych hipotez jawny |
| 2432–2471, lie:lem:kac-moody-symmetrizer-unique | PASS — dzielenie przez niezerowe wpisy na krawędzi, spójność i przypadek n=1, dodatnie skalowanie zachowuje jądro i znak formy | PASS — D,D',c i indeksy, dodatniość jawna |
| 2472–2499, lie:def:kac-moody-matrix-types | PASS — rozróżnienie dodatnio określonej, osobliwej półokreślonej i nieokreślonej formy | PASS — B, kolumny rzeczywiste, jądro jako jądro odwzorowania |
| 2500–2534, komentarz o trójpodziale | PASS — niezależność od D, wyczerpanie przez diagonalizację, dodatnia wartość na wektorze bazowym, nie przenosi trójpodziału na niesymetryzowalne ani rozkładalne | PASS — jawne ograniczenie kontekstu |
| 2535–2545, V_R | PASS — niezależność bazy nad C implikuje niezależność nad R, zawieranie Q i Delta | PASS — rzeczywista podprzestrzeń h*, także dla niesymetryzowalnej A |
| 2546–2613, lie:prop:kac-moody-symmetric-form | PASS — jednoznaczne dwuliniowe przedłużenie, symetria DA, mianownik 2d_i>0, współczynnik odbicia v(h_i), rachunek niezmienniczości i bijektywność działania | PASS — dziedzina, przeciwdziedzina, D, indeksy i parametry formy |
| 2614–2628, komentarz o formie | PASS — dodatnia długość kwadratowa korzeni rzeczywistych, jądro formy rozłączne z nimi; brak założenia dodatniej określoności | PASS — definicja jądra i rozróżnienie formy od iloczynu skalarnego |
| 2629–2858, lie:thm:kac-moody-finite-dimension | PASS — dodatni iloczyn daje indeks o dodatnim współczynniku i parowaniu, odbicie zachowuje znak przy co najmniej dwóch niezerowych współczynnikach i zmniejsza wysokość; wielokrotność pojedynczego korzenia prostego nie jest korzeniem (alternowanie i gradacja wolnej algebry); zakończenie indukcji, ograniczenie całkowitych współczynników przez najmniejszą wartość własną; skończona suma skończenie wymiarowych składowych i odwrotny argument o niezależności; dla ogólnej GCM skończoność Delta daje skończony obraz W na V_R przez wierną permutację bazy korzeni, uśredniony iloczyn skalarny i macierz Grama DA, bez zakładania symetryzowalności | PASS — wysokość, m_i, b, norma, c, G jako grupa ograniczeń (nie utożsamienie z W), oba iloczyny skalarne i symetryzator |
| 2859–3127, lie:thm:kac-moody-finite-serre-agreement | PASS — odwracalność A i baza h_i, dodatnia określoność bloków, realizacja skończonego układu korzeni z klasyfikacji, ortogonalna suma sprawdza wszystkie warunki układu i bazy; zgodne prezentacje przez dwa homomorfizmy z właściwymi relacjami, złożenia identyczne na generatorach; w półprostej algebrze niezerowy ideał przecina niezerowe H_l dzięki prostocie i zerowemu centrum składnika; jądro sigma przecina obraz realizacji trywialnie, transport przez izomorfizm daje injektywność | PASS — rozróżnienie trzech algebr i kopii h, typy L,psi,phi,q_S,sigma, indeksacja bloków, hipotezy twierdzeń skończonego typu |
| 3128–3141, komentarz | PASS — prostota przy nierozkładalności, równość j=r tylko w typie skończonym bez Gabbera–Kaca | PASS — zakres i odsyłacze |
| 3142–3338, lie:thm:kac-moody-affine-kernel | PASS — osobliwość i półokreśloność B, n=1 wykluczone; wartości bezwzględne nie zwiększają formy, diagonalizacja daje równoważność zerowania z jądrem; spójność propaguje zerową współrzędną, stąd dodatni wektor i jednowymiarowość; rzędy nad Q,R,C zgodne przez minory; wymierny wektor, wspólny mianownik i NWD dają dodatni pierwotny wektor; tożsamość Bezouta daje całkowitość mnożnika i jednoznaczność | PASS — rozróżnienie jąder nad ciałami i podgrupy całkowitej, kolumny, indeksy i dziedziny |
| 3339–3429, lie:cor:kac-moody-affine-null-lattice | PASS — delta niezerowa z niezależności alpha_i, Aa=0 daje zerowe wartości i ustalenie przez W, całkowite jądro daje Z delta, symetria DA daje jądro formy R delta; wymiar algebry nieskończony, realizacja n+1 i centrum 1 z wcześniejszych wyników | PASS — a,delta,D, forma, R delta i Z delta określone; delta nie zadeklarowana jako korzeń |
| 3430–3456, komentarz | PASS — delta niezerowy funkcjonał zanikający na rozpiętości h_i, centrum po drugiej stronie parowania, rozróżnienie A i A^T; brak twierdzenia o przynależności delta do Delta | PASS — typy i przynależność do h*, h i Q jawne |
| 3457–3468, typ nieokreślony | PASS — nieskończoność z kryterium skończonego wymiaru, brak wnioskowania o jądrze z nieokreśloności | PASS — ograniczenie do symetryzowalnych nierozkładalnych |

Wynik: czysty odczyt 14 jednostek i fragmentów oraz 6 dowodów. Brak nowych koniecznych poprawek R3/S3 lub DG-01 w tym zakresie. Bez zmiany źródła i przykładów.

## Styki i domknięcie pierwszej rundy

- 323/324: krata Q z niezależnymi funkcjonałami przechodzi do gradacji algebry wstępnej; nie zakłada się istnienia algebry przed jej konstrukcją.
- 984/985: po rozkładzie trójkątnym i dowodzie zanurzenia realizacji można użyć wag do wykazania jednorodności ideałów i r.
- 1676/1677: relacje Serre'a już dowiedzione w g(A), bez utożsamienia obu ilorazów; transport funkcjonałów i generatorów przez pi do g(A) jawny.
- 2393/2394: działanie W i krotności korzeni uzyskane dla dowolnej GCM; symetryzowalność wprowadzana lokalnie dla formy, a nie w dowodzie odwrotnej implikacji kryterium skończoności.
- Wszystkie wcześniejsze raporty stabilizacji przypięte do identycznego źródła: część 1 (blob raportu ee060134f7776f65370e4591d84e1ecde1bb6543, 1–984, 9 dowodów), część 2 (cdac64fd2c4a9f67227a36c777c600535efbfa8f, 985–1676, 6), część 3 (99728e0d9e77a7d64cbe1790513266b978cc9a92, 1677–2393, 9) oraz niniejsza część 4 (2394–3468, 6). Zakresy bez luk i nakładania. Bez ponawiania poprzednich odczytów; sprawdzono ich zgodność i styki.

## Zależności i kontrola

Odczytano aktualny AGENTS.md, standardy, plan, inwentaryzację i rejestry M/E/kanoniczny. Pięć kontrolowanych zależności zgodnych:
- LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42 — GCM, typ skończony również rozkładalny, klasyfikacja i realizacje układów korzeni.
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c.
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1 — rozkład na proste ideały, właściwe hipotezy.
- LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd — prezentacja Serre'a i istnienie algebry skończonej, zgodna konwencja macierzy.
- LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 — gradacja wielostopniowa wolnej algebry Liego (szkic).

22/22 różnych celów ref grupy, 61/61 całego rozdziału w sześciu kontrolowanych plikach. 45 unikatowych etykiet lokalnych, stos środowisk LaTeX bez błędu. Kontrole na treści GitHub, brak wykonawczego checkoutu; ręczny wariant pilotażu, bez CLI (w tym sync_code_listings) i P2. Pełny resolver i skan archiwów otwarte, bez CI/PDF, aktywacji, zmian rejestrów i formalnych E3/DG-01/DK-01.

Pierwsza pełna czysta stabilizacja: 5/5 grup, 30/30 dowodów, 3468/3468 wierszy, 61 jednostek i fragmentów łącznie, styki 4/4. Pełne czyste rundy 1/2. Druga stabilizacja i sceptyczny odbiór otwarte. Pokrycie planu materiałowego 25/27, odbiór matematyczny 24/27. Następnie odrębna druga stabilizacja grup 1–2 na aktualnym blobie, potem grupy 3–5 i sceptyczny odbiór. Integracja LIE-18–24 odrębnie.
