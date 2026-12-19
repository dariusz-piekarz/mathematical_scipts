# LIE-21 — sceptyczny odbiór teorii i DK-01 (09.12.2026)

review_id: LIE-21-skeptical-confirmation-2026-12-09
phase: skeptical_confirmation
clean: true
Właściciel: LIE-owner. Odrębny trzeci odczyt przez asystenta (nie niezależna recenzja ludzka). Źródło drafts/pl/lie_algebras/21-twierdzenie-ado.tex, blob 30750381649f75e60a4021df88bd50b8494d25b1, 598 wierszy. Wejście zgodne z audytem naprawczym i dwoma czystymi stabilizacjami; źródła nie zmieniono. Dowody stabilizacji: 9ee5bcc037829a8185fa4148107fcb118ce56c41 (LIE-21-stabilization-01-2026-12-09) i b86d0849ab6ece8550284226955b87b12e36c90f (LIE-21-stabilization-02-2026-12-09). Odczyt wszystkich pięciu sekcji, 12 dowodów, 32 grup obejmujących formalne jednostki i tekst ciągły.

## Zależności

| Ścieżka | Aktualny blob | Wynik |
|---|---|---|
| chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex | 185d0df723aa0fea74bfe9782bbe824f105e7e2c | zgodny |
| chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex | 62c47b460862349d6fae32fa07697839883cb791 | zgodny |
| drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex | 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a | zgodny |
| drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex | 874dc9a53b47c5ff7da00e20798862e61823222a | zgodny |
| chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex | 4914539f93225e5a5af56eb6e6d122787408a420 | zgodny |

Zgodność 5/5 z oboma raportami stabilizacyjnymi. Odczytano dodatkowo dowody PBW, własności uniwersalnej U, nilpotentności [g,r], rozkładu Leviego i wielokrotnego iloczynu tensorowego w zakresie kontroli wykorzystanych hipotez. PBW ma dowód przez redukcję słów i Jacobiego, bez Ado; nilpotentność [g,r] korzysta z twierdzenia Liego po rozszerzeniu skalarów i formalnego podobieństwa operatorów, a zerowanie iloczynów wraca do K przez zgodność macierzy. Nie wymaga identyfikacji rozszerzonego radykału z całym radykałem. Levi korzysta z indukcji i drugiego lematu Whiteheada; nie ma odsyłaczy do Ado w LIE-18, LIE-20 ani AL-10. To kontrola konkretnych zastosowań, nie ponowny odbiór tych rozdziałów ani globalny dowód acykliczności. 28/28 różnych celów ref jednoznacznych w sprawdzonych sześciu źródłach, 14 etykiet lokalnych bez kolizji, stos środowisk zrównoważony, celowany skan terminologii bez trafień.

## Próby podważenia argumentu

- Reprezentacja dołączona może mieć niezerowe jądro: właśnie centrum; suma z reprezentacją wierną na centrum ma zerowe jądro. Nie wymaga wierności drugiego składnika na całej g.
- Wagi PBW nie definiują wartości dowolnego elementu U; argument dotyczy słów i podprzestrzeni rozpiętych przez jednomiany bazowe. Nawias może zawierać składniki o większej wadze, ale nigdy mniejszej. Dwa składniki redukcji maleją w dobrze ufundowanym porządku długość/inwersje.
- Próg N>c jest istotny: wyklucza z J_N wszystkie jednomiany długości jeden i jedynkę. Skończoność ilorazu wynika z dodatniości wag, nie z założenia skończoności U. Przy n=0 N>=1 i V=K.
- H=nU jest rzeczywiście dwustronny, gdyż n jest ideałem Liego; H^k=n^k U, nie potęgą w sensie dolnego szeregu centralnego. Zanik pojedynczych potęg operatorów nie wystarczałby w tym argumencie: założono zanik dowolnych k-krotnych iloczynów.
- I=ker pi+H może przecinać n nietrywialnie. Zamiast I używa się J=I^k, dla którego pi(J)=pi(H^k)=0 i J∩n=0. Ponieważ V jest niezerowa i pi unitalny, J nie zawiera jedynki. Nie potrzeba stabilności samego ker pi. W granicznym przypadku k=1 warunki wymuszają n=0; nadal działają wszystkie kroki.
- Skończony kowymiar J nie wynika tu z ogólnego, nieuzasadnionego twierdzenia o potęgach ideałów. Dla każdej litery a_i istnieje moniczny p_i nad K z p_i(rho(a_i))=0; p_i(a_i)^k w J. Redukcja jest w obrębie pojedynczego bloku a_i, bez przemieszczania innych czynników, obniża całkowity stopień i daje skończony zbiór rozpinający (nie musi to być baza).
- Derywacja D_y działa na U i odwzorowuje U do H. Reguła Leibniza zachowuje J; nie zakłada się przedłużania pierwotnej reprezentacji na V. Komutator [D_y,L_x] ma znak L_[y,x], a [L_x,D_t] ma znak L_[x,t]. Nie ma dodatkowego składnika z nierozszczepionego rozszerzenia, gdyż h jest podalgebrą dopełniającą.
- W przypadku a=0 otrzymujemy W=K; dalsze kroki dopuszczają a=0. Dla n=0 wszystkie d_y są zerowe, warunek wierności na n pusty, a wymaganie niezerowości W pozostaje spełnione.
- [g,r]+Z(g) jest nilpotentny nie dlatego, że suma dowolnych nilpotentnych podalgebr jest nilpotentna, lecz dlatego, że jeden składnik jest centralny; szeregi centralne pokrywają się od indeksu 2. Centrum leży w radykale jako rozwiązalny ideał.
- Abelowość r/n nie gwarantuje istnienia podalgebry dopełniającej n w r. Argument używa tylko jednowymiarowych dopełnień na kolejnych stopniach flagi; każdy poprzedni stopień jest ideałem i mieszane nawiasy leżą w n. Wykładnik k nie rośnie przy iterowaniu lematu. m=0 nie wymaga kroku indukcji.
- Rozkład Leviego daje właściwe dopełnienie na końcu, nad K, i [s,r] zawarte w n. Nie zakłada się algebraicznego domknięcia K ani rozkładu wielomianów p_i na czynniki liniowe. Końcowa suma z ad daje wierność na całej g; g=0 ma reprezentację na K. Realizacja macierzowa zachowuje kolejność składania i nie twierdzi minimalności N.

## Odbiór jednostkowy R3/S3

| Zakres / jednostka | R3 | S3 | Sceptyczna kontrola |
|---|---|---|---|
| 1–6, motywacja | PASS | PASS | Rozdzielone zanurzenie PBW i wymóg skończonego wymiaru. |
| 7–17, kontekst | PASS | PASS | Ciało i typy ustalone, komutator, centrum i ad jawne. |
| 18–47, ado-center | PASS | PASS | Jądro, Jacobiego, typy dwóch składowych, przypadki zerowe. |
| 48–50, synteza | PASS | PASS | Wierność ograniczenia nie jest mylona z samą reprezentacją centrum. |
| 51–63, szereg | PASS | PASS | c=0, indeksy i inkluzje dla wszystkich dodatnich i,j. |
| 64–89, ado-weight-basis | PASS | PASS | Dopełnienia wektorowe, nie podalgebry; wagi maksymalne, ograniczenie także powyżej c. |
| 90–97, PBW | PASS | PASS | U, baza i zakres n niezerowej, zerowy wielowskaźnik. |
| 98–111, ado-weight | PASS | PASS | Waga słowa, J_N jako rozpiętość, N=0. |
| 112–132, ado-weight-multiplication | PASS | PASS | Waga nie maleje, indukcja na długości i inwersjach, oba indeksy mogą być zerowe. |
| 133–161, ado-weight-quotient | PASS | PASS | N>c, właściwość, n∩J_N=0, baza i skończony wymiar. |
| 162–204, ado-nilpotent | PASS | PASS | Reprezentacja mnożenia, wierność przez jedynkę, wspólny wykładnik, n=0. |
| 205–207, synteza | PASS | PASS | Dowolne N-krotne iloczyny, nie tylko potęgi. |
| 208–211, nowy kontekst | PASS | PASS | Potęgi w U(a), n dowolny ideał. |
| 212–242, ado-generated-ideal | PASS | PASS | Przesuwanie n przez słowo, dwustronność i obie inkluzje H^s=n^sU. |
| 243–245, derywacje | PASS | PASS | Reguła Leibniza i typ D:B→B. |
| 246–285, ado-extend-derivation | PASS | PASS | Wieloliniowość, zejście przez R, jedyność, obraz w H; AL-10 ma właściwą dziedzinę i konkluzję. |
| 286–288, motywacja | PASS | PASS | Brak obietnicy przedłużenia na tej samej V. |
| 289–306, teza ado-extension | PASS | PASS | Hipotezy rozkładu, mieszanych nawiasów i jednolitego k kompletne. |
| 307–333, krok 1 | PASS | PASS | J=I^k, zerowy obraz i zerowe przecięcie z n, niezerowe W. |
| 334–358, krok 2 | PASS | PASS | Moniczne wielomiany nad K, malejące wykładniki, nieprzemienne bloki, a=0. |
| 359–388, krok 3 | PASS | PASS | D_y zachowuje I i J, nie wymaga zachowania ker pi; komutator derywacji i dobrze określony iloraz. |
| 389–430, krok 4 | PASS | PASS | Właściwe znaki, liniowość, wierność przez 1, zachowanie wspólnego k. |
| 431–433, synteza | PASS | PASS | Właściwe rozróżnienie I i J. |
| 434–437, radykał | PASS | PASS | r i mieszany nawias podprzestrzeni ustalone. |
| 438–478, ado-nilpotent-ideal | PASS | PASS | Centralny składnik i identyczne szeregi od 2; r/n abelowy. |
| 479–481, ustalenie n | PASS | PASS | W całej indukcji ten sam ideał. |
| 482–528, ado-radical-representation | PASS | PASS | Flaga, jednowymiarowe dopełnienia, hipotezy lematu, stałe k i m=0. |
| 529–531, synteza | PASS | PASS | Nie zakłada się rozszczepienia r/n, zakres indeksu jawny. |
| 532–571, ado | PASS | PASS | Levi nad K, właściwy ideał i podalgebra, centrum i ad, g=0. |
| 572–574, kontekst macierzowy | PASS | PASS | N dodatnie i typy M_N/gl_N. |
| 575–595, ado-matrix | PASS | PASS | Składanie i mnożenie, injektywność, obraz podalgebrą. |
| 596–598, synteza | PASS | PASS | Zakres egzystencjalny, brak twierdzenia o minimalności. |

## Rozliczenie

Odbiór sceptyczny 32/32 grup, 12/12 dowodów, R3 32/32, S3 32/32, nowych koniecznych poprawek 0; brak nieprzejrzanego zakresu bieżącego źródła. Procedura teorii 2+1 zakończona na zgodnych wejściach. DK-01 PASS dla tego szkicu na wskazanym blobie; pokrycie obu osi udokumentowane w raportach. Odbiór merytoryczny DG-01 pozytywny, formalny status produkcyjny nie nadany przed integracją i techniką. E3: 0 przykładów i kontrprzykładów także w tekście ciągłym; konstrukcje i rachunki należą do dowodów. Rozdział teoretyczny ma zamknięty łańcuch dowodowy i nie potrzebuje przykładu do poprawności ani kompletności zaplanowanego twierdzenia; nie dopisywano opcjonalnego przykładu Heisenberga. Zakres merytoryczny E3 rozliczony jako pusty, nie przypisano formalnego E3. Pełny skan archiwów, globalny resolver, P2, aktywacja, manifesty, rejestry produkcyjne i CI/PDF otwarte. Kolejny krok: przygotowanie integracji LIE-21 po uzgodnieniu wejść LIE-18–20 i AL-10, w tym sprawdzenie właścicieli/archiwów, planu, zależności oraz kolejki technicznej, bez ponawiania odebranych dowodów na zgodnych blobach.
