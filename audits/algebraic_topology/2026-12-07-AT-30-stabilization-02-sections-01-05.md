# AT-30 — domknięcie czystej stabilizacji I i druga stabilizacja §§1–5
2026-12-07. Blob bf026c65677788557ed79de3d7d70a5b16b087f9 bez zmian. Cztery zależności DG mają identyczne bloby jak w poprzednim raporcie.

## Czysty odczyt naprawionych bloków
- §1: rozpinanie przez rozwinięcie wszystkich czynników i uporządkowanie składników jest poprawne. Normalizacja przez wyznacznik daje funkcjonały współrzędnych na rodzinie bazowej; przypadek k=0 oddzielony. PASS.
- §2: zwarta podrozmaitość przecięta z domkniętą w M daje zwarty podzbiór, a dyskretność wynika z wymiaru zero i zanurzenia. Przypadek pusty nie stwarza wyjątku. Dla celu zerowymiarowego każda różniczka do przestrzeni zerowej jest surjektywna. Termin zanurzenie jest wyjaśniony poprzez embedding. PASS.
- §3: zmiana terminologii nie zmienia regularności przeciwobrazu ani przyjętej struktury podrozmaitości. PASS.
Pierwsza czysta stabilizacja 5/5, w tym §§4–5 niezmienione od pełnego pierwszego odczytu.

## Druga stabilizacja (odczyt całego rozdziału)
1. Atlas pokrywa M otwartymi kartami; model bez brzegu, zgodny z DG-01; derywacje w punkcie tworzą przestrzeń liniową, przestrzeń kostyczna jest jej przestrzenią sprzężoną. Gładkość przekrojów jest definiowana względem indukowanej struktury wiązki. Dowód bazy: dla k>0 oceny na uporządkowanych układach wektorów bazowych tworzą macierz jednostkową, co gwarantuje niezależność; k=0 nie wymaga ocen. PASS.
2. Surjektywność punktowa wystarcza do lokalnej postaci submersji. Hipotezy o zanurzeniu zapewniają podprzestrzenie styczne i strukturę wiązki normalnej. Wymiar przecięcia wynika z sumy przestrzeni stycznych; przypadek pusty jest wyłączony z formuły wymiaru. Twierdzenie tubularne przyjęte w zakresie domkniętego zanurzenia bez brzegu. Twierdzenie Sarda i przypadek n=0 poprawne. Uramowanie daje globalne odwzorowanie wiązek, odwracalne lokalnie przez macierz odwrotną; odwrotny kierunek przez obrazy wektorów bazowych. Rząd zero daje jedyny możliwy izomorfizm wiązek zerowych. PASS.
3. Kontrola stosowalności teorii, bez ponownego przeliczania: regularny przeciwobraz, trywializacja wiązki normalnej, dodatni promień i dziedzina odwrotności, orientacja przecięcia według kolejności krzywych, rozróżnienie otwartego pierścienia i jego brzegu, pusty warunek transwersalności. Rachunki i oba listingi pozostają niezmienione; sceptyczny odbiór przykładów odrębny. PASS.
4. Odsyłacze DG-01, DG-03, DG-15, DG-16 odpowiadają zakresom przyjmowanych wyników, cele zachowane; rozdział nie przejmuje pełnych dowodów DG. PASS.
5. Zestaw dalszych kierunków nie deklaruje wyników nieudowodnionych w dodatku. PASS.

Zależności: DG-01 8a02c2470918ae2e6b8ed3adda11e00c2428d0bf; DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d; DG-15 40ffa495e4fb898f11b031f73d6390667291f5d7; DG-16 05d1387d7a72b8376d9bed945b36e469bd276824. 5 etykiet, 4 kwalifikowane odsyłacze, 2 listingi.
CI lokalne 47905839038 PASS dla commitu e8f1c365102c8259ef6c4c466758d6948cb7a01d. Terminologia 47905839057 FAIL: dwa błędy w TG-04 (macierz towarzysząca), brak zgłoszeń AT-30 w logu. Bramka notacji 47905838989 FAIL, AT-DG-AG 47905838983 FAIL; globalne AT 47905838902 i aplikacja 47905839421 w toku w chwili odczytu. PDF nieodebrany.
Postęp: teoria stabilizacja 2/2 (5/5); sceptyczny odbiór teorii 0/5; przykłady rachunkowo 4/4, sceptycznie 0/4. E3 i DG-01 otwarte.
