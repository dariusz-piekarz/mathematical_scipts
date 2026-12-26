# AA-05–08 — sceptyczny odbiór lokalny i uzupełniająca kontrola konstrukcji

Właściciel AA-DK01-R3S3-2026-12-08. Wejście 8738afc54fb06715493e9d2bd4277a908958f3a6, plan a8205128464b2bd41d555e6e3b6d21acd4d9e085. Cztery bloby zgodne z raportem 5f6f2b0af52fb1f149c492989ee1c53ef0e49a44. Punktem odniesienia jest mapa aec7fa76a22fa9fc2d80edb3e0fb4cb65eb96370: 38 T, 11 P, 9 E. Odczyt sceptyczny ukierunkowany na kompletność sformułowań, przypadki brzegowe, konieczność hipotez oraz zależności, nie powtórzenie historycznego E3 lub całej regresji rachunkowej. Odczyt wykonano na wejściu, korekty poniżej zapisano po nim; faza z korektami nie jest czysta w dotkniętych jednostkach.

## Sceptyczna kontrola zakresów mapy

| Zakresy mapy | Kontrola sceptyczna | Wynik / zależność |
|---|---|---|
| 05-01,02 | r=0 wyłącznie dla G trywialnej, bijekcja pustych zbiorów indeksów; ścisłe zawierania i normalność tylko w poprzednim członie, nie globalnie. | bez korekty |
| 05-04,05,06 | powtórzenia podgrup odpowiadają trywialnym czynnikom, usuwanie wszystkich takich czynników zachowuje równoważność; szereg pochodny dla G trywialnej; istnienie szeregu kompozycyjnego gwarantuje sens warunku egzystencjalnego. | bez korekty |
| 05-07,09,10 | Z_0 normalna, przeciwobraz centrum normalny przez indukcję; C_1 trywialna; dla n=5 są dokładnie dwa dodatkowe punkty potrzebne do konstrukcji podwójnych transpozycji; iloczyn i komutator nie wymagają prostoty A_n. | bez korekty w tych zakresach |
| 06-01 | ciąg z trywialnym N lub Q nadal dobrze określony. Przy rozszczepieniu trzeba przenieść sprzężenie na N, nie utożsamiać arbitralnie N z i(N). | poprawiono zależny dowód 267–309 |
| 06-05 | q=2: brak p dzielącego q−1, nie wymaga się niepustej rodziny p; niezerowy wielomian stopnia 0 ma zero pierwiastków, a faktoryzacja w dowolnym ciele zachowuje stopień i niezerowość. | bez korekty |
| 06-06 | G trywialna rozpatrzona przed maksimum klas; dla |G|>1 indeks ostatniego kroku nie powinien sięgać P_{r+1}. | korekta zakresu indeksów |
| 06-07,08 | F_q dla q pierwszego, nie dowolnej liczby q; zapowiedź tensora przemiennego nie wyklucza konstrukcji nieprzemiennej w AA-18. | bez korekty |
| 07-01–03 | S może być pusty, alfabet formalny, pusty stos i niezmienność przy sąsiedniej odwrotnej parze; sklejanie przed redukcją. | bez korekty |
| 07-04 | S pusty: jedyne słowo e musi mieć jawnie określony obraz w dowolnej G; definicja ewaluacji słowa nie może zaczynać się dopiero od długości 1. | korekta dowodu |
| 07-05–07 | r=0 i r=1 odróżnione od formuły dla r≥2; skończony nośnik i przemienność w abelianizacji; pusty alfabet iloczynu wolnego, etykiety rozróżniają równe elementy z różnych czynników. | bez korekty |
| 07-08 | w grafie z pętlami i krawędziami równoległymi powrót tą samą krawędzią jest czymś innym niż przejście innej. Dowód pętli drzewa rzeczywiście wstawia powroty, a nie tylko je usuwa. | doprecyzowano zależny lemat 760–788; zachowano dowód braku relacji |
| 07-09 | rozkład kuli używa globalnych ruchów, które nie muszą zachować kuli; etykieta nie jest dodatkowym wymiarem; 64 to górne ograniczenie, nie twierdzenie o minimalności. Wchłonięcie środka nie może być dopisaniem punktu do obu kopii. | bez korekty w rozkładzie; zachować rachunki |
| 07-10–15 | działanie na pustym zbiorze, rozkłady obu pustych zbiorów i pusty rozkład etykietowany; paradoksalność pustego zbioru nie stoi w sprzeczności z wnioskiem o niepustych zbiorach; T bijekcja, n całkowite nieujemne. | bez korekty |
| 07-16–20 | dla n=1 pusty iloczyn skalarny to 1; redukcja liczników nie jest homomorfizmem do skończonej grupy; wolna grupa nie musi działać swobodnie; wybór reprezentantów orbit, usunięcie D, przejście do pełnej SO(3), a na końcu do ruchów R^3. | bez korekty w sprawdzonych zakresach |
| 07-21–27 | uniwersalność dotyczy każdej funkcji, nie tylko generującej; F_0, F_1 i definicja wolnej bazy; iloczyn wolny pustej rodziny, konkretna orientacja krawędzi, etykiety źródłowe/docelowe; wektory w F_3^3. | bez korekty |
| 08-02–04 | I puste daje jedną pustą rodzinę; skończony nośnik przy I skończonym; r=0 grupa trywialna, iloraz Z^0. | bez korekty |
| 08-06 | k=0 w p^∞ dopuszcza 0, A[p^k] dla całkowitego dodatniego k. | bez korekty |
| 08-07 | przy dowodzie jednoznaczności rodzina n_i jest nowa, więc współczynniki Bézouta muszą być skonstruowane dla niej, a nie odziedziczone jako konkretne liczby z dowodu istnienia. | korekta |
| 08-08 | Prüfer jest podgrupą; w zależnym twierdzeniu H_k musi mieć całkowity dodatni indeks, a rozkład n=p^s m mieć całkowite parametry. | korekta zależnego twierdzenia 507–549 |
| 08-10,11 | para uniwersalna i dowolna grupa docelowa; B trywialna, m=1, homomorfizm indukowany na tensorach i na ilorazach; naturalność wynika z wartości na generatorach. | bez korekty |
| AA08-DK-P01 | I skończone także puste; nieskończoność sumy prostej potwierdza rodzina wektorów o nośniku jednoelementowym, funkcja przekątniowa różni się od każdej pozycji listy. | bez korekty |

Bilans lokalnej kontroli 49 zakresów T/P: 43 bez dalszej korekty w sprawdzonym zakresie, 6 do ponownego odczytu (06-01,06-06,07-04,07-08,08-07,08-08; trzy bezpośrednio zmienione i trzy z nowo doprecyzowanymi zależnościami). To rozliczenie robocze, a nie 43 formalne PASS DK-01; nie przypisuje automatycznego odbioru wszystkim twierdzeniom zależnym od tych konstrukcji. 9 E z wcześniejszej fazy zachowujemy, treści przykładów nie zmieniono; dla zależności wymagane porównanie znaczenia. 

## Uzupełniająca kontrola środowisk proof

W tej i poprzedniej iteracji na tych samych wejściowych blobach odczytano następujące całe środowiska (w poprzedniej iteracji przypięty ref d3dfee11, bloby identyczne). Odczyt kompletności konstrukcji, a nie ponowny pełny audyt wszystkich dowodów. W AA-05 19/19, AA-06 11/11, AA-08 12/12 środowisk: razem 42/42 w tych trzech rozdziałach.
- AA-05 początki proof: 30,65,89,182,245,380,445,495,551,583,611,647,722,779,823,842,940,984,1019. Sprawdzono odpowiedniość, ilorazy i motylek, indukcję szeregów, normalność, rozwiązalność, dowody prostoty i centralne szeregi. W AA-05 znaleziono cztery dodatkowe jednostki, głównie wymagające jawnych całkowitych indeksów.
- AA-06 początki proof: 25,56,90,118,171,231,282,516,574,655,689. Sprawdzono typy konstrukcji iloczynu, włókna mapy zbiorów, automorfizmy, dopełnienie, rozszczepienie, klasyfikację pq i normalizator. Dwie korekty jednostek.
- AA-08 początki proof: 75,138,221,258,285,309,364,426,469,520,620,668. Sprawdzono aksjomaty modułowe, torsję i wykładnik, rozkład, p-rangę, Prüfera, konstrukcję tensorową. Trzy jednostki do korekty.
- AA-07: dodatkowy odczyt 22–30,119–161,400–418,687–741,760–789,994–1007,1133–1175,1269–1284,1353–1416 oraz zakresy mapy i wcześniej udokumentowane grafy/Banach–Tarski. 38 środowisk proof istnieje, lecz nie deklarujemy pełnego pokrycia; trzeba domknąć mapę odczytów zwłaszcza w części o prezentacjach i iloczynie wolnym. W tej iteracji dwie jednostki do korekty.

## Zapisane poprawki

| ID | Wiersze wejściowe | Zmiana | Ocena |
|---|---|---|---|
| AA05-DK-P01 | 819–822 | n całkowite w lemacie o sprzężoności | S3 |
| AA05-DK-P02 | 922–931 | i dodatnie całkowite w rekurencji dolnego szeregu centralnego | S3 |
| AA05-DK-P03 | 932–939 | c dodatnie całkowite w lemacie o własnościach dolnego szeregu | S3 |
| AA05-DK-P04 | 1014–1018 | a∈Z_{≥0} w rzędzie p^a; bez ograniczenia wykładnika do liczb całkowitych nie wynika, że G jest p-grupą (np. S3 przy p=2, a=log_2 6), a wniosek byłby fałszywy. | R3/S3 |
| AA06-DK-P01 | 267–309 | jawny q∈Q, n∈N; transport sprzężenia przez i i homomorfizm Q→Aut(N). | S3, uzupełnienie uzasadnienia |
| AA06-DK-P02 | 689–762 | r i wykładniki dodatnie całkowite, indeksy P_i oraz krok tylko dla j<r. | S3 |
| AA07-DK-P01 | 176–210 | ewaluacja liter w G, długość całkowita nieujemna, obraz pustego słowa e_G. | S3 |
| AA07-DK-P02 | 760–788 | równoważność dróg przez wstawienia i usunięcia natychmiastowych powrotów; pusty iloczyn pętli. | R3/S3 — sformułowanie odpowiada konstrukcji dowodu |
| AA08-DK-P02 | 349–404 | k_i dodatnie całkowite, dla a_i=0 wybór 1; rekonstruujemy e_j dla nowych potęg, przed mnożeniem równości. | S3 |
| AA08-DK-P03 | 460–468 | k dodatnie całkowite w liczności A[p^k]. | S3 |
| AA08-DK-P04 | 507–549 | H_k dla całkowitego k; s nieujemne całkowite, m dodatnie całkowite w rozkładzie n. | S3 |

13 zamian w 11 jednostkach, z których 3 bezpośrednio należą do mapy 58; pozostałe są zależnymi lub nowo zidentyfikowanymi jednostkami. Nie sumować automatycznie tych liczb z 145 pierwotnymi zgłoszeniami. Nie zmieniano danych rachunkowych ani etykiet, stabilizację dotkniętego zakresu trzeba przeprowadzić od nowa.

| Rozdział | Blob końcowy | Commit źródła | Zamiany |
|---|---|---|---:|
| AA-05 | 3adcd987129cf761356b947a37b6439a7ea3cd2e | 7215e66146cc7d38f38a4a0e7767b0d3739a7ba6 | 4 |
| AA-06 | 242cf74952e18a854a7fc226c46c485eacd11b2d | 9f7380def48c0736267c2310b23c5de85d8e29b1 | 3 |
| AA-07 | c15093f4161168d84a458b46943f41761b05dd3f | 3e8071f102219e00fead5d2333b41ca860536d56 | 2 |
| AA-08 | c76eb54cd0bb3ef4bbb26027850eba2afa8ce83e | 3e3902128a6ae5c3c13f25fe98ff33a1ccc993f5 | 4 |

Na refie 3e3902128a6ae5c3c13f25fe98ff33a1ccc993f5 zachowano 173/173 etykiet, identyczną sekwencję begin/end, 80 środowisk proof (19+11+38+12); dokładny odczyt zwrotny 4/4. Brak zmian manifestów i formalnych rejestrów; CI/PDF nie zlecano. 49/145 pierwotnych zgłoszeń z zastosowanymi poprawkami. Następny krok: pierwsza czysta stabilizacja 11 dotkniętych jednostek i uzgodnienie bezpośrednich zależności 06-01,07-08,08-08, potem druga i sceptyczny odbiór tylko zmienionego zakresu; uzupełnić brakujące pokrycie AA-07 oraz formalny DK-01. Bez ponawiania historycznych rachunków.