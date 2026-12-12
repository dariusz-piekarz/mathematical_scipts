# LIE-21 — pełny audyt naprawczy (09.12.2026)

Właściciel LIE-owner. Zakres: całość szkicu drafts/pl/lie_algebras/21-twierdzenie-ado.tex, wejście 9010e2af5daf479fceaea36fcf3318f9bbe99974 (600 wierszy), naprawy e98ce4814372d7b16d06bfa69378c2d1438600f4 i 68886a02705c49d63180ec85bd80bc8df2a53611, aktualny odczytany blob 30750381649f75e60a4021df88bd50b8494d25b1 (598 wierszy). Odczyt wszystkich pięciu sekcji i 12 dowodów, tekstu ciągłego, definicji, hipotez, typów i przypadków brzegowych. Nie stwierdzono błędu wymagającego zmiany zasadniczego argumentu Ado; konieczne naprawy kontekstu, uzasadnień i terminologii wykonano (25 lokalnych zamian w pierwszym commicie i 3 w drugim; nie są to 28 niezależnych defektów). Zachowano wszystkie 14 etykiet.

## Zależności

Cztery zależności z planu zachowane: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-03 62c47b460862349d6fae32fa07697839883cb791, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a, LIE-20 874dc9a53b47c5ff7da00e20798862e61823222a. Dodano jawny odsyłacz do AL-10 (chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex, aktualny blob 4914539f93225e5a5af56eb6e6d122787408a420, thm:lin10-wielokrotny); sprawdzono jego hipotezy i konkluzję, nie polegano na starszym blobie inwentaryzacji. Nie zmieniano zależności. Weryfikacja 28/28 różnych celów ref w sześciu odczytanych źródłach, brak lokalnych kolizji etykiet, stos środowisk zrównoważony, brak trafień w celowanym skanie zakazanych form. Nie jest to globalny resolver ani wykonawczy test terminologii.

## Pokrycie jednostkowe R3/S3

Zakresy odnoszą się do aktualnego blobu; PASS oznacza lokalną ocenę po wskazanych poprawkach w ramach audytu naprawczego, nie zaliczenie odrębnej stabilizacji. Tabela grupuje 32 jednostki (łącznie z istotnym tekstem ciągłym). Wszystkie 12 środowisk dowodu oceniono wraz z odpowiadającymi sformułowaniami.

| Zakres/jednostka | R3 | S3 | Uzasadnienie, naprawa |
|---|---|---|---|
| 1–6, motywacja | PASS | PASS po naprawie | Odsyłacz do wiernej reprezentacji przed pierwszym użyciem; wspólne ciało. |
| 7–17, kontekst | PASS | PASS po naprawie | Jawny typ g i V, End, gl, centrum, ad; jądro z LIE-02. |
| lie:lem:ado-center, 18–47 | PASS | PASS | Nawias składowych, jądro jako przecięcie, wymiar, g=0; nie wymaga V niezerowej. |
| 48–50, synteza | PASS | PASS po naprawie | Jawny zakres g i ograniczenie reprezentacji, nie przestrzeni. |
| 51–63, dolny szereg | PASS | PASS | Indeksy, rozpiętość nawiasów, klasa c=0, inkluzja z LIE-02. |
| lie:lem:ado-weight-basis, 64–89 | PASS | PASS | Dopełnienia istnieją, suma prosta, wagi maksymalne, współczynniki zerowe przy wadze ponad c. |
| 90–97, kontekst PBW | PASS | PASS po naprawie | Jawny zakres n niezerowej, d, baza, wagi, U, kanoniczne zanurzenie, wielowskaźnik. |
| lie:def:ado-weight, 98–111 | PASS | PASS | Waga słowa, nie dowolnego elementu U; puste słowo, J_0. |
| lie:lem:ado-weight-multiplication, 112–132 | PASS po naprawie | PASS po naprawie | Zdefiniowano iloczyn podprzestrzeni przed użyciem; uzasadniono istnienie odwróconej pary i zmianę liczby inwersji; wagi nie maleją, indukcja dobrze ufundowana. |
| lie:prop:ado-weight-quotient, 133–161 | PASS | PASS | Dwustronność z p=0 lub q=0, właściwość przez 1, rozłączne podrodziny PBW, skończona baza. |
| lie:thm:ado-nilpotent, 162–204 | PASS | PASS po naprawie | Osobno n=0, odtworzono lokalne ustalenia U,J_s,q_N w gałęzi niezerowej; regularne działanie, wierność przez 1 i J_1^N zawarte w J_N. |
| 205–207, synteza | PASS | PASS po naprawie | Jawne odniesienie do twierdzenia, ustalone N>c. |
| 208–211, nowy kontekst | PASS | PASS po naprawie | n dowolny ideał a, nie przenosi się założenie nilpotentności z sekcji 2; potęgi podprzestrzeni w U. |
| lie:lem:ado-generated-ideal, 212–242 | PASS | PASS | Indukcja na słowach, prawa i lewa stabilność, H^s=n^s U w obie strony; n=0 także. |
| 243–245, derywacje | PASS | PASS | Definicja derywacji łącznej, typ i reguła Leibniza. |
| lie:lem:ado-extend-derivation, 246–285 | PASS po naprawie | PASS po naprawie | Jawne indeksy i typ mapy tensorowej; wieloliniowość i odsyłacz AL-10 z hipotezami, zachowanie ideału relacji, zejście do ilorazu, jedyność, obraz w H. |
| 286–288, motywacja | PASS | PASS | Nowa przestrzeń, nie przedłużenie tej samej reprezentacji. |
| lie:lem:ado-extension, teza 289–306 | PASS | PASS po naprawie | Rozkład wektorowy, h podalgebra, a ideał, n ideał a; jawny sens nawiasu podprzestrzeni, k dodatnie i V niezerowa. |
| Krok 1, 307–333 | PASS | PASS po naprawie | H^k zerowane, obrazy potęg, J zawarte w ker pi, J właściwy, przecięcie zerowe; definicja potęg operatorów przed użyciem. |
| Krok 2, 334–358 | PASS | PASS po naprawie | Jawny zakres a niezerowej ograniczony do tego kroku, a=0 zakończone; formalna zmienna t i ewaluacja przed użyciem, terminologia zależności liniowej; wielomiany moniczne, redukcja wewnątrz bloków bez przestawiania. |
| Krok 3, 359–388 | PASS po naprawie | PASS po naprawie | Powrót do ogólnego przypadku a, liniowość d_y, D_y(U) zawarte w H, zachowanie I^k bez zachowania ker pi, komutator derywacji i zejście. |
| Krok 4, 389–430 | PASS po naprawie | PASS | Jawne uzasadnienie liniowości x↦L_x; znaki nawiasów mieszanych poprawne, działanie dobrze określone, wierność przez 1 i wspólny wykładnik k. |
| 431–433, synteza | PASS | PASS po naprawie | Oznaczenia z dowodu, rozróżnienie I i I^k. |
| 434–437, kontekst | PASS | PASS | Radykał i nawias podprzestrzeni. |
| lie:lem:ado-nilpotent-ideal, 438–478 | PASS po naprawie | PASS | Uzasadniono podprzestrzeń centrum, indeks 1 szeregu pochodnego, odsyłacz do nawiasu ilorazowego; suma ideałów, gamma od 2, abelowość r/n. |
| 479–481, ustalenie n | PASS | PASS | Ten sam ideał w dalszej konstrukcji. |
| lie:prop:ado-radical-representation, 482–528 | PASS po naprawie | PASS | Wyraźne inkluzje kolejnych przeciwobrazów przed użyciem; dopełnienie liniowe przez jedną prostą Liego, wszystkie hipotezy lematu, stałe k; m=0/r=0. |
| 529–531, synteza | PASS | PASS po naprawie | Jawny zakres j<m i odwołanie do indukcji; brak wymogu rozszczepienia r/n. |
| lie:thm:ado, 532–571 | PASS | PASS | Levi nad K, prawidłowe podstawienie do lematu, ad usuwa jądro dzięki centrum, g=0 i dodatni wymiar. |
| 572–574, kontekst macierzowy | PASS | PASS | M_N i gl_N, N dodatnie i komutator. |
| lie:cor:ado-matrix, 575–595 | PASS | PASS po naprawie | Baza i macierz, poprawny opis dowolnej macierzy, mnożenie odpowiada składaniu, wierność i podalgebra obrazu. |
| 596–598, synteza | PASS | PASS | Istnienie, nie minimalny wymiar, bez rozszerzenia zakresu. |

Uwagi: nie zaliczamy odczytu naprawczego jako czystej stabilizacji; po poprawkach wymagane dwa niezależne pełne czyste odczyty i sceptyczny odbiór. 0 przykładów (także po odczycie tekstu ciągłego); wszystkie rachunki są elementami dowodów, więc E3 ma pusty zakres merytoryczny, bez formalnego awansu. Ewentualny przykład Heisenberga pozostaje propozycją, nie dodano go. Pełny skan archiwów, globalny resolver, P2, CI/PDF oraz formalne DK-01/E3/DG-01 pozostają otwarte. Bez aktywacji i zmian formalnych rejestrów, manifestów lub aktywnej inwentaryzacji. Następnie pierwsza czysta stabilizacja na aktualnym blobie z pięcioma zależnościami; integrację LIE-18–20 prowadzić niezależnie.
