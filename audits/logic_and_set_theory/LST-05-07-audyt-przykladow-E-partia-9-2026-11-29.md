# LST-05–07 — dziewiąta partia audytu szczegółowości przykładów

29.11.2026. Zakres E, nie pełny audyt wszystkich dowodów. Odrębne przebiegi tego samego asystenta, nie niezależny recenzent zewnętrzny.

## LST-05
Blob 581ac4c4921ccc5f55feb286c1b757e88698fc9d bez zmian. Sceptyczna kontrola 18 przykładów i 5 uwag: równość i relacja pełna również dla pustego zbioru, kongruencje, podziały, klasy geometryczne, generowane równoważności, nasycenia, faktoryzacja, niezależność działań od reprezentantów oraz rachunki na ułamkach. Brak koniecznych poprawek. Mapa zależności zgodna z poprzednimi audytami. 3/3, kolejka techniczna bez E3.

## LST-06
Blob f1a34df14d9a1cea064a651b657fdf739dbdb757 bez zmian. Drugi czysty odczyt 21 przykładów i 7 uwag. Kontrola kontrprzykładu z jedynym elementem minimalnym, porządku podzielności, kresów, gęstości, dobrych porządków i ilorazu preporządku. Mapa zależności zgodna. 2/3.

## LST-07
Blob fefabc8315e285cf9f92455d34e127c74dd0613a → 579203477550be6055ee4fafdf6c85128916fd75, commit 6868810bafa9ad33f3aca45124691ce3399bb976. Pierwszy odczyt 10 przykładów i 9 uwag oraz tekstu ciągłego. 13 lokalnych edycji: założenia różności elementów, jawne świadki surjektywności i jej braku dla kwadratu, lista wartości na skończonym zbiorze, liczenie funkcji, sprawdzenie parzystości i przesunięcia, wyznaczanie włókien z nierówności na indeksy, obie kompozycje przy odwrotnościach jednostronnych, projekcja sumy rozłącznej i funkcja wyboru, pełna analiza rozwiązań równania y²=x z osobnym przypadkiem zera. Zachowano etykiety, strukturę środowisk i diagram. 0/3.

## Walidacja
Faktycznie wykonano 15/15 grup testów JavaScript, 95634 iteracje kontrolne: 499 funkcji między zbiorami o liczebnościach 0–4 (liczba, włókna, iniekcje, surjekcje i wszystkie odwrotności jednostronne oraz dwustronne), 499 sprawdzeń liczby przekrojów, 6561 par całkowitych (przesunięcie, parzystość, reszty), 3 konkretne włókna, 201 przypadków pierwiastkowych, 43350 kongruencji, 28224 przypadki ułamków, 512 domknięć, 25 par równoważności, 320 nasyceń, 3285 podzbiorów we wszystkich 219 porządkach na czterech elementach, 1600 par NWD/NWW, 201 ograniczeń przedziału, 3630 wymiernych kandydatów na kres i 6724 zmiany znaków reprezentantów. Testy skończone nie zastępują dowodów ogólnych. 

Sprawdzono 49 przykładów, 21 uwag, 31 odsyłaczy (20 lokalnych, 11 zewnętrznych), strukturę środowisk i unikalność etykiet. Pięć diagramów sprawdzanych źródłowo, bez renderowania. Zmiana LST-07 unieważnia mapę zależności LST-04 (odsyłacz ch:functions). Etykieta i definicja funkcji pozostają poprawne; zgodnie z obecnym selektorem całoplikowym archiwizujemy dotychczasowe dowody LST-04 i kierujemy do ponownej walidacji, bez zaliczania w tej partii pełnego nowego odczytu LST-04. Nie stwierdzono nowego błędu w LST-04. CI, finalna kompilacja, PDF i niezależny odbiór nadal niepotwierdzone. Wszystkie rekordy pozostają E2.
