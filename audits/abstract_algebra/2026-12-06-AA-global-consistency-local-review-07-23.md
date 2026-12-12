# AA-07 i AA-23 — odczyt zmienionych fragmentów po naprawie VI

2026-12-06. Odczyt lokalny, bez powtarzania historycznych pełnych audytów. Raport wejściowy: 2026-12-06-AA-global-consistency-repair-06.md. Porównano aktualne źródła z wcześniejszymi blobami.

## AA-07
80e92d9218640b868fec364f02ed9ad75e878119 -> 0a4e484168da268ff8287d4eaf7e13f07a6789fd. Cztery grupy zmian, 1449 -> 1462 wierszy, 85 wystąpień etykiet w aktualnym źródle.
- Wiersze 69–82: AA-05, blob 229981111a6344d58bc19cd2a8cea161fef66ee7, rzeczywiście definiuje sumę rozłączną etykietowanych kopii po aa:def:finite-multiset. Inwolucja alfabetu wymienia kopie i działa także dla zbioru pustego.
- Wiersze 945–969: definicja SO(3) poprzedza tezę; rachunek normy jest poprawny, iloczyn i odwrotność zachowują ortogonalność i wyznacznik jeden, macierz jednostkowa należy do grupy. Identyfikacja sumy rozłącznej kopii rozłącznych podzbiorów z ich sumą jest bijekcją, także gdy część jest pusta. Ruchy sztywne zachowują orientację przez warunek det=1.
- Wiersze 1091–1110: definicja nie jest powielona; lemat o osi obrotu ma wcześniejszą definicję. Odsyłacz do późniejszej podsekcji jest zapowiedzią, nie przesłanką dowodową. Dowód lematu pozostaje bez zmian.
- Brak koniecznej poprawki w odczytanych zmianach. Nie nadano jeszcze statusu pełnej stabilizacji zależności ani formalnego E3/DG-01.

## AA-23
89246f6082d4d103f9d43dcc6c9c5c628983b21e -> f7cb5dcb70a0609de113848cdc53cb3d313d9f24. Dwie grupy zmian, 583 -> 584 wiersze, 20 wystąpień etykiet.
- Wiersze 158–179: AA-12, blob 3b434de8c555b8ed7c86141e4f25947a94a77f74, aa:tw:prime-local-correspondence, daje dokładnie żądaną bijekcję. Warunki dotyczące A i S są zgodne; w AA-12 definicja i dowód poprzedzają zastosowanie w AA-23. Zachowanie i odzwierciedlanie inkluzji wynikają z monotoniczności obu wzajemnie odwrotnych odwzorowań. Oba wnioski w wierszach 213–246 są poprawnie oparte na tym wyniku.
- Wiersze 181–209: wzór Phi jest poprawny, ale dla standardu DG-01 w zachowanym rachunku należy jawnie sprawdzić zachowanie dodawania, mnożenia i jedynki, wykorzystując aa:def:localization (AA-12). Dobre określenie i surjektywność są uzasadnione. Warunek zerowania wynika z definicji równości ułamków, pierwszość p i rozłączność z S pozwalają usunąć mnożnik t. Przy identyfikacji jądra podać aa:lem:local-ideal-membership (AA-12). Przy izomorfizmie podać aa:tw:ring-isomorphism (AA-09, blob ee2571b14268c5b02146afc91da7cea83eb03fa7). Doprecyzować, że p jest ideałem pierwszym rozłącznym z S. W ostatnim zdaniu można bez nowego twierdzenia uzasadnić brak dzielników zera przez rachunek ułamków w dziedzinie i niezerowość mianowników.
- Wynik: poprawna matematycznie konstrukcja, lecz wymaga wskazanych lokalnych uzupełnień DG-01. Nie zalicza się jako czysty odczyt.

Nie zmieniono TeX, testów ani rejestrów centralnych; nie potwierdzono pięciu deklarowanych aktualizacji oczekiwań testowych. Pełnej suity i kompilacji nie wykonano. Raport zachowuje jedynie dowody odczytu lokalnego. Kolejno: uzgodnienie zakresu z aktywnymi przydziałami, naprawa AA-23, kontrola zależności i czyste odczyty dotkniętego zakresu. Nie powtarzać zaliczonych historycznych audytów.
