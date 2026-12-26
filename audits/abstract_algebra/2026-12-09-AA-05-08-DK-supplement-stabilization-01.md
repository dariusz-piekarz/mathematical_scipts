# AA-05–08 — pierwsza czysta stabilizacja 11 dodatkowych jednostek i uzupełnienie pokrycia AA-07

Właściciel AA-DK01-R3S3-2026-12-08. Przypięte wejście 5235572e7c1b72082c2b550c424080af0acc759a, plan 3465e1890f0632dc4671828d1dffd8058023a3eb. Bloby zgodne z raportem 79faa35fd02ec97504f3cf225de409c2160abdf0: AA-05 3adcd987129cf761356b947a37b6439a7ea3cd2e; AA-06 242cf74952e18a854a7fc226c46c485eacd11b2d; AA-07 c15093f4161168d84a458b46943f41761b05dd3f; AA-08 c76eb54cd0bb3ef4bbb26027850eba2afa8ce83e.

## Pierwszy czysty odczyt

| ID | Wiersze aktualne | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| AA05-DK-P01 | 819–836 | PASS | PASS | n całkowite, n≥5; przestawienie dwóch punktów poza nośnikiem pierwszego trójcyklu pozwala skorygować znak sprzężenia, także dla n=5. |
| AA05-DK-P02 | 922–932 | PASS | PASS | Rekurencja zaczyna się od gamma_1, indeks dodatni całkowity; c=0 ma sens i odpowiada grupie trywialnej. |
| AA05-DK-P03 | 933–964 | PASS | PASS | Dodatni całkowity c daje określony człon gamma_c; charakterystyczność przez automorfizmy, zawieranie przez monotoniczność komutatorów i rozwiązalność przez indukcję. |
| AA05-DK-P04 | 1015–1033 | PASS | PASS | a całkowite nieujemne, p pierwsza; a=0 osobno, rząd każdego niebanalnego ilorazu jest potęgą p; co najwyżej a ścisłych wzrostów. |
| AA06-DK-P01 | 267–315 | PASS | PASS | Krótki ciąg dokładny i przekrój; transport sprzężenia przez izomorfizm i:N→i(N) daje automorfizmy N. Złożenie sprzężeń i homomorficzność s dowodzą homomorficzności phi. Przypadki N lub Q trywialnej poprawne. |
| AA06-DK-P02 | 684–771 | PASS | PASS | G trywialna przed rozkładem; r i a_i dodatnie całkowite; P_i dla wszystkich 1≤i≤r, krok dla j<r; r=1 bez kroku. Przecięcia trywialne z względnej pierwszości, maksimum klas istnieje dla niepustej skończonej rodziny. |
| AA07-DK-P01 | 176–213 | PASS | PASS | Ewaluacja na słowach zredukowanych ma typ do G, obraz pustego słowa jest e_G; kasowanie par odwrotnych zachowuje iloczyn. Jedyność z generatorów, także S pustego. |
| AA07-DK-P02 | 763–794 | PASS | PASS | Równoważność zamkniętych dróg przez wstawienia/usunięcia powrotów obejmuje rzeczywiste kroki dowodu. Orientacja e i odwrotne przejście rozróżnione, drzewo pozwala usunąć pętlę w nim zawartą, pusty iloczyn jest drogą pustą. |
| AA08-DK-P02 | 349–407 | PASS | PASS | Każdy element torsyjny daje skończony rozkład; przy dowodzie jednoznaczności nowa rodzina potęg różnych liczb pierwszych ma własne współczynniki e_j z Bézouta. Zerowy składnik dopuszcza k_i=1, pusta relacja jest trywialna. |
| AA08-DK-P03 | 463–480 | PASS | PASS | k dodatnie całkowite; liczność w jednym czynniku to p^min(k,e), mnożenie dla r skończonego, r=0 daje jedynkę. |
| AA08-DK-P04 | 510–553 | PASS | PASS | k dodatnie całkowite, s nieujemne całkowite i m dodatnie całkowite względnie pierwsze z p; kongruencja modulo p^(k+s) ma rozwiązanie i implikuje potrzebną kongruencję modulo p^k. Ścisłe zawierania H_k i unia zgodne z definicją Prüfera. |

11/11 pierwszych czystych odczytów, bez korekt. W uzgodnieniu zależności sprawdzono 06-01 (definicja ciągu i przekrój; dowód 267–315), 07-08 (lemat o braku relacji 796–833 i zastosowanie 835–880), 08-08 (definicja podzielności/Prüfera 492–506 na poprzednim blobie, odczyt z zachowanym tekstem; twierdzenie 510–553 aktualne). Zachowano poprzednie lokalne odbiory niezmienionych jednostek i przykładów. Dotknięte zależności pozostają w zakresie drugiej stabilizacji i sceptycznego odczytu.

## Pokrycie środowisk dowodowych AA-07

Mechanicznie wyodrębniono 38 pełnych środowisk proof w aktualnym źródle. Porównanie całych środowisk z 8738afc54fb06715493e9d2bd4277a908958f3a6: 37 identycznych, jedno zmienione (189–213, poprzednio 189–210) odczytane w całości na nowo. Zmiana sformułowania lematu o drogach nie zmieniła samego środowiska proof, ale odczytano je ponownie wraz z sformułowaniem. Wykorzystano zakresy rzeczywistych odczytów udokumentowane w raportach 21b9523,84b21b1,aec7fa76,5f6f2b0,79faa35 oraz dodatkowy odczyt w tej iteracji. Kontrola pokrycia przy przenoszeniu odczytu po identyczności całego środowiska nie przenosi automatycznie statusu przy zmienionym kontekście.

Odczyt dodatkowy na aktualnym blobie: 53–69,176–214,245–253,274–330,385–401,489–630,744–833,834–880,892–913,1189–1207,1310–1336,1425–1444,1497–1524. Sprawdzono m.in. jednoznaczność wolnej grupy, domknięcie normalne i faktoryzację przez iloraz, niezmienniczość rangi z liczby homomorfizmów, regułę redukcji w czynnikach z przypadkami neutralnymi, postać normalną i uniwersalność iloczynu wolnego, drzewo rozpinające i powroty po konkretnych krawędziach, rangę Schreiera, osie obrotów, stabilizatory, przedłużenie promieniowe oraz przeniesienie rozkładu przez podobieństwo. Nie wykonano ponownego rachunku tabeli macierzy.

| Aktualne granice proof AA-07 (38) | Dowód pokrycia |
|---|---|
| 59–69,189–213,245–251,293–301,313–328,389–399,497–522,530–552,563–630,779–794,806–833,845–880,899–912,1192–1201,1314–1320,1332–1334,1428–1430,1434–1436,1500–1502,1516–1523 | Odczyty aktualnych granic (niektóre także historyczne). |
| 126–134,143–161,170–174,365–381,717–732,1073–1079,1115–1117,1127–1129,1144–1148,1169–1175,1266–1274,1278–1282,1350–1352,1362–1366,1373–1393,1400–1416,1456–1464,1470–1494 | Zachowane wcześniejsze odczyty pełnego środowiska, potwierdzona identyczność tekstu po przesunięciach wierszy. |

Łącznie 38/38 środowisk ma pokrycie odczytami. W połączeniu z wcześniejszymi 19+11+12 daje to 80/80 środowisk proof w AA-05–08. Jest to rozliczenie pokrycia środowisk, nie automatyczny pełny PASS R3/S3 każdej wewnętrznej konstrukcji, tekstu ciągłego, przykładów i sformułowań. Do formalnego DK-01 trzeba uzgodnić dowody jednostkowe oraz zakresy zależne, a do odbioru technicznego manifest/CI/PDF. Nie uruchomiono CI ani nie zmieniono formalnych rejestrów i manifestów.

TeX niezmieniony. Następny krok: druga czysta stabilizacja 11 jednostek, następnie odrębny sceptyczny odbiór i uzgodnienie dowodów pokrycia DK-01. Nie powtarzać historycznych rachunków i odebranych niezmienionych jednostek.
