# LIE-16 — audyt naprawczy i zachowane dowody historyczne (09.12.2026)

Odczyt standardów i przydziału LIE-owner na 7570205277dc8b881f506e537d9fbd5a5267284c. Źródło chapters/pl/lie_algebras/16-wzor-wymiarowy-weyla.tex, blob 6bc76f6669a00d7f1ed56fdbc5a73bb0ba836ee4 -> e4befd1029e980fda8e9ebdaf2c4c0afa1e43ee0, commit 23d3cad068cae97675fb959356b58ab4b8c0d165. 30 kontrolowanych zamian oraz ujednolicenie indeksu K wymiaru. Nie dodano wyników ani przykładów, nie zmieniono etykiet. Inwentaryzacja i historyczne porównanie AA-71: poprzedni raport 2026-12-09-LIE-10-15-preflight-and-LIE-16-inventory.md.

## Jednostki i defekty
R3/S3 osobno; poniższe stany dotyczą audytu naprawczego, nie czystego odczytu po zmianach. Każda naprawiona jednostka wymaga weryfikacji; DK-01 pozostaje otwarta.

| Jednostka (wiersze po naprawie) | R3 | S3 | Naprawa / zakres |
|---|---|---|---|
| 5–11, kontekst i motywacja | defekt naprawiony | defekt naprawiony | homomorfizm sumujący współczynniki, typy K, g, h, Phi, Delta, h_i, t_alpha, P, P_+, rho, L(lambda), E, znak, alternant, pierścień grupowy, wymierność i normalizacja |
| 15–21, definicja specjalizacji | defekt naprawiony | defekt naprawiony | R-liniowe rozszerzenie z bazy, jawny indeks mu |
| 22–26, własności specjalizacji | defekt naprawiony | defekt naprawiony | dobre określenie, jedynka, mnożenie na skończonych sumach, zakres lambda, F, v, t |
| 28–40, teza symetrii | otwarte po zmianie kontekstu | otwarte po zmianie kontekstu | zachowano tezę, alternant i rho określone wcześniej |
| 41–52, dowód symetrii | otwarte po zmianie | defekt naprawiony | wyznacznik odwrotności, inwersja grupy, specjalizacja tożsamości mianownika |
| 54–67, teza rzędu znikania | defekt naprawiony | defekt naprawiony | ścisła dominacja, całkowite k, zerowa potęga |
| 68–80, dowód rzędu znikania | defekt naprawiony | defekt naprawiony | dodatnie parowania, zakresy, analityczne przedłużenie ilorazu, współczynniki Taylora |
| 84–94, teza wzoru | otwarte po zmianie kontekstu | otwarte po zmianie kontekstu | zachowano obie postacie wzoru |
| 95–108, dowód wzoru | otwarte po zmianie | defekt naprawiony | jawna lambda i skończony moduł, tożsamość w Z[P], zakres iloczynów, zachowana identyfikacja wymiernych parowań |
| 110–119, wniosek | defekt naprawiony | defekt naprawiony | wielomian w formalnej zmiennej X, wartości dla całkowitych m, stopień |
| 120–122, dowód wniosku | defekt naprawiony | defekt naprawiony | m lambda w P_+, dodatnie mianowniki, wymierność |
| 126–134, A1/A2 | defekt naprawiony | defekt naprawiony | modele, całkowite a,b, czynniki wzoru, identyfikacje reprezentacji naturalnej, sprzężonej i dołączonej |
| 136–156, B2 | defekt naprawiony | defekt naprawiony | model i kolejność korzeni, wspólne skalowanie, uzasadnienie tabeli i czynników, najwyższy korzeń oraz prostota |
| 158–181, G2 | defekt naprawiony | defekt naprawiony | model, całkowite a,b, jawne czynniki, najwyższy korzeń i identyfikacja reprezentacji dołączonej |
| 183, zakończenie | defekt naprawiony | defekt naprawiony | nieizomorficzność przez klasyfikację wag najwyższych, odsyłacz do wymiarów |

## Zależności i kontrola statyczna
Na 23d3cad068cae97675fb959356b58ab4b8c0d165 odczytano następujące źródła i ustalono właścicieli jawnych celów odsyłaczy:
- LIE-01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a
- LIE-04 3e2a5f60f2b4a3abffeff8e221013125df8563a9
- LIE-05 7316c39e9fb5d1f93f24a03157fad02509676d0c
- LIE-06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3
- LIE-10 6acaf291bdbf941ce699c1afdfc920d43e271e8f
- LIE-12 9bc75d67cb910f72920df49aa20a638275be8075
- LIE-13 dec2c032ad114e5119a1e1f56224bc9791876515
- LIE-14 9701535887b55b1c76f65f20bda54bd4ddfcb965
- LIE-15 d6d882df0d94dba70ce6d55a0580a25b9aef8e10

25/25 różnych jawnych celów ref odnaleziono dokładnie raz w sprawdzonych źródłach, 9 etykiet zachowanych, środowiska zrównoważone, 4 dowody i 3 przykłady. Nie jest to globalny resolver ani kompilacja. Historyczne DIM-01/02 zachowane (skrypt 057e6c737afe0a63f24ba63f3c7808dedcba0192); nie zmieniono danych ani wyników obliczeń, wykorzystano historyczne dowody i uzupełniono uzasadnienia. Nie ponawiano testów. Aktualne M/E nie mają formalnego E3/DG-01 dla LIE-16, więc nie przypisujemy automatycznie wyjątku §5.1; wykorzystać udokumentowane wcześniejsze pokrycie, uzupełnić brakujące czyste odczyty zmienionych jednostek. Bez formalnego awansu, CI/PDF i wykonawczego P2; manifest po odbiorze. Następnie uzgodnienie metadanych i pierwszy czysty odczyt zmienionego zakresu, R3/S3 i zależności; techniczny odbiór LIE-10–15 po usunięciu blokady AA.
