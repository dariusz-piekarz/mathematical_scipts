# AA-18–21 — pierwszy czysty odczyt stabilizacyjny, 2026-12-05

Odczyt pełnych czterech źródeł po audytach naprawczych, na HEAD 20276c675aacdded14367bccdf331823feb88253. Wszystkie cztery bloby niezmienione względem raportu stabilization-attempt-01. Kryteria DG-01, niezależnej kontroli E, aktualnego AGENTS i standardów terminologicznych. Odczyt objął wszystkie jednostki dowodowe, przykładowe, uwagi i rachunki w tekście, nie tylko poprzednie poprawki. Brak koniecznych poprawek merytorycznych, bez zmian TeX.

| AA | Blob | Dowody | Przykłady | Uwagi | Wynik |
|---|---|---:|---:|---:|---|
| 18 | f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f | 12 | 7 | 2 | 1/2 |
| 19 | 6c3168fdb5170625112b35f855137f31011dc7ee | 9 | 5 | 1 | 1/2 |
| 20 | 907ce71ffc90f0dab6962b8732601880a0a6f313 | 2 | 7 | 2 | 1/2 |
| 21 | 6ca214b4608359ce02ebbe42c5fb2e8368852f8c | 7 | 7 | 1 | 1/2 |

## Pokrycie i uzasadnienie
- AA-18: konstrukcja F/L i jednoznaczność obu uniwersalnych homomorfizmów, działanie R na ilorazie, dwuliniowość i zbilansowanie; trójkąt uniwersalny poprawny na poziomie źródła. Przykład nieprostego tensora odwołuje się do niezależnego późniejszego dowodu bazy, bez cyklu dowodowego. Dla grup abelowych zbilansowanie względem Z wynika z addytywności; AA-08 daje tę samą własność uniwersalną. Oba izomorfizmy jednostki, sumy proste dowolnych rodzin (skończony nośnik), dwukrotna uniwersalność łączności; iloraz przez IN i dwa ideały, gcd oraz przypadki n=1 i n>=2. Dokładność: obrazy generatorów i jądro przez iloraz H; utrata iniekcji, niepłaskość. Płaskość modułów wolnych i składników prostych na podstawie AA-16; lokalizacja: przechodniość relacji, niezależność reprezentantów, odwrotności izomorfizmu, naturalność i oba kierunki dokładności; Q nierozszczepialne jako składnik modułu wolnego, ponieważ wszystkie homomorfizmy do Z znikają. Sprzężenie Hom, naturalność w trzech zmiennych, Hom grup cyklicznych z warunkiem my=0. Baza tensorowa również dla zerowego wymiaru, funkcjonały współrzędne. Tematyczne cele ALG-04, KAT-14, LA-10 zgodne z treścią.
- AA-19: definicja ciała, jądro homomorfizmu, kwaterniony — norma i odwrotność obustronna oraz ij=-ji; relacja ułamków przez skracanie niezerowego mianownika, rachunki niezależności reprezentantów i rozdzielności, odwrotności i uniwersalność. Q, funkcje wymierne (podstawienie -1 także w char 2), Z/6. Charakterystyka pierwsza, ciało pierwsze przez jądro Z→K i Bézouta, Frobenius i argument stopni modulo p. Konstrukcje C przez pary i iloraz, dodatni mianownik, jednoznaczna reszta, oba pierwiastki ±i. Iloraz K[X]/(X²) nie jest ciałem. TG-01 zawiera dokładnie przywołaną konstrukcję formalnego pierwiastka.
- AA-20: pierścień zerowy, porządek leksykograficzny zgodny z przesunięciem, niezerowy współczynnik wiodący w obecności dzielników zera, eliminacja kończy się z ograniczenia stopnia, jednoznaczność przez iniekcję wykładników. Przykłady e_1,e_2,e_3, eliminacja w dwóch i trzech zmiennych, Z/4, suma kwadratów i sześcianów, kontrprzykład liniowości. Viète z krotnościami, char 2 i 3, uwaga o normalizacji przez współczynnik wiodący i działaniu automorfizmów; wniosek nie potrzebuje rozdzielczości ani twierdzenia o odpowiedniości.
- AA-21: maksymalność bazy w obu kierunkach, Zorn także dla pustego łańcucha, oczyszczenie mianowników i niezależność parametrów; lemat wymiany, Gauss dla F[z], przecięcie ciał przez porównanie współczynników i iteracyjne usuwanie zmiennych. Wielomian minimalny i wymiana z zachowaniem A; przypadek x=d i skończona baza pusta; nieskończone bazy przez skończone nośniki, właściwe ciała pośrednie i arytmetykę kardynałów. Wieża ciał: rozłączność, niezależność, algebraiczność i przechodniość. Przykłady u+v, uv, nieskończone bazy i automorfizm trójkątny, charakterystyka 2, t^m, czysta nierozdzielczość (stopień p i p-te potęgi wszystkich ilorazów), zależność t,t² i wymiana u+v². Podstawowe zależności w TG-01 i TG-02 istnieją, a dowód Gaussa AA-11 ma wymagane hipotezy.

## Bloby zależności
Odczyty przypięte do HEAD; potwierdzono 29/29 odsyłaczy w zbiorze badanych źródeł (jednoznaczne cele), 64 etykiety rozdziałów, zbilansowane środowiska. Nie oznacza to globalnej walidacji etykiet. Poniżej rzeczywiste bloby, nie wartości z historycznej inwentaryzacji.

- chapters/pl/abstract_algebra/08-grupy-abelowe-torsja-i-iloczyn-tensorowy.tex: 83742f470da1914f5e7da1b8a8f7bf03bbb17f0f
- chapters/pl/abstract_algebra/09-pierscienie-idealy-i-homomorfizmy.tex: ee2571b14268c5b02146afc91da7cea83eb03fa7
- chapters/pl/abstract_algebra/10-podzielnosc-dziedziny-euklidesowe-i-idealy-glowne.tex: 5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc
- chapters/pl/abstract_algebra/11-pierscienie-wielomianow-i-kryteria-nierozkladalnosci.tex: 2f2acd42686a863c26294c0dcdf44ccad76a0954
- chapters/pl/abstract_algebra/12-pierwiastniki-idealow-i-lokalizacja-pierscieni.tex: 3b434de8c555b8ed7c86141e4f25947a94a77f74
- chapters/pl/abstract_algebra/16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex: c5875d5f80df3dfc69a7842c8afc1b8c22c1a794
- chapters/pl/galois_theory/01-rozszerzenia-cial-i-ciala-rozkladu-wielomianow.tex: 7f5a40d32455edb3dd1958b3f1561892d33b8218
- chapters/pl/galois_theory/02-zanurzenia-automorfizmy-i-rozszerzenia-galois.tex: ffacce6e06954c0ab4a43cb297027befc0f6515f
- chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex: f41dfeca18ed712e032b1c87d5374f7d71e3a789
- chapters/pl/category_theory/14-sprzezenia-funktorow.tex: a4c89d1f02e067d7603f10e54baea680d214a6b7
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: c68dea2f9f0b1feebf0a49b3f697bd15a2d2899f
- Dodatkowe bezpośrednie zależności wewnątrz partii: AA-19 (ciało ułamków) dla AA-18 i AA-21; AA-20 (fundamentalne twierdzenie o wielomianach symetrycznych) dla AA-21, bloby z tabeli.
- Inwentaryzacja zawiera dla AA-10,11,12,16 inne bloby niż przypięty HEAD; rozstrzygnięcie na podstawie drzewa HEAD i pobranego źródła. Nie zmieniano statusów tych rozdziałów poza zakresem; rozbieżność do wyjaśnienia przy uzgadnianiu rejestrów.
- Bez pełnego CI i kontroli PDF, bez regeneracji manifestów. E3 i DG-01 formalnie otwarte. Następnie drugi niezależny odczyt stabilizacyjny.
