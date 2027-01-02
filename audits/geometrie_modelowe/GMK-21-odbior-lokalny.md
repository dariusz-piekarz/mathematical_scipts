# GMK-21 — odbiór lokalny
Baza: 9d6ffd1d27828c9f936d5f97f2673ac658848bcc, gałąź draft/geometrie-modelowe.
Zakres: nowy rozdział 21, aktualizacja planu zgodnie z decyzją użytkownika (dysk Poincarégo główny; Klein i półpłaszczyzna jako równoważne narzędzia). Źródła 01–20 bez zmian.
SHA256 GMK-21: e4e6426156f2b8358e7494caccc71c0e1c1fb48e0658edbba6f1551f7824b2a8.

## Odczyty naprawczy, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyka i kompletność/semantyka) potwierdziły wszystkie główne dowody. Doprecyzowano definicję krzywej kawałkami C¹ i skończony podział, zmianę parametru, jawne dziedziny metryk i kątów, użycie absolutnej ciągłości i monotoniczności warunku równości, zapisy wzorów i odsyłacze, niepustą dziedzinę przejść, brzeg idealny obu modeli i różniczkę rzeczywistą w modelu Kleina. Poprawiono język i rozróżnienie miary kąta nieskierowanego od orientacji. E3: 12000 prób numerycznych (po 4000 konfiguracji dla wzorów odległości i transformacji, różniczkowej weryfikacji metryki Kleina, izometrii automorfizmów dysku). Wszystkie zgodne z dowodami. Przykłady liczbowe d(0,1/3)=ln2, d(0,3/5)=ln4, d(0,7/9)=ln8, cosh d(1/3,i/3)=25/16, piony i→2i→4i→8i zweryfikowane.
- Definicje dysku, iloczynu skalarnego, dł., metryki i kątów: R3 PASS, S3 PASS (otwarty dysk, brzeg idealny poza nim; krzywe na skończonych przedziałach i jawna zmiana parametru; wektory niezerowe).
- Kąty i wzór radialny: R3 PASS, S3 PASS (skracanie dodatniego czynnika, droga stała, absolutna ciągłość, całka i równość wymuszają stały kierunek poza środkiem).
- Izometrie dysku i wzór odległości: R3 PASS, S3 PASS (mianowniki, obustronna odwrotność, różniczka i czynniki długości, jednoznaczność obrazu drogi, zachowanie nieskierowanych kątów).
- Metryka i zupełność: R3 PASS, S3 PASS (symetria, nierówność trójkąta przez sklejenie, separacja, ciąg Cauchy'ego o ograniczonym promieniu i oszacowanie na domkniętym mniejszym dysku).
- Półpłaszczyzna, Cayley i pionowy odcinek: R3 PASS, S3 PASS (dodatniość Im, odwrotność, tożsamość elementów długości, orientacja, brzeg idealny, wzór na cosh d i minimalność pionu).
- Klein: R3 PASS, S3 PASS (bijekcja radialna, wzór odwrotny, transport iloczynu skalarnego, metryka biegunowa i kartezjańska także w środku, brak konforemności poza środkiem, jawny wzór na odległość).
- Przykłady, tekst ciągły i rysunki: lokalna kontrola kąta, skali, odległości i opisów. Sześć diagramów. Opis geodezyjnych i równoległości jest zapowiedziany do GMK-22, a nie deklarowany bez dowodu.
## Odbiór techniczny
Reader: 21 dokumentów, 1022 jednostki, 330 etykiet, 290/290 odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i braków. PDF: 202 strony, GMK-21 od s.194, 428 linków z poprawnymi celami; brak widocznych komend LaTeX, brak ostrzeżeń odsyłaczy i Overfull, jedyny historyczny Underfull w GMK-07. Ogląd nowych stron i diagramów. Nie uruchomiono produkcyjnego CI, nie aktywowano tomu na ITER6.
Następny: GMK-22 — proste w trzech modelach, równoległość i odbicia.
