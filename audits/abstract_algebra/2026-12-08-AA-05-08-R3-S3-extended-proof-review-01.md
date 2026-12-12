# AA-05–08 — czysty odczyt dwóch ostatnich korekt i rozszerzony odczyt AA-07

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście 92ae35cefc8bf0387ce5dffbc1832884736db506, plan wejściowy 42347acd640afbf0e499138f5b8f862d073ae377. Cztery bloby zgodne z raportem d6b08d7ea2b8cc548351c70b44f28ec8d61eda5d. Nie powtarzano 10 lokalnych odczytów AA-05 ani odebranych rachunków historycznych.

## Odczyt dwóch ostatnich korekt

| ID | Wiersze wejściowe | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| AA07-T02 | 105–174 | PASS | PASS | r oznacza stan zredukowanego stosu, zaczyna się od e, aktualizacja obejmuje pusty stan. Wstawienie odwrotnej pary odtwarza stan, indukcja zapewnia osiągalność, wszystkie końcowe słowa zredukowane są identyczne. Wnioski o sklejaniu zgodne; funkcja red i wcześniejsze rachunki niezmienione. |
| AA08-T08 | 651–717 | PASS | PASS | m całkowite dodatnie, mB podgrupa, mapa na prostych tensorach niezależna od reprezentanta. Dla dowolnego homomorfizmu f:B→B' mapa na ilorazach wynika z f(mB)⊆mB', a id⊗f z dwuliniowości i własności uniwersalnej. Kwadrat naturalności komutuje na każdej klasie b+mB, ponieważ obie drogi dają klasę 1⊗f(b) w odpowiednim tensorze. Przypadek m=1, grupy trywialnej i wzór dla Z zgodne z konstrukcją. |

2/2 odczyty lokalnie czyste. Nie nadawano formalnego DK-01. Mapa historyczna 50 pozycji (32 T,9 E,9 P), nie zmieniamy jej mianownika w związku z dodatkowymi zależnościami.

## Rozszerzenie pokrycia AA-07

Dodatkowo odczytano 615–966 (kontekst iloczynu wolnego, cały odcinek grafów Schreiera, drzewa, Nielsen–Schreier, wzór na rangę oraz przykłady) oraz 968–1032, 1104–1210,1255–1514 (kontekst twierdzenia Banacha–Tarskiego, wszystkie pozostałe etapy). W połączeniu z odczytami 1039–1103 i 1208–1255 udokumentowanymi w poprzednim raporcie pokryto konstrukcję rozkładu kuli w zakresie od definicji aż do końcowego dowodu oraz wniosek o niemierzalności. Nie wykonywano nowej regresji rachunkowej macierzy. Potwierdzono zasadę przenoszenia czterech części grupy na wszystkie orbity, właściwy moment wykorzystania wyboru, zachowanie rozłączności poziomów, przejście od podziału sfery do stożków, wchłonięcie środka i złożenie skończonych rozkładów. Liczby 4,16,64 pochodzą z wcześniejszych rachunków, nie są nową optymalizacją liczby części.

Dalsze korekty dotyczą kompletności ram, a nie zmiany zasadniczego dowodu:

| ID dodatkowy | Wiersze wejściowe | Uzupełnienie |
|---|---|---|
| AA07-DK-G01 | 676–680 | S dowolny zbiór, skończone drogi z wyróżnionym początkiem i przejściami po konkretnych krawędziach; droga pusta i zredukowana. |
| AA07-DK-G02 | 795–804 | v_i,w_i są końcami zorientowanego przejścia e_i^{ε_i}, zamienianymi dla ε_i=-1. |
| AA07-DK-B01 | 1105–1106 | G działa na Y; ustalone g∈G i bijekcja T, całkowity nieujemny n i T^0. |
| AA07-DK-B02 | 1304–1307 | Aksjomat wyboru w postaci funkcji na zbiorze niepustych zbiorów, z jawną przeciwdziedziną i warunkiem należenia. |
| AA07-DK-B03 | 1324–1326 | Paradoksalność X względem konkretnej grupy G=ρ(F_2) i działania na X, nie nieokreślonych obrotów. |
| AA07-DK-B04 | 1438 | W zastosowaniu przesunięcia łańcucha jawne Y=R^3, grupa ruchów sztywnych zachowujących orientację; nie zakładamy, że T_0 zachowuje kulę. |
| AA07-DK-B05 | 1448 | Zbiór M z wcześniejszego dowodu zdefiniowany na nowo, wskazano T_0 i typ identyczności na R^3. |

Siedem zapisanych lokalnych zamian. Dodatkowe ID są identyfikatorami napraw w odczycie uzupełniającym, nie nowymi pierwotnymi zgłoszeniami ani jeszcze rozłącznymi jednostkami T1. AA07-T08 pozostaje otwarte: odczyt pełnego dowodu wykonano, ale nowe korekty nie pozwalają zaliczyć czystej stabilizacji całej zmienionej zależności. Nie zerować automatycznie AA07-T02 i AA08-T08 (tekst tych jednostek bez zmian, nowe korekty AA-07 dotyczą dalszych sekcji). Dalsze pełne pokrycie konstrukcji w pozostałych dowodach AA-05–08 pozostaje otwarte; mapa 50 pozycji wymaga rozliczenia granic jednostek. 

## Stan po zapisie

| Rozdział | Blob końcowy | Zmiana |
|---|---|---|
| AA-05 | ed23e18a5b4947121cc7789d950df6199cb2bff1 | brak |
| AA-06 | a007898e9e1234058c027042ba7590767a237257 | brak |
| AA-07 | 0cd25553173c56c8ebc26d614ae96007c3861c75 | commit cb040f6946b64a6525a00541024319fa2a3ed6b5 |
| AA-08 | 8e16cc48f736f3e73b86622af13b7a57c9d3424d | brak |

Odczyt zwrotny zmiany AA-07 dokładnie zgodny. Na refie cb040f6946b64a6525a00541024319fa2a3ed6b5 zachowano 173/173 etykiet, sekwencje begin/end, brak nowych celów ref (odsyłacze dodane lokalnie do już istniejących w rozdziale celów). Trzy pozostałe bloby niezmienione. Bez dodatkowego CI/PDF, zmian manifestów i formalnych rejestrów. 49/145 zgłoszeń pierwotnych z zastosowanymi poprawkami. Następny krok: czysty odczyt siedmiu dodatkowych korekt AA-07 i ich bezpośrednich zależności, następnie rozliczenie pierwszej stabilizacji bez ponawiania czystych odczytów; pełny DK-01 i odbiór techniczny pozostają otwarte.
