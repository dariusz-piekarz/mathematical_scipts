# AA-05–08 — czysty odczyt siedmiu dodatkowych korekt AA-07

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście b958ceb0fafae465385a3a94e01e952edc4b776f, plan a9027491aee7885c23ee6d898897bd442cc8234e. Bloby zgodne z raportem 21b9523854bc28a3a2c675394d60c032e0430e85: AA-05 ed23e18a5b4947121cc7789d950df6199cb2bff1; AA-06 a007898e9e1234058c027042ba7590767a237257; AA-07 0cd25553173c56c8ebc26d614ae96007c3861c75; AA-08 8e16cc48f736f3e73b86622af13b7a57c9d3424d.

## Czysty odczyt lokalny

| ID | Wiersze aktualne AA-07 | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| AA07-DK-G01 | 676–729 | PASS | PASS | S jest zbiorem, drogi są skończonymi ciągami przejść po konkretnych krawędziach, także przeciwnie do orientacji. Pusta droga ma ustalony początek. Definicja zredukowania rozróżnia powrót tą samą krawędzią i przejście inną równoległą krawędzią. W grafie Schreiera koniec Hg s nie zależy od reprezentanta; przejście odwrotne jest jednoznaczne. |
| AA07-DK-G02 | 760–874 | PASS | PASS | v_i,w_i są końcami zorientowanego przejścia, zatem t_{v_i}e_i^{ε_i}t_{w_i}^{−1} jest właściwą pętlą także dla ε_i=-1. Usuwanie krawędzi drzewa nie kasuje krawędzi spoza drzewa; pierwsze ewentualne skreślenie takiej pary wymaga sąsiednich odwrotnych symboli. Argument Nielsen–Schreiera używa tej samej reguły redukcji etykiet. |
| AA07-DK-B01 | 1109–1126 | PASS | PASS | T pochodzi z ustalonego g w grupie działającej na Y, jest bijekcją; wszystkie poziomy indeksowane nieujemnymi liczbami całkowitymi, włącznie z D. L⊆E i T(L)=L\D. Rozkład na L i E\L daje pokrycie i rozłączność; D puste nie powoduje problemu. |
| AA07-DK-B02 | 1317–1331 | PASS | PASS | Aksjomat wyboru jawnie podaje zbiór U niepustych zbiorów, funkcję na nim i warunek c(U)∈U. Dotyczy rodziny orbit, również gdy rodzina jest pusta. Wybór T i swoboda działania dają istnienie i jednoznaczność współrzędnych gt. |
| AA07-DK-B03 | 1333–1347 | PASS | PASS | X z eq:6-1 jest G-niezmienniczy; G=ρ(F_2) działa na X. Zbiory C^T powstają z podziału G przeniesionego przez izomorfizm ρ, a równość h(C^T)=(hC)^T zachowuje działanie. Dwie etykiety, cztery części, rozłączność i pokrycie pozostają poprawne. |
| AA07-DK-B04 | 1443–1461 | PASS | PASS | T_0 jest globalnym ruchem sztywnym R^3, nie musi zachowywać B^3. Punkty T_0^n(0) są różne i leżą na Γ⊂B^3. Zastosowanie lematu o przesunięciu łańcucha względem grupy ruchów sztywnych ma odpowiednią dziedzinę i hipotezy. |
| AA07-DK-B05 | 1463–1488 | PASS | PASS | M zdefiniowany na nowo; t_0=T_0 i t_1=id_R^3. Bijekcja k działa na dwóch częściach, a obrazy tworzą podział B^3_*. W końcowym rozdrobnieniu indeksy s,v,t jednoznaczne. Złożenie z k^{-1} w każdej kopii i przesunięciem docelowym to jeden dozwolony ruch na części. Oszacowanie 2·16·2=64 nie wymaga dodatkowego mnożnika za etykiety. |

Dodatkowo odczytano 1385–1413: przejście od podgrupy G do pełnej SO(3) przed zastosowaniem lematu o łańcuchu, konstrukcja 16 części i zakres etykiet. Wyniki lokalne 7/7 R3/S3 PASS, bez nowych korekt. Zachowano wcześniejsze czyste odczyty AA07-T02 i AA08-T08. Nie powtarzano historycznej tabeli macierzowej ani rachunków grupowych.

## Rozliczenie fazy i dalszy zakres

Mapa robocza 50 pozycji (32 T, 9 E, 9 P) z raportów 32e813c2c7a1e78de21a5691575f259ebc677bda i d6b08d7ea2b8cc548351c70b44f28ec8d61eda5d pozostaje niezmieniona. Dwie ostatnie korekty z tej mapy mają czysty odczyt w raporcie 21b9523854bc28a3a2c675394d60c032e0430e85. Rozszerzony odczyt AA07-T08 (Banach–Tarski) został uzupełniony przez siedem odczytów powyżej; nie ma otwartej korekty w sprawdzonych miejscach. Nie traktować 50 pozycji plus siedem korekt jako 57 rozłącznych jednostek semantycznych. Czysty odczyt lokalny po naprawach zakończony w zakresie wykrytych korekt; nadal trzeba rozliczyć granice całych jednostek i przypisać dowody T1/E1, a następnie wykonać wymagane dalsze odczyty i pełne pokrycie konstrukcji w pozostałych dowodach. Nie nadawano formalnego DK-01, E3 ani DG-01.

TeX niezmieniony. Cztery bloby zgodne z wejściem, 173 etykiety zachowane przez identyczność źródeł. Bez dodatkowego CI/PDF, zmian manifestów i formalnych rejestrów. 49/145 zgłoszeń pierwotnych z zastosowanymi poprawkami. Następny krok: rozliczenie pierwszej stabilizacji na poziomie jednostek 2+1/1+1 i brakujących granic dowodów, a następnie druga stabilizacja, bez ponawiania zaliczonych lokalnych odczytów wyłącznie dla wyrównania liczników.
