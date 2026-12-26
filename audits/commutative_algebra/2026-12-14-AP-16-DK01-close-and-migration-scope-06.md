# AP-16 — lokalne zamknięcie DK-01 i zakres migracji

AP-owner, wyłącznie nieaktywny szkic. AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c. Źródło eab702623bbbccf8cfc44bb1176edddf3ad44682, bez zmian.

## Czysty odczyt przykładu
ga:ex:local-affine-regular (wiersze 456–526): R3 PASS, S3 PASS. Sprawdzono ewaluację w zerze i jej jądro, maksymalność, noetherowskość i lokalność, ciało reszt, mapę algebr z gradacją, zachowanie gradacji w lokalizacji, wymiar zanurzeniowy, przypadek n=0 i kierunek translacji wraz z odwrotnością. Historyczny rachunek nie był powtarzany. Jednorazowa rewalidacja zmienionego zakresu wystarcza zgodnie z §5.1; nie nadaje formalnego E3.

Łączne pokrycie lokalne: teoria i kontekst 11/11 R3 i S3 PASS (raporty 02–05), przykład 1/1 R3 i S3 PASS, historyczne bloki dowodowe 7/7 rozliczone, 12 etykiet. DK-01 merytorycznie zamknięte na blobie szkicu; formalne E3/DG-01, technika i migracja otwarte. Brak nowych obliczeń lub teorii.

## Zakres migracji i zależności
Porównano 9/9 fizycznych blobów zależności z aktualną gałęzią ap-13-15-central-integration-2026-12-14: AA-16 i AP-01/02/03/04/09/10/13/14 identyczne z raportem 05. Donor ALG-17 na szkicu i tej gałęzi c4b9716fd0896836f5bb5c9699d6e0cd0444fd1d; na ITER6 257c3866d21f16ccfe49d2858435dc97717d8c5e, więc nie przenosić zmian wprost na ITER6.

9 historycznych etykiet do zachowania i aliasowania ALG-17 → AP-16: ga:ex:local-affine-regular, ga:def:local-hilbert-samuel, ga:thm:local-hilbert-samuel-polynomial, ga:lem:local-hilbert-samuel-quotient, ga:lem:local-chain-hilbert-bound, ga:lem:local-system-parameters, ga:lem:local-primary-generator-bound, ga:thm:local-hilbert-samuel-dimension, ga:cor:local-krull-height. 5 wystąpień ref w przenoszonym zakresie donora; 9 dalszych ref pozostających w ALG-17 (wiersze 568, 760, 1312, 1326, 1327, 1329, 1381, 2268, 2972) do kwalifikowanego przekierowania. Zakres wstępny, pełny skan aktywnych i archiwalnych importerów poza donorem otwarty. Nie usuwać zbiorczego przykładu AP-21 ani definicji regularności schematu. Przed zapisem potrzebne uzgodnienie ALG-owner i bazy, zachowanie pozostałych dowodów, archiwum, aliasy, manifesty, rejestry i test migracyjny.

## AP-15 / blokada centralna
Odczyt GitHub PR: #46 open mergeable=false; #49 draft open mergeable=true do gałęzi #46; #53 draft open mergeable=true do gałęzi #49; #54 draft open mergeable=false do ITER6. #58 zwrócił 404, nie ustalono jego statusu. AP-15 lokalne CI/PDF i matematyka zakończone według planu; centralne bramki niepotwierdzone. Nie scalać na siłę ani nie modyfikować przypiętego kandydata. Nie uruchomiono CI/PDF/resolvera; bez formalnych awansów.

Następnie pełna mapa importerów dziewięciu etykiet, przygotowanie nieaktywnego preview i propozycji aliasów na zgodnej bazie, ograniczone przekazanie ALG-owner; aktywacja dopiero po uzgodnieniu zależnego stosu.
