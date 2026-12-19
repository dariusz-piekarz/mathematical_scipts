# AP-10 — sceptyczny odbiór i mapa migracji (partia 06)

AP-owner; gałąź nieaktywna ap-10-inactive-preflight-2026-12-13. Szkic blob 4134c783ec1fc8079957603291266be0c2ebb671, commit matematyczny 003b3c57317cd64cffd517afe637bba35d6bef9e, 712 wierszy. Odczyt AGENTS, standardów, planu i rejestrów bez zmiany. Żadnej zmiany TeX ani ponawiania historycznych audytów w tej partii.

## Sceptyczny odbiór wyłącznie nowej teorii
W. 156–256 na przypiętym blobie; obie stabilizacje z part. 04–05.
- ap:def:irreducible-primary-decomposition: R3 PASS, S3 PASS. Warunek nierozkładalności dotyczy wszystkich ideałów, także niewłaściwych, ale definiowany Q jest właściwy. Dodatnia liczba pierwotnych składowych, brak nieuprawnionej jednoznaczności. Przypadek pierścienia zerowego nie wymaga sztucznej składowej.
- ap:lem:irreducible-primary: sceptyczny PASS, R3 PASS, S3 PASS. Próby podważenia: właściwość zera w R/Q dzięki Q właściwemu; przecięcie przeciwobrazów J',K' równe Q, surjekcja konieczna i obecna; rosnący ciąg I_m ideałów, ACC daje równość sąsiednich wyrazów, nie zakłada dzielenia przez b ani a. Z z=ca=db^n i ab=0 wynika db^(n+1)=0, więc d w I_n, z=0. Nierozkładalność zera i a≠0 daje b^n=0. Kwantyfikator n może zależeć od pary a,b; b=0 nie stanowi wyjątku. Brak użycia twierdzenia o rozkładzie w jego lemacie pomocniczym.
- ap:thm:lasker-noether: sceptyczny PASS, R3 PASS, S3 PASS. Maksymalność w rodzinie kontrprzykładów (nie maksymalny ideał) wynika z ACC. Ścisłe zawieranie obu składowych wyklucza R jako jedną z nich; obie mają skończony niepusty rozkład przez maksymalność. Połączenie list daje dopuszczalne przecięcie, sprzeczność. Przejście od nierozkładalności do pierwotności nie używa jednoznaczności ani skończonego wymiaru Krulla. Pierścień zerowy obsłużony. Nie znaleziono defektu.
Wynik: nowa teoria 2/2 w obu stabilizacjach i odbiorze sceptycznym, 3/3 jednostki R3/S3. Łącznie z raportem part. 05, 18/18 jednostek formalnych oraz tekst ciągły na obu osiach. **Lokalne DK-01 PASS dla przypiętego nieaktywnego szkicu**; rejestr produkcyjny niezmieniony. Nie zastępuje technicznego E3/DG-01/CI/PDF ani niezależnego provenance.

## Mapa właścicieli i etykiet
Cel wszystkich poniższych jednostek AP-10, klucz bez zmian. Źródła przypięte:
AA-13 d86a7a1278197474403dc79d4083d72d23e65387,
ALG-04 f651403adf7059bb40803f0e6dae53b39d872faf,
ALG-17 afa5955de3ffc871b0740060cc713cf8ed5d3ac1.

| Źródło | Klucz | Wiersz źródła | Pozostające lokalne ref w źródle |
|---|---|---:|---|
| AA-13 | aa:def:primary-ideal | 15 | 0 |
| AA-13 | aa:lem:primary-radical-prime | 24 | 0 |
| AA-13 | aa:prz:primary-decomposition-explicit | 43 | 0 |
| ALG-04 | tw:primary-kx | 663 | 0 |
| ALG-17 | ga:lem:local-minimal-primes-finite | 691 | 1553,2831 |
| ALG-17 | ga:lem:local-prime-avoidance | 731 | 1602 |
| ALG-17 | ga:def:local-associated-prime | 1231 | 0 |
| ALG-17 | ga:lem:local-max-annihilator | 1247 | 2894,3052 |
| ALG-17 | ga:lem:local-ass-exact | 1269 | 0 |
| ALG-17 | ga:thm:local-ass-finite | 1300 | 0 |
| ALG-17 | ga:thm:local-zero-divisors-ass | 1335 | 1557 |
| ALG-17 | ga:thm:local-ass-localization | 1357 | 1793,2800 |
| ALG-17 | ga:def:local-module-support | 1405 | 0 |
| ALG-17 | ga:lem:local-support-min-ass | 1422 | 1555,1825,1932 |
| ALG-17 | ga:ex:local-embedded-associated-prime | 1474 | 1740 |

Każdy z 15 kluczy fizycznie dokładnie raz w źródle i szkicu. 12 pozostających lokalnych odsyłaczy w ALG-17 do 7 jednostek; przekwalifikować na AP-10::klucz bez modyfikowania rachunków. Trzy odsyłacze wewnętrzne przenoszone z teorią (w. 1316,1348 do maksymalnego anihilatora; 1467 do lokalizacji Ass) zachować lokalne w AP-10. Etykieta ga:sec:local-associated-primes (w. 1220) pozostaje nawigacyjna w ALG-17 zgodnie z mapą 488; zachować krótki wstęp i odesłania do AP-10; usunąć duplikaty dopiero przy atomowej migracji. 
Pełne odczyty 57/57 aktywnych rozdziałów z katalogu books.json 293deac0759e1acb8365b38bc6a8edcea3992195 na gałęzi szkicu: AA 26, AP 9, ALG I 11, ALG II 11. Skan dosłownych kluczy w nawiasach klamrowych, także kwalifikowanych, w czterech partiach 14+14+14+15; brak innych wystąpień poza trzema wskazanymi właścicielami. Nie jest to globalny resolver ani pełna kontrola importerów spoza tych czterech książek; takie przypadki, aliasy, odsyłacze tekstowe oraz aktualne wejścia po scaleniach pozostają do rozliczenia. Historyczna mapa ALG-488 blob 613e9937b6b5acbbe14f9add4b473ee3dab1e2b5 potwierdza 12 kluczy ALG i trzy wewnętrzne oraz 12 pozostających lokalnych ref; aktualne wiersze po AP-09 przesunięte.

## Granice atomowej migracji
AA-13: trzy jednostki pozostałe w sekcji o ideałach pierwotnych; zachować nawigację, archiwum pełnego źródła i historię.
ALG-04: sekcja o krotnościach; nieetykietowana definicja i stwierdzenie o pierwszym pierwiastniku pokrywają się z AA-13, zastąpić kwalifikowanymi odesłaniami. Przykład Punkt i punkt pogrubiony zachować w ALG (długość lokalnego schematu i krotność). Twierdzenie tw:primary-kx przenieść; uwagę o ogólnym Lasker–Noether uaktualnić odsyłaczem do nowego wyniku AP-10 zamiast sugerować brak dowodu.
ALG-17: dwa bloki minimalnych pierwszych i unikania (w. 690–756), sekcja Ass/nośnik (w. 1219–1516). Zachować ga:sec:local-associated-primes i odesłania; nie usuwać następnej sekcji o głębokości. Oprócz 12 ref należy rozliczyć zależności tekstowe, m.in. układ parametrów, spadek wymiaru przy elemencie regularnym, głębokość i zastosowania. Nie ponawiać ich matematyki, tylko zapewnić dotychczasowe hipotezy i dostęp do przeniesionych wyników.

## Integracja
AP-09 #34 niescalony, mergeable=false, 0/7 niezależnych zatwierdzeń AP-09 w rejestrze na ITER6 (blob 5589a9d4fecc9aa8708d1ccefaf645d52832dfc4). Nie ingerowano w kandydata. AP-10: zakres matematyczny lokalnie odebrany. Następnie globalne rozliczenie importerów i archiwów, przygotowanie dokładnych zmian migracyjnych w osobnej gałęzi bez aktywacji; po domknięciu AP-09 uzgodnienie aktualnej bazy i atomowy kandydat. Rejestry, CI/PDF i provenance po aktywacji; bez ponawiania matematyki.
