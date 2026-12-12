# LIE-21 — druga czysta stabilizacja (09.12.2026)

review_id: LIE-21-stabilization-02-2026-12-09
phase: stabilization
clean: true
Właściciel: LIE-owner. Drugi odrębny pełny odczyt po naprawach; poprzedni czysty raport 9ee5bcc037829a8185fa4148107fcb118ce56c41. Źródło drafts/pl/lie_algebras/21-twierdzenie-ado.tex, blob 30750381649f75e60a4021df88bd50b8494d25b1 (598 wierszy), wejście i wyjście identyczne. Odczyt wszystkich pięciu sekcji, 12 dowodów, 32 grup teorii i tekstu ciągłego. Stabilizacja 2/2; sceptyczny odbiór odrębnie.

## Zależności i kontrola źródłowa

| Ścieżka | Aktualny blob | Wynik |
|---|---|---|
| chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex | 185d0df723aa0fea74bfe9782bbe824f105e7e2c | zgodny |
| chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex | 62c47b460862349d6fae32fa07697839883cb791 | zgodny |
| drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex | 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a | zgodny |
| drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex | 874dc9a53b47c5ff7da00e20798862e61823222a | zgodny |
| chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex | 4914539f93225e5a5af56eb6e6d122787408a420 | zgodny |

28/28 różnych celów ref jednoznacznych w sprawdzonych sześciu źródłach, 14 etykiet lokalnych bez kolizji, stos środowisk zrównoważony, celowany skan terminologiczny bez trafień. Nie zastępuje globalnego resolvera ani wykonawczej kontroli P2.

## Drugi odczyt jednostkowy

| Zakres / jednostka | R3 | S3 | Uzasadnienie wyniku |
|---|---|---|---|
| 1–6, motywacja | PASS | PASS | Cel nad wspólnym ciałem; PBW zapewnia zanurzenie, nie skończoność wymiaru U. |
| 7–17, kontekst | PASS | PASS | Typy g,V,End,gl,ad i centrum określone przed zastosowaniem; jądro ad przez wcześniejsze stwierdzenie. |
| 18–47, ado-center | PASS | PASS | Dwa składniki działania liniowe; rachunek nawiasu i znikanie obu składowych jądra; V=0 nie stanowi defektu. |
| 48–50, synteza | PASS | PASS | Wierność ograniczenia do centrum nie oznacza jeszcze wierności na g; potrzebna pełna reprezentacja. |
| 51–63, szereg | PASS | PASS | Gamma_i malejące, indeksy dodatnie, nawias podprzestrzeni, c=0 dla n=0. |
| 64–89, ado-weight-basis | PASS | PASS | Suma dopełnień daje bazę, maksymalność w_j i oszacowanie wag składników nawiasu przez gamma_{w_j+w_k}; bez wymogu jednorodności nawiasu. |
| 90–97, PBW | PASS | PASS | Zakres niezerowej n i wybór bazy wskazane; uporządkowanie, zanurzenie i jedynka jawne. |
| 98–111, ado-weight | PASS | PASS | Waga zależy od słowa; dla monomianów PBW zapis jednoznaczny, pusty monomian w J_0. |
| 112–132, ado-weight-multiplication | PASS | PASS | Redukcja pary nie zmniejsza wagi, porządek leksykograficzny kończy indukcję, liniowość przenosi wynik na J_pJ_q, w tym p=0 lub q=0. |
| 133–161, ado-weight-quotient | PASS | PASS | Dwustronność i właściwość, n rozpięta przez monomiany poniżej progu, niezależność klas, skończoność przez ograniczenie wszystkich wykładników. |
| 162–204, ado-nilpotent | PASS | PASS | Osobne n=0; w pozostałym przypadku wierność mnożenia po przyłożeniu do jedynki, zerowanie całego N-krotnego iloczynu przez filtrację. |
| 205–207, synteza | PASS | PASS | Wspólny wykładnik dla dowolnych czynników, nie tylko jednej potęgi. |
| 208–211, nowy kontekst | PASS | PASS | Dowolny ideał n w a; U(a), iloczyny i potęgi podprzestrzeni ustalone od nowa. |
| 212–242, ado-generated-ideal | PASS | PASS | Przesuwanie czynnika n z prawa na lewo przez indukcję na długości; składnik nawiasowy pozostaje w n. H=nU dwustronny, H^s=n^sU przez dwie inkluzje. |
| 243–245, derywacje | PASS | PASS | Rozdzielenie dwóch reguł Leibniza i typ D:B→B. |
| 246–285, ado-extend-derivation | PASS | PASS | Własność uniwersalna tensorów zapewnia dobre określenie na każdej składowej; relacje generujące R przechodzą w R; reguła Leibniza na ilorazie, jedyność, obraz w H przy d(a) zawartym w n. |
| 286–288, motywacja | PASS | PASS | Nowe V nie musi być przestrzenią starej reprezentacji; zachowane są dwie własności na ustalonym ideale. |
| 289–306, teza ado-extension | PASS | PASS | Wszystkie hipotezy sumy wektorowej, ideałów i podalgebry jawne; dodatnie k, niezerowe V i W oraz zakres z_i. |
| 307–333, krok 1 | PASS | PASS | Pi zachowuje jedynkę; H^k zeruje się przez pi, więc I^k również; J właściwy i J∩n=0 bez założenia H∩ker pi=0. |
| 334–358, krok 2 | PASS | PASS | Dla a=0 W=K; moniczność p_i^k zapewnia redukcję wykładnika w jego własnym bloku, bez przemienności U; skończoność rozpiętości nie wymaga niezależności klas. |
| 359–388, krok 3 | PASS | PASS | D_y(U) zawarte w H zawartym w I; D_y zachowuje J przez Leibniza; dobrze określone działanie na W. Komutator derywacji i tożsamość Jacobiego, zgodność na generatorach wystarcza do równości. |
| 389–430, krok 4 | PASS | PASS | Działanie przez L_x i derywacje na tej samej W; znaki mieszane sprawdzone, rozkład jednoznaczny, wierność na n przez J∩n=0, wspólny wykładnik k zachowany. |
| 431–433, synteza | PASS | PASS | I^k, a nie I, służy do ilorazu; nie zakłada się stabilności ker pi. |
| 434–437, radykał | PASS | PASS | Kontekst g skończenie wymiarowej nad K, radykał i nawias podprzestrzeni. |
| 438–478, ado-nilpotent-ideal | PASS | PASS | Centrum zawarte w r dzięki rozwiązalności; dodanie centrum do b nie zmienia dolnego szeregu od drugiego wyrazu, stąd nilpotentność; r/n abelowy. |
| 479–481, ustalenie n | PASS | PASS | n ustalony dla dalszej indukcji, zawiera centrum g. |
| 482–528, ado-radical-representation | PASS | PASS | Przeciwobrazy flagi ilorazu są ideałami r; prosta Kt_{j+1} podalgebrą; mieszane nawiasy w n i n ideałem każdego a_j. Indukcja zachowuje k, wierność i skończony niezerowy wymiar; m=0 obsłużone. |
| 529–531, synteza | PASS | PASS | Brak ukrytego założenia o rozszczepieniu całego ilorazu r/n. |
| 532–571, ado | PASS | PASS | Zastosowanie Leviego nad K, a=r i h=s; mieszany nawias w n, wierność na centrum; dołączenie ad kończy dowód. g=0 dopuszczona, V niezerowa. |
| 572–574, kontekst macierzowy | PASS | PASS | Rozmiar N dodatni, algebra łączna i Liego rozróżnione. |
| 575–595, ado-matrix | PASS | PASS | Macierz operatora określona na bazie, kolejność składania i mnożenia zachowana, injektywność i zamknięcie obrazu względem nawiasu. |
| 596–598, synteza | PASS | PASS | Istnienie realizacji nie daje minimalnego rozmiaru; zakres twierdzenia zachowany. |

Wynik: R3 32/32, S3 32/32, dowody 12/12, nowe konieczne poprawki 0. TeX niezmieniony. Brak przykładów także nieformalnych; rachunki należą do dowodów. Dwie odrębne czyste stabilizacje na identycznych wejściach. Nieprzejrzany zakres bieżącego źródła: brak. Pełny skan archiwów, globalny resolver, P2, CI/PDF i integracja pozostają otwarte. Bez aktywacji i formalnych awansów DK-01/E3/DG-01. Następnie odrębny sceptyczny odbiór teorii i rozliczenie DK-01.
