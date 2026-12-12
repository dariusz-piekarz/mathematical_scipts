# AA-02–05 — pierwsza stabilizacja po poprawkach (05.12.2026)

Wszystkie cztery bloby zgodne z zapisanymi wynikami przebiegów naprawczych. Odczyt kontrolny oparty na pełnym materiale odczytanym w poprzednim przebiegu, znanych poprawkach oraz ponownym potwierdzeniu identyczności aktualnych źródeł. Kontrolowano oddzielnie E i DG-01; nie wprowadzano zmian do TeX.

## AA-02
Blob: 2423971275a161e72b43a34fa15c80d47a1af6e7. Zakres: 23 dowodów, 13 przykładów, 2 uwag.
Warstwy: kryteria równości, bijekcje lewych i prawych warstw, rozkład Z/4Z i S3. Lagrange i rzędy elementów; mnożenie klas reszt niezależne od reprezentantów, Bézout i jednostki, Euler/Fermat i funkcja phi. Homomorfizmy, obrazy, jądra, normalność, ilorazy i trzy twierdzenia o izomorfizmie; odpowiedniość, komutatory, abelianizacja, Cayley. Uzupełnione przykłady redukcji modulo 12 i S3/A3 zawierają uzasadnienie surjektywności oraz jąder. Rachunki modulo 15 i 26, pseudopierwszość, wyznacznik i kontrprzykłady A4 oraz nienormalności sprawdzone.
Wynik: brak koniecznych poprawek, pierwszy czysty odczyt obu standardów (1/2).
Zależności: chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e; chapters/pl/logic_and_set_theory/05-relacje-rownowaznosci-i-zbiory-ilorazowe.tex 581ac4c4921ccc5f55feb286c1b757e88698fc9d.

## AA-03
Blob: 46d02659ef36db23bcc2cc68f95999673a5ad36a. Zakres: 11 dowodów, 11 przykładów, 2 uwag.
Aksjomaty działania i reprezentacja permutacyjna; stabilizatory jako podgrupy, równoważność warstw i punktów orbity, model działania przechodniego, jądro i rdzeń, sprzęganie podgrup i normalizator. Centralizatory i równanie klas, p-grupy, iloraz przez centrum, rząd p², Burnside. Przykłady działań S3, C4, S4 i Z, warstwy, rdzeń, sprzężenia, grupy rzędu 4 i kolorowania: zgodność założeń i obliczeń.
Wynik: brak koniecznych poprawek, pierwszy czysty odczyt obu standardów (1/2).
Zależności: chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e; chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex 2423971275a161e72b43a34fa15c80d47a1af6e7.

## AA-04
Blob: 570163973a744a4221fd8122b90efccaaaa0ec6c. Zakres: 12 dowodów, 8 przykładów, 3 uwag.
Orbity Cp i p-grup; w dowodzie Cauchy'ego abstrakcyjny generator i jego działanie T rozróżnione, przesunięcie cykliczne nie zakłada przemienności. Centralny element rzędu p. Kongruencja współczynnika dwumianowego i trzy twierdzenia Sylowa, w tym a=0, liczność orbit, działanie na warstwach bez normalności, stabilizator podzbioru. Normalność, grupy pq, rząd 30 i mały indeks. Przykłady S3, Z/6Z, S4, A4 oraz grupy rzędu 21; rachunki i warunki sprawdzone.
Wynik: brak koniecznych poprawek, pierwszy czysty odczyt obu standardów (1/2).
Zależności: chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e; chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex 2423971275a161e72b43a34fa15c80d47a1af6e7; chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex 46d02659ef36db23bcc2cc68f95999673a5ad36a.

## AA-05
Blob: 97a212c6946ca6a093e57759e246d7eef985925c. Zakres: 14 dowodów, 6 przykładów, 2 uwag.
Proste ilorazy, istnienie i porównanie szeregów kompozycyjnych, indukcja Jordana–Höldera, obydwa izomorfizmy i wielozbiory czynników; proste grupy abelowe. Komutatory, rozwiązalność podgrup/ilorazów/rozszerzeń, A5 i A_n, dolny/górny szereg centralny i p-grupy. Przykłady C6, S3, A4, S4, A5, grupy diedralnej i S3 nienilpotentnej; rzędy czynników, kolejność sprzężeń V4 oraz konwencja D4/D8 sprawdzone.
Wynik: brak koniecznych poprawek, pierwszy czysty odczyt obu standardów (1/2).
Zależności: chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e; chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex 2423971275a161e72b43a34fa15c80d47a1af6e7; chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex 46d02659ef36db23bcc2cc68f95999673a5ad36a; chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex 570163973a744a4221fd8122b90efccaaaa0ec6c.

## Kontrole
- Odsyłacze zwykłe w AA-01–05 prowadzą do istniejących etykiet; brak duplikatów, błędów zagnieżdżenia środowisk.
- Zewnętrzny odsyłacz LST-05::thm:lxv-quotient-factorization: odnaleziono dokładny cel w kanonicznym LST-05, przeczytano twierdzenie i dowód faktoryzacji przez relację równoważności. Zgodność merytoryczna potwierdzona. Nie sprawdzono renderowania odsyłacza w aplikacji.
- Niezależne rachunki skończone wykonane w JavaScript: 3 lewe warstwy S3 względem podgrupy rzędu 2; klasy sprzężoności S3 o rozmiarach 1,2,3; klasy A5 o rozmiarach 1,12,12,15,20, możliwe rzędy sum klas z identycznością dokładnie 1,13,16,21,25,28,33,36,40,45,48,60; Burnside dla kwadratu: 48 punktów stałych łącznie i 6 orbit; enumeracja podgrup S3 rzędu 2 i 3 daje 3 i 1, A4 rzędu 4 i 3 daje 1 i 4. Są to pomocnicze kontrole obliczeniowe, nie dowody ogólne.
- CI po aktualizacji manifestu (commit 255b6ff492f488f5c789ea52f46f32a7d172a6a1): Algebra books validation (ITER6) run 47519508521 completed/success, Mathematical notation and terminology gate run 47519508579 completed/success. Nie weryfikowano w tej iteracji szczegółowych logów ani PDF.
- Formalne statusy E3 i DG-01 pozostają otwarte. Następny krok: drugi czysty odczyt i +1, potem kontrola PDF. Bez nowych przykładów i zmian treści.
