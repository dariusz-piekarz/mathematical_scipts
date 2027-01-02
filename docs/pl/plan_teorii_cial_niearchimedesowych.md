# TCN — Teoria ciał z wartościowaniem i ciał niearchimedesowych

Decyzja Dariusza: 29 XII 2026, 23:21 CET. Pełny zakres zatwierdzony po AP; w szczególności nie zawężać do liczb p-adycznych i hiperrzeczywistych, lecz szczególnie pogłębić te części. Właściciel: TCN, jeden rozdział jednocześnie. Punkt wyjścia ITER6 a950d39. Wstępnie 42 rozdziały (około 40); korekta numeracji przed aktywacją tylko z zachowaniem etykiet. Bez ćwiczeń. Wymagane pełne uzasadnienia, audyty matematyczny naprawczy, E3/DG-01 i S3/R3 zgodnie z AGENTS oraz drugi krytyczny odczyt matematyczny w tych audytach, dokładne bloby zależności.

## Granice własności po odczycie źródeł aktywnych

| Źródło | Zakres zachowany | Blob na punkcie wyjścia |
|---|---|---|
| DA-20 | Krull, kanoniczna grupa wartości i pierścień, podstawowy rachunek, kule, naturalne wartościowanie uporządkowanych ciał, zgrubianie | 9deafb0cc276a490d3605112b82f8e3e912ad094 |
| DA-26 | Ogólne działania na szeregach Hahna, nośniki, derywacje i transszeregi; TCN skupia się na rozszerzeniach ciał i zupełności | d2cf4d303ac1e6eee7bfcefaeff6c0c98e9c5964 |
| AP-15 | DVR, Dedekind, normalność | 65780c8a2a6f96cadf135d8642acf260cbef691b |
| AP-24 | Henselizacja pierścieni lokalnych, rozkłady, idempotenty | 92f8c93d5b7e7b83dfbdaab53faa471fa2b6482a |
| AP-26 | Łańcuchy ideałów, dominacja, Prüfer | 7ff021c76ea11d6ea9cef47a441b2a861dc1e22c |
| TL-03 | Arytmetyczne wartościowania pierwsze na całkowitych i wymiernych, Legendre | 5f102e4485db25841ca1e88b37bf09a79302463b |
| TL-08 | Kongruencje, podnoszenie pierwiastków, zgodne reszty | 93189864458c468b517ab3d5b500db80b59b55ae |
| GRTOP-06/13 | Grupy proskończone i lokalnie zwarte, Z_p i Q_p w przykładach | 914b81d5e595dad88e6aff62144edf0920a1c824 / 3cb6a676b076311d03e80990873980151f5023ea |
| AM1-03/04 | Archimedesowość, konstrukcja R*, st i podstawowy transfer | baf4a74bf74bdde7fdc62cae12ca714c57b42995 / 9bb784e2d71eb03180cf14c02bf3ab25039ec0be |
| MOD-29 | Ultrailoczyny i twierdzenie Łosia; MOD-25 dotyczy wartościowań zmiennych logicznych, nie ciał | ca0bf349fe1088c81d22b89e06e347594773a9dd |
| GOM-02/23/25 | Grupy i ciała uporządkowane, definiowalne ciała Hardiego, asymptotyka | f196b83d49eb31ba190aa2705d404ff039230c9b / 5376fb1e8288fce215ab12b3348cb12552f27ef5 / 7e43cb48ea55ef8253c30a8603cf9f658b91731d |

Kontrola dokładnych etykiet oraz dalszych źródeł (zwłaszcza TG, KAT, AP-23/25) przed danym rozdziałem. Nie powtarzać dowodów kanonicznych, przypominać ich treść ze stabilnym odsyłaczem. W szczególności analiza niearchimedesowa w osobnym przyszłym skrypcie obejmie funkcje analityczne, rachunek różniczkowy, szeregi Mahlera, całki, przestrzenie Banacha, algebry Tate i geometrię analityczną; TCN zachowuje zbieżność arytmetyczną i podstawowy logarytm/wykładniczą. Rachunek analizy niestandardowej i miara Loeba pozostają poza TCN.

## Kolejność

| TCN | Zakres |
|---|---|
| 01 | Wartości bezwzględne, wartościowania Krulla i równoważność; odsyłacze DA-20 i AP-26 |
| 02 | Uporządkowane grupy wartości, ranga, grupy archimedesowe, zgrubianie i składanie |
| 03 | Topologia i uzupełnienia ciał z wartościowaniem; ogólna ranga i jednostajność |
| 04 | Pełne twierdzenie Ostrowskiego dla liczb wymiernych |
| 05 | Konstrukcje Q_p i Z_p, zgodność modeli, zwartość i działania |
| 06 | Rozwinięcia p-adyczne, jednoznaczność i okresowość liczb wymiernych |
| 07 | Algorytmy arytmetyczne, propagacja błędu i precyzja p-adyczna |
| 08 | Zbieżność szeregów i iloczynów p-adycznych, rachunki arytmetyczne |
| 09 | Podstawowy p-adyczny logarytm i funkcja wykładnicza, jednostki |
| 10 | Ciała szeregów Laurenta, F_p((t)), równa charakterystyka |
| 11 | Istnienie przedłużeń wartościowań na rozszerzenia ciał |
| 12 | Indeks rozgałęzienia, stopień reszt, nierówność fundamentalna i defekt |
| 13 | Ciała henselowskie, kryteria jednoznaczności przedłużenia i podnoszenie |
| 14 | Henselizacja, uzupełnienie i domknięcie algebraiczne |
| 15 | Wielokąty Newtona i wartości pierwiastków |
| 16 | Lemat Krasnera i ciało C_p |
| 17 | Rozszerzenia natychmiastowe i zupełność sferyczna |
| 18 | Klasyfikacja niearchimedesowych ciał lokalnych |
| 19 | Rozszerzenia nierozgałęzione, reprezentanci Teichmüllera |
| 20 | Rozszerzenia całkowicie rozgałęzione, wielomiany Eisensteina |
| 21 | Wektory Witta i mieszana charakterystyka |
| 22 | Dyferenta i wyróżnik, dualność śladowa |
| 23 | Grupy rozkładu, inercji i rozgałęzienia |
| 24 | Wyższe grupy rozgałęzienia, funkcja Herbranda i numeracja górna |
| 25 | Normy, ślady i filtracje grup jednostek |
| 26 | Symbol Hilberta i grupa Brauera ciała lokalnego |
| 27 | Lokalna teoria ciał klasowych: wzajemność i twierdzenie o istnieniu |
| 28 | Lokalna teoria ciał klasowych: normy, przewodniki, rozgałęzienia i jawne przykłady |
| 29 | Ciała maksymalne i ciągi pseudocauchy’ego |
| 30 | Ciała Hahna i Puiseux, rozszerzenie wartościowań i domknięcie algebraiczne |
| 31 | Ciała Levi-Civity, porównanie rozszerzeń R, naturalne wartościowanie |
| 32 | Rzeczywiście domknięte ciała z wartościowaniem i wypukłe pierścienie |
| 33 | Algebraicznie domknięte ciała z wartościowaniem, ACVF |
| 34 | Ciała p-adycznie domknięte, pCF, eliminacja kwantyfikatorów |
| 35 | Zasady Ax–Kochena–Ershova oraz zakres hipotez, defekt i kontrprzykłady |
| 36 | Hiperrzeczywiste i hipernaturalne; struktura arytmetyczna i porządek |
| 37 | Obiekty wewnętrzne, zewnętrzne i standardowe |
| 38 | Nasycenie i realizowanie typów, zależność od ultrafiltru |
| 39 | Zasady overspill i underspill, dowody i ograniczenia |
| 40 | Transfer w bogatszych strukturach, języki wielosortowe i superstruktury |
| 41 | Zbiory hiperskończone, sumy i iloczyny; arytmetyka bez miary Loeba |
| 42 | Liczby nadrzeczywiste Conwaya i porównanie z pozostałymi rozszerzeniami |

Stan: 0/42 lokalnie odebranych. Przydział TCN-01, niezależny od innych aktywnych tomów. Aktywacja po odbiorze wszystkich rozdziałów, docelowy master i manifest, rejestry, resolver, dedykowany CI/PDF, kontrola wszystkich stron. Brak częściowych PDF w dostawie.

TCN-01 lokalnie odebrany: blob e95419bd719044a6a729403004588de08ae380ff, 12 jednostek, 7 dowodów, 3 przykłady, 13/13 odsyłaczy, 5 zależności, 492 094 regresje, 6 stron diagnostycznych; M1/M2, DG-01/E3 oraz S3/R3 lokalnie rozliczone w audits/nonarchimedean_fields/2026-12-29-TCN-01-audyt.md. 1/42. Następny właścicielski przydział: TCN-02.

TCN-02 lokalnie odebrany: blob cfe5920e2ea3f5f4b2e78acb5129a6b487b9e590, 11 jednostek, 7 dowodów, 2 przykłady, 20/20 odsyłaczy, 3 zależności, 270 412 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 lokalnie rozliczone w audits/nonarchimedean_fields/2026-12-29-TCN-02-audyt.md. 2/42. Następny TCN-03.

TCN-03 lokalnie odebrany: blob 96c9ba593bac719a33bba1161d2564277520ebb5, 11 jednostek, 7 dowodów, 2 przykłady, 15/15 odsyłaczy, 5 zależności, 74274 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-03-audyt.md. 3/42. Następny TCN-04.

TCN-04 lokalnie odebrany: blob e53112746cf3618b3e88ea0493ec8985ef8ed7b1, 7 jednostek, 6 dowodów, 1 przykład, 20/20 odsyłaczy, 5 zależności, 90637 regresji, 4 strony nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-04-audyt.md. 4/42. Następny TCN-05.

TCN-05 lokalnie odebrany: blob 49271a7e6a8ab97b978126510313ccc056ca176a, 8 jednostek, 6 dowodów, 1 przykład, 28/28 odsyłaczy, 11 zależności, 69664 regresji, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-05-audyt.md. 5/42. Następny TCN-06.

TCN-06 lokalnie odebrany: blob ec9a9b8251921aaab0bf1c19a1bd593c3c1b6994, 9 jednostek, 6 dowodów, 2 przykłady, 21/21 odsyłaczy, 4 zależności, 215565 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-06-audyt.md. 6/42. Następny TCN-07.

TCN-07 lokalnie odebrany: blob 0ea5e94ebe76af97797799cd9577a0a7879bcd54, 12 jednostek, 8 dowodów, 3 przykłady, 11/11 odsyłaczy, 3 zależności, 277294 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-07-audyt.md. 7/42. Następny TCN-08.

TCN-08 lokalnie odebrany: blob 9ff4bd6598657f160f2e9f80c0f502a64acf380b, 9 jednostek, 6 dowodów, 3 przykłady, 16/16 odsyłaczy, 4 zależności, 6117 regresji, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-08-audyt.md. 8/42. Następny TCN-09.

TCN-09 lokalnie odebrany: blob f85b55727bbc2a23d822d51fb577d397a63954d6, 10 jednostek, 9 dowodów, 1 rozbudowany przykład, 28/28 odsyłaczy, 5 zależności, 8189 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-09-audyt.md. 9/42. Następny TCN-10.

TCN-10 lokalnie odebrany: blob 2a23fcdef8bd256d246ed8d602175395089e489f, 7 jednostek, 5 dowodów, 1 przykład, 12/12 odsyłaczy, 7 zależności, 93975 regresji, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-10-audyt.md. 10/42. Następny TCN-11.

TCN-11 lokalnie odebrany: blob 5fe57f44d1eb5bfd22a60e3ce7dad6387190065f, 9 jednostek, 6 dowodów, 2 przykłady, 23/23 odsyłaczy, 5 zależności, 80871 regresji, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-11-audyt.md. 11/42. Następny TCN-12.

TCN-12 lokalnie odebrany: blob a9e86ad56fe0d11f3fa1a0801a9d1aefd3d248ed, 16 jednostek, 9 dowodów, 2 przykłady, 1 jawny wynik zewnętrzny, 37/37 odsyłaczy, 11 zależności, 24881 regresji, 9 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-12-audyt.md. 12/42. Następny TCN-13.

TCN-13 lokalnie odebrany: blob 3b66d331900f66d3e5b4b1c8fe719fcbde17815e, 8 jednostek, 5 dowodów, 2 przykłady, 41/41 odsyłaczy, 10 zależności, 4306 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-13-audyt.md. 13/42. Następny TCN-14.

TCN-14 lokalnie odebrany: blob 1068547be5e7c03307d9393c9e09504cdf18723a, 11 jednostek, 8 dowodów, 1 przykład, 1 jawny wynik zewnętrzny, 41/41 odsyłaczy, 13 zależności, 18229 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-14-audyt.md. 14/42. Następny TCN-15.

TCN-15 lokalnie odebrany: blob 858af8415f551aa7c939bff3b5362fbb42229b15, 10 jednostek, 6 dowodów, 3 przykłady, 15/15 odsyłaczy, 5 zależności, 79500 regresji, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-15-audyt.md. 15/42. Następny TCN-16.

TCN-16 lokalnie odebrany: blob efb07289a509fc17bd52bfcb4ee344300bbcf682, 11 jednostek, 9 dowodów, 1 przykład, 23/23 odsyłaczy, 9 zależności, 11342 regresje, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-16-audyt.md. 16/42. Następny TCN-17.

TCN-17 lokalnie odebrany: blob 1ad823512f572349279bf71e64df9e0b9998fa29, 11 jednostek, 9 dowodów, 1 przykład, 21/21 odsyłaczy, 7 zależności, 36082 regresje, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-17-audyt.md. 17/42. Następny TCN-18.

TCN-18 lokalnie odebrany: blob 42beced78efc402829e5df40b134914dac7e6646, 9 jednostek, 6 dowodów, 1 przykład, 21/21 odsyłaczy, 9 zależności, 78708 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-18-audyt.md. 18/42. Następny TCN-19.

TCN-19 lokalnie odebrany: blob 4d75d98367fb48dc70504c1d4af0431105d7b65d, 12 jednostek, 9 dowodów, 1 przykład, 26/26 odsyłaczy, 7 zależności, 10100 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-19-audyt.md. 19/42. Następny TCN-20.

TCN-20 lokalnie odebrany: blob b7ad91b4a2e3fae4f38dec3129897bdac802861d, 11 jednostek, 5 dowodów, 3 przykłady, 21/21 odsyłaczy, 6 zależności, 15247 regresji, 5 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-20-audyt.md. 20/42. Następny TCN-21.

TCN-21 lokalnie odebrany: blob 51cc738395c653c22c3ce4ac9d677ba1dd783d60, 16 jednostek, 11 dowodów, 2 przykłady, 24/24 odsyłaczy, 2 zależności, 70102 regresje, 8 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-21-audyt.md. 21/42. Następny TCN-22.

TCN-22 lokalnie odebrany: blob ccf465cd26692dbb1ed4f6d4bb49c2aa4c8fa20d, 12 jednostek, 7 dowodów, 3 przykłady, 29/29 odsyłaczy, 6 zależności, 5384 regresje, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-22-audyt.md. 22/42. Następny TCN-23.

TCN-23 lokalnie odebrany: blob ea3f792762d370a42d527b4448d8e364629341b7, 15 jednostek, 9 dowodów, 4 przykłady, 35/35 odsyłaczy, 5 zależności, 47240 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-23-audyt.md. 23/42. Następny TCN-24.

TCN-24 lokalnie odebrany: blob b08551113259ead445e2c4220e67a14a68de4556, 16 jednostek, 8 dowodów, 4 przykłady, 1 jawny wynik zewnętrzny, 22/22 odsyłaczy, 3 zależności, 3670 regresji, 7 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-24-audyt.md. 24/42. Następny TCN-25.

TCN-25 lokalnie odebrany: blob f54d1a9316feb68c2aff287f257d58a064194ca6, 12 jednostek, 9 dowodów, 2 przykłady, 26/26 odsyłaczy, 3 zależności, 13840 regresji, 6 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-25-audyt.md. 25/42. Następny TCN-26.

TCN-26 lokalnie odebrany: blob b0fe10cef3fbe901a333b86082483dcfbe37883b, 21 jednostek, 11 dowodów, 2 przykłady, 3 jawne wyniki zewnętrzne, 36/36 odsyłaczy, 4 zależności, 37226 regresje, 10 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-26-audyt.md. 26/42. Następny TCN-27.

TCN-27 lokalnie odebrany: blob b61433edaf8ec330f22af0de7aa056aa9abc245c, 16 jednostek, 11 dowodów, 1 przykład, 3 jawne wyniki zewnętrzne, 44/44 odsyłaczy, 6 zależności, 33717 regresji, 9 stron nowego materiału w składzie diagnostycznym; M1/M2 i DG-01/E3/S3/R3 rozliczone w audits/nonarchimedean_fields/2026-12-30-TCN-27-audyt.md. 27/42. Następny TCN-28.

TCN-28 lokalnie odebrany: blob a811a776a7365a95f83cad2d5dac9b56b890989a, 17 jednostek, 12 dowodów, 3 przykłady, 43/43 odsyłaczy, 9 zależności, 16336 regresji, 12 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-28-audyt.md. Pełne własne dowody jawnej wzajemności, twierdzenia o istnieniu i Hassego–Arfa, domykające wcześniejsze odwołania z TCN24/27. 28/42. Następny TCN-29.

TCN-29 lokalnie odebrany: blob 248c4800948db6a7ab7e34d4e2ced7925df2b8c6, 16 jednostek, 10 dowodów, 3 przykłady, 35/35 odsyłaczy, 5 zależności, 543392 regresje, 7 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-29-audyt.md. 29/42. Następny TCN-30.

TCN-30 lokalnie odebrany: blob b300e359976833f8f80fc2cfc271bf3f40351ebd, 11 jednostek, 8 dowodów, 2 przykłady, 21/21 odsyłaczy, 7 zależności, 30724 regresje, 6 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-30-audyt.md. 30/42. Następny TCN-31.

TCN-31 lokalnie odebrany: blob db2932ca88a18dc24890e98fc15c866db4ab0ed1, 11 jednostek, 8 dowodów, 2 przykłady, 20/20 odsyłaczy, 8 zależności, 125263 regresje, 6 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-31-audyt.md. 31/42. Następny TCN-32.

TCN-32 lokalnie odebrany: blob 81ce38b0039a8bd425656dde52516d8cecd83aea, 15 jednostek, 11 dowodów, 2 przykłady, 39/39 odsyłaczy, 10 zależności, 121074 regresje, 9 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-32-audyt.md. Pełny dowód QE RCVF i słabej o-minimalności. 32/42. Następny TCN-33.

TCN-33 lokalnie odebrany: blob b429f0ca84aaafe074fe8b9ede6be041b2db1b8b, 16 jednostek, 14 dowodów, 1 przykład, 33/33 odsyłaczy, 7 zależności, 339735 regresji, 8 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-33-audyt.md. Pełny dowód QE ACVF, C-minimalności i klasyfikacji teorii zupełnych. 33/42. Następny TCN-34.

TCN-34 lokalnie odebrany: blob 79add364192ef0c7c9c75db4612530bba7526aad, 24 jednostki, 20 dowodów, 1 przykład, 65/65 odsyłaczy, 13 zależności, 89057 regresji, 11 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-34-audyt.md. Pełny dowód QE Macintyre'a, zupełności pCF i dokładnego indeksu potęg; algebraiczna maksymalność bez użycia ogólnego lematu o defekcie. 34/42. Następny TCN-35.

TCN-35 lokalnie odebrany: blob 07e025fa8a99979094ebbc8e71873036e5a8fcb1, 15 jednostek, 9 dowodów, 2 przykłady, 2 jawne jednostki zewnętrzne, 18/18 odsyłaczy, 7 zależności, 18577 regresji, 8 stron nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-35-audyt.md. Pełne dowody kontrprzykładu Artina–Schreiera oraz transferu i asymptotycznego twierdzenia Ax–Kochena o formach, głęboka ogólna zasada AKE oznaczona jako zewnętrzna. 35/42. Następny TCN-36.

TCN-36 lokalnie odebrany: blob 8c0444da5d8a304d0de9505992b1e98ab7b82444, 14 jednostek, 11 dowodów, 2 przykłady, 17/17 odsyłaczy, 7 zależności, 28947 regresji, 4 strony nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-36-audyt.md. Pełne dowody arytmetyki hipernaturalnej, części całkowitej, gęstości hiperracjonalnych, rangi i współkońcowości wartościowania naturalnego oraz mocy ultrapotęg. 36/42. Następny TCN-37.

TCN-37 lokalnie odebrany: blob 4f919d94f0ad30a9dcc0702f693f24058cae8c5b, 14 jednostek, 11 dowodów, 1 przykład, 21/21 odsyłaczy, 2 zależności, 76018 regresji, 4 strony nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-37-audyt.md. Konstrukcja zbiorów i odwzorowań wewnętrznych, zewnętrzność nieskończonych standardowych kopii, Fin, ideału nieskończenie małych i części standardowej; brak kresu górnego standardowych naturalnych. 37/42. Następny TCN-38.

TCN-38 lokalnie odebrany: blob 0062cf45654bb3e00c57569fbd03120690821e97, 11 jednostek, 8 dowodów, 1 przykład, 19/19 odsyłaczy, 4 zależności, 117997 regresji, 4 strony nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-38-audyt.md. Diagonalny dowód przeliczalnego nasycenia, realizacja typów, przekroje, ostateczna stałość ciągów Cauchy'ego dla wartościowania naturalnego, ograniczenia i warunkowy izomorfizm ultrapotęg pod CH. 38/42. Następny TCN-39.

TCN-39 lokalnie odebrany: blob 93f01ae7c7ae5effc36b888a27bccbb0d159d826, 11 jednostek, 9 dowodów, 2 przykłady, 24/24 odsyłaczy, 3 zależności, 57927 regresji, 3 strony nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-39-audyt.md. Zasady overspill i underspill (w tym odcinki i ogony, wersje realne), wewnętrzna indukcja i przykłady zewnętrzne. 39/42. Następny TCN-40.

TCN-40 lokalnie odebrany: blob 81479d0c81ff4a900e3b1e535c2a414b2fce8bcc, 11 jednostek, 7 dowodów, 1 przykład, 11/11 odsyłaczy, 2 zależności, 9656 regresji, 4 strony nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-40-audyt.md. Sorty zbiorów, transfer wielosortowy, superstruktury z atomami, dowód transferu ograniczonego, kresy górne zbiorów wewnętrznych i przykład zbieżności ciągu. 40/42. Następny TCN-41.

TCN-41 lokalnie odebrany: blob dc310ef4b2fe68eb6d8b4642509363f2298df2a7, 12 jednostek, 8 dowodów, 2 przykłady, 18/18 odsyłaczy, 2 zależności, 22999 regresji, 4 strony nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-41-audyt.md. Zbiory hiperskończone, moc wewnętrzna i zewnętrzna, sumy/iloczyny, sumy iterowane, siatki i aproksymacje. 41/42. Następny TCN-42.

TCN-42 lokalnie odebrany: blob 178535a87853a48e5179c1df02818090e8e70e6f, 13 jednostek, 6 dowodów, 1 przykład, 3 jawne jednostki zewnętrzne, 10/10 odsyłaczy, 2 zależności, 9119 regresji, 4 strony nowego materiału; M1/M2 i DG-01/E3/S3/R3 w audits/nonarchimedean_fields/2026-12-30-TCN-42-audyt.md. Konstrukcja najprostszego elementu przekroju, porządek ciągów znaków, działania Conwaya, postać normalna, wartościowanie naturalne i relacja z ultrapotęgami. 42/42 lokalnie. Następnie globalny odbiór źródeł, aktywacja, rejestry i produkcja.

Globalny odbiór źródeł: 42/42 i wprowadzenie, 523 jednostki, 357 dowodów, 80 przykładów, 1063 odsyłacze, 71 ścieżek zależności. Zestawienie blobów i trzy lokalne poprawki terminologiczne TCN-27/30/40 w audits/nonarchimedean_fields/2026-12-30-TCN-globalny.md i 2026-12-30-TCN-globalne-wejscia-i-zaleznosci.json. Aktywacja 43 źródeł, master, preambuła, manifest i rejestr książek, Reader i dedykowane CI. Formalny odbiór produkcyjny i PDF jeszcze otwarte.

Odbiór produkcyjny TCN zakończony: a86fe585d48343bd196f35770d0af4ffa7166416, 8/8 workflow SUCCESS, 42 rozdziały i wprowadzenie, 268 stron, 357 dowodów i 80 przykładów. Reader 1063/1063 odsyłaczy; produkcyjny artefakt TCN-PDF 18221393579, SHA256 7732ea4038435f0f79b9de5c322c5f07aecfa55e93ec0eef8aa59c9da798dffd; pełny odbiór w audits/nonarchimedean_fields/2026-12-30-TCN-odbior-produkcyjny.md. Rejestry dotyczą przypiętych źródeł i dowodów, bez zmian pozostałych tomów. Następna praca: ANI1 (zatwierdzone 38 rozdziałów).
