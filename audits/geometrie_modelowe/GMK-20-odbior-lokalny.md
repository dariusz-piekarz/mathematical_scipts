# GMK-20 — odbiór lokalny i audyt części sferycznej
Baza: e4d2580e3b9904c78928556de47d507f4e866de2, gałąź draft/geometrie-modelowe.
Zakres: nowy rozdział 20 oraz lokalne uzupełnienia 11, 15–19. Nie powtarzano zaakceptowanych niezmienionych dowodów. Źródła 01–10, 12–14 bez zmian.

## Audyt matematyczny, E3/DG-01
Dwa niezależne odczyty nowego rozdziału i dodatkowy lokalny odbiór uzupełnień po audycie całej części sferycznej. Naprawiono niejednoznaczność maksymalizatora rzutu (normalizacja przez normę, przez cos r wyłącznie w przypadku styczności), zduplikowaną etykietę z GMK-14, przypadek równika i biegunów, domenę potęgi, normalną płaszczyzny odbicia (również w przypadku U=M), wyprowadzenie normalnych stycznych, warunki i kierunki obiegu stycznej oraz skalę rzutu cięciw. Wykazano rozpinanie przez trzy normalne boków, jedyność środka wpisanego i zawieranie koła w przecięciu czterech półsfer. Dodano metryczne kryteria przecięcia i wspólnych stycznych, potęgę punktu i oś potęgową, kątowe kryterium czworokąta wpisanego oraz pełny dowód odwrotnego Pitota przez polarny czworokąt. E3: skrypt check20.py 12000 konfiguracji (układy przecięć, długości, styczne z punktu, Ptolemeusz); check20extra.py 11000 prób (cykliczność, dualność, metryczne kryteria, potęga), plus 3000 prób Stewarta. Próby wspomagają kontrolę, nie zastępują dowodów. Przykłady: r1=r2=π/3, kwadrat o promieniu π/4, rachunki jawne.

## R3/S3 — zakres
- Koła, promienie, długości, pole, sektor i granice: R3 PASS (r∈(0,π), rozdzielenie przekroju i czaszy, parametryzacja, pominięte brzegi), S3 PASS (X,U,x,u, d_S i P, jednostki, sektor).
- Przecięcia i metryczne kryterium: R3 PASS (zależne i niezależne normalne, D oraz styczność, granice r1±r2, antypody), S3 PASS (układ, znaki, parametry, definicja styczności). E3 przykład dwóch równych kół.
- Styczna i styczne z punktu: R3 PASS (rzut, przypadek zerowego rzutu, jedno/dwa/zero, antypod, r=π/2 oraz większe koła), S3 PASS (orientacja normalnej i dziedzina, punkty styczności, metryka).
- Wspólne styczne: R3 PASS (znaki, degeneracja zależnych normalnych, oba rodzaje i długości), S3 PASS (rozróżnienie obu stron, orientacja, niejednoznaczność łuku przy antypodach).
- Potęga i oś: R3 PASS (niezerowy mianownik, bijekcja tangens połowy, podwójny pierwiastek, granica, przypadek zerowej normalnej), S3 PASS (jawna dziedzina, parametry, skierowany łuk), E3 sprawdzenie kwadratowego równania.
- Współokręgowość: R3 PASS (wyznacznik i istotna niewspółliniowość przestrzenna), S3 PASS (wektory i typ macierzy).
- Ptolemeusz: R3 PASS (cięciwy i kolejność w rzucie, stanowią czworokąt płaski, długość 2R sin(ω/2)); S3 PASS (miary kątowe, biegun H, rozszerzenie rzutu na cięciwy), E3 sprawdzony kwadrat.
- Kąty stycznej i cykliczność: R3 PASS (odbicie ze zdefiniowaną normalną, oba końce boku, wypukłość, orientacja, oba kierunki kryterium, jednoznaczność płaszczyzny), S3 PASS (środek mniejszego koła, sektory i kąty modulo 2π).
- Koło wpisane: R3 PASS (oba kierunki układu, wnętrza boków i zawieranie koła, normalne rozpinają R³), S3 PASS (typy wektorów, punkty styczności i promień).
- Pitot i odwrotność: R3 PASS (długości styczne, polarny czworokąt w otwartej półsferze i wypukłość, rachunek kątów, punkty styczności nie w wierzchołkach); S3 PASS (n_i, boki cykliczne, sfera jednostkowa oraz skala koła), E3 kontrola konfiguracji polarnych.
- Symetrie i tabela: R3/S3 PASS w ustalonym zakresie; pełna klasyfikacja w późniejszej części zgodnie z planem.
- Tekst ciągły i dziewięć nowych rysunków: kontrola poprawności matematycznej, podpisów, oznaczeń, projekcji.

## Globalny audyt pokrycia i spójności GMK-11–20
Dwa odrębne odczyty, porównanie z zatwierdzonym planem 47 rozdziałów oraz blokiem euklidesowym. Pokryte wszystkie punkty planu. Nie zmieniano kolejności (własności i konstrukcje poprzedzają zastosowania, twierdzenia trig przed obliczaniem pól; rzut gnomoniczny przed użyciem w GMK-20). Dodatkowe istotne luki uzupełnione: Stewart w GMK-18 (pełny dowód iloczynem skalarnym, wzór środkowej, odsyłacz do dwusiecznej), kryteria i potęga oraz kątowa cykliczność i odwrotny Pitot w GMK-20. Lokalne poprawki: GMK-11 gramatyka i własność iloczynu skalarnego; GMK-15 przypomnienie wektorów promieniowych wierzchołków; GMK-16 definicja cotangensa przed użyciem; GMK-17 definicja arctangensa przed tezą; GMK-18 odsyłacz do GMK-15 zamiast „poprzedni rozdział”; GMK-19 miara kąta wklęsłego i definicja kwadratu. Poprawki zmienionych zakresów po odczycie naprawczym. Część sferyczna 65 ilustracji z podpisami i etykietami. Nie ma nieuzasadnionych wyprzedzających odsyłaczy dowodowych. Nie nadawano statusów w globalnych rejestrach produkcyjnych.

## Odbiór techniczny
Reader: 20 dokumentów, 977 jednostek, 316 etykiet, 284/284 odsyłaczy, zero braków, duplikatów i ostrzeżeń. PDF: 193 strony, GMK-20 od s.181, 415 wewnętrznych odsyłaczy i wszystkie prawidłowe cele. Skan widocznych komend LaTeX czysty. Brak Overfull i ostrzeżeń odsyłaczy; jeden historyczny Underfull w GMK-07. Ogląd nowych stron i zmienionych fragmentów. Nie uruchomiono produkcyjnego CI, nie aktywowano w ITER6.
Następny: GMK-21, półpłaszczyzna Poincarégo.
