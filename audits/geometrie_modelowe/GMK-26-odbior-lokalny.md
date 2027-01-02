# GMK-26 — odbiór lokalny
Baza: 95ae57818b4488064b02fa02d16d81b7909cfb55, draft/geometrie-modelowe.
Zakres: nowy rozdział 26, master 01–26, plan oraz korekta oznaczenia „niezdegenerowany”/„zdegenerowany” zgodnie z życzeniem użytkownika. W 11 wcześniejszych rozdziałach 03,09,13–20,25 zmieniono 79 niepożądanych wystąpień i jawnie nazwano warunek niezdegenerowania w 03 i 25. W 13 definicja już istniała. Sprawdzono bajtowo, że poza ustalonymi zamianami fleksyjnymi i tymi dwiema uwagami treść wcześniejszych rozdziałów nie uległa zmianie. Brak pozostałych form „wyrodz-” w źródłach skryptu.
SHA256 GMK-26: 90713da82487552b473f4a8bff867903242f09fd44e64d7371fd24fa2c53ef44.

## Audyt naprawczy, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyczny oraz semantyczno-redakcyjny) potwierdziły twierdzenia, w tym istnienie i położenie środków oraz styczności. Uzupełniono przypadek W_0=0 w kryterium przecięcia dwusiecznej zewnętrznej, dziedzinę artanh, definicję metryki, dodatniość normalnych, argument z wyznacznikiem Grama, styczność i oznaczenia. Dodatkowo odczytano różnice terminologiczne.
- Symetralna: R3 PASS (równoważność metryczna, płaszczyzna geodezyjna, wzór środka i prostopadłość); S3 PASS (model, wektory, dodatniość i współrzędne).
- Dwusieczne: R3 PASS (cztery kliny, równość odległości i kątów, punkty na ramionach); S3 PASS (miary, normalne, półprosta/prosta).
- Twierdzenia o podziale boku: R3 PASS (istnienie i jedyność, sinusy hiperboliczne, przecięcie zewnętrznej, znak kwadratu, W_0=0, przypadki idealne i ultrarównoległe); S3 PASS (boki, długości, stosunki, pełna prosta).
- Normalne i rzut: R3 PASS (dodatniość dopełnienia, jednoznaczność wyboru, parametr i minimum); S3 PASS (dziedzina artanh, typy wektorów i kierunków, półpłaszczyzny).
- Wpisany: R3 PASS (istnienie, jedyność, rzuty we wnętrzach boków, styczność i zawarcie koła), S3 PASS (wagi, promień i środek, definicja).
- Dopisane: R3 PASS (warunek konieczny i wystarczający, właściwa składowa hiperboloidy, skierowane półpłaszczyzny i spodki na właściwych odcinkach/półprostych, jedyność); S3 PASS (typy, normalne, wyznacznik). Przykład równoboczny: próg arcosh(3/2), również przypadek równości bez zwykłego okręgu dopisanego.
- Opisany: R3 PASS (niezdegenerowany układ, klasyfikacja znaku, jedyność, równoważność przecięcia symetralnych); S3 PASS (trzy typy krzywych, normalna i parametry, promień). Przykłady na poziomym horocyklu i hipercyklu x=y w półpłaszczyźnie są niezdegenerowanymi trójkątami.
- Siedem diagramów: symetralna, dwusieczne, podział boku, zewnętrzna z dwoma przypadkami, wpisany i dopisany, trzy krzywe opisane. Powiększono figury i rozsunęto wierzchołki hipercykla.
E3: 12000 trójkątów; sprawdzono normalne, promienie wpisane, warunek dopisanych, klasyfikację krzywej opisanej i dwusieczną zewnętrzną. PASS. Testy liczbowe nie zastępują dowodów.

## Odbiór techniczny
Reader: 26 dokumentów, 1249 jednostek, 418 etykiet, 358/358 odsyłaczy, zero ostrzeżeń, duplikatów i brakujących celów.
PDF: 247 stron, GMK-26 od s. 240; 532 prawidłowe linki wewnętrzne, zero widocznych komend LaTeX i pozostałości niepożądanej terminologii w wydobytym tekście; brak ostrzeżeń odsyłaczy i Overfull, jedno historyczne Underfull w GMK-07. Ogląd wszystkich nowych stron i reprezentatywnych stron z korektą terminologii. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-27 — środkowe, wysokości i współpękowość.
