# LIE-17 — uzgodnienie pokrycia historycznego, domknięcie merytoryczne DK-01 (09.12.2026)

Migawka 276c7c2e93e7fd9e466333ec82dfd812037c7ac8. Aktualny blob e568b6d885c1c6ec65603f7f79d3b70ffd549618; przed naprawą 02c558c6f468eb4b15291f7868cfd64b7b8b5bed, historyczny 74ce108e02500804172271157af3792ce98fa83b. Odczytano AGENTS, DG-01, standard E3 i DK-01. Raport naprawczy f8ad996d0cbee6e7b800ab5f042fc086feb0103f i czysty odczyt 6b167a2278558f2c9d6290c9b0844c17314ae736. Wszystkie osiem przypiętych źródeł i skrypt KMF zgodne z ostatnim odczytem. Tryb ręczny API.

## Mapa rzeczywistego pokrycia

AA-72: raport V (2b7aa291e9e56588ba83ed9e49a93b7e4633a7f3) i VI (cc2632272292c8fc3136818a0ad43256504f2f02) dokumentują dwa czyste odczyty identycznego źródła po korekcie technicznej, VII przekrojowy (4bec132fdafc070f794c4fa11e173879be028dfc) niezależną kontrolę wszystkich czterech dowodów, algorytmu i przykładów. Wyniki historyczne nie są nowymi przebiegami na aktualnym blobie i nie nadają formalnego statusu E3/DG-01. Przenosimy ich rzeczywiste pokrycie argumentów po uzgodnieniu zależności i jednorazowym czystym odczycie zmienionych jednostek. Nie wpisujemy fikcyjnych nowych 2+1/1+1.

| Jednostka i zakres aktualnych wierszy | Dowód historyczny | Uzupełnienie lokalne | R3 | S3 |
|---|---|---|---|---|
| Kontekst i wysokość 5–9 | V/VI/VII: hipotezy, rho, dodatnia wysokość | 01: typy i baza E, aktualne odsyłacze | PASS | PASS |
| Funkcja partycji 13–23 | V/VII: rodziny, P(0) | 01: jawna dziedzina | PASS | PASS |
| Skończoność 24–26 | V/VII: ograniczenie wysokością | 01: jawne indeksy | PASS | PASS |
| P_j 28–34 | VI: baza rekurencji | 01: krotki, przypadek pusty i dopisanie zer | PASS | PASS |
| Rekurencja 36–46 | V/VI/VII: dwie bijekcje i puste klasy | 01: zakres j i stosowalność | PASS | PASS |
| Nieodwracalność 50 | V/VII: zakaz odwracania w pierścieniu | 01: homomorfizm augmentacji | PASS | PASS |
| Moduł funkcji 52–58 | V/VI/VII: skończone mnożniki i łączność | 01: typy, e^0, podmoduł | PASS | PASS |
| Funkcja tworząca 60–85 | V/VI/VII: przesunięcie, lokalna skończoność | 01: kwantyfikatory, j=0 | PASS | PASS |
| Wzór Kostanta 89–117 | V/VI/VII: CF, CB, współczynnik | 01: lokalny kontekst i właściciele twierdzeń | PASS | PASS |
| Klasa modulo Q 119–126 | V/VII: zachowanie klasy | 01: parametry i zakres odbić | PASS | PASS |
| Tablice 130–140 | V/VI/VII: porządek, granice, koszt | 01: I_n, T_j, b_j | PASS | PASS |
| Orbita 142 | V/VI/VII: regularność, znak, terminacja | 01: iloczyn skalarny i argument funkcji | PASS | PASS |
| A1 146–154 | V/VI/VII, KMF-01 | 01: lokalny kontekst i odsyłacz | PASS | PASS |
| A2 156–168 | V/VI/VII, KMF-01/02, niezależny model GT | 01: lokalne dane, prostota i odbicia | PASS | PASS |

Wstęp (5) i komentarz końcowy (170) nie wprowadzają nowego wyniku ani dodatkowego przykładu: cel i ograniczenie zastosowania są jawne. Sekcje 1–5 pokryte, poza zakresem tylko komentarz źródłowy, nagłówki i białe wiersze.

## Brakujące potwierdzenie szczegółowości, nie powtórzenie dowodów

W nowo dopisanym uzasadnieniu (50) unitalność augmentacji jest konieczna i rzeczywiście wynika z LIE-13: obraz jednostki jest 1, obrazu czynnika 0 nie da się odwrócić. W (28–34) wstrzyknięcie krotek z dopisanymi zerami zachowuje wagę także dla j=0; nie powstaje dodatkowy rozkład z pustej rodziny poza zerem. W (52–58) podmoduł skończenie wspartych funkcji jest zamknięty na działanie, więc utożsamienie e^0 nie miesza wektora zero z jedynką. W (62–82) pusty iloczyn działa jako identyczność. W (130–140) u-b_j nie może wyjść przez górną granicę skrzynki; ujemna współrzędna wyklucza rozkład. W (142) znak jest wyznacznikiem jednoznacznego w, a nie parzystością arbitralnie wybranej reprezentacji bez uzasadnienia. Nie znaleziono nowej koniecznej poprawki. Pozostałe historyczne argumenty nie wymagają ponownego odczytu od podstaw.

E3 — sceptyczne potwierdzenie tylko uzupełnionych fragmentów przykładów po odczycie 01: A1 lokalne założenia odpowiadają klasyfikacji LIE-12, oba składniki są określone także dla ujemnych b; parzystość wyklucza błędny przypadek na brzegu i odwołanie do przykładu Verma jest właściwe. A2: prostota zapewnia brak właściwych podmodułów, najwyższy korzeń jest wagą najwyższą, a znaki i współrzędne odbić w zadanej bazie nie zmieniają danych rachunku. Rozkład na krotności k_i jest odtwarzalny z dwóch równań; przykład m_0(-rho) sprawdza nieobecną wagę i uzasadnia potrzebę naprzemiennej sumy. W obu przypadkach dane, cele, założenia, użyty wzór, wyniki i przypadki brzegowe wystarczające; brak dodatkowych obliczeń przykładowych poza tymi dwoma środowiskami (algorytmy mają funkcję konstrukcji i argumentu teoretycznego). Nie powtarzano KMF ani niezależnego modelu A2. Aktualny odczyt uzupełnia historyczne dowody, nie zastępuje technicznego E3.

## Decyzja

Merytorycznie DK-01 PASS (14/14 na obu osiach), DG-01 i E3 mają pokrycie merytoryczne 12/12 teorii (4/4 dowodów) i 2/2 przykładów przy wykorzystaniu rzeczywistej historii oraz lokalnego odczytu. Nie nadano formalnego DG-01 ani E3. TeX bez zmian. Manifest przeliczony w całości: 16/17 zgodnych bez zmiany, jedyny zmieniony wpis 17 = 17967 bajtów, SHA-256 ef13a517daaa2d0a5cf3e4b5728e553a1ef1a3ed06d33ecf315c212fc9cb7ed6; implementację SHA-256 sprawdzono na wektorze abc i zgodności pozostałych 16 wpisów. Commit 476ace12008e3ed1e6373750ed81b3c607393957, blob b9e14a8e4143ed083ed57083bbaf0cc152f79c84. Nie uruchomiono generatora CLI ani nowych CI/PDF/P2; brak nowych dowodów technicznych. Następnie uzgodnienie M/E/inwentaryzacji i sprawdzenie blokady AA przed zbiorczym odbiorem 10–17. Szkic 18 wstrzymany.
