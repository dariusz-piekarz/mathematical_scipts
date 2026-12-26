# LIE-17 — audyt naprawczy R3/S3 i zachowanie pokrycia historycznego (09.12.2026)

Przegląd materiałowy: bcac90b7770c045788f5f47a9bc2cb7186af47a7. Źródło przed 02c558c6f468eb4b15291f7868cfd64b7b8b5bed, po e568b6d885c1c6ec65603f7f79d3b70ffd549618; commity 24c18745bb739f13a48d2653d5d5e00d6f5d47ea i bf35d627bc8fafb135116e4ec50faf9c1e501e20. 37+3 kontrolowane zamiany. 5 sekcji, 4 dowody, 2 przykłady, 8 etykiet bez zmian; sekwencja środowisk zachowana. 18/18 różnych jawnych celów ref zidentyfikowanych w źródłach lokalnych na pierwszym commicie; druga poprawka nie zmieniła ref. Odczyt ręczny API, nie wykonawczy resolver/P2.

## Jednostki i zakres napraw

R3/S3 w poniższej tabeli oznaczają ustalenia przed korektą; „naprawiono” nie jest czystym odczytem po zmianie ani formalnym statusem. Oddzielny odbiór pozostaje otwarty.

| Jednostka | R3 | S3 | Naprawa |
|---|---|---|---|
| Kontekst i wysokość | defekt: dobrze określona wysokość i rho w P bez jawnego uzasadnienia | defekt: E, h_i, s_i, L(lambda), A_nu, indeksy | wskazane definicje, typy, podmonoid Q_+, baza, rho i identyfikacja całkowitych |
| Funkcja partycji | skończoność wykazana | defekt: jawny kwantyfikator | doprecyzowano argument |
| Argument skończoności | PASS w dawnym zakresie | defekt: indeksy | jawne Phi^+ |
| Rodziny P_j | defekt: przypadek j=0 i skończoność nie w pełni zdefiniowane | defekt: typ i indeksy | definicja krotek, pusta rodzina, dopisanie zer |
| Rekurencja | historyczny dowód zachowany | defekt: zakres j | jawny zakres, dowód bez zmiany |
| Nieodwracalność | defekt: brak uzasadnienia | defekt: alpha | homomorfizm augmentacji dowodzi nieodwracalności |
| Moduł funkcji | konstrukcja poprawna | defekt: typ Hf, G, indeksy, identyfikacja e^0 | jawna dziedzina, współczynniki, podmoduł, funkcja delta |
| Funkcja tworząca | defekt: przypadek pustego iloczynu niejawny | defekt: kwantyfikatory | j=0, nu, rodziny i argumenty P |
| Wzór Kostanta | historyczna tożsamość bez zmiany | defekt: odwołanie AA-69, lokalne parametry | kontekst, lambda/mu, w, odsyłacz do mianownika |
| Klasa modulo Q | historyczny argument zachowany | defekt: zakres i, lambda/mu | jawne ustalenia |
| Algorytm tablicowy | rekurencja i terminacja zachowane | defekt: typy T_j, I_n, n, b_j | pełna dziedzina indeksów, współrzędne E i zakresy |
| Algorytm orbity | defekt: związek znaku z wyznacznikiem niejawny | defekt: zakres danych, znaczenie parowania, argument P | rho, iloczyn skalarny, znak, nu-(mu+rho) |
| A1 | rachunki historyczne zachowane | defekt: wybór lokalnego układu i omega | g, h, P, rho, grupa Weyla; aktualny odsyłacz |
| A2 | defekt: uzasadnienie nieprzywiedlności reprezentacji dołączonej i jawne działanie odbić | defekt: wybór układu, krotności, kolejność i znaki | prostota, najwyższy korzeń, współrzędne i s_i, k_i, znak identyczności, mu poza nośnikiem |

Wstęp i zakończenie: historyczne odwołania AA-68/69/70/71 zastąpiono odsyłaczami do aktualnych wyników; komentarz migracyjny poprawiono na LIE-17 (historyczny AA-72). Nie dodano wyników ani przykładów. W module funkcji nie wprowadzono iloczynu dowolnych nieskończonych szeregów.

## Zależności

Przypięte źródła jawnych odsyłaczy (na 24c1874):
- LIE-05 7316c39e9fb5d1f93f24a03157fad02509676d0c (model rzeczywisty korzeni)
- LIE-06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3 (baza korzeni prostych)
- LIE-10 6acaf291bdbf941ce699c1afdfc920d43e271e8f (krata, przestrzeń wagowa)
- LIE-12 9bc75d67cb910f72920df49aa20a638275be8075 (klasyfikacja i A1)
- LIE-13 dec2c032ad114e5119a1e1f56224bc9791876515 (pierścień grupowy, augmentacja, charakter)
- LIE-14 9701535887b55b1c76f65f20bda54bd4ddfcb965 (rho, alternanty, mianownik, regularność)
- LIE-15 d6d882df0d94dba70ce6d55a0580a25b9aef8e10 (wzór charakterów)
- LIE-16 9793ceb246e39d2fc84d3871cc2bfc6ab328acb6 (wzór wymiarowy, motywacja)

Historyczne raporty AA-72 I–VI dokumentują dowody i rachunki KMF-01/02 na skrypcie 182ed4998ef59dce8c422b072a4652f7b7b7564f; nie powtarzano rachunków. Zmiany nie modyfikują danych ani wyników A1/A2. Wykorzystanie historycznych odbiorów zależy od zgodności kontekstu i zależności; formalne E3 i DG-01 LIE-17 nadal otwarte (E0/pending). Nie utożsamiać historycznego CI/PDF z nowym.

## Punkt wznowienia

Audyt naprawczy zakończony, oddzielny czysty odczyt zmienionych jednostek i uzgodnienie metadanych M/E/inwentaryzacji otwarte. Wykorzystać rzeczywiste historyczne pokrycie; bez powtarzania odebranych rachunków. Nie nadawać formalnych statusów ani nie aktualizować manifestu przed odbiorem. Bez dodatkowego CI/P2, bez ingerencji w AA; techniczny odbiór LIE-10–16 wciąż blokuje 11 regresji AA. Szkic 18 wstrzymany.
