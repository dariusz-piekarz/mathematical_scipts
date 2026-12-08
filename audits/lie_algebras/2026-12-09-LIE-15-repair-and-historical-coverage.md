# LIE-15 — audyt naprawczy i zachowanie historycznych dowodów (09.12.2026)

Odczyt ccac6240d1b2f44b2fc5be1ab11cf8cccc949a90, korekta cdddca14344abf4fcb307c08ed42eed4f17d4961, chapters/pl/lie_algebras/15-wzor-charakterow-weyla.tex, blob dc3cf0507282cd92438ab13cbb8e9e1a24819496 -> d6d882df0d94dba70ce6d55a0580a25b9aef8e10. 31 lokalnych operacji zamiany. Zachowano wszystkie 7 etykiet, 4 dowody i 2 przykłady, bez nowych twierdzeń ani zmiany metody dowodu.

| Jednostka | R3 | S3 | Naprawa |
|---|---|---|---|
| Wstęp i kontekst | doprecyzowano | naprawiono | Związano obiekty z g,h,P i W; pierścień grupowy, L(lambda), przestrzenie wagowe, rho, D, znak, Casimir; zastąpiono historyczne numery stabilnymi odsyłaczami. |
| Forma na h* i realizacja | naprawiono | naprawiono | Typy argumentów, liniowość t, macierz B i jej odwrotność, współrzędne w bazie wag, rozszerzenie do Q i R, zachowanie normalizacji również dla sum prostych, nierówności poza K. |
| aa:lem:weyl-casimir-eigenvalue — teza | doprecyzowano | naprawiono | Lambda w P_+, C_kappa jako endomorfizm, skalar wymierny. |
| Dowód Casimira | naprawiono | naprawiono | Bazy i indeksy, operatory na module, sprzężone pary korzeniowe, suma t_alpha, komutator, waga najwyższa i zgodne zależności. |
| aa:lem:weyl-weight-trace — teza | doprecyzowano | naprawiono | Ustalono lambda, wszystkie mu, wymiar nad K, c_lambda i wymierność. |
| Dowód rekurencji | naprawiono | naprawiono | Lokalne wybory X/Y dla wszystkich korzeni, typ śladów i ograniczeń, ślady nad K, teleskopowanie i wymierność T_alpha(mu); także przestrzenie zerowe. |
| Q[P] i operatory | naprawiono | naprawiono | Skończone formalne sumy, mnożenie, dziedziny i przeciwdziedziny, baza Laurenta i ciało ułamków. |
| aa:lem:weyl-differential-product — teza | doprecyzowano | naprawiono | Jawnie nazwane ciało ułamków i kwantyfikacja. |
| Dowód reguły iloczynu | naprawiono | naprawiono | Rozwinięcie kwadratu, derywacje i typ B_F, niezerowość wszystkich dzielników przed dzieleniem. |
| aa:tw:weyl-character-formula — teza | doprecyzowano | naprawiono | Określone ciało ułamków i zanurzenie Z[P]. |
| Dowód wzoru | naprawiono | naprawiono | Ustalono lambda, m_mu, T_alpha w Q[P], porównanie współczynników i zgodne odsyłacze. Wektory własne ograniczono do niezerowych A_(eta+rho), eta dominująca (alternant osobliwej wagi może być zerowy). Jawne całkowite indeksy i dodatniość różnicy norm. |
| aa:prz:weyl-character-a1 | naprawiono | naprawiono | Lokalna algebra, h, omega, m całkowite nieujemne, pierścień, pośrednie teleskopowanie, niezerowy mianownik i wcześniejszy model. |
| aa:prz:weyl-character-a2 | naprawiono | naprawiono | Lokalny kontekst sl3, baza i najwyższa waga, prostota z nierozkładalnego A2, ideały jako podmoduły, endomorfizm podwojenia, skracanie niezerowych czynników, rozpisane osiem składników. |
| Zakończenie | naprawiono | naprawiono | Homomorfizm podstawienia na pierścieniu i jego niedopuszczalność dla ilorazu z zerowym obrazem mianownika. |

Zależności bezpośrednie: 03 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994; 12 9bc75d67cb910f72920df49aa20a638275be8075; 13 dec2c032ad114e5119a1e1f56224bc9791876515; 14 9701535887b55b1c76f65f20bda54bd4ddfcb965. 31/31 jawnych różnych celów ref jednoznacznych w odczytanych źródłach, 7 etykiet zachowanych, stos środowisk zrównoważony. To kontrola statyczna, nie pełny resolver ani wykonawczy P2.

WCF-01/02/03 zachowane (historyczny raport AA-70 IV, skrypt 90fff2aead16bdcee61cbac00d90cc9c0d5e02da potwierdzony w przeglądzie). Dane i metody przykładów bez zmian; nie powtarzano regresji ani rachunków historycznych. Bieżące M/E były pending/E0, historyczny D/P nie stanowi dowodu formalnego DG-01/E3; wykorzystać wcześniejsze pokrycie, uzupełnić brakujące odczyty. Audyt naprawczy nie jest czystym odczytem; DK-01 i odbiór po naprawie otwarte. Manifest po odbiorze, bez dodatkowego CI/PDF, lokalnego checkoutu i formalnych awansów. Odbiór techniczny 10–14 odroczony do usunięcia blokady AA.
