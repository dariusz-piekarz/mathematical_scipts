# AP-14 — audyt naprawczy DK-01, sekcja 3 (13.12.2026)

AP-owner; gałąź ap-14-inactive-draft-2026-12-13. Odczyt AGENTS.md i raportu partii 03. Stary blob cf0c98c63c236458ab2be3ec6eb923386742a492, nowy 6edb9f31dbfccae486a6ceb649a7d9a57fc21e60, commit a110a626b27d4c9252813b2adc34867e0c7b340a. Sekcja 3 wyłącznie; sekcje 1,2,4 znakowo niezmienione.

| Jednostka | R3 przed naprawą | S3 przed naprawą | Rozliczenie |
|---|---|---|---|
| ga:thm:local-krull-intersection | defekt | defekt | Uzupełniono przypadek pierścienia zerowego (Nakayama w AP-04 zakłada niezerowy pierścień), odsyłacz do definicji radykału, zakres indeksów, skończone generowanie podmodułu i jawne zastosowanie Artina–Reesa; lokalny przypadek z niezerowym A. |
| ga:cor:local-finite-order | defekt | defekt | Zdefiniowano formę początkową przed użyciem, dziedzinę i przeciwdziedzinę rzędu, uporządkowanie z +infty, istnienie i jednoznaczność indeksu, dowód nierówności także dla ab=0 i równoważność z niezerowym iloczynem form. |
| ga:cor:local-graded-domain | PASS | defekt | Jawne kwantyfikatory i równość rzędów, odsyłacz do poprzedniego wniosku; skończoność rzędu iloczynu implikuje ab różne od zera. |
| ga:ex:local-krull-jacobson | PASS | defekt | Typy A,M,I, jednostka i generowanie M, jawny zakres potęg, maksymalność ideałów z ilorazów przez rzutowania; do J(A)=0 wystarczają dwa ideały maksymalne o przecięciu zero. Historyczne rachunki bez zmian. |

Audyt naprawczy, nie czysty odczyt. Trzy historyczne dowody i jeden historyczny przykład; jednorazowa rewalidacja zmienionych jednostek po rozliczeniu historycznego pokrycia pozostaje otwarta. Bez nowych przykładów. 713 wierszy całego szkicu, 18 etykiet, 10 dowodów, trzy historyczne przykłady; 4/4 lokalne ref i 12/12 wystąpień atlasref (9 różnych celów) statycznie. Bloby zależności:
- AP-03: fab27aff85f00ad8f51f064afce1b47192234ec9
- AP-04: 2b155a23e66525c6cdf9781efb5522801e7d97f2
- AP-06: c3a50bae96c11f80748e707f8355b1b5c55ea2ce
- AP-09: a847a44ab9910c24b241e67ec9a9db5634cd5c11
- AP-13: 6f94b4be566c2eaeb61267d2771c7e36b4518936

Następnie AP-14 sekcja 4: rozszerzona algebra Reesa, płaskość nad k[t], izomorfizmy ilorazu i lokalizacji, skończoność typu. Potem uzgodnienie historycznych odbiorów ALG-17/18 i rewalidacja naprawionych jednostek, 2+1 wyłącznie nowej teorii. Bez aktywacji, formalnych statusów ani CI/PDF; bez ponawiania AP-13.
