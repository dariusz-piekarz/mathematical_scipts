# AP-16 — czysty odczyt partii 04, przykład i zależności

AP-owner; AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c. Źródło f26f7b84d6dcb8d5c4082129e14d57761598b46d → eab702623bbbccf8cfc44bb1176edddf3ad44682, commit 55309d99b1046c91bd90e379bfa3fade88b7ece7.

## Odbiór partii 04
Wiersze 331–451 przed zmianą: ga:lem:local-primary-generator-bound, ga:thm:local-hilbert-samuel-dimension, ga:cor:local-krull-height z dowodami. R3 3/3, S3 3/3. Sprawdzono potęgę ideału maksymalnego i przypadki r=0, e=0, filtrację i długość, porównanie wielomianów, zastosowanie układu parametrów i lokalizacji w ideale pierwszym. W zapisie końcowym poprawiono wyłącznie leksykalne „Monomiany” → „Jednomiany” oraz zastąpiono ogólny odsyłacz AP-02 konkretną etykietą istniejącego twierdzenia o lokalizacji. Te dwie poprawki są techniczno-redakcyjne, bez zmiany matematyki. Łącznie 11/11 jednostek teorii i kontekstu odebranych lokalnie w partiach 03–05, 7/7 historycznych dowodów rozliczonych w partiach 03–04.

## Przykład
ga:ex:local-affine-regular: R3 PASS, S3 defekt przed naprawą. Uściślono punkt 0, pierścień współrzędnych, jądro ewaluacji, maksymalność, noetherowskość i lokalność, identyfikację ciała reszt, strukturę k-liniową kolejnych ilorazów, izomorfizm algebr z gradacją, stopień jeden, regularność i przypadek n=0, automorfizm translacji oraz indukowany izomorfizm lokalizacji. Nie zmieniono danych, metody ani wyniku historycznego rachunku. Odczyt po naprawie pozostaje otwarty. Brak nowego przykładu.

## Lokalne zależności
Na gałęzi szkicu odczytano rzeczywiste pliki właścicieli, nie tylko rejestry:
- AP-01 e3d64f8e2fcc48ece1747bbde75e5d6351a7048c: 2 cele;
- AP-02 8e3db6109456cea2e30f50360be24672cff09d8e: 2 cele (odpowiedniość i lokalizacja w pierwszym);
- AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9: 2 cele (wielomiany i lokalizacje noetherowskie);
- AP-04 2b155a23e66525c6cdf9781efb5522801e7d97f2: 1 cel;
- AP-09 a847a44ab9910c24b241e67ec9a9db5634cd5c11: 3 cele;
- AP-10 17fcd41efc20f5a780647e71a12645988d8180f6: 2 cele;
- AP-13 6f94b4be566c2eaeb61267d2771c7e36b4518936: 1 cel;
- AP-14 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad: 4 cele, w przykładzie ga:lem:local-graded-localization — maksymalność n i lokalizacja dokładnie jak w hipotezach;
- AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07: 2 cele.

19 różnych zewnętrznych celów (23 wystąpienia atlasref), 4 różne lokalne cele ref, każdy istnieje jednokrotnie w odpowiednim fizycznym pliku. Dwa nowe cele odczytano przed zapisem. To kontrola lokalna źródeł i zastosowań, nie produkcyjny resolver. Zachowano wszystkie 12 etykiet, 7 proof i 1 przykład.

Następnie jednorazowy lokalny odczyt naprawy przykładu (bez powtarzania rachunków), domknięcie pokrycia DK-01, przygotowanie zakresu atomowej migracji i zależności względem aktualnej bazy. Przed aktywacją odrębnie sprawdzić aktualną bazę, mapę właścicieli i stan PR #54/#58. Nie uruchomiono CI/PDF/resolvera, nie zmieniono aktywnych rozdziałów, rejestrów formalnych ani PR.
