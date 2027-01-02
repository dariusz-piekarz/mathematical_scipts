# ALG-17 — pierwszy odczyt stabilizacyjny, sekcje 1–4

Data: 2026-12-05. Szkic: drafts/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex.

Wejście: 65440371ebf02e0aa05f40dbb779d4229ea347fd. Wyjście: 7c67b67139c9f8bec670a47ecfc392fd390b7003 (commit 2505bc6e79d62431cd412efd57b2546091975400).

## Zakres
- Sekcja 1: minimalne generatory ideału maksymalnego, regularność w wymiarze zero, surjekcja na pierścień stopniowany, lokalizacja składowych; dwa bloki przykładowe.
- Sekcja 2: algebra i moduł Reesa, Artin–Rees, topologia indukowana; przykład ostrego przesunięcia.
- Sekcja 3: przecięcie potęg ideału, rząd i dziedzinowość, przykład bez założenia Jacobsona.
- Sekcja 4: addytywność długości, wielomian Hilberta–Samuela, spadek stopnia przy elemencie regularnym, indukcja na długości łańcucha, minimalne ideały pierwsze, unikanie, parametry, ograniczenie liczby generatorów, wymiar i wysokość.

Łącznie: 19 bloków dowodowych, 4 bloki przykładowe. Sprawdzono także argumenty w definicjach i akapitach poza środowiskami dowodów.

## Ustalenia
Zależność wymiaru od stopnia wielomianu nie korzysta z twierdzenia o wysokości. Dowód dolnego ograniczenia wykorzystuje Artina–Reesa w lokalnej dziedzinie po ilorazie przez początkowy ideał pierwszy, a górnego — unikanie skończenie wielu minimalnych ideałów, istnienie parametrów i oszacowanie długości przez jednomiany. Przykład punktu wymiernego odwołuje się do późniejszego twierdzenia o wymiarze, lecz jego dowód nie korzysta z tego przykładu. Nie stwierdzono cyklu w tym łańcuchu.

Wprowadzono 13 lokalnych zmian: nazwa typu wyniku, jawny ideał maksymalny i ciało reszt przykładu afinicznego, gramatyka i przypadek n=0, definicja standardowego stopniowania, uzasadnienie lokalizacji iloczynów i odsyłacz do jej dokładności, konwencja stopnia wielomianu zerowego i użycie Nakayamy dla e=0, jawne odsyłacze do definicji radykału i jego opisu, termin unia zamiast suma zbiorów, uzasadnienie uzupełniania układu parametrów zerami.

Zweryfikowano rzeczywiste etykiety wszystkich 13 celów atlasref w tej partii w źródłach AA-12, AA-13, AA-14, AA-23, ALG-03, ALG-04, ALG-16. W całym szkicu 121 różnych etykiet, 112 wystąpień lokalnych ref; wszystkie cele istnieją, środowiska begin/end zbilansowane. Bez kompilacji, bez formalnego odbioru E3/DG-01.

## Status
Pierwszy odczyt z koniecznymi poprawkami: 4/17 sekcji, 19/70 dowodów, 4/16 bloków przykładowych. Stabilizacja czysta 0/2. Kolejna partia: sekcje 5–8.
