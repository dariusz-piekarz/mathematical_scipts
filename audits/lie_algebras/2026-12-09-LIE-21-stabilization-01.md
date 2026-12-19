# LIE-21 — pierwsza czysta stabilizacja (09.12.2026)

review_id: LIE-21-stabilization-01-2026-12-09
phase: stabilization
clean: true
Właściciel: LIE-owner. Odrębny pełny odczyt po naprawach z raportu 2026-12-09-LIE-21-repair-audit.md (49845a1feb42ae75ef8539da2fc3655d267da44e). Źródło drafts/pl/lie_algebras/21-twierdzenie-ado.tex, blob 30750381649f75e60a4021df88bd50b8494d25b1, 598 wierszy. Wejście i wyjście identyczne; bez zmian TeX. Odczyt wszystkich pięciu sekcji, 12 dowodów, 32 grup teorii i tekstu ciągłego. Pierwsza stabilizacja 1/2, bez sceptycznego odbioru.

## Zależności

| Ścieżka | Aktualny blob | Wynik |
|---|---|---|
| chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex | 185d0df723aa0fea74bfe9782bbe824f105e7e2c | zgodny |
| chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex | 62c47b460862349d6fae32fa07697839883cb791 | zgodny |
| drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex | 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a | zgodny |
| drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex | 874dc9a53b47c5ff7da00e20798862e61823222a | zgodny |
| chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex | 4914539f93225e5a5af56eb6e6d122787408a420 | zgodny |

28/28 różnych celów ref jednoznacznych w tych źródłach i szkicu, 14 etykiet bez kolizji w sprawdzonym zakresie, zrównoważone środowiska; celowany skan terminologii bez trafień. Nie jest to globalna kontrola resolvera, kompilacja ani wykonawczy test P2.

## Odczyt jednostkowy

| Zakres / jednostka | R3 | S3 | Wynik odczytu i kontrola matematyczna |
|---|---|---|---|
| 1–6, motywacja | PASS | PASS | Wierność i PBW mają odsyłacze; ciało wspólne, cel nie zakłada skończoności U. |
| 7–17, kontekst | PASS | PASS | K, g, V, End, gl, centrum i ad jawne; konwencja komutatora zgodna. |
| 18–47, ado-center | PASS | PASS | Suma prosta zachowuje nawias przez Jacobiego; jądro jest przecięciem; dopuszczalne V=0 i g=0. |
| 48–50, synteza | PASS | PASS | Ograniczenie do centrum dotyczy reprezentacji całej g. |
| 51–63, szereg | PASS | PASS | Indeksy dodatnie, klasa 0 tylko dla n=0, malejący szereg i inkluzja wag z LIE-02. |
| 64–89, ado-weight-basis | PASS | PASS | Dopełnienia istnieją, suma prosta, wagi maksymalne, współrzędne nawiasu spełniają ograniczenie także gdy suma wag przekracza c. |
| 90–97, PBW | PASS | PASS | Niezmienny wybór bazy do wskazanego stwierdzenia; U i zanurzenie, pusty jednomian, d, wielowskaźniki jawne. |
| 98–111, ado-weight | PASS | PASS | Waga przypisana słowu, a nie elementowi U bez zapisu; J_0=U, indeksy w N_0. |
| 112–132, ado-weight-multiplication | PASS | PASS | Zamiana pary zmniejsza inwersje, składnik nawiasowy długość; indukcja na dobrze ufundowanych parach; współczynniki zerowe nie wymagają wag. Iloczyn podprzestrzeni zdefiniowany przed użyciem. |
| 133–161, ado-weight-quotient | PASS | PASS | Dwa kierunki mnożenia z J_0, 1 poza J_N, n rozpięta przez rozłączną część bazy; iloraz ma skończoną bazę z ograniczonymi wykładnikami. |
| 162–204, ado-nilpotent | PASS | PASS | Odtworzono kontekst w gałęzi n niezerowej; przy n=0 N>=1; regularne działanie wierne przez 1, wszystkie N-krotne iloczyny zerują się, nie tylko potęgi. |
| 205–207, synteza | PASS | PASS | Wspólny wykładnik odniesiony do ustalonej reprezentacji. |
| 208–211, nowy kontekst | PASS | PASS | a i n nie muszą być nilpotentne; U=U(a), potęgi podprzestrzeni mają nowe ustalenie. |
| 212–242, ado-generated-ideal | PASS | PASS | Indukcja przesuwania jednego czynnika n działa dla wszystkich x jednocześnie, nU jest prawym ideałem z definicji, lewa stabilność z U n zawartego w n U; obie inkluzje potęg. |
| 243–245, derywacje | PASS | PASS | Rozdzielono regułę Leibniza dla nawiasu i mnożenia, typ mapy B→B. |
| 246–285, ado-extend-derivation | PASS | PASS | Wieloliniowość dla m>=1, AL-10 zapewnia mapę na składowej; suma prosta, stopień 0, reguła Leibniza, zachowanie relacji z właściwym znakiem, zejście do ilorazu, jedyność na generatorach, obraz w H. |
| 286–288, motywacja | PASS | PASS | Nowa reprezentacja nie musi przedłużać starej na V. |
| 289–306, teza ado-extension | PASS | PASS | Jawne a ideał g i h podalgebra, rozkład wektorowy, n ideał a, mieszane nawiasy w n; V niezerowa i skończona, k dodatnie, oba warunki z tym samym k. |
| 307–333, krok 1 | PASS | PASS | Homomorfizm unitalny przez własność uniwersalną, H^k zerowane, obraz I^k zerowy mimo możliwego braku stabilności ker pi; właściwy J i J∩n=0. |
| 334–358, krok 2 | PASS | PASS | a=0 daje U=K; zależność potęg operatora w skończonym End(V) daje moniczny p_i dodatniego stopnia, p_i(a_i)^k w J; redukcja wewnątrz bloków PBW maleje po sumie wykładników. |
| 359–388, krok 3 | PASS | PASS | Zakres wraca do a dowolnej; d_y liniowa i derywacja, D_y(U) w H, potęga I zachowana także k=1; komutator derywacji i jednoznaczność na a gwarantują działanie h; zejście przez J. |
| 389–430, krok 4 | PASS | PASS | L_x i D_y typowo zgodne, liniowość, jednoznaczny rozkład; mieszany komutator [D_y,L_x]=L_[y,x], właściwy znak drugiego mieszania; wierność przez 1 i n^k w J. |
| 431–433, synteza | PASS | PASS | Rozróżnienie I i J nie wymaga założenia n niezerowej w lemacie. |
| 434–437, radykał | PASS | PASS | Skończony wymiar i charakterystyka 0 jawne; r i [g,r] ustalone. |
| 438–478, ado-nilpotent-ideal | PASS | PASS | Nilpotentność b z LIE-20, centrum rozwiązalnym ideałem; suma ideałów, gamma od 2 równe także przy b=0, iloraz r/n abelowy. |
| 479–481, ustalenie n | PASS | PASS | Ten sam ideał zawiera centrum i mieści się w r. |
| 482–528, ado-radical-representation | PASS | PASS | Flaga ilorazu, podniesienia, łańcuch ideałów, dopełnienie każdorazowo jednowymiarową podalgebrą; sprawdzenie nawiasów mieszanych i hipotez, stałe k w indukcji, m=0/r=0 obsłużone. |
| 529–531, synteza | PASS | PASS | Brak założenia istnienia podalgebry dopełniającej n w r; zakres j<m jawny. |
| 532–571, ado | PASS | PASS | Levi nad K, r i s spełniają założenia lematu, wierność na n daje wierność na centrum; suma z ad, niezerowa przestrzeń, g=0 uwzględnione. |
| 572–574, kontekst macierzowy | PASS | PASS | N dodatnie, M_N(K) i gl_N(K) rozróżnione. |
| 575–595, ado-matrix | PASS | PASS | Macierz względem bazy jednoznaczna, składanie odpowiada mnożeniu, injektywność i obraz zamknięty na nawias. |
| 596–598, synteza | PASS | PASS | Twierdzenie egzystencjalne, nie minimalny rozmiar, brak nowych hipotez. |

Wynik: R3 32/32, S3 32/32, dowody 12/12, 0 nowych koniecznych poprawek. Nieprzejrzany zakres w bieżącym TeX: brak. Odczyt czysty po naprawach, pierwszy z dwóch wymaganych. Brak jednostek przykładowych także w tekście ciągłym; rachunki są fragmentami dowodów. Nie nadano formalnego E3 ani DG-01 ani DK-01. Pełny skan archiwów, globalny resolver, P2, CI/PDF i integracja pozostają otwarte. Bez aktywacji i zmian formalnych rejestrów/manifestów. Następnie drugi odrębny pełny odczyt stabilizacyjny, później sceptyczny odbiór.
