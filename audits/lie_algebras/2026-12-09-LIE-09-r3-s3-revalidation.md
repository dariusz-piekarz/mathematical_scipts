# LIE-09 — lokalna rewalidacja R3/S3 (09.12.2026)

Diagnoza: 2026-12-09-LIE-09-r3-s3-diagnostic.md. Stary blob 689ff3ea47b3658773453b1d1638d2d2a0877419, nowy 560de7eaaf6cdadb7232b7f00c83078c348b273d. 59 kontrolowanych zamian w cf8e642e3e3401f630d49fe6730c629dca45a83d, 7 doprecyzowań po lokalnym odczycie w 0363c89ccb413daf46d0f95e0997979e39acf11e. Historyczny odbiór E3/DG-01 na starym blobie: 2026-12-08-LIE-05-09-technical-acceptance.md, 5/5 dowodów, 2/2 przykładów, CI 48105326553, PDF 61–65. Odczyt zmienionych jednostek i odpowiadających dowodów/rachunków zgodnie z AGENTS §5.1; bez powtarzania 2+1/1+1.

| Jednostka | R3 | S3 | Wynik lokalnego odczytu |
|---|---|---|---|
| Motywacja | PASS | PASS | Jawny zakres półprostych skończenie wymiarowych algebr nad algebraicznie domkniętym ciałem char. zero; nie ogranicza ogólnego lematu Fittinga. |
| aa:lem:lie-fitting | PASS | PASS | Całkowite wykładniki, typy obu ograniczeń, wektory w V. Stabilizacja jądra i obrazu i argument wymiarowy bez zmian, także d=0. |
| aa:def:lie-fitting-null | PASS | PASS | Endomorfizm ad_x i potęgi jawne; podprzestrzeń przez stabilizację. |
| aa:lem:lie-fitting-subalgebra | PASS | PASS | Typ D i współczynników w K, indeksy i dolny szereg centralny; brak dzielenia, więc dowolna charakterystyka. |
| aa:tw:cartan-generic-fitting | PASS | PASS | Topologia przeniesiona z K^n, niezależność bazy przez wielomianową zmianę współrzędnych i jej odwrotność, n=0 osobno. O jawnie niepusty otwarty, x dowolny. Przecięcie flagi i indukowane ilorazy mają właściwe typy; zerowanie lambda_i(x) implikuje lambda_i=0. U/c jako niezerowy skończenie wymiarowy K-moduł reprezentacji, nie iloraz algebr Liego. Engel stosowany do całego obrazu nilpotentnych operatorów. |
| aa:tw:cartan-toral-equivalence | PASS | PASS | S,N i W_mu określone na g, odwrotność zapisana w End_K(W_mu); N_mu^k=0 wynika z N^k=0. Rozkład na składowe i centralizator s, wybór h przez największy wymiar, ograniczenie do c nilpotentne i diagonalizowalne; obie inkluzje zachowane. |
| aa:cor:cartan-conjugacy-full | PASS | PASS | Jawny automorfizm i jego działanie, rząd tylko z wcześniejszego wniosku dla g≠0; przypadek zerowy osobno. |
| aa:prz:lie-fitting-sl2 | PASS | PASS | g, K, E_ij, wektory i skalary zadeklarowane. Zachowane jądra, normalizator Ke, wartości własne ad_h, wniosek o maksymalnej toralnej. |
| aa:prz:cartan-nontoral | PASS | PASS | K, baza, x i skalary, centrum jawne. Obie kontrimplikacje zachowane. |
| Uwaga | PASS | PASS | Regularność względem ustalonej maksymalnej toralnej, równość Fittinga i jądra dla każdego elementu toralnego. |

10/10 zmienionych jednostek po lokalnej rewalidacji; dwie niezmienione (komentarz po dowodzie i schemat) zachowują ustalenia diagnostyki. DK-01 merytorycznie PASS 12/12 w obu osiach.

Uzgodnienie konkretnych zastosowań aktualnych zależności: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c — działanie dołączone, derywacje, szeregi, flaga w charakterystyce zero, Engel dla skończenie wymiarowej niezerowej przestrzeni i relacje sl2; LIE-03 62c47b460862349d6fae32fa07697839883cb791 — kryterium półprostoty i forma Killinga sl2; LIE-04 60631c157127233a44827c472ed5f17fa94b1344 — rozkład Jordana, definicje toralności i Cartana, centralizator maksymalnej toralnej; LIE-08 374bf68e02057b1321b87316cf4a984f684ec71d — Zariski (n≥1, n=0 oddzielony), regularność, sprzężoność, rząd (dla g≠0). Hipotezy i konteksty zgodne z użyciami. Historyczne dependency_blobs pozostawić.

Kontrola przyrostowa: 9/9 etykiet w identycznej kolejności, 22/22 różnych celów ref zachowane, sekwencje środowisk identyczne. Manifest wpisu LIE-09 przeliczony po potwierdzeniu starego SHA-256 i długości: 20894 bajtów, SHA-256 faec9beb199e78c7994dea5283684aa40f142f3fd6fcba20693bfe8e13c19446. Bez wykonawczego generatora, pełnego resolvera, P2, aktualnego CI/PDF. Zachować historyczne E3/DG-01 i ich dowody na starym blobie. Metadane i plan do uzgodnienia; globalny odbiór techniczny oddzielny.
