# AZ1-23 — pierwsza stabilizacja, partia 2: sekcje 3–4 i celowana kontrola lematów

12.12.2026. Wejście 18dda476162c42958c0f349731e194ff547cf540; źródło 9533f3ff1739c0beef89c963f4fa55dc3b1e98c2. Odrębny od audytu naprawczego odczyt sekcji 3–4 i celowany odczyt dwóch lematów po korekcie w partii 1. Brak zmian TeX; clean=true dla wskazanych jednostek. Nie jest to formalny odbiór ani niezależna recenzja ludzka.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| az1:lem:perron-family-bounds | PASS | PASS | v,w jawnie ustalone, kwantyfikator brzegowy, maksimum ciągłe i SH; stała dolna i ograniczenie górne na domknięciu |
| az1:lem:perron-lift | PASS | PASS | domknięty dysk właściwie oznaczony; miara okręgu zgodna z AZ1-19 i AZ1-21; nierówność średniej także na styku, zachowanie danych i monotoniczność |
| az1:def:dirichlet-superharmonic | PASS | PASS | funkcje skończone na U, przeciwny znak, zgodność z SH |
| az1:lem:perron-superharmonic-comparison | PASS | PASS | suma SH, maksimum dodatnie musi leżeć we wnętrzu, stałość i sprzeczność z niepustym brzegiem; druga część niezależna od wyboru v |
| az1:def:dirichlet-regular-point | PASS | PASS | wszystkie ciągłe dane, granica od strony U; regularność całego obszaru |
| az1:def:dirichlet-barrier | PASS | PASS | ciągłość na domknięciu, superharmoniczność w U, jedyne zero, minimum dodatnie poza otoczeniem |
| az1:thm:dirichlet-barrier-regularity | PASS | PASS | pusty F_delta i c=0, dodatnie minimum w przeciwnym przypadku, oba ograniczenia brzegowe, dolna funkcja i superharmoniczna majoranta, epsilon/2 |
| az1:cor:dirichlet-exterior-disk | PASS | PASS | zmniejszona kula z jedynym punktem styczności według PDE-19; logarytm modułu bez zer na domknięciu; bariera globalna |
| az1:thm:regular-domain-dirichlet | PASS | PASS | regularność daje ciągłe sklejenie, odwrotnie rozwiązanie jednocześnie ogranicza obwiednię z obu stron; jednoznaczność i równość normy maksimum |
| kontekst sekcji 4 | PASS | PASS | K zwarty metryczny niepusty, U regularny, u_g jednoznaczne |
| az1:def:dirichlet-solution-operator | PASS | PASS | dziedzina, przeciwdziedzina, działania, norma supremum i dodatniość |
| az1:thm:dirichlet-solution-operator | PASS | PASS | kombinacja rozwiązań przez liniowość laplasjanu, jednoznaczność, stałe, dodatniość przez minimum, izometria i norma 1 |
| konwencja miary Radona | PASS | PASS | lokalna zwartość i Hausdorff, skończoność, regularność ME-20 na wszystkich borelowskich, masa 1 |
| az1:thm:regular-domain-harmonic-measure | PASS | PASS | dodatni funkcjonał ewaluacji na C(K,R), norma 1, wszystkie hipotezy ME-21, masa 1 i jednoznaczność |
| konwencja uzupełnienia | PASS | PASS | dziedzina przez różnicę symetryczną, niezależność reprezentacji, zachowanie całek borelowskich |
| az1:thm:regular-domain-harmonic-measure-harnack | PASS | PASS | stała zależna od E i U, nieujemna harmoniczna funkcja testowa, aproksymacja domkniętego F (pusty przypadek osobno), majoranta 1 i DCT, supremum po zwartych, zamiana punktów, równość zbiorów zerowych i uzupełnień |
| słaba zbieżność i Dirac | PASS | PASS | funkcje testowe ciągłe, miary skończone, definicja przed twierdzeniem |
| az1:thm:regular-domain-harmonic-measure-continuity | PASS | PASS | harmoniczność z reprezentacji; ciągłość u_g na domknięciu, granica wewnętrzna i brzegowa, Dirac |
| zgodność z dyskiem | PASS | PASS | regularność z rozwiązalności AZ1-20 i jednoznaczność miary reprezentującej AZ1-22 |

Odczyt wszystkich 12 środowisk teorii sekcji 3–4 i 8 dowodów czysty; razem z dwoma lematami 10 kolejnych czystych dowodów. Poprzedni czysty odczyt twierdzenia Perrona i czterech definicji zachowany, nie powtarzano. Pierwsza stabilizacja 11/14 dowodów, 4/5 sekcji. Wszystkie 19 środowisk teorii sekcji 1–4 mają pierwszy czysty odczyt. Sekcja 5 otwarta. Zależności: AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf; AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288; AZ1-21 989ee77f4feaa99b345173c047a2871ef1a37d2b; AZ1-22 8fd491133c4462f3b0939d95c2fedd8037502c88; PDE-19 aaebb2a942633c56d5a512aa5b02dc2726b119a6; ME-21 87a497048f3ffde0bffb4898d00dfe6e92eb80be; ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c; ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b. 19/19 różnych kwalifikowanych celów sekcji 1–4 sprawdzonych w źródłach, 13/13 sekcji 3–4. 43/43 lokalnych ref całego rozdziału, zbilansowane środowiska; nie produkcyjny resolver. Następnie pierwsza stabilizacja sekcji 5. Formalne rejestry, pełne archiwa, CI/PDF otwarte.
