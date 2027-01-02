# AZ I — wspólna aktywacja AZ1-38,39,47–50

16.12.2026. Baza ITER6 `c7438adaf8bd1d782f55c1541f177f47801273fe`. Zakres zatwierdzony przez użytkownika: 01–39,47–50, 43 pozycje dydaktyczne. Bez 40–46, bez dodatkowych audytów. Przeniesienie materiału zakończonego merytorycznie; dla 39,47–50 zmieniono wyłącznie pierwszy komentarz statusowy, pozostałe bajty źródła niezmienione. AZ1-38 bez zmiany kandydata PR #82.

| ID | Blob audytowany | Blob aktywny | R3/S3 osobno | Dowody DG-01 | Przykłady E3 |
|---|---|---|---:|---:|---:|
| AZ1-38 | e141a6cceb137c19880a591da120145df96f8cc5 | 027731538aa77ff1f88fa6b10207f5f4f4e926a8 | 25/25 | 17/17 | 2/2 |
| AZ1-39 | a57c844856b6ce56cc6f304f42165935f359c226 | f9ee9a566032da0733c0aef6d6e67468fa59861e | 12/12 | 11/11 | 1/1 |
| AZ1-47 | 2463c21cb3aed6b15874f02835dd8fb0d13cc932 | 9cb1657189ff34fe95e59511961d280ab1f4cc0a | 11/11 | 9/9 | 0/0 |
| AZ1-48 | 323c3aaab6365c814e92eab87adaf6e0fad4b1bc | 4243185a48ab1836fd493dd08ea35715b680f5a4 | 10/10 | 9/9 | 0/0 |
| AZ1-49 | 443fdd8cf908c691399a45de1f7b3a575e5a5d3b | a24382cf2861046fcac04b0dc930eadebf22a2a4 | 13/13 | 11/11 | 0/0 |
| AZ1-50 | aecec4d161d2e2c70f488d708880ac020aee935e | 364ffe4194837119b079c03ce48aec806c442567 | 14/14 | 11/11 | 0/0 |

Dowody: raporty naprawcze, E3/DG-01 (direct_e3_review) i S3/R3 z 16.12.2026 dla każdego rozdziału. Dla 38 także historyczna część audytu naprawczego z 15.12. Wcześniejsze rozdziały i dowody zachowane.

Właściciele: porównanie blobów z raportami na przypiętej bazie, kandydaci 38/47/48 zgodni (dla 47/48 zmiana tylko komentarza). Wszystkie 23 pozycje z raportów 39/47–50 zgodne; dodatkowo 6 jawnych właścicieli 38 zgodnych z kandydatem PR #82. Kontrola statyczna etykiet oraz wystąpień odsyłaczy (105 atlasref, 76 lokalnych) nie wykazała brakujących celów ani kolizji etykiet w AZ I. Nie jest to produkcyjny resolver. Zarejestrowano pozycje 38→38,39→39,47→40,48→41,49→42,50→43. Kolejność mastera, katalogu, manifestu i rejestrów zgodna. Formalne E3, DG-01, CI, PDF i globalne S nowych rozdziałów otwarte do odbioru. Zakres techniczny całego AZ I jeden wspólny, nie kompilować niezwiązanych skryptów.

## Punkt wznowienia

Odbiór zakresowego CI/PDF i resolvera na dokładnym commicie aktywacji; formalizacja 4 rejestrów, następnie końcowy globalny S, także graf niejawny i archiwa. Nie ponawiać odebranych audytów na równoważnych źródłach.

Uzgodnienie ostatniego HEAD: `c7438adaf8bd1d782f55c1541f177f47801273fe` → `2ea8bcb1bb7b4d8dfc97ab54aebe7d0d30b93ab7`, jedyny przyrost to raport RTPC global-S-AF-archive-implicit-06; brak zmian źródeł, katalogu, rejestrów i wejść AZ I. Zachowano wszystkie zmiany innych właścicieli.
