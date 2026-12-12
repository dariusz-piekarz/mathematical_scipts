# ALG-17 — zakończenie odczytu po naprawach, sekcje 13–17

Data: 2026-12-05. Szkic: drafts/pl/algebraic_geometry/17-geometria-lokalna-regularnosc-normalnosc-cohen-macaulay-gorenstein.tex. Odczytano blob 99497485480622f6a5ba2af3eb9146d916bb6eb6. Bez zmian źródła.

## Wynik
- Sekcja 13 (3 dowody, 1 przykład): kryterium cokołu, niezmienniczość typu w kolejnych ilorazach przez elementy regularne, dualność algebry lokalnej nad ciałem. Sprawdzono naturalną identyfikację Hom, nilpotentność ideału maksymalnego i nieosobliwość parowania przy jednowymiarowym cokole. Oba rachunki cokołu poprawne.
- Sekcja 14 (4 dowody, 1 przykład): indukcja na długości dla Ext, w tym przypadek n=0; skończona generowalność Ext dla modułów skończenie generowanych; indukcja na wymiarze ilorazu, zanikanie poza kowymiarem, redukcja modułu kanonicznego i jego głębokość. Sprawdzono dokładność kontrawariantną F i identyfikację ilorazu przez ideał maksymalny z F(cokołu), równość liczby generatorów i typu, argument K∩xB=xK oraz Nakayamę. Rachunki dla CI i ilorazu przez kwadrat ideału maksymalnego poprawne.
- Sekcja 15 (6 dowodów): przesuwanie stopni Ext i Baer, minimalne rezolucje, użycie zrównoważoności Tor, wymiar injektywny R, rozszczepienie kolejnych acyklicznych wyrazów kompleksu Hom_R(B,J), dolne ograniczenie przez Ext z ciałem reszt. W wymiarze zero sprawdzono dualność skończonej długości, podwójną ewaluację i skończoną rezolucję rzutową oraz argument z cokołem i ostatnią różniczką. Redukcja kryterium Gorensteina do wymiaru zero nie wykorzystuje ogólnego twierdzenia Bassa. Hipoteza CM pozostaje jawna.
- Sekcja 16 (1 dowód, 2 przykłady): ograniczenie relacji kwadratowych po wyeliminowaniu niezależnych relacji liniowych, niezależność od prezentacji; wszystkie pięć relacji kontrprzykładu jest niezależnych także w charakterystyce 2. Cokół, długość i wymiar zanurzeniowy wyliczone poprawnie. Trzy funkcje Hilberta–Samuela zgodne z przyjętym indeksowaniem.
- Sekcja 17: sprawdzono wszystkie implikacje i ich kontrprzykłady oraz ograniczenia zakresu wyników.

Odczyt 14 dowodów i 4 przykładów: bez koniecznych poprawek. Zweryfikowano cele CAT-23::cat:thm:baer i CAT-24::cat:thm:tor-balanced w źródłach. Kontrola statyczna całego szkicu: 121 unikalnych etykiet, 117 lokalnych odsyłaczy, środowiska begin/end zbilansowane.

## Podsumowanie odczytu
17/17 sekcji, 70/70 dowodów, 16/16 bloków przykładowych. Po audycie naprawczym (94 poprawki) cały kolejny odczyt nie wymagał żadnej zmiany merytorycznej; w pierwszej partii wprowadzono wyłącznie dwie korekty redakcyjne (commit 4e4b12cbfb737e81edf2e84937b099c825906d20). Stabilizacja merytoryczna 1/2, stabilizacja w ścisłym sensie pełnego odczytu bez zmian 0/2. Kolejny krok: pełny odczyt niezmienionego szkicu (sekcje 1–17), następnie odbiór zgodnie z procedurą 2+1. Bez kompilacji, integracji i formalnego nadania E3/DG-01.
