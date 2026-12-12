# AM2-17–20 — lokalna rewalidacja DK-01, część 3 (12.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Punkt wznowienia: plan AM2 c1fff529e6e2ea747a622a2b8ba484117a4fcbb4; AGENTS.md c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Raport diagnostyczny AM2-19 a2e17d57c854ec93a29f9b2e4104a5679d512e5a (numeracja zakresów poniżej). Historyczny odbiór 22/22 dowodów, 0 formalnie wydzielonych przykładów, argumentacje w tekście: AM2-17-20-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md, blob 3350c885f03d46ac2c88ba4f39f3422752af026e. Nie ponawiano E3/DG-01 ani rachunków historycznie odebranych bez zmiany danych.

Blob diagnostyczny bce44feeb5fff3640a7fc6fd72257a80d284d540, wejściowy naprawczy 9cf47d748b525f018f49a3a41176eee3c6bae5df (zgodny z c7da0758e6649a7cc08d601f6a5102e55c34637e). Odczytano aktualny tekst matematyczny etapami od pierwszego wiersza do ostatniej sekcji. Trzy główne korekty lokalne: c911564cce9f049820848902e608632fca6531c9 (16 operacji), 02e23983f2aa9e92fdb07dfe659e4e7e8f553af9 (16), 9dca0400cd00ec35cea484532969514e33f534b6 (31); końcowe trzy doprecyzowania e443f5a0638f975ab7c3e57504b6b63f48bb0073. Końcowy blob c016a7c4af92e562c6342eb07da4f1d85dc66d78. Po zapisach odczytano zmienione miejsca. Nie otwierano na nowo odebranego w części 1 zgłoszenia 2113–2123 dotyczącego zakresu p. Zachowano jego konwencję 1≤p<∞ i p=∞ osobno.

## Normy, zupełność, topologie Frécheta (34 zakresów)

| Zakres diagnostyczny | R3 lokalnie | S3 lokalnie | Uzasadnienie |
|---|---|---|---|
| 1–17 | PASS | PASS | a,b i p we wnętrzu zgodnie z AM1-23; jednostronne pochodne na końcach, uzasadniona dziedziczność ośrodkowości |
| 18–35 | PASS | PASS | n przed K, dziedzina D_p i typ pochodnej, norma euklidesowa |
| 36–63 | PASS | PASS | N_i na D_p, norma supremum i operatorowa, trzy uzupełnienia i F=0 |
| 64–96 | PASS | PASS | q_f:K→F, argument x, bijekcja i domknięcie trzeciego czynnika |
| 97–123 | PASS | PASS | dwie izometrie, ciągłość odcięcia, gęstość grafu w odpowiedniej normie |
| 124–132 | PASS | PASS | v jednostkowy, m dodatni, granica nieróżniczkowalna w p |
| 133–165 | PASS | PASS | siatki i interpolacja F-wartościowa, tablica Ae_i, norma maksimum |
| 166–194 | PASS | PASS | N_*, skończoność supremum, jawne oszacowanie S≤b+c i N₂≤3N_* |
| 195–206 | PASS | PASS | typ ewaluacji i operatora pochodnej, normy źródła |
| 207–225 | PASS | PASS | E,F,U,k, L⁰=F, jawna norma także dla C_b⁰ |
| 226–250 | PASS | PASS | ciąg Cauchy'ego i granice A_j o właściwych typach |
| 251–298 | PASS | PASS | indukcja po rzędach, lokalna kula, różnice operatorów i jednostajna granica |
| 300–313 | PASS | PASS | Lipschitz na wypukłym U, E=0 osobno, ograniczoność wartości odrębna |
| 314–327 | PASS | PASS | n,k przed K, ciągłe przedłużenia, norma C^k |
| 328–357 | PASS | PASS | izometria do iloczynu, domknięcie grafu przedłużeń i ośrodkowość |
| 358–367 | PASS | PASS | ograniczenie do wnętrza, kontrprzykład z granicami jednostronnymi |
| 368–402 | PASS | PASS | AM1-23 rodzina f_a, operator kolejnego całkowania Riemanna i G_a |
| 405–432 | PASS | PASS | typy J_* oraz hipotezy dla topologicznego izomorfizmu zamiast izometrii |
| 433–451 | PASS | PASS | J∘A, normy operatorowe, odwrotność J_* |
| 452–470 | PASS | PASS | rzędy pochodnych i rozkład na współrzędne R^q |
| 482–498 | PASS | PASS | półnormy na C^k, K pusty, przesunięcia otoczeń |
| 499–519 | PASS | PASS | ciągłość działań, typy argumentów i skalarów |
| 520–558 | PASS | PASS | wyczerpanie, puste początkowe zbiory, k=∞ i rodzina q_m |
| 559–589 | PASS | PASS | metryka z szeregu, zbieżność i warunek Cauchy'ego |
| 590–624 | PASS | PASS | indeksy i,m,j, typy A_j, kula domknięta i lokalna zupełność |
| 625–641 | PASS | PASS | przeliczalna rodzina kostek, pokrycie wnętrzami |
| 642–665 | PASS | PASS | zanurzenie do iloczynu, skończone podpokrycie i K pusty |
| 666–687 | PASS | PASS | baza przeliczalna, funkcje stałe i ewaluacja odwrotna |
| 688–716 | PASS | PASS | q_M, funkcja odcinająca poza K_M, argument przez jednorodność |
| 717–727 | PASS | PASS | typ różniczkowania, k=∞, norma wartości ewaluacji i norma globalna |
| 728–755 | PASS | PASS | r_{K,j}, wielowskaźniki i ciągłość mnożenia |
| 756–774 | PASS | PASS | ciąg x^m, r i j, lokalna zbieżność a norma globalna |
| 775–787 | PASS | PASS | C∞ na K i rodzina norm, F=0 wyłączone w nienormowalności |
| 788–834 | PASS | PASS | metryka, argument oscylacyjny, c,l,M, e_1 i sprzeczność z ograniczeniem normy |

## Przestrzenie Höldera i wygładzanie (24 zakresów)

| Zakres diagnostyczny | R3 lokalnie | S3 lokalnie | Uzasadnienie |
|---|---|---|---|
| 848–865 | PASS | PASS | n,K,G i typ rozszerzonej półnormy [·]_α |
| 866–879 | PASS | PASS | k,α i L⁰, podprzestrzeń, norma i Lip |
| 880–902 | PASS | PASS | skalarne współrzędne, oszacowania operatorowe, k=0 |
| 903–950 | PASS | PASS | zupełność przez granicę par i naturalne ciągłe zanurzenie |
| 951–968 | PASS | PASS | [f]_1=‖Df‖∞, skalowanie do wnętrza i kontrprzykład |
| 969–987 | PASS | PASS | k,α, J, J_* i warunek małych ilorazów, hipotezy ograniczonej odwrotności |
| 988–1009 | PASS | PASS | interpolacja dla funkcji o wartościach w przestrzeni unormowanej, norma i przypadki zerowe |
| 1010–1026 | PASS | PASS | v jednostkowy, redukcja do pierwszej współrzędnej |
| 1027–1067 | PASS | PASS | φ, rozłączne przedziały, zmienna z i pochodne w zerze |
| 1068–1100 | PASS | PASS | globalna półnorma φ^(k), oszacowania na parach w różnych przedziałach |
| 1101–1116 | PASS | PASS | dwa ciągi binarne, stała rozdzielenia i rozłączne kule |
| 1117–1129 | PASS | PASS | K, typ ω_α i konwencja pustego supremum |
| 1130–1141 | PASS | PASS | definicja małej przestrzeni i norma odziedziczona |
| 1142–1171 | PASS | PASS | α<1, domknięcie w normie Höldera, ograniczenia funkcji gładkich |
| 1172–1207 | PASS | PASS | t_+, przypadek k=0, stała c, pary 0,re_1 |
| 1208–1236 | PASS | PASS | τ,b,η,η_ε, dziedziny i normalizacja iterowaną całką Riemanna |
| 1237–1256 | PASS | PASS | kolejność całkowania i zmiany zmiennych współrzędnych |
| 1256–1287 | PASS | PASS | typ G,DG, zwarta kostka Q, moduł ν i oszacowanie reszty |
| 1287–1300 | PASS | PASS | stała kostka Q' wewnątrz dziedziny, różniczkowanie jądra |
| 1301–1339 | PASS | PASS | jednostajna zbieżność pochodnych, wybór δ przed τ,ε |
| 1340–1358 | PASS | PASS | ciągłość zanurzenia C^{k+1}, gęstość i funkcje stałe |
| 1359–1376 | PASS | PASS | α=1, podział odcinka na N części i stałość |
| 1377–1409 | PASS | PASS | domknięcie C∞ w C^{k,1}, identyczność norm, brak potrzeby warunku małego Höldera |
| 1410–1446 | PASS | PASS | n,k,F, φ i przesunięcie przedziałów ku brzegowi otwartej kostki |

## Zwarte zanurzenia, C₀ i L^p (33 zakresów)

| Zakres diagnostyczny | R3 lokalnie | S3 lokalnie | Uzasadnienie |
|---|---|---|---|
| 1447–1457 | PASS | PASS | zanurzenie liniowe ciągłe różnowartościowe, ograniczoność w X, zbieżność w normie Y |
| 1458–1477 | PASS | PASS | K,d, Banach F, oba warunki Arzeli–Ascolego z kwantyfikatorami |
| 1478–1498 | PASS | PASS | ewaluacja, zwarte domknięcia wartości i skończone pokrycie |
| 1499–1536 | PASS | PASS | sieci, podciąg przekątny, punkty x,z i zupełność C(K,F) |
| 1537–1554 | PASS | PASS | aproksymacja ciągu z domknięcia, pusta rodzina, punktowa ograniczoność |
| 1555–1574 | PASS | PASS | n,k,F i L⁰, typy rodzin pochodnych i dodatkowe ograniczenie Höldera |
| 1575–1595 | PASS | PASS | ciągłość operatorów pochodnych i podciąg zbieżny w C^k |
| 1596–1617 | PASS | PASS | M,δ, granica w C^{k,α}, interpolacja w przestrzeni operatorów |
| 1618–1633 | PASS | PASS | J zwarty, dwa dobrze określone operatory J_* |
| 1634–1658 | PASS | PASS | rodziny ograniczone w normach źródłowych, obrazy pochodnych |
| 1659–1679 | PASS | PASS | indeksy bazowe, tablice współczynników, j=0 osobno |
| 1680–1696 | PASS | PASS | F skończenie wymiarowa, naturalne zanurzenia i normy |
| 1697–1725 | PASS | PASS | ograniczony ciąg, jednakowa ciągłość i zwartość wartości |
| 1726–1748 | PASS | PASS | wyraźnie ponowne indeksowanie podciągu, interpolacja i h^{k,β} |
| 1749–1776 | PASS | PASS | nieskończony wymiar F, funkcje stałe i brak straty regularności |
| 1777–1785 | PASS | PASS | ciało K, C(U,F) oraz jawna definicja supp_U f |
| 1786–1810 | PASS | PASS | L_ε(f), zwartość w U, norma supremum i zachowanie na brzegu |
| 1811–1840 | PASS | PASS | domknięcie w C_b⁰, liniowość, zespolona F przez leżącą u podstaw rzeczywistą przestrzeń |
| 1841–1865 | PASS | PASS | L pusty osobno, zwarte r-otoczenie, θ i oszacowanie błędu |
| 1866–1908 | PASS | PASS | K_m, przestrzeń z nośnikiem w K_m, sieci, typy w_i,p_i |
| 1908–1923 | PASS | PASS | przeliczalna unia zbiorów gęstych i liniowa izometria F |
| 1924–1946 | PASS | PASS | gładkość w sensie rzeczywistym, jawne przedłużenie zerowe i jednostajna ciągłość |
| 1946–1977 | PASS | PASS | jądro, dziedzina splotu, iterowana całka Riemanna, suma Minkowskiego i pusty nośnik |
| 1978–1994 | PASS | PASS | izometria przedłużenia, ograniczone U i właściwe obrazy |
| 1995–2020 | PASS | PASS | zbiory poziomowe, odwrotność i jądra ewaluacji |
| 2021–2029 | PASS | PASS | stała na kostce i funkcja znikająca w nieskończoności |
| 2030–2058 | PASS | PASS | k,α,F,K,U i znaczenie zupełności Frécheta w tabeli |
| 2059–2098 | PASS | PASS | p∈int K, N_i,N_*, I=[-1,1] przed tabelą, normy i uzupełnienia |
| 2099–2112 | PASS | PASS | BV,AC, jawny typ izometrii i klasa pochodnej względem λ₁ |
| 2124–2137 | PASS | PASS | normy ciągowe i L^p z ustalonym ciałem oraz miarą λ₁ |
| 2138–2166 | PASS | PASS | reprezentant mierzalny, obcięcie, całka Lebesgue'a i błąd aproksymacji |
| 2166–2193 | PASS | PASS | A,B,O, różnica symetryczna i nierówność Minkowskiego |
| 2193–2209 | PASS | PASS | klasy funkcji charakterystycznych, ogólna przestrzeń z miarą i definicja atomu |

## Zależności i kontrola techniczna statyczna

Porównanie końcowego źródła z wejściem partii: 29 etykiet, 69 poleceń ref/eqref/atlasref, 126 znaczników begin/end — sekwencje identyczne. Brak listingów i bloków TikZ w tym rozdziale. Wszystkie 47 wystąpień lokalnych ref/eqref i 22 atlasref (16 różnych celów) mają istniejące cele źródłowe. Odczytano istotne hipotezy AM1-23, DT-01, PDE-16, RTPC-03/19, OP-04 i FA-12. W szczególności potwierdzono rodzinę f_a z AM1-23, normalizację i gładkość funkcji odcinającej, zakres norm Höldera, zwartość operatora, normę BV/AC i zakres p. Lokalna kontrola AM2-01/08/15/16/17 i 19 potwierdza istnienie celów i zastosowania w zakresie zmienionych sformułowań. Bloby celów: AM2-01 d59f49a4be995e49ad0414898c1f0ba57d5d4f52, AM2-08 0b4d1ddf68c094055c4987c853854ff48d0d95a8, AM2-15 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac, AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, AM2-17 a3438196ae2da3c2fdefa338a5742c3b6cfb962f; AM1-23 885a39e2f6698e1b258f9590b93ccdb2d410676c, DT-01 4ffef9134b31be75daf4d26c07d4baf70ab90448, PDE-16 b35f65dc3d11557b2bf54195a4204417271af139, PDE-09 30091fad12a19e8bc03c3067f84f30c847e43dfe, RTPC-19 51341770d4d6620f1c60dfcf1fdd1163994032d6, RTPC-03 8e17a40b15e2d5a461a8f089388c51553dfbc8e2, OP-04 01e03d32829845fb1d0e9159e8d247d31a56c056, FA-12 1054d3936c5cb3977bf7075087c242ea97add9e7. Nie jest to produkcyjny resolver. Zapis miary Lebesgue'a λ₁ i całek względem dλ₁ zgodny z aktualną regułą terminologiczną w odczytanym zakresie; brak trafień sekwencyjn/dualn w źródle. Nie uruchomiono globalnego skanera ani CI/PDF.

Stan: 34+24+33=91 nowych lokalnie potwierdzonych zgłoszeń, 92/92 AM2-19 (wcześniejsze jedno R3+S3 z części 1). W partii 151/197, w kampanii 496/1377 lokalnie potwierdzonych; naprawy 542/1377, diagnostyka 40/40, CI/PDF 16/40 na wcześniejszych wejściach. Pozostałe 46 zgłoszeń AM2-20, następnie uzgodnienie M/E, odsyłaczy, osobny znacznik CI/PDF i naprawy 129 zgłoszeń AM2-21–24. Rejestry niezmienione do zakończenia partii, brak nowych formalnych statusów. Scalenie DG dopiero przy AM2-38–40.
