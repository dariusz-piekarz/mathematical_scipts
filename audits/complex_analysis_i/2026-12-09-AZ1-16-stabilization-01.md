# AZ1-16 — pierwszy odczyt stabilizacyjny

Wejście 72e9604f377a4baf231a9fb06c7c9b50d23877be, wyjście d1a4fdb4883d3250f72366190751fe294fb2c04e (49dbeec823c5222ad291f6bcbd94f1a86fe6f3ad). AGENTS.md 618c1b2f9e100ef6d42383c81d6e18c3a866d656 oraz dokumenty procedur i rejestry ponownie pobrano. Plan 724a5c24acf7c7878c7b018f52d298ecda4a714e. Zależności AZ1-01/05/07/09/13/14/15: 7/7 zgodnych blobów z poprzednim audytem. Odczyt wszystkich czterech sekcji na wejściu, z zachowaniem wcześniej udokumentowanych rachunków.

## Teoria — R3/S3 według jednostek raportu naprawczego

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Konwencje | PASS | PASS | Typy przestrzeni, kół, funkcji, dróg i współczynników; zakres sekcji 1–2 jawny. |
| az1:def:residue | PASS | PASS | Jednoznaczność Laurenta na kole nakłutym, współczynnik a_{−1}. |
| az1:prop:residue-integral | PASS | PASS | Promienie w dopuszczalnym zakresie; porównanie na wspólnym okręgu. |
| Rozszerzenie lokalnego residuum | PASS | PASS | W,g,c oraz warunek istnienia koła nakłutego; meromorficzne ograniczenie ma wartości skończone. |
| az1:prop:residue-linearity | PASS | PASS | Wspólny promień i liniowość całki. |
| az1:prop:residue-vanishing i uwaga | PASS | PASS | Współczynniki jawnie związane z f; pochodna holomorficzna i zerowy współczynnik; bez odwrotnej implikacji. |
| az1:cor:residue-local-primitive | PASS | PASS | Indeks określony przed użyciem, kryterium pierwotnej i całki; r/2 dopuszczalny. |
| Kontekst sekcji 2 | PASS | PASS | Jawne wznowienie założeń c,r,f. |
| az1:thm:residue-pole-formula | PASS | PASS | Przedłużenie na pełne koło, jednoznaczność, Taylor i indeks m−1. |
| az1:cor:residue-simple-pole i uwaga | PASS | DEFEKT | Sam wniosek i dowód bez defektu; w następującej uwadze nie zadeklarowano ponownie h i m. Poprawiono wyłącznie uwagę; odczyt punktowy po zmianie pozostaje otwarty. |
| az1:thm:residue-quotient-simple-zero | PASS | PASS | v'(c)≠0, rozkład i niezerowy mianownik, promienie wspólne; oba przypadki u(c), zbieżność szeregu K. |
| Uwaga o osobliwości istotnej | PASS | PASS | Odwołanie do współczynnika Laurenta i wzoru całkowego, bez rozszerzenia formuły biegunowej. |
| Kontekst cyklu | PASS | PASS | Pierścień Z, moduł, otwarta dziedzina, indeks poza śladem i całka. |
| az1:thm:residue-theorem | PASS | PASS | K zwarty w U, S∩K skończony, wybór promieni z zapasem; indeks cyklu pomocniczego w trzech przypadkach; Cauchy na U\\S, pusta suma i cykl zerowy. |
| az1:cor:meromorphic-residue-theorem | PASS | PASS | Względnie domknięty dyskretny zbiór biegunów, całka po skończonych wartościach. |
| Kontekst zewnętrza | PASS | PASS | V_R dla każdego dodatniego skończonego R, zakres f. |
| az1:def:residue-infinity i lokalność | PASS | PASS | Inwersja na kole nakłutym, g holomorficzna, wspólne zewnętrze i niezależność ograniczeń. |
| az1:prop:residue-infinity-integral | PASS | PASS | Odwrócenie drogi, pochodna inwersji, oba znaki i współczynnik Laurenta. |
| Uwaga o osobliwości w ∞ | PASS | PASS | Nie wymaga bieguna; czynnik zmiany zmiennej. |
| az1:thm:sum-residues-infinity i końcowa uwaga | PASS | PASS | S skończony, wszystkie lokalne residua istnieją, duży okrąg, przypadek pusty, ograniczenie zastosowania dla nieograniczonego zbioru biegunów. |

Wynik: 19/20 grup teorii po pierwszym czystym odczycie, 11/11 dowodów czystych. Jedna grupa wymaga punktowego domknięcia pierwszego odczytu. Zmiana tylko w nienumerowanej uwadze o biegunie wyższego rzędu; wszystkie 11 środowisk proof i 7 środowisk przyklad identyczne znakowo. Nie zmieniono tez ani danych.

## Przykłady — pierwszy czysty odczyt 1/1

| Etykieta | R3 | S3 | Odczyt szczegółowości, bez ponawiania rachunków |
|---|---|---|---|
| az1:ex:pole-zero-residue | PASS | PASS | Dziedzina i holomorficzność, klasyfikacja i współczynniki podane. |
| az1:ex:essential-residue | PASS | PASS | Złożenie holomorficzne, seria i uzasadnienie istotności, promień całki. |
| az1:ex:residue-simple-pole | PASS | PASS | Wielomiany na wskazanym kole, proste zero i odsyłacz. |
| az1:ex:residue-higher-pole | PASS | PASS | Funkcja pomocnicza i jej pochodna, rząd bieguna uzasadniony. |
| az1:ex:residue-cycle-indices | PASS | PASS | S i cykl określone, ślady omijają S, oba indeksy i lokalność residuów, hipoteza U=C. |
| az1:ex:residue-infinity-sign | PASS | PASS | Zewnętrze i inwersja, znak, orientacja. |
| az1:ex:sum-residues-rational | PASS | PASS | Dziedziny, zera i koła, zastosowanie wzoru w zerze, bilans. |

Wszystkie 7/7 korzystają z jednorazowej kontroli rachunkowej w raporcie repair-01; źródła przykładów i zależności zgodne, bez ponownego przeliczania. Sceptyczny odbiór otwarty.

## Statyka i dalszy krok
21 etykiet, 32/32 lokalnych odsyłaczy, 38 niezmienionych wystąpień kwalifikowanych (28 różnych celów, poprzednio zweryfikowanych na zgodnych blobach), poprawnie zagnieżdżone środowiska. Wykonawczy resolver, pełna kontrola archiwów, formalne DK-01/E3/DG-01 i odbiór techniczny otwarte. Bez aktywacji i zmian ITER6. Najpierw punktowe domknięcie pierwszego odczytu uwagi o biegunie wyższego rzędu, następnie druga stabilizacja teorii oraz sceptyczny odbiór przykładów.
