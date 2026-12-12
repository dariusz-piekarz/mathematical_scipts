# AP-01–04 — kontrola przedmigracyjna, partia 4

AP-owner; migawka ec533abd7d2fe95cea803c34939999d813002979. Kontynuacja skanu 93 etykiet: TG (16 plików), teoria reprezentacji (5), algebry Liego (17 aktywnych plików chapters/pl), algebra liniowa (28). Wszystkie 66 odczytów zwróciło treść; 0 nowych trafień dla makr atlasref/ref/eqref/autoref/pageref/cref/Cref po normalizacji kwalifikacji i prefiksu AA-. Razem 186/739 ścieżek i 82 wystąpienia; 553 nieprzejrzane. AA 26, ALG 25, DA 19, KAT 50, TG 16, reprezentacje 5, LIE 17, AL 28. Nie jest to semantyczny resolver ani analiza niejawnych zależności. Nie obejmuje nieaktywnych szkiców innych skryptów. Między 8655e53 i migawką zmieniły się AT-13 i jego plan/raport, poza poprzednio przejrzanym zakresem. Statusy rejestrów i standardy na odczytanej migawce bez zmian (porównanie blobów standardów, planu globalnego, inwentaryzacji i trzech rejestrów z poprzednimi odczytami).

## Odczyt zmienionych jednostek i R3/S3

Zakres dotyczy tylko zmian po migracji, nie pełnych rozdziałów. Bloby wejściowe: AP-01 7558d9c83bcbc9a0f6f43371df8018ffa25c3188; AP-02 336aadb051da11155a60e1033f67f4d3de7804a3; AP-03 f7133b7e397bb7b89803a5bab26edabecd6bc4c8; AP-04 08100bd80c16b99293482dd887bcdd63bc923ead.

| Jednostka / zakres na wejściu | R3 | S3 | Wynik |
|---|---|---|---|
| AP-01 282–293, tw:pierwiastek | PASS | PASS | Teza o ideale z radical-ideal, redukowanie ilorazu z nilradical-reduced; zachowany pełny wniosek. |
| AP-01 297–345, ga:def:prime-spectrum i tekst | defekt szczegółowości uzasadnienia bazy | defekt zakresu rodziny i zmiennych a,b | Dopisano D(f) jako dopełnienie V((f)), dowód sumy otwartych i jawne typy; wymagany odczyt po zmianie. |
| AP-01 346–382, podstawowe otwarte | PASS | PASS | Równość przecięć i kryterium pierwiastnika, puste rodziny, skończony wybór z reprezentacji potęgi, pokrycia podprzestrzeni. |
| AP-02 184–222, własność uniwersalna | PASS | PASS | 0∈S wymusza zerowy T, jedyny unitalny homomorfizm; przypadek pozostały przez odwrócenie f(u), f(s), f(t). |
| AP-02 377–434, odpowiedniość pierwszych | PASS | PASS | Puste spektra dla 0∈S; dla pozostałych zachowanie i odzwierciedlanie inkluzji przez odwrotne operacje. |
| AP-02 683–750, lokalizacja modułu | PASS | PASS | Przechodniość i niezależność reprezentantów przez uvt i iloczyny anihilatorów, aksjomaty, zerowanie i liniowość. |
| AP-02 752–776, dokładność | PASS | PASS | Element jądra ma reprezentanta um=f(m'), końce przez lokalizację zera. |
| AP-02 778–826, homomorfizmy rho, kompleks i epsilon | PASS merytoryczny wzorów | defekt jawnego typu r, M, indeksów i A-działania | Uściślono typy, rho_JJ oraz epsilon; sprawdzony rachunek g^{n+n'} i zgodność składania. |
| AP-02 828–851, sformułowanie i przypadki brzegowe | PASS | defekt zapisu skróconego kompleksu dla r=1 | Rozpisano oddzielnie r=1, przy r=0 podano epsilon. |
| AP-02 852–891, wykrywanie dokładności lokalnie | PASS | PASS | Anihilator niezerowego elementu jest właściwy; maksymalny nad nim i lokalne niezerowanie; krótkie ciągi dają lokalizację kohomologii. |
| AP-02 893–914, skończony iloczyn | PASS | PASS | Wspólny mianownik oraz iloczyn anihilatorów; rodzina pusta. |
| AP-02 916–942, iterowana lokalizacja | PASS | PASS | Obie relacje mają ten sam warunek ug^k(s'g^{n'}m-sg^nm')=0, odwrotne wzory, dodawanie i skalary, także nilpotencja g. |
| AP-02 944–969, zgodność i odwracalność rho | defekt szczegółowości odwrotności | PASS | Uzupełniono pełny rachunek z g,v∈B, v jednostką, skrócenie v^{k+n+m} i oba złożenia, bez założenia regularności g. |
| AP-02 971–1062, homotopia | PASS merytoryczny | doprecyzowanie d^r | Dla j∉I oba składniki różnią się znakiem, dla j∈I jedyny składnik ma znak (-1)^{2a}=1; q=-1,0,r objęte. Jawnie nazwano d^r zerowym. |
| AP-03 542–581, tw:noeth-mod | PASS | PASS | Utożsamienie N z obrazem i jądrem surjekcji, stabilizacja w N i Q; r=0 i indukcja zachowane. Czysty lokalny odczyt zmienionego fragmentu, bez powtarzania odebranego dowodu. |
| AP-03 582–600, lem:maximal-exists | PASS | PASS | Rodzina właściwych nad I niepusta, maksymalny w rodzinie maksymalny globalnie, I=0 dla R≠0. |
| AP-04 | poza zakresem | poza zakresem | Bez ponownego odczytu. |

Niezależna kontrola kombinatoryczna znaków: 1538 przypadków bazowych rozszerzonego kompleksu sympleksu (1–7 wierzchołków, każdy j, wszystkie podzbiory wraz z pustym), 0 błędów dh+hd=id. Jest to kontrola współczynników, nie test lokalizacji modułów, nie formalizacja Lean ani CI. 

AP-01 i AP-02 wymagają po tych uzupełnieniach ponownego lokalnego odczytu dotkniętych jednostek; nie zerowano historycznego E3/DG-01. AP-03 zmienione ostatnio uzasadnienie odczytano czysto; zakres pozostałych jednostek nie jest tu formalnie odebrany. 82/82 etykiet, brak błędów zbilansowania środowisk. AP-01: 390 wierszy; AP-02: 1094 wierszy; AP-03: 600 wierszy; AP-04: 750 wierszy. Nie zmieniano przykładów, aktywnych AA/ALG, konfiguracji aliasów, katalogu ani formalnych rejestrów. Nie uruchomiono CI/PDF. Kolejka: AT i kolejne skrypty, czysty odczyt wyłącznie dotkniętych jednostek AP-01/02, pełny resolver, importy/testy i uzgodnienie właścicieli przed aktywacją. Zapis na głowie 613b591d38d14dedf09d4cb2c1da7c546b69cbfb po sprawdzeniu braku konfliktu.
