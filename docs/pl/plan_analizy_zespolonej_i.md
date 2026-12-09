# Analiza zespolona I — plan zatwierdzony 08.12.2026

Zakres zatwierdzony przez użytkownika: jeden tom, 52 rozdziały, klasyczna i zaawansowana analiza jednej zmiennej. Poniższe numery porządkują zależności przed pierwszą integracją; nie są renumeracją żadnego aktywnego skryptu. Id roboczy AZ1, katalog docelowy complex_analysis_i. Obowiązuje AGENTS.md.

## Aktualny układ pierwszych trzech rozdziałów (09.12.2026)

- AZ1-01: notacja geometryczna i obszary; sfera Riemanna i metryka sferyczna; inwersja i porównanie metryk.
- AZ1-02: pochodna i holomorficzność; rachunek funkcji holomorficznych; równania Cauchy'ego–Riemanna; pochodne Wirtingera; lokalna odwrotność; różniczkowanie wzdłuż krzywych.
- AZ1-03: wykładnicza; funkcje trygonometryczne i hiperboliczne; argument i logarytm; potęgi i pierwiastki; funkcje odwrotne; zasadnicze twierdzenie algebry.

Zachowujemy stabilne etykiety, czytelne nazwy wyników oraz logiczne grupowanie bez powielania dowodów. Numeracja wewnętrzna może zmieniać się w toku przygotowania tomu; odsyłacze pozostają etykietowe. AZ1-03 zawiera również zasadnicze twierdzenie algebry; kolejność dalszych rozdziałów podano w aktualnej tabeli poniżej.

## Stan wejściowy i przydział
- Przypięty odczyt ITER6: df64c6b4022a82971dc6fa53aa1906d2cc2d487e. Brak aktywnego tomu AZ I w katalogu. Nie tworzyć pustego entrypointu, wpisów formalnych E3/DG-01 ani produkcyjnego rejestru przydziałów.
- Właściciel roboczy: czat AZ I, przydział wyłącznie do lokalnego planu oraz szkicu AZ1-01 w drafts/pl/complex_analysis_i/. Gałąź przygotowawcza az1-plan-i-szkic-01. Inne skrypty tylko do odczytu. Integracja do ITER6 po uzgodnieniu aktualnego HEAD i odbiorze.
- Archiwum docs/pl/complex_analysis_materials/zespolone-funkcje-elementarne.tex, blob 521e6759d66da03ec403c7adf3875abc88ba1a58: historyczne 2/2, CI/PDF PASS; zachować raport i wszystkie stabilne etykiety, rozliczyć nowe AM1-19 i AM2-11. Nie nadawać automatycznie nowego PASS.
- Plan zatwierdzony, pełne pokrycie na poziomie jednostek jeszcze nieustalone. Przed każdym rozdziałem sprawdzić aktywne i archiwalne źródła, zależności, hipotezy, bloby i audyty.

## Kolejność docelowa — układ dydaktyczny (09.12.2026)

Poniższa tabela rozdziela kolejność czytania i tworzenia od stabilnego identyfikatora AZ1-NN. Pozycja 1–52 to planowana kolejność w tomie, nie nowe ID. Pierwsze trzy pozycje i wszystkie identyfikatory pozostają bez zmian. Nie aktualizować nazw plików, resolvera ani odsyłaczy historycznych. Przy przyszłej aktywacji rozdziałów kolejność w książce i katalogu musi być zgodna z osobno odebranym kontraktem technicznym (numer wydrukowany nie jest ID).

| Pozycja | ID | Tytuł | Zakres i zależności |
|---:|---|---|---|
| 1 | AZ1-01 | Geometria płaszczyzny zespolonej | Sfera Riemanna, metryka sferyczna, zbieżność do nieskończoności, obszary; AM1-05/19, TO-08/17, DG-01 |
| 2 | AZ1-02 | Różniczkowalność zespolona | Pochodna i klasy funkcji holomorficznych, CR, Wirtinger, lokalna odwrotność C¹, reguła krzywej; AM2-15/21. Looman–Menchoff wyłącznie w 12. |
| 3 | AZ1-03 | Zespolone funkcje elementarne | Migracja archiwum, logarytm i gałęzie, potęgi, funkcje odwrotne, elementarny dowód ZTA; AM1-19, AM2-11 |
| 4 | AZ1-05 | Całkowanie zespolone | Drogi kawałkami C¹, całka względem dz, oszacowanie ML, zmiana parametryzacji, odwrócenie, konkatenacja, funkcje pierwotne i niezależność od drogi; 01–02, AM2-35–40. |
| 5 | AZ1-06 | Lokalne twierdzenie Cauchy'ego | Goursat dla trójkąta bez ciągłości f′, wersja z jednym punktem wyjątkowym przy ciągłości, istnienie lokalnych pierwotnych, obszary gwiaździste; 02,05. |
| 6 | AZ1-08 | Wzór całkowy Cauchy'ego | Lokalny wzór na kole bez indeksu, całka z jądrem Cauchy'ego poza śladem drogi, pochodne wszystkich rzędów, wartość średnia, oszacowania Cauchy'ego, Morera; 05–06. Wersja globalna wyłącznie w 07. |
| 7 | AZ1-09 | Analityczność | Taylor z lokalnego wzoru Cauchy'ego, związek holomorficzności i analityczności, tożsamość, krotność zera i lokalna postać; AM2-11,08; pełna odwrotność po uzyskaniu regularności. |
| 8 | AZ1-10 | Podstawowe twierdzenia | Liouville, maksimum/minimum modułu, odwzorowanie otwarte, ZTA jako odsyłacz do 03, twierdzenie o odwrotności bez C¹ lub odsyłacz do 09; 08–09. Borel–Carathéodory tylko w 26. |
| 9 | AZ1-11 | Granice funkcji holomorficznych | Weierstrass, Hurwitz, zbieżność pochodnych, całki z parametrem zespolonym; AM1-33, AM2-32,08–10. Hurwitz dowodzić lokalnie (bez Rouchégo) lub odłożyć pełny dowód do 17. |
| 10 | AZ1-07 | Indeks i globalne twierdzenie Cauchy'ego | Indeks i jego własności, homotopie, cykle, jednospójność, globalne twierdzenie i globalny wzór Cauchy'ego, pierwotne, logarytm i pierwiastki funkcji niezerujących się; AT,05–06,08–11. Nie używać 13–17 w dowodach. |
| 11 | AZ1-12 | Operator d-bar w jednej zmiennej | Cauchy–Pompeiu, transformata Cauchy'ego, rozwiązanie fundamentalne, holomorficzność dystrybucyjna, lemat Dolbeaulta, Looman–Menchoff; DT, AM2-40,08–11 |
| 12 | AZ1-13 | Szeregi Laurenta | Pierścienie zbieżności, wzory na współczynniki, jednoznaczność; AM2-11,08 |
| 13 | AZ1-14 | Osobliwości izolowane | Twierdzenie o osobliwościach usuwalnych, bieguny, osobliwości istotne, Casorati–Weierstrass; 13 |
| 14 | AZ1-15 | Funkcje meromorficzne | Rzędy, nieskończoność, funkcje wymierne; 01,13–14 |
| 15 | AZ1-16 | Teoria residuów | Twierdzenie o residuach, residuum w nieskończoności; 07,13–15 |
| 16 | AZ1-17 | Zasada argumentu | Rouché, krotności, stabilność i ciągła zależność zer; 09,16 |
| 17 | AZ1-18 | Zastosowania residuów | Całki rzeczywiste, niewłaściwe, wartości główne, szeregi; AM1-32,16–17 |
| 18 | AZ1-04 | Przekształcenia Möbiusa | Dwustosunek, okręgi uogólnione, punkty stałe, klasyfikacja pojedynczych przekształceń; 01–02, AA-25. Pełna klasyfikacja automorfizmów dysku pozostaje w 26. |
| 19 | AZ1-25 | Odwzorowania konforemne | Biholomorfizmy, konforemność, przykłady jawne; odsyłacz do lokalnej odwrotności 02/09–10, nie powtarzać dowodu; 04,09–10,15. |
| 20 | AZ1-26 | Lemat Schwarza i geometria dysku | Schwarz–Pick, przypadki równości, wyższy rząd, automorfizmy, metryka Poincarégo; 04,10,25; tu także Borel–Carathéodory |
| 21 | AZ1-27 | Rodziny normalne | Montel, Vitali, Marty, Zalcman, rodziny meromorficzne; TO-18,01,08,11,26 |
| 22 | AZ1-28 | Twierdzenie Riemanna o odwzorowaniu | Dowód, jednoznaczność, Bloch i Landau jako odrębne wyniki; 07,25–27 |
| 23 | AZ1-19 | Funkcje harmoniczne | Sprzężenie harmoniczne, holomorficzność, własność wartości średniej, maksimum; PDE-03/14,07–10,25–26. |
| 24 | AZ1-20 | Problem Dirichleta na dysku i półpłaszczyźnie | Całka Poissona, Harnack, wzór Schwarza; HA-03, PDE-03/14,19 |
| 25 | AZ1-21 | Funkcje subharmoniczne | Własności i charakterystyki, log modułu, regularizacja, dystrybucje; PDE-14, DT,19–20 |
| 26 | AZ1-22 | Teoria potencjału płaskiego | Potencjał logarytmiczny, funkcja Greena, rozkład Riesza, lokalna teoria miary harmonicznej; 12,19–21 |
| 27 | AZ1-23 | Ogólny problem Dirichleta | Perron, bariery, regularność brzegu, miara harmoniczna, funkcja Greena na odpowiednich obszarach; 19–22 |
| 28 | AZ1-24 | Pojemność logarytmiczna | Energia, równowaga, Frostman, polarność, średnica transfinitywna, kryterium Wienera w 2D i osobliwości usuwalne przy właściwych hipotezach; 21–23 |
| 29 | AZ1-29 | Zachowanie na brzegu | Odbicie Schwarza, Carathéodory, końce pierwsze, zbieżność jąder Carathéodory'ego, Schwarz–Christoffel; 20,25–28 |
| 30 | AZ1-30 | Odwzorowania właściwe i wielospójność | Stopień i włókna, skończone iloczyny Blaschkego, pierścienie i moduł, funkcje Ahlforsa, obszary kołowe Koebego; 17,22–29 |
| 31 | AZ1-31 | Funkcje jednolistne | Twierdzenie o polu, Koebe, wzrost i dystorsja, obrót, funkcje gwiaździste i wypukłe; 26–28 |
| 32 | AZ1-32 | Przedłużanie analityczne | Elementy analityczne, monodromia, granice naturalne, twierdzenie Hadamarda o lukach; 07,09,13 |
| 33 | AZ1-33 | Holomorficzne równania różniczkowe | Istnienie i jednoznaczność, zależność od danych, równania liniowe, Frobenius, osobliwości, monodromia; 11,32; RRC/DA |
| 34 | AZ1-34 | Pochodna Schwarza | Reguła składania, niezmienniczość Möbiusa, równania drugiego rzędu, Kraus, Nehari; 04,31,33 |
| 35 | AZ1-35 | Aproksymacja holomorficzna | Runge, Mergelyan, Walsh; AM2-12,07–08,12 |
| 36 | AZ1-36 | Iloczyny holomorficzne | Iloczyny kanoniczne, Weierstrass na C i na obszarach, zadany dzielnik zer; AM2-05,35 |
| 37 | AZ1-37 | Twierdzenie Mittag-Lefflera | Zadane części główne na C i obszarach; 13,35 |
| 38 | AZ1-38 | Funkcje całkowite | Jensen i Poisson–Jensen, rząd, typ, wykładnik zbieżności zer, Hadamard; 19–21,36 |
| 39 | AZ1-39 | Rozkład wartości | Schottky, Picard mały i wielki, Montel z wartościami pomijanymi, Phragmén–Lindelöf; 14,27,38 |
| 40 | AZ1-40 | Teoria Nevanlinny | Charakterystyka, pierwsze i drugie twierdzenie główne, lemat logarytmicznej pochodnej, relacja defektów; 15,38–39 |
| 41 | AZ1-41 | Przestrzeń funkcji holomorficznych | O(Ω), topologia zbieżności na zwartych, Fréchet, operatory; TO-18, AF,11,27 |
| 42 | AZ1-42 | Przestrzenie Hardy'ego | H^p na dysku, granice radialne i nietangencjalne, Fatou, Hardy–Littlewood, F. i M. Riesz, Privalov; ME,HA,20,41 |
| 43 | AZ1-43 | Faktoryzacja Hardy'ego | Warunek Blaschkego, funkcje wewnętrzne i zewnętrzne, czynnik osobliwy, klasy Nevanlinny i Smirnowa; 38,42 |
| 44 | AZ1-44 | Przestrzenie Bergmana i jądra | A^p, ewaluacja, jądra Bergmana/Szegő, wzory transformacji, rzuty; OP-25,42 |
| 45 | AZ1-45 | Interpolacja holomorficzna | Schur, Nevanlinna–Pick, jednoznaczność, wielokrotności, Carathéodory–Fejér, wersja macierzowa; OP-21/25 (rozliczyć właściciela),26,42–44 |
| 46 | AZ1-46 | Zaawansowana teoria H-infinity | Miary i zanurzenie Carlesona, interpolacja nieskończona, twierdzenie o koronie; 42–45 |
| 47 | AZ1-47 | Zespolone funkcje Gamma i Beta | Przedłużenia, residua, iloczyn i wzory funkcyjne; AM1-35,36–38 |
| 48 | AZ1-48 | Funkcja dzeta Riemanna | Przedłużenie, równanie funkcyjne, iloczyn Eulera; AM1-35,47; zastosowania arytmetyczne poza zakresem |
| 49 | AZ1-49 | Funkcje eliptyczne | Kraty, Weierstrass, Jacobi, theta; AM1-35,16,36 |
| 50 | AZ1-50 | Funkcje specjalne i przedłużenia | Hipergeometryczne, Bessela, Airy'ego, Lamberta, polilogarytmy; AM1-35,32–33 |
| 51 | AZ1-51 | Wprowadzenie do powierzchni Riemanna | Atlasy holomorficzne, odwzorowania, przykłady; DG-01,01,25,32,49 |
| 52 | AZ1-52 | Nakrycia i rozgałęzienia | Powierzchnie logarytmu i pierwiastka, nakrycia rozgałęzione, monodromia i przedłużanie na powierzchniach; AT,32,51 |

### Rozdzielenie wyników lokalnych i globalnych

Zgodnie z wykładem Błockiego (2007, §3–10) po rachunku różniczkowym przechodzimy do całkowania, Goursata, lokalnego wzoru na kole, regularności i analityczności. Indeks, homotopie i globalny wzór następują później; AZ1-08 nie zależy od AZ1-07. W AZ1-06 uwzględnić ciągłą funkcję holomorficzną poza jednym punktem bez wcześniejszego twierdzenia o osobliwości usuwalnej. AZ1-11 nie może korzystać z jeszcze nieudowodnionego Rouchégo. Rozdział Möbiusa przeniesiony przed konforemność, następnie Schwarz i rodziny normalne; potencjał płaski po tej części. Zachowano pozostałe rozszerzenia i wszystkie 52 tematy. Nie jest to dosłowne odwzorowanie wszystkich 33 rozdziałów źródła: m.in. zagadnienia liczb pierwszych, geometria riemannowska i dynamika pozostają poza zatwierdzonym zakresem. Dalsze położenie bloków zaawansowanych może być dopracowane po rozliczeniu ich zależności na poziomie jednostek.

### Aktualny punkt pracy

Po odbiorze estetycznym AZ1-01–03: przegląd materiałowy AZ1-05 (pozycja 4: całkowanie zespolone), z porównaniem §3 Błockiego i istniejącego AM2-35–40. AZ1-04 (Möbius) zachowuje identyfikator oraz raport przeglądu materiałowego; jego tworzenie odłożone do pozycji 18. Przed aktywacją AZ1-05 potwierdzić, że katalog/parser/manifest i testy rozróżniają pozycję 4 od ID AZ1-05. Bez pustego aktywnego rozdziału AZ1-04.

## Właściciele i zakaz duplikacji
AM1-05: konstrukcja C, sprzężenie, moduł, interpretacja geometryczna; AM1-19: exp na C, prawa wykładnicze, Euler, de Moivre, pierwiastki. AM1-18/AM2-08–11: teoria ogólna zbieżności i szeregów, w tym Cauchy–Hadamard i różniczkowanie szeregów nad C. AM2-05: iloczyny nieskończone; AM2-12: ogólna aproksymacja; AM2-13–24: rachunek różniczkowy; AM2-35–40: krzywe, formy, Stokes. AM1-35: rzeczywiste funkcje specjalne. AZ I dodaje wyłącznie właściwą strukturę zespoloną i nowe wyniki. TO-08/17/18: spójność, uzwarcenie Aleksandrowa, topologie przestrzeni odwzorowań. DG-01: konstrukcja CP^1, mapy i rzut stereograficzny; AZ1-01: metryka sferyczna i zastosowania analityczne. AT: ogólne nakrycia i homotopia. HA-03: jądro Poissona; HA-20: rzeczywiste Hardy. PDE-03/14: ogólna teoria harmoniczna, Harnack, Greena i subharmoniczność przy odpowiednich hipotezach. OP-21: istniejący dowód Picka i jednoznaczności; OP-25: ogólna teoria RKHS i mnożników. Nie kopiować dowodów; alternatywny dowód tylko jeśli wnosi istotną metodę, po rozliczeniu właściciela. ME, AF, DT: ogólne narzędzia. AZ II: wiele zmiennych; GAZ: snopy i pełna geometria zespolona; teoria liczb: zastosowania arytmetyczne.
Dynamika, quasikonforemność, Teichmüller, pełna teoria powierzchni Riemanna, modularność, de Branges (pełny dowód), pojemność analityczna, Loewner i Arakelian poza zatwierdzonymi 52 jako ewentualne osobne rozszerzenia; nie rozpoczynać bez decyzji. Przy trudnych twierdzeniach (np. korona, Mergelyan, drugie twierdzenie główne Nevanlinny) nie zastępować dowodu deklaracją PASS; jawnie rozliczyć wymagane lematy.

## Odbiór
Nowa teoria 2+1, przykłady 1+1, rachunki od podstaw raz na zgodnych danych; E3 i DG-01 korzystają z pokrycia. Tanie kontrole podczas szkiców; zakresowe CI i PDF po odbiorze merytorycznym i integracji, globalny odbiór po uzgodnionym zakresie. Partie po cztery do planowania, ale zależności rozstrzygać przed szkicem. Formalna inwentaryzacja aktywnego katalogu dopiero przy integracji pierwszego rozdziału. Końcowe kontrole spójności, duplikacji, odsyłaczy, cykli dowodowych i aplikacji.

## Punkt wznowienia
AZ1-01: szkic w drafts/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex, audyty otwarte. Odczytano AM1-05 blob 8c2905ea778667102e05d6b495d4121963db1c7a, AM1-19 blob 86d78d009448c7fd734a7bd1c85c22112aa5c95a, TO-08, TO-17 blob c481c6a59f9df28daf3175ede8daa3b3d2289b25, DG-01 blob 8a02c2470918ae2e6b8ed3adda11e00c2428d0bf. Sprawdzono nazwy katalogów aktywnych i archiwalnych; nie ukończono pełnego przeszukania semantycznego archiwów ani resolvera. Następny krok: audyt naprawczy AZ1-01 z rozliczeniem właścicieli, hipotez, przykładów i odsyłaczy. Brak CI/PDF, brak integracji.

### 08.12.2026 — AZ1-01, audyt naprawczy 01
Odczytano aktualny ITER6 8dc483f14a15db10fc891fc4f2615d0edcbff86a i źródło szkicu 52233dc18427e6abfc2e42fa17bb6be3af5b23fb. Przydział bez zmian. Włączono DK-01 zgodnie z aktualnym AGENTS.md; doprecyzowano kontekst, notację, definicje, typy i kwantyfikatory; dowód topologicznej identyfikacji sfery nie zależy od późniejszej teorii holomorficznej DG. TO-08 ma spójność drogową, lecz nie stwierdzenie o skończonych łamanych; AM2-35 dotyczy długości łamanych wpisanych. Lemat pozostaje lokalnie do czasu pełnej kontroli archiwów. TO/DG odsyłacze tekstowe z rzeczywistymi etykietami; kwalifikacja resolvera otwarta. Raport audits/complex_analysis_i/2026-12-08-AZ1-01-repair-01.md. Następny krok: pierwsza czysta stabilizacja teorii oraz czysty odczyt przykładów (po sprawdzeniu ewentualnych duplikatów i celów). CI/PDF i integracja otwarte. Nie inicjowano rejestru produkcyjnego; odczyt ręczny bez deklaracji wykonania CLI.

### 08.12.2026 — AZ1-01, pierwsza stabilizacja
Przypięte źródło 5fed714b829d19fb63fe94b888b5377c53f7ff2a, zależności na 978f70dcb3a4e004b715cdbb2c610e2ae91692e1, bez zmiany blobów. Odczyt teorii 1/2 czysty matematycznie, przykłady 1/1 czyste; kwalifikacja czterech odsyłaczy GT/DG wyłącznie techniczna (GT jest rzeczywistym prefiksem topologii ogólnej w parserze). Zachowane formuły, treść dowodów i przykłady. Raport audits/complex_analysis_i/2026-12-08-AZ1-01-stabilization-01.md. Statyczna kontrola wszystkich celów PASS; wykonawczy resolver i pełne przeszukanie semantyczne archiwów otwarte. Następny etap: drugi odrębny odczyt teorii i sceptyczny odbiór przykładów. Formalne DK-01/E3/DG-01, CI/PDF i integracja otwarte. Przydział bez zmian.

### 08.12.2026 — AZ1-01, druga stabilizacja i odbiór przykładów
Źródło 4b8f81eb98c27846177c4a5ba04909e09b6d35a8 na 4937bf0a15746d7c473ad7b2a0170ba2189e8ad9; ITER6 978f70dcb3a4e004b715cdbb2c610e2ae91692e1. Zgodność 5/5 bezpośrednich zależności; 14/14 formalnych środowisk identycznych względem wersji sprzed technicznej kwalifikacji odsyłaczy. Teoria 2/2, przykłady 1+1 (2/2), bez zmian TeX. Pełne zakresy odczytu i uzasadnienia: audits/complex_analysis_i/2026-12-08-AZ1-01-stabilization-02.md. Następnie odrębny sceptyczny odbiór teorii; formalne DK-01/E3/DG-01, kontrola archiwów, wykonawczy resolver oraz integracja i CI/PDF otwarte. Przydział bez zmian.

### 08.12.2026 — AZ1-01, sceptyczny odbiór i rozliczenie duplikatu
Na źródle 4b8f81eb98c27846177c4a5ba04909e09b6d35a8 sceptyczny odbiór teorii PASS. Kontrola AM2-39 wykazała istniejący ogólny dowód łączenia punktów łamaną (ma2:thm:line-path-independence, blob d9b5c42a15b74b0d6709deb4d7b4c848a501c39f, linie 836–845). Zachowano etykietę i tezę AZ1, zastąpiono powtórzenie specjalizacją n=2. Tylko ten dowód podlega punktowemu 2+1; 13/14 formalnych środowisk niezmienionych, w tym oba przykłady, 4 pozostałe dowody i wcześniejsze odczyty zachowane. Przygotowano dokładny zakres integracji nowej dziedziny (book, preambuła, parser AZ1, katalog/rejestry, CI/PDF). Raport audits/complex_analysis_i/2026-12-08-AZ1-01-skeptical-01.md. Wspólne pliki niezmienione; brak wykonawczego resolvera, pełnej kontroli archiwów i CI/PDF. Następnie punktowa rewalidacja nowego dowodu i pakiet integracyjny na świeżym ITER6, po uzgodnieniu metadanych. Przydział bez zmian.

### 08.12.2026 — AZ1-01, punktowa stabilizacja 01
Źródło db2403165f6935daeb4f10a9b096fab5a6232af1, ITER6 cccf50cddd6a62f507cae6ddf78fe9c9e74438b4; sześć zależności bez zmian. Pierwszy czysty odczyt zmienionego dowodu łamanej PASS, pozostałe odbiory zachowane. Przygotowano nieaktywne pliki dokumentu głównego i preambuły oraz plan mapowań/katalogu w docs/pl/complex_analysis_materials/az1-integration/. Statyczne kontrole wzorców i stylu PASS; brak CI/PDF, nie zmieniono TeX, wspólnych metadanych ani rejestrów. Raport audits/complex_analysis_i/2026-12-08-AZ1-01-targeted-stabilization-01.md. Następnie drugi czysty i odrębny sceptyczny odczyt zmienionego dowodu; właściwa integracja na aktualnym ITER6 po uzgodnieniu wspólnych metadanych. Przydział bez zmian.

### 08.12.2026 — AZ1-01, punktowy odbiór zakończony
Odczyty audits/complex_analysis_i/2026-12-08-AZ1-01-targeted-stabilization-02.md, audits/complex_analysis_i/2026-12-08-AZ1-01-targeted-skeptical-01.md: teoria 5/5 po 2+1, przykłady 2/2 po 1+1. Źródło matematyczne niezmienione. Gałąź az1-integration-2026-12-08 na bazie 163977b0aed834df7a8853d7c7d0b3b58f84ec9e, docelowy rozdział chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex, blob bd03cbb9094791edcafd20f1205af1a7b0ddaa95 (zmieniony tylko komentarz). Dokument główny i preambuła umieszczone na gałęzi kandydującej. Przydział lokalny przechodzi na tę gałąź; stary szkic historyczny. Raport audits/complex_analysis_i/2026-12-08-AZ1-01-integration-candidate.md. Następnie uzgodnienie katalogu, parsera/generatora i rejestrów z centralnym właścicielem, dedykowana bramka CI, PDF i resolver. Bez ponawiania matematyki.

### 08.12.2026 — AZ1-01, bramka techniczna
Dodano dedykowane testy i workflow do gałęzi kandydującej, raport audits/complex_analysis_i/2026-12-08-AZ1-01-ci-preparation.md. TeX niezmieniony. Następnie odczyt rzeczywistych wyników CI, weryfikacja PDF, uzgodnienie infrastruktury i rejestrów z centralnym właścicielem. Formalne DK-01/E3/DG-01 otwarte.

### 08.12.2026 — AZ1-01, pierwszy odbiór techniczny
CI 48118921748 oba zadania PASS, artefakt 16193783076; PDF 6 stron obejrzany, samotny akapit końcowy na osobnej stronie. Usunięto wyłącznie redundantną zapowiedź, blob 5bf93e0221433f06078c123e8c6cf685d6531f34, 14/14 formalnych środowisk i wszystkie etykiety/odsyłacze identyczne. Raport audits/complex_analysis_i/2026-12-08-AZ1-01-technical-review-01.md. Ponowna kompilacja konieczna wyłącznie z powodu paginacji; formalne statusy i scalenie otwarte. Zachować wszystkie wcześniejsze odbiory merytoryczne.

### 08.12.2026 — AZ1-01, ponowny odbiór techniczny
CI 48119592990 oba zadania PASS, artefakt 16193638532, PDF 5/5 stron obejrzanych, korekta paginacji skuteczna. Blob 5bf93e0221433f06078c123e8c6cf685d6531f34; raport audits/complex_analysis_i/2026-12-08-AZ1-01-technical-review-02.md. Lokalny odbiór techniczny zakończony, formalne wpisy i centralne uzgodnienie otwarte.

### 08.12.2026 — AZ1-02, szkic
Aktywny przydział drafts/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex na gałęzi az1-integration-2026-12-08. Szkic 6 dowodów, 3 przykładów; 16 etykiet, 6 lokalnych i 7 kwalifikowanych wystąpień bez braków statycznych. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-draft-01.md. Nie włączono do katalogu i nie uruchamiano CI. Następnie audyt naprawczy i DK-01 (R3/S3 oddzielnie), bez ponawiania AZ1-01. Zachować odrębne centralne uzgodnienie AZ1-01.

### 08.12.2026 — AZ1-02, audyt naprawczy
Źródło b7001403e87fe39b034c99e46f6cde9bcf9d8555 → d03ad6e7625e51fe0736348d130b079439a221f4, ITER6 d431a34606be6ab9cff0f72e228f7f206212edb6. Audyt sześciu dowodów, trzech przykładów i tekstu ciągłego; osobna ocena R3/S3 w audits/complex_analysis_i/2026-12-08-AZ1-02-repair-01.md. Brak fałszywych tez i błędnych rachunków, poprawiono jawność struktur, reszty, zmiennych, reguł i zakresów, rozpisano przejścia. Statyka 16 etykiet, 6 lokalnych i 8 kwalifikowanych wystąpień PASS. Rachunki 3/3 sprawdzone od podstaw raz; bez nowych przykładów i twierdzeń. Formalne bramki otwarte, bez CI. Przydział drafts/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex, następnie pierwsza czysta stabilizacja teorii i przykładów. AZ1-01 bez zmian.

### 08.12.2026 — AZ1-02, pierwszy odczyt stabilizacyjny
Źródło d03ad6e7625e51fe0736348d130b079439a221f4 → 61a798e4eec12d0548798e7e1b406a918658db73, ITER6 1c1c09c18f3c298722925960235f7b8cd29ea91d, zależności 4/4 zgodne. Punktowo poprawiono kontekst pochodnych częściowych (ilorazy różnicowe) oraz jawność założeń i dziedzin w dowodzie ilorazu. Pierwsza stabilizacja 5/6 dowodów, 3/3 przykładów; zmieniony kontekst i reguła ilorazu wymagają punktowego odczytu. Pozostałe 15/17 formalnych środowisk identyczne; wszystkie etykiety i odsyłacze zachowane. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-stabilization-01.md z R3/S3 osobno. Bez CI, bez zmian AZ1-01 i rejestrów. Następnie domknięcie punktowe pierwszej stabilizacji, później druga stabilizacja i sceptyczny odbiór przykładów. Przydział bez zmian.

### 08.12.2026 — AZ1-02, punktowe domknięcie pierwszej stabilizacji
Źródło 61a798e4eec12d0548798e7e1b406a918658db73 bez zmian, ITER6 1f8cb843c5cbb0d02997852ea3e64ae1e0e821a8, zależności 4/4 zgodne. Punktowy czysty odczyt kontekstu (18–45) i reguły ilorazu (277–348) PASS R3/S3; pierwsza stabilizacja teorii 6/6 oraz kontekst i pozostałe jednostki domknięte, przykłady 3/3 po pierwszym czystym odczycie. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-targeted-stabilization-01.md. Bez ponawiania pozostałych pięciu dowodów i rachunków, bez CI, bez zmian AZ1-01 ani rejestrów. Następnie drugi odrębny odczyt teorii i sceptyczny odbiór przykładów. Przydział drafts/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex bez zmian.

### 08.12.2026 — AZ1-02, druga stabilizacja i sceptyczny odbiór przykładów
Źródło 61a798e4eec12d0548798e7e1b406a918658db73 bez zmian, ITER6 4b5d4e4dc9755e4a64771481bf97a41472ebbf8b, zależności 4/4 zgodne. Drugi czysty odczyt całej teorii 6/6 dowodów i 8/8 formalnych jednostek teorii, R3/S3 osobno, raport audits/complex_analysis_i/2026-12-08-AZ1-02-stabilization-02.md. Odrębny sceptyczny odbiór przykładów 3/3, 1+1 domknięte, raport audits/complex_analysis_i/2026-12-08-AZ1-02-examples-skeptical-01.md; zachowano udokumentowane rachunki. Bez CI, bez zmian AZ1-01 i rejestrów. Następnie odrębny sceptyczny odbiór teorii i przygotowanie integracji AZ1-02. Przydział bez zmian.

### 08.12.2026 — AZ1-02, sceptyczny odbiór i przygotowanie integracji
Źródło 61a798e4eec12d0548798e7e1b406a918658db73 bez zmian, ITER6 5ec78e1382de87aaebc0cceadf931c8be75effbd; 6/6 dowodów po 2+1, 3/3 przykładów po 1+1. R3/S3 osobno w audits/complex_analysis_i/2026-12-08-AZ1-02-skeptical-01.md. Przygotowano instrukcje aktywacji i nieaktywny wzorzec testu w docs/pl/complex_analysis_materials/az1-integration/, raport audits/complex_analysis_i/2026-12-08-AZ1-02-integration-preparation.md. Uaktualniono wskazanie aktualnego blobu i lokalnego odbioru AZ1-01. Książka, katalog, workflow i rejestry niezmienione; aktywacja wymaga uzgodnienia routingu, a następnie zakresowego CI/PDF. Bez ponawiania matematyki. Przydział drafts/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex bez zmian.

### 08.12.2026 — AZ1-02, aktywacja kandydata
Źródło 61a798e4eec12d0548798e7e1b406a918658db73 → 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c, zmieniono tylko komentarz statusowy; chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex dodany po AZ1-01 w książce i katalogu na az1-integration-2026-12-08. Szkic zachowany do technicznego potwierdzenia. Rozszerzono istniejący workflow complex-analysis-i-ch01 o zakres AZ1-02, zachowując wszystkie dotychczasowe bramki, jeden PDF obu rozdziałów. Zwykły push strukturalny, bez znacznika; raport audits/complex_analysis_i/2026-12-08-AZ1-02-activation-01.md. Formalne statusy, centralne uzgodnienie i odbiór wykonawczy otwarte, bez ingerencji w ITER6. Następnie odbiór CI/PDF, wycofanie szkicu po walidacji, AZ1-03. Przydział wyłącznie AZ1-02: aktywna ścieżka i dotychczasowy szkic do wycofania.

### 08.12.2026 — AZ1-02, lokalny odbiór techniczny
CI 48167221265 oba zadania PASS, artefakt 16220860585, PDF 10 stron A4, oględziny 10/10; AZ1-02 blob 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c. Szkic 61a798e4eec12d0548798e7e1b406a918658db73 wycofany po potwierdzeniu identyczności matematycznej i odbiorze. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-technical-review-01.md. Formalne wpisy i centralne uzgodnienie otwarte; AZ1-01 bez zmian.

### 08.12.2026 — AZ1-03, przygotowanie migracji
Aktywny przydział wyłącznie drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex, identyczny blob 521e6759d66da03ec403c7adf3875abc88ba1a58 z odebranym historycznie archiwum, 15 dowodów i 3 formalne przykłady, 21 etykiet, 2 rysunki. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-migration-preparation-01.md: rozliczenie AM1-19/AM2-11/AZ1-02, odsyłacze, powtórzone reguły ilorazu i złożenia, DK-01, zachowanie etykiet i dowodów historycznych. Archiwum zachowane; szkic nieaktywny. Następnie migracja odsyłaczy i usunięcie powtórzeń oraz audyt naprawczy R3/S3 z uzgodnieniem pokrycia historycznego. Bez CI i ingerencji w ITER6.

### 08.12.2026 — AZ1-03, migracja i pierwsza partia napraw kompletności
521e6759d66da03ec403c7adf3875abc88ba1a58 → a031948431636bf2c2a176f74757a77a2b85853b, ITER6 7b5f3fb68e49e41031f06c6ff2b1b0c9dab0875b. Usunięto powtórzone argumenty o promieniu wykładniczej, ilorazie i złożeniu, zaktualizowano odsyłacze, jawne dziedziny, typy i kwantyfikatory. 46 lokalnych zamian; 21 etykiet zachowanych, 18 lokalnych i 29 kwalifikowanych wystąpień PASS statyczny; 15/41 formalnych środowisk identycznych bajtowo. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-migration-repair-01.md; historyczne dowody nieprzeliczane, brak formalnego awansu. Następnie pełny jednostkowy odczyt R3/S3, rozliczenie wpływu zmian i historycznego pokrycia. Szkic nieaktywny, bez CI, bez zmian innych rozdziałów. Przydział drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex.

### 08.12.2026 — AZ1-03, pełny odczyt naprawczy R3/S3
Źródło a031948431636bf2c2a176f74757a77a2b85853b → bb1caa9d9db43cb71d977f5132ab1a0f0c49c9c4 (commit b40f48409fb8127cde3ce5d4031c83a691ef7404). Odczyt 41 formalnych środowisk i kontekstu, 17 dalszych korekt; 21 etykiet, 20 lokalnych odsyłaczy z celami, 29 kwalifikowanych bez zmian. 11/41 środowisk identycznych z odebranym archiwum (3 dowody, 2 przykłady, 2 rysunki w tym zakresie); zachowano historyczne wyniki bez formalnego awansu. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-completeness-repair-02.md. Bez CI, PDF, zmian ITER6, aktywnego katalogu i rejestrów. Następnie uzgodnienie aktualnych zależności AM1-19/AM2-11/AZ1-02, jednostkowe rozliczenie 12 zmienionych dowodów i pierwszy czysty odczyt zmienionego zakresu wraz z kontekstem. Przydział drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex bez zmian.

### 08.12.2026 — AZ1-03, uzgodnienie zależności i pierwszy odczyt stabilizacyjny
Źródło bb1caa9d9db43cb71d977f5132ab1a0f0c49c9c4 → fd13d048fb4b02671de502a11d63c3d855d746af (71c8d50003bfe037808fa0acbc5e37db82424256), ITER6 cf13e660856438b2b841d8b6c0a28fcb2ec3aec9. 3/3 bezpośrednie zależności zgodne, 17/17 różnych celów kwalifikowanych istnieje, 29 wystąpień. Rozliczenie 15 dowodów: 4/4 zmienione argumentacje po pierwszym czystym odczycie, 11/11 zachowane historycznie (8 zmian redakcyjnych/odsyłaczy i 3 identyczne). 20/21 sformułowań teorii czystych; jednostka 35 poprawiona (hipotetyczna gałąź J na otoczeniu punktu krytycznego zamiast A spoza dziedziny B), wymaga punktowej stabilizacji. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-stabilization-01.md. Bez CI, formalnego DK-01/E3/DG-01 i zmian innych rozdziałów. Następnie punktowe domknięcie pierwszej stabilizacji uwagi 35, potem druga stabilizacja zmienionej teorii i odbiór przykładów. Przydział bez zmian.

### 08.12.2026 — AZ1-03, punktowe domknięcie i druga stabilizacja teorii, przykłady
Źródło fd13d048fb4b02671de502a11d63c3d855d746af bez zmian, ITER6 fa54776bfd3f24057870474cfd83c2dfcd9e5a81, zależności zgodne. Punktowy odczyt uwagi 35 R3/S3 PASS (audits/complex_analysis_i/2026-12-08-AZ1-03-targeted-stabilization-01.md); drugi czysty odczyt 21/21 jednostek teorii i 4/4 zmienionych dowodów, 11/11 zachowanych historycznie (raport audits/complex_analysis_i/2026-12-08-AZ1-03-stabilization-02.md). Pierwszy odczyt przykładów 4/4, w tym kontrprzykład w uwadze 24, bez ponawiania historycznych rachunków (audits/complex_analysis_i/2026-12-08-AZ1-03-examples-stabilization-01.md). Bez zmian TeX, CI, PDF, formalnego DK-01/E3/DG-01, rejestrów i ITER6. Następnie sceptyczny odbiór zmienionej teorii i przykładów, następnie przygotowanie integracji i uzgodnienie historycznych aliasów. Przydział AZ1-03 bez zmian.

### 08.12.2026 — AZ1-03, sceptyczny odbiór i przygotowanie integracji
Źródło fd13d048fb4b02671de502a11d63c3d855d746af bez zmian, ITER6 d60167508e4423ed72fe30af01f5f0aa13b3bcc8, cztery zależności zgodne. 4/4 zmienionych dowodów po 2+1, 11/11 zachowanych historycznie, zmieniona teoria R3/S3 PASS; 4/4 jednostek przykładowych po 1+1. Raporty audits/complex_analysis_i/2026-12-08-AZ1-03-skeptical-01.md i audits/complex_analysis_i/2026-12-08-AZ1-03-examples-skeptical-01.md. Przygotowano mapę 21 warunkowych migracji kwalifikowanych i plan aktywacji (audits/complex_analysis_i/2026-12-08-AZ1-03-integration-preparation.md); bez nadania aliasów, pełnego przeszukania archiwów i testu resolvera. TeX, aktywny katalog, entrypoint, workflow, rejestry i ITER6 bez zmian; formalne DK-01/E3/DG-01, CI/PDF otwarte. Następnie uzgodnienie tabeli aliasów, przygotowanie testu AZ1-03 i aktywacja na gałęzi kandydującej, bez powtarzania odebranej matematyki. Przydział drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex bez zmian.

### 08.12.2026 — AZ1-03, aktywacja kandydata
Źródło fd13d048fb4b02671de502a11d63c3d855d746af skopiowane bez zmian do chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex; szkic pozostaje do odbioru. Dopisano rozdział do entrypointu i katalogu, test tools/tests/test_complex_analysis_i_ch03.py i rozszerzenie istniejącego workflow. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-activation-01.md. CI/PDF, formalne DK-01/E3/DG-01 i centralne uzgodnienie aliasów otwarte, bez ingerencji w ITER6. Następnie rzeczywisty odbiór techniczny i wycofanie szkicu po PASS; przydział wyłącznie AZ1-03 w obu ścieżkach.

### 08.12.2026 — AZ1-03, częściowy odbiór techniczny
CI 48174589181 na 253e57560d8e2411028c1cedcd67bd1889f2715d: testy AZ1-01/02/03 PASS, shared-listings PASS; główne zadanie nadal w toku, brak PDF. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-technical-review-01.md. Szkic pozostaje, aliasy i formalne rejestry otwarte, bez dodatkowego CI. Następnie odczyt zakończonego przebiegu, oględziny PDF, wycofanie szkicu po PASS; przydział AZ1-03 bez zmian.

### 08.12.2026 — AZ1-03, końcowy lokalny odbiór techniczny
CI 48174589181, oba zadania PASS, artefakt 16223653550: PDF 20 stron A4, oględziny 20/20, w tym dwa rysunki i tabela; stabilność aux/toc PASS. Źródło fd13d048fb4b02671de502a11d63c3d855d746af bez zmian, szkic wycofany po potwierdzeniu identyczności. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-technical-review-02.md. Lokalny odbiór matematyczny i techniczny zakończony. Centralne aliasy, formalne rejestry i integracja ITER6 otwarte. Następnie AZ1-04 — przekształcenia Möbiusa, przydział wyłącznie drafts/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex (najpierw przegląd właścicieli i archiwów, bez zmian innych rozdziałów). Nie ponawiać AZ1-03.

### 08.12.2026 — AZ1-02, korekta terminologiczna
13 zamian nazw liniowości, 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c → f2c245e01972b9add1219a0def85cb523f60731e; bez zmian matematyki, etykiet i odsyłaczy. Standard terminologiczny dopisany na gałęzi kandydującej. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-terminology-01.md. Zachowane odbiory merytoryczne, otwarty ponowny odbiór techniczny AZ1-02 oraz aktualnego PDF tomu. Następnie AZ1-04 po potwierdzeniu CI/PDF, nie ponawiać matematyki AZ1-01–03.

### 08.12.2026 — AZ1-02, jawne kryterium Wirtingera
Dodano wniosek i dowód kryterium punktowego i holomorficzności, z hipotezą różniczkowalności rzeczywistej i odsyłaczem do istniejącego kontrprzykładu. f2c245e01972b9add1219a0def85cb523f60731e → 1f18f8213b47507ba248a7efe6deb56025efd2e1. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-wirtinger-corollary-01.md. Pozostałe źródło identyczne; otwarty punktowy odbiór 2+1 i bieżący CI/PDF, nie ponawiać odebranej teorii i przykładów. Test lokalny dostosowany.

### 08.12.2026 — AZ1-02, punktowy odbiór Wirtingera zakończony
Nowy wniosek, dowód i uwaga 3/3 po 2+1, R3/S3 PASS, źródło 1f18f8213b47507ba248a7efe6deb56025efd2e1 bez zmian. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-wirtinger-skeptical-01.md. CI 48177736896 PASS, PDF 20 stron, 5 zmienionych stron 6–10 obejrzane, 15 pozostałych identyczne pikselowo z poprzednim odebranym PDF. Wniosek 2.3.3 na stronie drukowanej 7; raport audits/complex_analysis_i/2026-12-08-AZ1-02-wirtinger-technical-01.md. Lokalny odbiór AZ1-01–03 aktualny, bez dodatkowego CI. Formalne rejestry i aliasy nadal centralnie otwarte. Następnie przegląd materiałowy AZ1-04 — przekształcenia Möbiusa; przydział wyłącznie drafts/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex.

### 08.12.2026 — AZ1-04, przegląd materiałowy
ITER6 24415d10de1146e9e155a2c525fa630219875db4, gałąź kandydująca 56f506dda334f2ae523395b159ce64ffa161f715. Odczytano AZ1-01/02, AA-25, ALG-02, DG-01, AL-20, OP-21 i archiwum funkcji elementarnych. AA-25 właściciel PGL2 i klasyfikacji skończonych podgrup; AZ1-04 właściciel dwustosunku, okręgów uogólnionych, pojedynczych przekształceń, elementarnego Cayleya i geometrii Möbiusa. AZ1-26 właściciel pełnych automorfizmów dysku i Schwarza–Picka. Raport audits/complex_analysis_i/2026-12-08-AZ1-04-material-review-01.md. Pełne przeszukanie archiwów/resolvera otwarte (wyszukiwanie kodu tylko na domyślnej gałęzi); nie nadano statusów i nie uruchomiono CI. Następnie tworzenie szkicu AZ1-04, przydział wyłącznie drafts/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex.

### 08.12.2026 — AZ I, obowiązkowy wzorzec dydaktyczny Błockiego
Na polecenie użytkownika podstawowym punktem odniesienia odtąd jest Z. Błocki, *Funkcje analityczne. Wykłady dla sekcji teoretycznej*, UJ 2007, https://gamma.im.uj.edu.pl/~blocki/publ/ln/fan_teor.pdf (oficjalny skrypt autora). Przed tworzeniem każdego rozdziału porównać właściwe sekcje wykładu: definicje, notację, hipotezy, wyniki, kolejność i brakujące przejścia. Nie kopiować tekstu ani dublować dowodów AM I/II i pozostałych skryptów; zachować uzgodniony rozszerzony zakres 52 rozdziałów. Wykład jako minimalne pokrycie klasycznej części, rozszerzenia osobno. Nie zmieniać numeracji i odsyłaczy samowolnie. Przed tworzeniem AZ1-04 rozliczyć rozdziały 1–2 wykładu wobec AZ1-01–03 i przedstawić uzgodnioną kolejność klasycznego rdzenia: po różniczkowaniu i funkcjach elementarnych całkowanie, lokalna teoria Cauchy'ego, wzór całkowy i podstawowe własności, szeregi i analityczność, globalne twierdzenie Cauchy'ego, osobliwości i residua, następnie dalsze tematy. Möbius w dotychczasowym planie pozostaje na razie niezmienionym identyfikatorem; decyzja o przeniesieniu pełnego rozdziału w sąsiedztwo konforemności po rozliczeniu zależności, bez samowolnej renumeracji. Uzupełniono AZ1-02 o O_*(U), O(U,V), domknięcie na działania (nowy wniosek), blob 07e14e7b63ab87daa50bd778e3ed5aeaa928c76a. Raport audits/complex_analysis_i/2026-12-08-AZ1-02-blocki-alignment-01.md. Pozostałe źródło identyczne; otwarty odbiór punktowy, CI/PDF; AZ1-04 bez szkicu.

### 08.12.2026 — AZ I, drugi przegląd pokrycia Błockiego
Rozdziały 1–2 wykładu (s. 1–8) rozliczono wobec AM1-05/19 i AZ1-01–03. AZ1-02: cztery dodatkowe wyniki (formy dz/dbar z, sprzężenie, lokalna odwrotność C¹, reguła krzywej), blob 37ebc924caed3c015fecd07dc389f352a1c85267, test dostosowany. Raport audits/complex_analysis_i/2026-12-08-AZ1-blocki-coverage-02.md. Następnie uzupełnienie AZ1-03 o brakujące własności wykładniczej i notację argumentu, rozliczenie właściciela ZTA; 2+1 wyłącznie nowych jednostek. Proponowana kolejność rdzenia zgodna z wykładem, bez renumeracji przed uzgodnieniem. AZ1-04 nadal wstrzymany; przydział celowanych uzupełnień AZ1-02/03.

### 08.12.2026 — AZ1-03, pokrycie wykładu Błockiego
Uzupełniono geometrię i sprzężenie wykładniczej, charakterystykę różniczkową oraz arg/Arg na C_* z konwencją [-π,π); gałąź na D jako ograniczenie. fd13d048fb4b02671de502a11d63c3d855d746af → 53fecafcd04559381c4ba8e535d43129f04918e1, test rozdziela 21 historycznych etykiet i 3 nowe. Raport audits/complex_analysis_i/2026-12-08-AZ1-03-blocki-alignment-01.md. ZTA i lemat d'Alemberta nadal wymagają rozliczenia właściciela; nie przyznano pełnego pokrycia. Następnie ustalenie ZTA, stabilizacja 2+1 tylko nowych jednostek AZ1-02/03, odbiór techniczny; AZ1-04 nadal wstrzymany.

### 09.12.2026 — AZ1-01–03, uporządkowanie materiału
Przeniesiono reguły różniczkowania przed CR, uporządkowano sekcje i nazwano wyniki. Zgodność całych dowodów i przykładów oraz etykiet i odsyłaczy potwierdzona. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-03-editorial-organization-01.md. Nowe bloby: 14c1eda52c8ec4cbb773263453e587f094a5ff45, 5cde1393831bfd91502f6b5ab7d45dbd82367242, 3c9fd39458f028509255c533807f7daaf748b4df. Odbiory historyczne zachowano, 2+1 nowych uzupełnień i aktualny odbiór PDF otwarte. Bez renumeracji rozdziałów, bez zmian ITER6. Następnie rozliczenie ZTA, zbiorcza stabilizacja i odbiór aktualnego tomu.

### 09.12.2026 — AZ1-03, elementarny dowód ZTA
Dodano osobną sekcję końcową z lematem d'Alemberta, dowodem ZTA i konsekwencją rozkładu liniowego, zgodnie z kolejnością przed teorią Cauchy'ego u Błockiego. 3c9fd39458f028509255c533807f7daaf748b4df → ac367ce65a7fcf30ff1f669c96c7c3f2110546e3. Raport audits/complex_analysis_i/2026-12-09-AZ1-03-fundamental-theorem-algebra-01.md. AZ1-03 jest proponowanym właścicielem dowodu elementarnego; w AZ1-10 odsyłacz zamiast powtórzenia. Rozliczenie innych zastosowań w całej bibliotece jeszcze otwarte. Następnie zbiorczy punktowy odczyt 2+1 nowych jednostek AZ1-02/03, kontrola redakcyjna i odbiór techniczny całego tomu.

### 09.12.2026 — AZ1-02–03, pierwsza stabilizacja uzupełnień
Pierwszy czysty odczyt 12/12 grup (6 AZ1-02, 6 AZ1-03), R3/S3 PASS w tym zakresie. Raport audits/complex_analysis_i/2026-12-09-AZ1-02-03-blocki-stabilization-01.md. TeX niezmieniony. Aktualne AGENTS/DK-01: nie ponawiać odebranych jednostek po samych naprawach kompletności; 2+1 dotyczy nowej teorii. CI 48183607574 success, artefakt 16227374512 opublikowany, PDF do oględzin. Następnie drugi odrębny odczyt nowej teorii, sceptyczny odbiór i odbiór estetyczny PDF. Formalne rejestry i integracja otwarte.

### 09.12.2026 — AZ1-02–03, 2+1 i pierwszy odbiór estetyczny
Druga stabilizacja i sceptyczny odczyt 12/12 grup, R3/S3 PASS, nowa teoria matematycznie odebrana. Raport audits/complex_analysis_i/2026-12-09-AZ1-02-03-blocki-skeptical-01.md. CI 48183607574 na poprzednich wejściach success, oględziny 26/26 stron PDF ujawniły overfull 14.02574pt, nieekonomiczny spis treści i rysunek w środku późniejszego dowodu. Naprawiono lokalnie układ i nagłówki, bez zmian dowodów i etykiet. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-03-layout-review-01.md. Aktualny PDF do ponownego odbioru; nie ponawiać 2+1. Bez centralnych statusów ani integracji. Następnie kontrola nowego CI, PDF i decyzja o kolejności po AZ1-03.

### 09.12.2026 — AZ1-01–03, drugi odbiór estetyczny
CI 48185536787 success, PDF 26 stron, bez ostrzeżeń, jednokartkowy spis treści. Pozostała niemal pusta strona rysunku 3.2; zmieniono położenie podziału strony, [!ht] i FloatBarrier, 8bbbaa70d73e3a142b002c96c1730d97e0ac890f → 001141b560460be069d08401104acf85b7d365fa. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-03-layout-review-02.md. Matematyka i etykiety zachowane. Nowy PDF do potwierdzenia, nie ponawiać 2+1. Kolejność dalszych rozdziałów po odbiorze.

### 09.12.2026 — AZ I, kolejność dydaktyczna według Błockiego
Zapisano kolejność 52 pozycji niezależnie od stabilnych ID. AZ1-05/06/08/09/10/11/07 stanowią rdzeń po pierwszych trzech rozdziałach; AZ1-04 przeniesiony przed AZ1-25. Lokalny wzór Cauchy'ego nie wymaga indeksu; wersja globalna w AZ1-07. Raport audits/complex_analysis_i/2026-12-09-AZ1-classical-order-01.md. Nie zmieniano nazw plików, kodu, rejestrów ani aktywnego tomu. Odbiór ostatniej poprawki układu PDF nadal zależny od CI 48186180167. Następnie przegląd AZ1-05 po odbiorze PDF, z rozliczeniem §3 wykładu i AM II.

### 09.12.2026 — AZ1-01–03, końcowy odbiór lokalny
CI 48186180167 PASS, PDF 25 stron, 22 identyczne pikselowo z poprzednim odebranym układem, 3 zmienione obejrzane. Rysunek 3.2 na początku strony wraz z dalszym tekstem; bez ostrzeżeń i błędnych wewnętrznych linków. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-03-layout-final-03.md. Lokalny odbiór pierwszych trzech rozdziałów zakończony. Bez ponawiania matematyki, bez zmian ITER6. Następnie AZ1-05 (pozycja 4) — przegląd materiałowy całkowania zespolonego; przed aktywacją rozliczyć technicznie kolejność a stabilny identyfikator.

### 09.12.2026 — AZ1-05, przegląd materiałowy i szkic sekcji 1–2
§3 Błockiego (s. 8–10) oraz AM1-30/AM2-35/36/38/39/40 rozliczone w audits/complex_analysis_i/2026-12-09-AZ1-05-material-review-01.md. Przydział wyłącznie drafts/pl/complex_analysis_i/05-calkowanie-zespolone.tex; pozycja 4, ID AZ1-05. Zapisano definicje drogi i całki, rozkład na dwie całki skierowane, ML, orientację i składanie. Następnie odcinki i brzegi, funkcje pierwotne i niezależność od drogi, całki na okręgach. Pełne archiwa, audyt naprawczy, techniczne rozróżnienie ID i kolejności otwarte. Bez aktywacji i CI.

### 09.12.2026 — AZ1-05, ukończenie szkicu
Sekcje 3–5 zapisano: odcinki i dodatnie brzegi, funkcje pierwotne i kryterium łamanych z AM2-39, całki potęg, logarytm, jednostajna granica i jądro Cauchy'ego na okręgu. Raport audits/complex_analysis_i/2026-12-09-AZ1-05-draft-02.md. Tworzenie 5/5, kontrola statyczna 18 etykiet i wszystkich odsyłaczy; audyty R3/S3 i 2+1, przykład 1+1, pełny resolver oraz kontrakt pozycji/ID pozostają otwarte. Bez aktywacji i CI. Następnie audyt naprawczy całego szkicu, sekcje 1–3, potem 4–5.

### 09.12.2026 — AZ1-03, doprecyzowanie lematu d'Alemberta
Na zgłoszenie użytkownika rozpisano b_k i niepusty zbiór indeksów J oraz minimalność m; teza i metoda bez zmian. Jednorazowy odczyt zmienionego dowodu PASS (R3/S3). 001141b560460be069d08401104acf85b7d365fa → b4e469f4bbaeb09a24b91fcee83df12f023b26fc, raport audits/complex_analysis_i/2026-12-09-AZ1-03-dalembert-index-clarification.md. Poprzedni odbiór merytoryczny zachowany; aktualny CI/PDF do sprawdzenia. AZ1-05 nadal oczekuje audytu naprawczego sekcji 1–3.

### 09.12.2026 — AZ1-05, audyt naprawczy sekcji 1–3
11 grup odczytu, 15 lokalnych napraw R3/S3, szkic 9ce74f521a1a8ef061527b8ef5c51fc2b9141da5 → 23bcd8699bcaa5f7400309cda99d13a2778a256c. Raport audits/complex_analysis_i/2026-12-09-AZ1-05-repair-01.md. Sekcje 4–5 i AZ1-03 niezmienione. Audyt naprawczy 3/5 sekcji; bez formalnych awansów i CI. Następnie sekcje 4–5.

### 09.12.2026 — AZ1-05, audyt naprawczy sekcji 4–5
9 grup odczytu, 19 lokalnych napraw, 23bcd8699bcaa5f7400309cda99d13a2778a256c → bcc1eaed900b4ee7de059efd9ea6a2b879029583. Raport audits/complex_analysis_i/2026-12-09-AZ1-05-repair-02.md. Audyt naprawczy 5/5 sekcji, 20 grup łącznie. Rachunek Log po odcinku zweryfikowany od podstaw; zachować dowód rachunku przy dalszym 1+1. Sekcje 1–3 oraz AZ1-03 niezmienione. Następnie pierwsza stabilizacja teorii całego rozdziału i pierwszy czysty odczyt przykładu. Bez CI i aktywacji.

### 09.12.2026 — AZ1-05, pierwsza stabilizacja
Pierwszy czysty odczyt 19/19 grup teorii i pierwszy odczyt 1/1 przykładu, R3/S3 PASS na blobie bcc1eaed900b4ee7de059efd9ea6a2b879029583. Cztery zależności AM zgodne z ITER6. Rachunku przykładu nie ponawiano (repair-02). Raport audits/complex_analysis_i/2026-12-09-AZ1-05-stabilization-01.md. TeX niezmieniony. Bez CI AZ1-05 i formalnych awansów. Odrębny CI AZ1-01–03 po doprecyzowaniu d'Alemberta 48188895904 success, PDF nieoglądany. Następnie druga stabilizacja teorii i odrębny sceptyczny odbiór.

### 09.12.2026 — AZ I, notacja metryk
Decyzja użytkownika: d_X, skrót d wyłącznie po jawnym wcześniejszym ustaleniu jednej metryki w całym rozdziale. Standard zapisano na gałęzi AZ I, poprawiono AZ1-01 i AZ1-02, lokalna rewalidacja notacji PASS, bez zmian matematyki. Raport audits/complex_analysis_i/2026-12-09-AZ1-metric-notation-01.md. Centralny standard wymaga uzgodnienia z ITER6, nowy CI/PDF otwarte. AZ1-05 bez zmian; kontynuować drugą stabilizację.

### 09.12.2026 — AZ1-05, druga stabilizacja teorii
Drugi czysty odczyt 19/19, R3/S3 PASS, szkic bcc1eaed900b4ee7de059efd9ea6a2b879029583 bez zmian. Zmiany notacji metryk w AZ1-01/02 rozliczone, bez wpływu na zależności matematyczne. Raport audits/complex_analysis_i/2026-12-09-AZ1-05-stabilization-02.md. Przykład pozostaje po pierwszym czystym odczycie, bez ponawiania rachunku. Następnie sceptyczny odbiór teorii i przykładu; bez CI AZ1-05, formalnych awansów i integracji.

### 09.12.2026 — AZ I, metryka sferyczna
Przyjęto nazwę metryka sferyczna, znormalizowana do średnicy 1 i odróżniona od geodezyjnej. Zmieniono AZ1-01 i plan, zachowano wzory, dowody, etykiety. Przywrócono poprawną strukturę standardów po wykryciu powielenia dokumentu. Raport audits/complex_analysis_i/2026-12-09-AZ1-spherical-metric-01.md. Nowy CI/PDF i centralne uzgodnienie otwarte. AZ1-05 bez zmian.

### 09.12.2026 — AZ1-05, sceptyczny odbiór
18/19 grup teorii bez zmian, przykład 1+1 PASS. Grupa 2: dodano jawne przejście od długości z całką Lebesgue'a do Riemanna przez AM2-29 i odsyłacz o skończonych zmianach z AM1-30. Lokalna kontrola po naprawie PASS, odrębny docelowy odczyt tylko tej grupy otwarty. Szkic bcc1eaed900b4ee7de059efd9ea6a2b879029583 → 33a89d47427f9b8eb25141b7b898d630dbdea65a, raport audits/complex_analysis_i/2026-12-09-AZ1-05-skeptical-01.md. Nie ponawiać pozostałych jednostek. Bez CI i formalnych awansów. Następnie domknięcie grupy 2 i kontrakt ID/pozycja.

### 09.12.2026 — AZ1-05, domknięcie lokalne i przygotowanie aktywacji
Docelowy odczyt grupy 2 PASS, teoria 19/19 lokalnie 2+1 (z redakcyjnym domknięciem), przykład 1+1 PASS. TeX bez zmian (33a89d47427f9b8eb25141b7b898d630dbdea65a). Kontrakt pozycji 4 / ID AZ1-05 sprawdzony statycznie, kandydat testu docs/pl/complex_analysis_materials/az1-integration/test_complex_analysis_i_ch05.py.in, raport audits/complex_analysis_i/2026-12-09-AZ1-05-targeted-closure-01.md. Nie uruchomiono testu, generatora, pełnego resolvera ani CI. Formalne DK-01/E3/DG-01, archiwa i rejestr centralny otwarte. Następnie aktywacja i jeden zbiorczy CI/PDF z rozszerzonym zakresem.

### 09.12.2026 — AZ1-05, aktywacja na gałęzi AZ I
Aktywny rozdział czwarty z zachowanym ID AZ1-05 i blobem 33a89d47427f9b8eb25141b7b898d630dbdea65a. Katalog i książka zgodne, test ch05 zainstalowany, workflow rozszerzony o kontrolę numeru 4 oraz artefakt całego tomu. Raport audits/complex_analysis_i/2026-12-09-AZ1-05-activation-01.md. Szkic zachowany do odbioru technicznego; rejestry tylko proponowane. Bez zmian ITER6. CI/PDF i wykonawcze testy otwarte.

### 09.12.2026 — AZ I, odbiór techniczny czterech rozdziałów
CI 48252272683 PASS, artefakt 16259291514, PDF 34 strony, 83 wewnętrzne cele odsyłaczy poprawne, AZ1-05 numer 4 w AUX i test stabilnego ID PASS. Przegląd renderów wykrył krótki samotny akapit na końcu AZ1-03 (fizyczna strona 26). Wyłącznie podział strony przed zasadniczym twierdzeniem algebry, bez zmiany matematyki. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-05-technical-review-01.md. Końcowy odbiór typografii po rewalidacji; formalne rejestry i centralna integracja nadal otwarte.

### 09.12.2026 — AZ I, końcowy lokalny odbiór techniczny
CI 48253451794 PASS, artefakt 16259996338; PDF 34 strony, 83/83 cele odsyłaczy, rastry zmienione wyłącznie na stronach 25–26, obie odebrane. Wycofano identyczny szkic AZ1-05 po odbiorze. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-05-technical-final-02.md. Formalne rejestry, archiwa, globalny resolver i integracja pozostają otwarte.

### 09.12.2026 — AZ1-06, przegląd materiałowy
Rozliczono §4 Błockiego, AZ1-01/02/05 oraz AM2-39/40. Cztery sekcje: wersja C¹ i rozcinanie, Goursat na trójkącie, jeden punkt wyjątkowy, pierwotne na obszarach gwiaździstych i lokalne. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-material-review-01.md. Bez używania wzoru Cauchy'ego, osobliwości usuwalnych ani ciągłości f′. Pełna kontrola archiwów otwarta. Tworzenie 0/4; następnie szkic sekcji 1–2, wyłącznie na gałęzi AZ I.

### 09.12.2026 — AZ1-06, szkic sekcji 1–2
Zapisano wersję Greena dla koła, rozcinanie odcinków i trójkątów, cykl współliniowy oraz dowód Cauchy'ego–Goursata bez ciągłości pochodnej. Tworzenie 2/4 sekcji, 6 etykiet i statyczna kontrola odsyłaczy. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-draft-01.md. Bez aktywacji, audytów formalnych i CI. Następnie punkt wyjątkowy i funkcje pierwotne na obszarach gwiaździstych.

### 09.12.2026 — AZ1-06, ukończenie szkicu
Zapisano sekcje 3–4: punkt wyjątkowy (wszystkie położenia względem trójkąta), kryterium trójkątów na obszarze gwiaździstym i lokalne pierwotne. Tworzenie 4/4, 10 etykiet i statyczna kontrola odsyłaczy. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-draft-02.md. Bez nowych przykładów, aktywacji, CI i formalnych awansów. Następnie audyt naprawczy sekcji 1–2.

### 09.12.2026 — AZ1-06, audyt naprawczy sekcji 1–2
10 grup odczytu, 14 lokalnych napraw R3/S3. Uzupełniono hipotezy Greena, orientację i pokrycie podziału, typy i zwartość oraz źródłowe odsyłacze. 8161e04ec07fb9082cf9b95782ad51c2e8d244b7 → d5f3b1ddb6352be23ddc2f38825801f8aa3c0e26. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-repair-01.md. Sekcje 3–4 bez zmian. Audyt naprawczy 2/4, bez formalnych awansów i CI. Następnie sekcje 3–4.

### 09.12.2026 — AZ1-06, audyt naprawczy sekcji 3–4
9 grup odczytu, 18 lokalnych napraw R3/S3, szkic d5f3b1ddb6352be23ddc2f38825801f8aa3c0e26 → ae0fc1831170ada80c91fb9891b025c1ba9f5ff1. Uzupełniono wyznaczniki, znoszenie krawędzi, hipotezy i oszacowanie ilorazu różnicowego na obszarze gwiaździstym. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-repair-02.md. Audyt naprawczy 4/4, 19 grup łącznie. Sekcje 1–2 bez zmian. Bez CI i formalnych awansów. Następnie pierwsza czysta stabilizacja 19 grup teorii.

### 09.12.2026 — AZ1-06, pierwsza stabilizacja teorii
Pierwszy czysty odczyt 19/19 grup, R3/S3 PASS na blobie ae0fc1831170ada80c91fb9891b025c1ba9f5ff1. Cztery zależności AM zgodne z ITER6. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-stabilization-01.md. TeX niezmieniony; brak nowych przykładów. Bez CI, aktywacji i formalnych awansów. Następnie druga stabilizacja teorii.

### 09.12.2026 — AZ1-06, drugi odczyt teorii
17/19 grup czystych, dwie lokalne korekty R3/S3 (jawny kwantyfikator FIP i zakres det_R), kontrola lokalna PASS. TeX ae0fc1831170ada80c91fb9891b025c1ba9f5ff1 → 68c16ad379255f512c872928efc2983a196a2b26, bez zmiany matematyki i etykiet. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-stabilization-02.md. Następnie docelowy czysty odczyt wyłącznie grup 9 i 11, domknięcie drugiej stabilizacji, potem sceptyczny odbiór. Bez CI i formalnych awansów.

### 09.12.2026 — AZ1-06, domknięcie drugiej stabilizacji i sceptyczny odbiór
Docelowy odczyt dwóch zmienionych dowodów PASS, zachowano pozostałe 17. Druga stabilizacja 19/19; odrębny sceptyczny odbiór 19/19 PASS, bez defektów. Teoria 2+1 lokalnie zamknięta na blobie 68c16ad379255f512c872928efc2983a196a2b26. Raporty audits/complex_analysis_i/2026-12-09-AZ1-06-targeted-stabilization-02.md i audits/complex_analysis_i/2026-12-09-AZ1-06-skeptical-01.md. 9 dowodów, 0 przykładów, 43 wystąpienia odsyłaczy sprawdzone statycznie. Bez zmian TeX, CI, aktywacji i formalnych awansów. Następnie przygotowanie techniczne aktywacji jako pozycji 5 i rozliczenie formalnych rejestrów.

### 09.12.2026 — AZ1-06, aktywacja na gałęzi AZ I
Aktywny rozdział piąty, ID AZ1-06, dokładny blob 68c16ad379255f512c872928efc2983a196a2b26. Katalog i książka zgodne, test ch06 i workflow rozszerzone, kontrola AUX numeru 5 i zachowany numer 4. Raport audits/complex_analysis_i/2026-12-09-AZ1-06-activation-01.md. Szkic zachowany do odbioru technicznego; rejestry tylko proponowane, bez formalnego E3/DG-01/DK-01. CI/PDF i wykonawcze testy otwarte, bez zmian ITER6.

### 09.12.2026 — AZ1-08, przegląd materiałowy
Rozliczono §5 i tw. 6.1 Błockiego oraz zależności AZ1-02/05/06. Cztery sekcje: lokalny wzór na kole, całki z jądrem i pochodne wszystkich rzędów, wartość średnia i oszacowania, Morera. Bez AZ1-07, analityczności, Liouville'a i późniejszych osobliwości w dowodach. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-material-review-01.md. Tworzenie 0/4; archiwa otwarte. CI AZ1-06 48261329067 zakończony success, odbiór artefaktu/PDF otwarty. Następnie odbiór PDF i szkic sekcji 1–2.

### 09.12.2026 — AZ I, lokalny odbiór techniczny pięciu rozdziałów
CI 48261329067 PASS, PDF 43 strony, 101/101 celów odsyłaczy, wizualnie odebrano spis treści i dziewięć nowych stron; 33 wcześniejsze identyczne. Wycofano identyczny szkic AZ1-06. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-06-technical-final-01.md. Formalne rejestry, archiwa i centralna integracja pozostają otwarte. Następnie tworzenie AZ1-08.

### 09.12.2026 — AZ1-08, szkic sekcji 1–2
Zapisano lokalny wzór Cauchy'ego, różniczkowanie całek z jądrem, wzór dla wszystkich pochodnych i regularność rzeczywistą C∞. Tworzenie 2/4, 6 etykiet, statyczna kontrola odsyłaczy. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-draft-01.md. Bez aktywacji i CI. Następnie wartość średnia, nierówności Cauchy'ego i Morera.

### 09.12.2026 — AZ1-08, ukończenie szkicu
Zapisano sekcje 3–4: wartość średnia, nierówności Cauchy'ego również dla koła otwartego, Morera i lokalna charakterystyka holomorficzności. Tworzenie 4/4, 11 etykiet, 10 dowodów i 28 wystąpień odsyłaczy sprawdzonych statycznie. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-draft-02.md. Bez aktywacji, CI i formalnych awansów. Następnie audyt naprawczy sekcji 1–2.

### 09.12.2026 — AZ1-08, audyt naprawczy sekcji 1–2
9 grup odczytu, 19 lokalnych zmian R3/S3. Uzupełniono powiększenie koła, jawne typy i jednostajną granicę jądra, indukcję globalnego istnienia pochodnych i kryterium C∞ z AM2-17. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-repair-01.md. Audyt naprawczy 2/4, sekcje 3–4 niezmienione. Bez aktywacji, CI i formalnych awansów. Następnie audyt naprawczy sekcji 3–4.

### 09.12.2026 — AZ1-08, audyt naprawczy sekcji 3–4
8 grup odczytu, 12 lokalnych zmian R3/S3. Rozliczono parametryzację i końce przedziału, maksimum i nierówności, granicę promieni, hipotezy Morery i wszystkie implikacje lokalnej charakterystyki. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-repair-02.md. Audyt naprawczy 4/4; 17 grup łącznie. Sekcje 1–2 niezmienione. Bez aktywacji, CI i formalnych awansów. Następnie pierwsza czysta stabilizacja 17 grup.

### 09.12.2026 — AZ1-08, pierwsza stabilizacja teorii
Pierwszy czysty odczyt 17/17 grup, R3/S3 PASS na blobie ef92fab91e4c586a2c6f4d2b47a7015d13536905. 11 etykiet, 10 dowodów, 39 wystąpień odsyłaczy sprawdzonych statycznie. Trzy zależności AM zgodne z ITER6. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-stabilization-01.md. TeX niezmieniony; bez nowych przykładów, aktywacji, CI i formalnych awansów. Pełne archiwa i resolver otwarte. Następnie druga stabilizacja wszystkich 17 grup teorii.

### 09.12.2026 — AZ1-08, druga stabilizacja teorii
Drugi czysty odczyt 17/17, R3/S3 PASS, teoria 2/2 na niezmienionym blobie ef92fab91e4c586a2c6f4d2b47a7015d13536905. Wszystkie osiem zależności zgodne z pierwszym odczytem, trzy AM zgodne z aktualnym ITER6. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-stabilization-02.md. Bez CI, aktywacji i formalnych awansów; archiwa i resolver otwarte. Następnie odrębny sceptyczny odbiór 17 grup teorii.

### 09.12.2026 — AZ1-08, sceptyczny odbiór teorii
Sceptyczny odczyt 17/17 PASS, teoria 2+1 na blobie ef92fab91e4c586a2c6f4d2b47a7015d13536905. Sprawdzono brak cyklu między AZ1-05/06 a wzorem Cauchy'ego i Morerą, przypadki brzegowe oraz zgodność ośmiu zależności. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-skeptical-01.md. TeX niezmieniony; bez nowych przykładów, CI, aktywacji i formalnych awansów. Następnie przygotowanie integracji jako pozycji 6 i rozliczenie archiwów oraz mapowań przed odbiorem technicznym.

### 09.12.2026 — AZ1-08, aktywacja na gałęzi AZ I
Aktywny identyczny blob ef92fab91e4c586a2c6f4d2b47a7015d13536905, pozycja 6, ID AZ1-08. Dopisano katalog i input, test ch08 i rozszerzenie dotychczasowego CI; brak kolizji etykiet w bezpośrednich zależnościach. Raport audits/complex_analysis_i/2026-12-09-AZ1-08-activation-01.md. Szkic zachowany do odbioru PDF. Pełne archiwa, resolver produkcyjny i rejestry centralne otwarte, bez zmian ITER6. Następnie odczyt CI i PDF sześciu rozdziałów.

### 09.12.2026 — AZ1-08, lokalny odbiór techniczny
CI 48275379770 PASS, PDF 51 stron, 119/119 celów odsyłaczy, AUX/TOC stabilne. Obejrzano spis treści i siedem nowych stron; 41 wcześniejszych stron identycznych pikselowo po przesunięciu o jedną stronę. Wycofano identyczny szkic AZ1-08. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-08-technical-final-01.md. Bez zmian aktywnego TeX i ITER6. Formalne rejestry, archiwa i pełny resolver/manifest otwarte. Następnie przegląd materiałowy AZ1-09.

### 09.12.2026 — AZ1-09, przegląd materiałowy
Rozliczono §7–8 Błockiego i istniejącą teorię szeregów AM2-11. Cztery sekcje: rozwinięcie Taylora; analityczność i jednoznaczność; zera, krotność i zasada identyczności; lokalna postać i odwrotność. Bez powielania teorii AM2-11, bez Weierstrassa, Rouchégo, maksimum i globalnego twierdzenia o otwartości w dowodach. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-material-review-01.md. Tworzenie 0/4, archiwa otwarte. Następnie szkic sekcji 1–2.

### 09.12.2026 — AZ1-09, szkic sekcji 1–2
Tworzenie 2/4: rozwinięcie Taylora, promienie, oszacowania, analityczność i jednoznaczność. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-draft-01.md. Kontrola statyczna PASS; bez aktywacji, nowych przykładów, CI i formalnych awansów. Następnie sekcje 3–4.

### 09.12.2026 — AZ1-09, szkic sekcji 3–4
Tworzenie 4/4: lokalny rozkład, krotność, identyczność, izolowanie zer, lokalna odwrotność i postać potęgowa, lokalne przeciwobrazy oraz różnowartościowość. Sekcje 1–2 niezmienione. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-draft-02.md. Kontrola statyczna PASS. Bez aktywacji, nowych przykładów, CI i formalnych awansów. Następnie audyt naprawczy sekcji 1–2.

### 09.12.2026 — AZ1-09, audyt naprawczy sekcji 1–2
Przejrzano 10 grup; uściślono konwencję potęgi zerowej, typ współczynników, parametryzację przy granicy pod całką, promień nieskończony, niezależność oszacowań, lokalność pochodnych i kryterium różniczki. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-repair-01.md. Audyt naprawczy 2/4, sekcje 3–4 identyczne. Statyka PASS. Bez CI, aktywacji i formalnych awansów. Następnie audyt naprawczy sekcji 3–4.

### 09.12.2026 — AZ1-09, audyt naprawczy sekcji 3–4
Przejrzano 12 grup (łącznie 22). Uściślono rozkład, krotność, składowe spójne, zwartość zbioru zer, lokalną postać i różnowartościowość. Usunięto duplikację dowodu liczby pierwiastków z AM1-19. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-repair-02.md. Audyt naprawczy 4/4; sekcje 1–2 identyczne. Statyka PASS. Bez CI, aktywacji i formalnych awansów. Następnie pierwsza czysta stabilizacja 22 grup teorii.

### 09.12.2026 — AZ1-09, pierwsza stabilizacja teorii
Pierwszy czysty odczyt 22/22, R3/S3 PASS na blobie f19902d8567bb532817c8e7b965e4466107565d5. 17 etykiet, 14 dowodów, 63 wystąpienia odsyłaczy sprawdzone statycznie. Osiem zależności zgodnych z audytem naprawczym, trzy zewnętrzne zgodne z ITER6. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-stabilization-01.md. TeX niezmieniony. Bez CI, aktywacji i formalnych awansów, pełne archiwa i resolver otwarte. Następnie druga stabilizacja 22 grup.

### 09.12.2026 — AZ1-09, druga stabilizacja teorii
Drugi czysty odczyt 22/22, R3/S3 PASS, teoria 2/2 na niezmienionym blobie f19902d8567bb532817c8e7b965e4466107565d5. Sprawdzono sytuacje graniczne oraz łańcuchy dowodowe AM2-11, AZ1-03, AZ1-02. Statyka PASS, osiem zależności niezmienionych, trzy zewnętrzne zgodne z ITER6. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-stabilization-02.md. Bez CI, aktywacji i formalnych awansów; archiwa i resolver otwarte. Następnie sceptyczny odbiór wszystkich 22 grup.

### 09.12.2026 — AZ1-09, sceptyczny odbiór teorii
Sceptyczny odczyt 22/22 PASS, teoria 2+1 na niezmienionym blobie f19902d8567bb532817c8e7b965e4466107565d5. Próby falsyfikacji, przypadki degeneracji, lokalne łańcuchy zależności dowodowych bez cykli. Statyka PASS, osiem zależności zgodnych, trzy zewnętrzne zgodne z ITER6. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-skeptical-01.md. Bez nowych przykładów, CI, aktywacji i formalnych awansów. Następnie przygotowanie integracji jako pozycji 7 i odbiór techniczny.

### 09.12.2026 — AZ1-09, aktywacja na gałęzi AZ I
Aktywny identyczny blob f19902d8567bb532817c8e7b965e4466107565d5, pozycja 7, ID AZ1-09. Dopisano katalog i input, test ch09 oraz rozszerzenie dotychczasowego CI; 17 etykiet, 63 odsyłacze statycznie. Rozszerzono kandydat integracyjny i proponowaną inwentaryzację. Raport audits/complex_analysis_i/2026-12-09-AZ1-09-activation-01.md. Szkic pozostawiono do odbioru PDF. Pełne archiwa, resolver i manifest produkcyjny otwarte, bez zmian ITER6. Następnie odczyt CI i PDF siedmiu rozdziałów.

### 09.12.2026 — AZ1-09, lokalny odbiór techniczny
CI fe0399b64bb6ed7f8da0c0e60dffc459b20057e9, run 48285787437 PASS; artefakt 16273712109, PDF 60 stron, 149/149 odsyłaczy, AUX/TOC stabilne. Obejrzano 9 nowych stron i spis treści; 48 stron poprzedniej treści identycznych pikselowo. Lokalny odbiór techniczny PASS, szkic wycofany po potwierdzeniu identycznego bloba. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-09-technical-final-01.md. Bez formalnych awansów i zmian ITER6; następnie przegląd materiałowy AZ1-10.

### 09.12.2026 — AZ1-10, przegląd materiałowy
Rozliczono §6 i §8 Błockiego (tw. 6.2–3, 8.3–4) oraz właścicieli AZ1-03/08/09, GT-03 i odrębny zakres PDE-03. Trzy sekcje: funkcje całkowite i Liouville; maksimum/minimum modułu (w tym wersje brzegowe); odwzorowanie otwarte z lokalnej postaci AZ1-09. ZTA i lokalna odwrotność jedynie odsyłacze, bez powtarzania dowodów. Przydział wyłącznie drafts/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex, tworzenie 0/3. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-material-review-01.md. Pełne archiwa, resolver i formalne odbiory otwarte, bez CI i zmian ITER6. Następnie szkic sekcji 1–2.

### 09.12.2026 — AZ1-10, szkic sekcji 1–2
Utworzono definicję funkcji całkowitej, Liouville'a, mocną i słabą zasadę maksimum, maksimum/minimum na brzegu i zasadę minimum. ZTA wyłącznie odsyłacz. R3/S3 uwzględniono przy pisaniu; statyka PASS, 8 etykiet, 6 dowodów, 15 wystąpień odsyłaczy. Tworzenie 2/3, raport audits/complex_analysis_i/2026-12-09-AZ1-10-draft-01.md. Bez aktywacji, CI i formalnych awansów. Następnie sekcja 3 — odwzorowania otwarte.

### 09.12.2026 — AZ1-10, szkic sekcji 3 i domknięcie tworzenia
Dopisano twierdzenie o odwzorowaniu otwartym przez lokalną postać AZ1-09, wariant dla niespójnego U i odsyłacze do lokalnej odwrotności. Sekcje 1–2 identyczne bajtowo. Tworzenie 3/3, statyka PASS: 9 etykiet, 7 dowodów, 24 wystąpień odsyłaczy. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-draft-02.md. Bez aktywacji, CI, zmian ITER6 i formalnych awansów. Następnie audyt naprawczy sekcji 1–2.

### 09.12.2026 — AZ1-10, audyt naprawczy sekcji 1–2
11 grup rozliczonych oddzielnie R3/S3. Naprawiono zakres definicji modułu i ekstremów, właściwy odsyłacz O(U), kolejność konwencji Taylora, jawność przypadków i uzasadnień maksimum/minimum. Tezy zachowane, sekcja 3 identyczna bajtowo. Audyt naprawczy 2/3, statyka PASS: 9 etykiet, 7 dowodów, 25 wystąpień odsyłaczy. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-repair-01.md. Bez CI, aktywacji i formalnych awansów. Następnie audyt naprawczy sekcji 3.

### 09.12.2026 — AZ1-10, audyt naprawczy sekcji 3
Rozliczono 4 grupy, łącznie 15. Uściślono topologie i kwantyfikatory, ograniczenia holomorficzne, argument składowych spójnych i hipotezy lokalnej odwrotności. Sekcje 1–2 identyczne bajtowo. Audyt naprawczy 3/3, R3/S3 po naprawach 15/15, statyka PASS. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-repair-02.md. Bez CI, aktywacji i formalnych awansów. Następnie pierwsza czysta stabilizacja 15 grup teorii.

### 09.12.2026 — AZ1-10, pierwsza stabilizacja teorii
Pierwszy czysty odczyt 15/15, R3 i S3 osobno 15/15, niezmieniony blob b506b344ca33b8b432a6d1a23c233954abb1695f. Statyka PASS, 9 etykiet, 7 dowodów, 25 odsyłaczy, 8 zgodnych zależności. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-stabilization-01.md. Bez CI, aktywacji i formalnych awansów; archiwa i resolver otwarte. Następnie druga czysta stabilizacja 15 grup.

### 09.12.2026 — AZ1-10, druga stabilizacja teorii
Drugi czysty odczyt 15/15, R3/S3 osobno 15/15, teoria 2/2 na niezmienionym blobie b506b344ca33b8b432a6d1a23c233954abb1695f. Odczyt zależności AZ1-03/08/09, kontrola lokalnej acykliczności i przypadków granicznych. Statyka PASS, 8 zgodnych źródeł. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-stabilization-02.md. Bez CI, aktywacji, formalnych awansów. Następnie sceptyczny odbiór 15 grup.

### 09.12.2026 — AZ1-10, sceptyczny odbiór teorii
Sceptyczny odczyt 15/15, R3 i S3 osobno 15/15, teoria 2+1 na niezmienionym blobie b506b344ca33b8b432a6d1a23c233954abb1695f. Próby falsyfikacji hipotez, przypadków zera i brzegu, niespójnego U oraz punktów krytycznych; lokalna kontrola zależności bez wykrytego cyklu. Statyka PASS. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-skeptical-01.md. Bez nowych przykładów, CI, aktywacji i formalnych awansów. Następnie przygotowanie integracji jako pozycji 8 i odbiór techniczny.

### 09.12.2026 — AZ1-10, aktywacja na gałęzi AZ I
Aktywny identyczny blob b506b344ca33b8b432a6d1a23c233954abb1695f, pozycja 8, ID AZ1-10. Katalog i książka zgodne; test ch10, 9 etykiet i 25 odsyłaczy statycznie, 8 zgodnych źródeł. Rozszerzono CI i kandydat integracyjny, zachowano szkic do odbioru PDF. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-activation-01.md. Produkcyjny manifest, formalne rejestry i pełne archiwa otwarte. Bez zmian ITER6. Następnie odczyt CI i PDF ośmiu rozdziałów.

### 09.12.2026 — AZ1-10, odbiór techniczny
CI 48295672021 PASS, artefakt 16280711063, 65 stron, 160/160 celów odsyłaczy, AUX/TOC stabilne. 59/60 stron wcześniejszego PDF identycznych pikselowo, zmiana wyłącznie w spisie treści; odebrano nowe strony 61–65. Raport audits/complex_analysis_i/2026-12-09-AZ1-01-10-technical-final-01.md. Aktywny TeX bez zmian. Formalne rejestry centralne, manifest produkcyjny, archiwa i integracja ITER6 otwarte.

### 09.12.2026 — AZ1-11, przegląd materiałowy
Rozliczono tw. 6.4 i 14.4–5 Błockiego oraz AM1-18/33, AM2-09/32, AZ1-08–10. Cztery sekcje: zbieżność lokalnie jednostajna; Weierstrass i szeregi; lokalny Hurwitz bez Rouchégo; całki z parametrem zespolonym. Montel wyłącznie w AZ1-27, pełna stabilność krotności w AZ1-17. Przydział wyłącznie drafts/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex oraz lokalny plan i raporty. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-material-review-01.md. Tworzenie 0/4, pełny skan archiwów i formalne odbiory otwarte, bez CI i zmian ITER6. Następnie tworzenie sekcji 1–2.

### 09.12.2026 — AZ1-11, tworzenie sekcji 1–2
Szkic drafts/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex, blob a1d0cb5d21165c54593da52eab8e873bdcba6648. Tworzenie 2/4: lokalna zbieżność, półnormy, Weierstrass, pochodne i szeregi. Statyka: 5 etykiet, 3 dowody, 16 wystąpień odsyłaczy z celami w sprawdzonym zakresie. R3/S3 uwzględniono podczas pisania, formalne odbiory otwarte. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-draft-01.md. Bez aktywacji, CI, pełnego resolvera i zmian ITER6. Następnie tworzenie sekcji 3–4.

### 09.12.2026 — AZ1-10, dwa dodatkowe dowody ZTA
Na polecenie użytkownika zachowano dowód elementarny w AZ1-03, dodano dowody z Liouville'a i zasady maksimum w AZ1-10. Aktywny blob b506b344ca33b8b432a6d1a23c233954abb1695f → 59178ec593ffaa75288aaa78402276d215a3bef4, commit 72fdd875208054a9f6eb5938fbe913460107a4c9. Wszystkie 7 wcześniejszych dowodów identyczne, 9 etykiet bez zmian, test zakresowy dostosowany, CI 48305657033 success. Nowy punktowy audyt R3/S3 i stabilizacja 2+1 wyłącznie nowych jednostek oraz odbiór PDF otwarte. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-zta-alternative-proofs-01.md. Bez zmian ITER6.

### 09.12.2026 — AZ1-11, tworzenie sekcji 3–4
Szkic 4/4 sekcji, blob a98f596ffe7f8fc5076bf9b6ccbbba7dc733b449. Hurwitz bez Rouchégo, granice funkcji różnowartościowych, całki Riemanna z parametrem zespolonym i całki niewłaściwe przy jednostajnej kontroli ogonów. Statyka: 10 etykiet, 8 dowodów, 32 wystąpienia odsyłaczy z celami w sprawdzonym zakresie, bez kolizji z dziesięcioma bezpośrednimi zależnościami. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-draft-02.md. Bez aktywacji, kompilacji szkicu i formalnego awansu. Następnie audyt naprawczy sekcji 1–2 AZ1-11 oraz punktowy odbiór nowych jednostek AZ1-10 i PDF. Pełne archiwa, resolver i centralne rejestry otwarte.

### 09.12.2026 — AZ1-10, punktowy odbiór ZTA i PDF
Pierwszy czysty odczyt pięciu nowych grup R3/S3 5/5, bez zmian bloba 59178ec593ffaa75288aaa78402276d215a3bef4. Nowe jednostki 1/2, sceptyczny odbiór otwarty. CI 48305657033, artefakt 16285881543, PDF 66 stron, 162 odsyłacze, bez wykrytych wad składu, różnice renderów 3, 62–65 i dodana 66. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-zta-targeted-review-01.md. Nie ponawiano wcześniejszych odbiorów.

### 09.12.2026 — AZ1-11, audyt naprawczy sekcji 1–2
10 grup, dziewięć lokalnych korekt R3/S3; nowy blob f474e126af06cba762be131acc71c335138972fd. Sekcje 3–4 identyczne. Statyka 10 etykiet, 32 odsyłacze, 8 dowodów. Audyt naprawczy 2/4 sekcji, stabilizacje otwarte. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-repair-01.md. Bez aktywacji, nowego CI i zmian ITER6. Następnie audyt naprawczy sekcji 3–4 i drugi odczyt nowych jednostek ZTA.

### 09.12.2026 — AZ1-11, audyt naprawczy sekcji 3–4
13 grup, 25 lokalnych zmian, łącznie 23 grupy w całym szkicu. Blob 85a8aaca49d7abd4f19894a71e52cb9022438b06. Sekcje 1–2 identyczne. Uściślono izolowanie zer, ograniczenia do składowych, promienie, typy i kwantyfikatory całek oraz jednostajną kontrolę ogonów. Statyka: 10 etykiet, 8 dowodów, 33 odsyłacze, środowiska zbilansowane. Audyt naprawczy 4/4. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-repair-02.md. Bez kompilacji szkicu, formalnych statusów i zmian ITER6.

### 09.12.2026 — AZ1-10, druga stabilizacja nowych dowodów ZTA
Drugi czysty odczyt 5/5, R3 i S3 osobno PASS, teoria nowych jednostek 2/2 na niezmienionym blobie 59178ec593ffaa75288aaa78402276d215a3bef4. Zachowano CI/PDF i odbiory wcześniejszych siedmiu dowodów. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-zta-stabilization-02.md. Następnie sceptyczny odbiór ZTA oraz pierwsza czysta stabilizacja 23 grup AZ1-11. Pełne archiwa, resolver i formalne rejestry centralne otwarte.

### 09.12.2026 — AZ1-10, sceptyczny odbiór dodatkowych dowodów ZTA
Nowe grupy 5/5, R3/S3 osobno PASS, lokalne 2+1 domknięte na niezmienionym blobie 59178ec593ffaa75288aaa78402276d215a3bef4. Zachowano wcześniejsze odbiory i udokumentowany CI/PDF; uzgodniono lokalnego kandydata integracyjnego. Raport audits/complex_analysis_i/2026-12-09-AZ1-10-zta-skeptical-01.md. Bez nowych formalnych statusów i zmian ITER6.

### 09.12.2026 — AZ1-11, pierwsza stabilizacja
23/23 grup, R3 i S3 osobno 23/23, czysty odczyt 1/2 na niezmienionym blobie 85a8aaca49d7abd4f19894a71e52cb9022438b06. Statyka: 10 etykiet, 8 dowodów, 33 odsyłacze, brak brakujących celów w sprawdzonych źródłach. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-stabilization-01.md. Bez wykonawczego P2, pełnego resolvera, pełnych archiwów, CI i formalnych awansów. Następnie druga czysta stabilizacja 23 grup AZ1-11.

### 09.12.2026 — AZ1-11, druga stabilizacja
Drugi czysty odczyt 23/23, R3 i S3 osobno 23/23, teoria 2/2 na niezmienionym blobie 85a8aaca49d7abd4f19894a71e52cb9022438b06. Odczyt hipotez przywołanych wyników, kontrola przejść granicznych i lokalnych zależności. Statyka 10 etykiet, 8 dowodów, 33 odsyłacze, 10 zgodnych zależności. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-stabilization-02.md. Bez wykonawczego P2, pełnego resolvera, pełnych archiwów, CI i formalnych awansów. Następnie sceptyczny odbiór wszystkich 23 grup AZ1-11.

### 09.12.2026 — AZ1-11, sceptyczny odbiór i przygotowanie integracji
23/23 grup, R3/S3 osobno PASS, teoria lokalnie 2+1 na niezmienionym blobie 85a8aaca49d7abd4f19894a71e52cb9022438b06. Próby falsyfikacji hipotez, przypadków zera i niespójnego U, oszacowań, granic i całek. Brak jednostek przykładowych w lokalnym odczycie źródła. 10 etykiet i 33 odsyłacze, brak kolizji z 12 sprawdzonymi plikami. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-skeptical-01.md. Przygotowano lokalny rekord AZ1-11 i test zakresowy docs/pl/complex_analysis_materials/az1-integration/test_complex_analysis_i_ch11.py.in jako kandydat, pozycja drukowana 9. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-integration-preparation-01.md. Test niewykonany, bez aktywacji, CI, formalnych statusów i zmian ITER6. Następnie aktywacja identycznego bloba w gałęzi AZ I, rozszerzenie CI, odbiór techniczny. Pełne archiwa, centralne rejestry i produkcyjny manifest pozostają otwarte.

### 09.12.2026 — AZ1-11, aktywacja na gałęzi AZ I
Aktywny identyczny blob 85a8aaca49d7abd4f19894a71e52cb9022438b06, pozycja 9, ID AZ1-11. Książka i katalog zgodne, test ch11 i workflow rozszerzone, zachowano poprzednie bramki. Zaktualizowano lokalnego kandydata i projekty wpisów rejestrów, bez formalnego awansu. 9/52 aktywnych na gałęzi AZ I. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-activation-01.md. CI/PDF otwarte, bez zmian ITER6. Następnie odbiór techniczny i AZ1-07.

### 09.12.2026 — AZ1-11, odbiór techniczny
CI 48312398426 PASS (oba zadania), artefakt 16288892327, PDF 73 strony, 180/180 nazwanych celów odsyłaczy, AUX/TOC stabilne. 65/66 wcześniejszych stron identycznych pikselowo; zmiana wyłącznie w spisie treści, obejrzano nowe strony 67–73. Raport audits/complex_analysis_i/2026-12-09-AZ1-11-technical-final-01.md. Aktywny TeX niezmieniony; zachowano 2+1 i zaktualizowano lokalnego kandydata. Formalne rejestry, pełny resolver, archiwa i ITER6 otwarte. Następnie przegląd materiałowy AZ1-07.

### 09.12.2026 — AZ1-07, przegląd materiałowy
Rozliczono §10 Błockiego, s. 22–28 (oględziny 7 stron): Cauchy–Pompeiu, indeks, cykle i lemat separacji, dowód Dixona, homotopie, pierwotne/logarytmy/pierwiastki i spójność dopełnienia w sferze. Skorygowano w planie literówkę w lemacie 10.3 (indeks 0 poza U, nie poza K). Sześć sekcji; bez używania AZ1-13–17 i bez dublowania AM/AT. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-material-review-01.md. Przydział szkicu drafts/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex, tworzenie 0/6. Pełne archiwa, dokładne hipotezy AT i formalne odbiory otwarte. Bez zmian ITER6. Następnie tworzenie sekcji 1–2.

### 09.12.2026 — AZ1-07, tworzenie sekcji 1–2
Szkic 2/6, blob 2ccd0165f422ce3a9b56d84a20128d9b93fefb6b, commit a44d2969d51712b64a0aeebe6c43f31151dfe32a. Cauchy–Pompeiu z kontrolą osobliwego jądra, zespolony Green i wzór brzegowy; indeks, całkowitość przez wykładniczą, ciągły argument, lokalna stałość, zanik i operacje. Statyka 8 etykiet, 6 dowodów, 19 odsyłaczy, cele istnieją w sprawdzonym zakresie. R3/S3 przy pisaniu, bez formalnych statusów. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-draft-01.md. Bez kompilacji szkicu, pełnego resolvera i archiwów, aktywacji, CI i zmian ITER6. Następnie tworzenie sekcji 3–4.

### 09.12.2026 — AZ1-07, tworzenie sekcji 3–4
Szkic 4/6, blob ce15cfd41289293a04b45d5322af06c61a4cfa7f, commit ff6df8a440b721bcd53611dad9396960559ae29b. Sekcje 1–2 identyczne. Łańcuchy i cykle, rozkład grafowy, indeks kwadratu, lemat separacyjny z uwzględnieniem usuniętych krawędzi; dowód Dixona z lokalną reprezentacją ilorazu różnicowego i całkami z parametrem AZ1-11, globalny wzór dla pochodnych. Statyka 16 etykiet, 12 dowodów, 37 odsyłaczy, cele istnieją w sprawdzonych źródłach. R3/S3 przy pisaniu, bez formalnych statusów. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-draft-02.md. Bez kompilacji szkicu, pełnego resolvera i archiwów, aktywacji, CI i zmian ITER6. Następnie sekcje 5–6.

### 09.12.2026 — AZ1-07, tworzenie sekcji 5–6
Szkic 6/6, blob 41f35dba8c81c31017e10edf5a95f9c57cf7120a, commit 615b6200126da9cd215b4ea66bbd5b5495d80fe4. Sekcje 1–4 identyczne. Indeks krzywych ciągłych przez aproksymację, stabilność i homotopia; kryterium logarytmu i pierwiastków stopnia n przez okresy, pięć równoważnych warunków analitycznych i spójność dopełnienia w sferze. Jednospójność topologiczna implikuje warunki, odwrotność odroczona do twierdzenia Riemanna. Statyka 27 etykiet, 21 dowodów, 68 odsyłaczy, cele w sprawdzonych źródłach istnieją. R3/S3 przy pisaniu, bez formalnych statusów. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-draft-03.md. Bez kompilacji, pełnego resolvera i archiwów, aktywacji, CI i zmian ITER6. Następnie audyt naprawczy sekcji 1–2.

### 09.12.2026 — AZ1-07, audyt naprawczy sekcji 1–2
14 grup R3/S3 odczytanych, 24 zastąpienia tekstu. Nowy blob 95842c8dbe2c9a2c9f5301c9f858a08a873e0033, commit 70245cdfc105b1e3ab277cd9adc2e8a66d2eef25. Uściślono całkę brzegową przez formy, kontekst G,M,V, spójność G po wycięciu koła, zerową miarę okręgu, regularność funkcji pomocniczej w dowodzie całkowitości indeksu i pełne hipotezy reparametryzacji. Sekcje 3–6 niezmienione. Statyka 27 etykiet, 21 dowodów, 70 odsyłaczy, cele w sprawdzonych źródłach istnieją. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-repair-01.md. Audyt naprawczy 2/6 sekcji, bez czystej stabilizacji, aktywacji, wykonawczego resolvera, kompilacji, CI, formalnych statusów i zmian ITER6. Następnie audyt naprawczy sekcji 3–4.

### 09.12.2026 — AZ1-07, audyt naprawczy sekcji 3–4
17 grup R3/S3 odczytanych (łącznie 31 w sekcjach 1–4), 37 lokalnych zastąpień, blob 2d4f269ee3e260a63acead3fe98a910d552b67c7, commit ed750862f5592ded9803564866b4569908af3e61. Formalizm łańcuchów, ślad i całka, rozkład grafowy, anulowanie krawędzi, lemat separacyjny i ciągłość na przekątnej w dowodzie Dixona; jawne hipotezy całki z parametrem i sklejania, przypadki zerowe. Sekcje 1–2 i 5–6 identyczne. Statyka 27 etykiet, 21 dowodów, 74 odsyłacze, cele istnieją w sprawdzonych źródłach. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-repair-02.md. Audyt naprawczy 4/6 sekcji, bez czystej stabilizacji, aktywacji, wykonawczego resolvera, kompilacji, CI, formalnych statusów i zmian ITER6. Następnie audyt naprawczy sekcji 5–6.

### 09.12.2026 — AZ1-07, zakończenie audytu naprawczego
Sekcje 5–6: 19 grup R3/S3, 40 lokalnych zastąpień; łącznie 50 grup i 101 zastąpień, audyt naprawczy 6/6. Blob 1e7b8280ac873ff9f33b743f4bef604995309330, commit 07cdab4baffce5ecdcef458e227a76c1c66e052b. Sekcje 1–4 identyczne. Aproksymacje, homotopie, logarytmy i pierwiastki, dokładna hipoteza Cauchy'ego–Goursata dla lokalnej pierwotnej, topologia sfery i równoważności. Statyka 27 etykiet, 21 dowodów, 83 odsyłacze, cele istnieją w sprawdzonych źródłach. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-repair-03.md. Bez czystej stabilizacji, aktywacji, wykonawczego resolvera, kompilacji, CI, formalnych statusów i zmian ITER6. Następnie pierwsza czysta stabilizacja wszystkich 50 grup.

### 09.12.2026 — AZ1-07, pierwszy odczyt stabilizacyjny z naprawą
Odczyt 50/50, R3 bez nowego defektu 50/50, S3/redakcja 42/50 bez zmian, 8 grup zmienionych (4, 15, 32, 35, 36, 37, 38, 44). 12 lokalnych zastąpień, blob 2e5856320e88a8cb35b341820b96151b3ffa91d6, commit 18cfeb29e90551cb36ffdc49d23667d5daeb93eb. Odwołania do AM2-38 dla całki z formy, identyfikacja łańcuchów przy zawieraniu zbiorów, metryki indeksowane przestrzenią. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-stabilization-01-repair.md. 27 etykiet, 21 dowodów, 85 odsyłaczy statycznie sprawdzonych w 12 plikach. Pierwsza czysta stabilizacja całego rozdziału nadal otwarta; następnie lokalny odczyt 8 zmienionych grup i ich styków zależności, bez powtarzania niezależnych odczytów. Bez aktywacji, wykonawczego resolvera, pełnych archiwów, CI i zmian ITER6.

### 09.12.2026 — AZ1-07, domknięcie pierwszej stabilizacji
Czysty odczyt 8 zmienionych grup i 11 styków zależności (19/19 R3 i S3 PASS); wraz z wcześniejszym niezależnym odczytem 50/50 R3 i S3, stabilizacja 1/2 zamknięta przyrostowo. TeX niezmieniony, blob 2e5856320e88a8cb35b341820b96151b3ffa91d6. Statyka 27 etykiet, 21 dowodów, 85 odsyłaczy i brak kolizji w 12 sprawdzonych plikach. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-stabilization-01.md. Bez wykonawczego resolvera, pełnych archiwów, CI, formalnych E3/DG-01 i zmian ITER6. Następnie druga niezależna stabilizacja 50 grup, później sceptyczny odbiór.

### 09.12.2026 — AZ1-07, druga niezależna stabilizacja
Odczyt 50/50 grup, R3 50/50 i S3 50/50 PASS, nowych defektów 0. Stabilizacja 2/2, TeX niezmieniony (blob 2e5856320e88a8cb35b341820b96151b3ffa91d6), wszystkie 12 zależności niezmienione. Statyka 27 etykiet, 21 dowodów, 85 odsyłaczy, bez kolizji w sprawdzonym zakresie. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-stabilization-02.md. Bez wykonawczego resolvera, pełnego skanu archiwów, kompilacji, CI, formalnego E3/DG-01 i zmian ITER6. Następnie sceptyczny odbiór wszystkich 50 grup.

### 09.12.2026 — AZ1-07, sceptyczny odbiór i przygotowanie integracji
50/50 R3 i S3, lokalna teoria 2+1 PASS. Korekta techniczna 4 wystąpień mathscr P → mathcal P: poprzedni blob 2e5856320e88a8cb35b341820b96151b3ffa91d6, aktualny 74d3dafa989b5c62b4106630d5fcead0b3bdf143; odwrócenie zamiany daje identyczne wejście, 21 dowodów bez zmian. Brak osobnych przykładów w odczytanym zakresie. 27 etykiet, 85 odsyłaczy; wykorzystano wcześniejszą kontrolę statyczną zależności, pełne ponowne pobranie przerwane limitem narzędzia. Raporty audits/complex_analysis_i/2026-12-09-AZ1-07-skeptical-01.md, audits/complex_analysis_i/2026-12-09-AZ1-07-integration-preparation-01.md. Test kandydata przygotowany, nie wykonany. Następnie weryfikacja baz i aktywacja na pozycji drukowanej 10, CI/PDF; formalne E3/DG-01, archiwa i pełny resolver otwarte. Bez aktywacji i zmian ITER6.

### 09.12.2026 — AZ1-07, aktywacja
Dokładny blob 74d3dafa989b5c62b4106630d5fcead0b3bdf143 przeniesiony do chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex, stabilny ID AZ1-07, pozycja drukowana 10. 12/12 zależności bez zmian, 85 odsyłaczy statycznie, brak kolizji i odsyłaczy wstecz w sprawdzonym zakresie. Książka i katalog zgodne, test e5d15508af6888fbfb8a27a68113030557164b86 oraz workflow rozszerzone bez osłabiania poprzednich bramek. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-activation-01.md. Aktywnych 10/52, CI/PDF oczekujące, formalne rejestry i ITER6 bez zmian.

### 09.12.2026 — AZ1-07, naprawa techniczna CI
CI 48328481049 FAIL na 4 odsyłaczach AT-04; parser stosuje TOP-04. Wszystkie 9 wcześniejszych testów i shared-listings PASS, kompilacja pominięta. Zamieniono tylko kwalifikator na TOP-04 w czterech wystąpieniach; cele w tym samym blobie AT, bez zmian merytorycznych. Nowy wspólny blob aktywnego źródła i szkicu 8f27286a97c00a801786e8764a7afac3527b77bf. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-technical-repair-01.md. Ponowne CI z dotychczasowymi bramkami, odbiór PDF otwarty, bez zmian ITER6.

### 09.12.2026 — AZ1-07, końcowy lokalny odbiór techniczny
CI 48331410006 success na 55c33cdf058e9d0d9e7be43bd6ead95a07a2c46b; oba zadania PASS, 10 testów rozdziałów PASS. PDF artefakt 16300200471, 92 strony; 72/73 wspólnych renderów identyczne, zmiana tylko spisu treści, obejrzano stronę 3 i 74–92. AUX/TOC stabilne, log bez ostrzeżeń i błędów, 216/216 nazwanych odsyłaczy istnieje. Rozdział 10, strona drukowana 71. Raport audits/complex_analysis_i/2026-12-09-AZ1-07-technical-final-01.md. Lokalnie CI/PDF PASS, 10/52 aktywnych; centralne rejestry, archiwa i pełny resolver otwarte. Bez zmian TeX i ITER6.

### 09.12.2026 — AZ1-12, przegląd materiałowy
Pozycja 11, przydział drafts/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex. Rozliczono §10 Błockiego (Cauchy–Pompeiu już w AZ1-07, tożsamość dystrybucyjna w AZ1-12) i §19 (transformata miary, Runge pozostaje AZ1-35), uzupełniająco Narasimhan §6 dla Loomana–Menchoffa. Ustalono 6 sekcji: operator dystrybucyjny, rozwiązanie fundamentalne, transformata Cauchy'ego, holomorficzność dystrybucyjna przez istniejący lemat Weyla PDE-07, lokalny Dolbeault, Looman–Menchoff (wariant wszędzie istniejących pochodnych, dowód Baire'a). Nie utożsamiać lokalnej rozwiązywalności z globalną ani CR punktowych ze słabymi. Raport audits/complex_analysis_i/2026-12-09-AZ1-12-material-review-01.md. Przegląd materiałowy w odczytanym zakresie zakończony, pełne archiwa pozostają otwarte. Tworzenie 0/6, bez CI, formalnych statusów i zmian ITER6. Następnie sekcje 1–2.

### 09.12.2026 — AZ1-07, doprecyzowanie dziedzin
Na pytanie użytkownika rozróżniono zbiór otwarty i obszar na początku rozdziału i sekcji 2–6. Wszystkie bloki teorii i dowodów oraz etykiety i odsyłacze niezmienione; jednorazowa kontrola nowych kontekstów PASS. Blob b25f9573ab431c98da7fc8ef0e48608abf7b5591, raport audits/complex_analysis_i/2026-12-09-AZ1-07-open-set-domain-clarification.md. Ponowny odbiór techniczny oczekuje, bez ponawiania historycznych audytów. AZ1-12 pozostaje następny.

### 09.12.2026 — AZ1-12, szkic sekcji 1–2
Tworzenie 2/6. Operator dystrybucyjny, parowanie bez sprzężenia, zgodność z klasycznym, Δ=4∂∂bar, lokalna całkowalność E i tożsamość fundamentalna przez AZ1-07. Jawne U otwarte, bez spójności. Blob f13ef957fb5b07e8d9be88fa52cf05a93db64cba, raport audits/complex_analysis_i/2026-12-09-AZ1-12-draft-01.md. Statyka 7 etykiet, 5 dowodów, 12 odsyłaczy. CI poprawki AZ1-07 48339817444 success, PDF jeszcze nieodebrany. Bez aktywacji, nowego CI, formalnych awansów i zmian ITER6. Następnie sekcje 3–4.

### 09.12.2026 — AZ I, przekrojowa kontrola S3: typy obiektów
Na polecenie użytkownika doprecyzowano istniejącą regułę S3 w AGENTS.md na gałęzi kandydata: jawny typ obiektu, struktura macierzysta, dziedzina i przeciwdziedzina, lub wcześniej zadeklarowany jednoznaczny wspólny kontekst. Kontrola 2/11 plików: AZ1-01 i AZ1-02, 16 lokalnych zastąpień, jednorazowy lokalny odczyt PASS, etykiety i odsyłacze bez zmian. Bloby 99a844b81bb8d224104e155350ca3988dcb67e85, 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0. Raport audits/complex_analysis_i/2026-12-09-AZ1-S3-context-types-01.md. AZ1-03/05 wstępnie zinwentaryzowane, następnie pełny odczyt i naprawy. Bez ponawiania historycznych audytów, centralnych awansów i zmian ITER6. Odbiór techniczny oczekuje. AZ1-12 przerwany po 2/6 na czas kontroli kontekstów.

### 09.12.2026 — AZ I, przekrojowa kontrola S3, partia 2
Pełny odczyt AZ1-03/05, 27+22 lokalnych zastąpień, pojedynczy lokalny odczyt PASS; etykiety, odsyłacze i matematyczne hipotezy zachowane. Bloby 9145e9aacb6b6c731006cd1145e7c0a1a4cdbdde, 6222a5802e34522ed653c221130382be4ec78243. Raport audits/complex_analysis_i/2026-12-09-AZ1-S3-context-types-02.md. Pokrycie 4/11; odbiór techniczny nowych blobów otwarty, historyczne zachowane. Bez centralnych awansów i zmian ITER6. Następnie AZ1-06/08.

### 09.12.2026 — AZ I, przekrojowa kontrola S3, partia 3
Pełny odczyt AZ1-06/08, 22+20 lokalnych zastąpień; jednorazowy odbiór zmienionych jednostek PASS. Konteksty dziedzin, typy obiektów pomocniczych, metryki, parametryzacje i funkcje podcałkowe. Etykiety, odsyłacze, hipotezy i rachunki zachowane. Bloby eab47f367439aabfbadbf3b7351e2b7886b2ed31, 364977f823fb630b0b4527625b960e003c1d8ba8. Raport audits/complex_analysis_i/2026-12-09-AZ1-S3-context-types-03.md. Pokrycie 6/11; aktualny odbiór techniczny otwarty, bez formalnych awansów i zmian ITER6. Następnie AZ1-09/10.

### 09.12.2026 — AZ I, przekrojowa kontrola S3, partia 4
Pełny odczyt AZ1-09/10, 23+17 lokalnych zastąpień, pojedynczy lokalny odbiór PASS. Jawne typy i konteksty: szeregi, zera i składowe, funkcje pomocnicze, topologie, obszary. Dwa analityczne dowody ZTA zachowane merytorycznie. Etykiety i odsyłacze bez zmian. Bloby a4d65eb2a4b36b2d7c34be313b291b8da818c559, fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c. Raport audits/complex_analysis_i/2026-12-09-AZ1-S3-context-types-04.md. Pokrycie 8/11; aktualny odbiór techniczny otwarty. Bez formalnych awansów i zmian ITER6. Następnie AZ1-11/07.

### 09.12.2026 — AZ I, przekrojowa kontrola S3, partia 5
Pełny odczyt AZ1-11/07, 19+36 lokalnych zastąpień, pojedynczy lokalny odczyt PASS. Zachowano konwencję dziedzin AZ1-07 i wszystkie hipotezy, rachunki, etykiety, odsyłacze. Bloby d65646d3192f9a5a5396e7f7d8767c84af357ffe, 0d5943891f4f73a96bde6b81d0f84c0c32684ed4, zsynchronizowane szkice. Raport audits/complex_analysis_i/2026-12-09-AZ1-S3-context-types-05.md. Pokrycie 10/11, łącznie 202 zastąpień. Odbiór techniczny otwarty; bez centralnych awansów i zmian ITER6. Następnie szkic AZ1-12 i podsumowanie.

### 09.12.2026 — AZ I, przekrojowa kontrola S3, podsumowanie
AZ1-12 szkic 2/6: 17 lokalnych zastąpień, pojedynczy lokalny odczyt PASS, źródło 08f09e62a4ad57d3df5d1f971cb60f7412c13f6e. Kontrola 11/11 istniejących plików (10 aktywnych i szkic), 219 zastąpień łącznie. Raport audits/complex_analysis_i/2026-12-09-AZ1-S3-context-types-06.md. Bez ponownego pełnego audytu matematycznego lub formalnych awansów. CI 48348526624 w toku dla cbede1af4053a677767fb72ebf273abea628944f, odbiór PDF otwarty. Wznowiono plan tworzenia AZ1-12 od sekcji 3–4. ITER6 bez zmian.

### 09.12.2026 — AZ I, odbiór zbiorczy S3, etap techniczny 1
CI 48348526624 success, 10/10 zestawów testów i kompilacja PASS dla cbede1af4053a677767fb72ebf273abea628944f; PDF 96 stron, AUX/TOC stabilne, 216/216 odsyłaczy z istniejącymi celami. Obejrzano wszystkie strony w montażach. Nowa regresja układu: duży odstęp na stronie fizycznej 25 przed rysunkiem 3.2; krótkie końce rozdziałów 7/9 do oceny kosmetycznej. CI PASS, formalny odbiór składu PDF otwarty. Raport audits/complex_analysis_i/2026-12-09-AZ1-S3-context-types-technical-01.md. Następnie minimalna korekta składu i kontynuacja AZ1-12 (3–4), bez powtarzania audytów.

### 09.12.2026 — AZ I, korekta składu AZ1-03
Usunięto wymuszone łamanie przed rysunkiem 3.2 i dopuszczono [!htbp], pozostawiono barierę pływaków i całą treść matematyczną. Odwracalność zmian sprawdzona bajtowo. Blob 6a7235de1819226b60878f91af8cbda40b2aefe2, raport audits/complex_analysis_i/2026-12-09-AZ1-S3-layout-repair-01.md. CI/PDF oczekujące; następnie kontynuacja AZ1-12 sekcji 3–4. Bez zmian ITER6.

### 09.12.2026 — AZ1-12, szkic sekcji 3–4
Tworzenie 4/6. Transformata Cauchy'ego L¹_c, rozwiązanie dystrybucyjne, ciągłość dla danych ograniczonych, gładkość dla testów, zachowanie poza nośnikiem, holomorficzność dystrybucyjna przez lemat Weyla i wniosek dla funkcji lokalnie całkowalnych. Wykorzystano ogólne wyniki DT-07 zamiast powielania dowodu. Blob 4ad4461771df8e065bb0b5300a72d01d75e6879d, raport audits/complex_analysis_i/2026-12-09-AZ1-12-draft-02.md, statyka 14 etykiet, 11 dowodów, 30 odsyłaczy. Bez aktywacji i formalnych awansów. Następnie sekcje 5–6.

### 09.12.2026 — AZ1-12, szkic sekcji 5–6
Tworzenie 6/6. Lokalna rozwiązywalność, jądro, lemat Dolbeaulta; Looman–Menchoff z pełnym dowodem prostokątowym, Baire'em i regularnością miary. Wersja z istniejącymi wszędzie pochodnymi. Blob baed4b25f947e24728ae77d56e7cf1288402aff3, raport audits/complex_analysis_i/2026-12-09-AZ1-12-draft-03.md, statyka 22 etykiet, 19 dowodów, 42 odsyłaczy. CI korekty składu AZ1-03 48351809132 success, PDF jeszcze nieodebrany. Bez aktywacji i formalnych awansów. Następnie audyt naprawczy AZ1-12.

### 09.12.2026 — AZ1-12, audyt naprawczy 01
Odczyt całych 6 sekcji, 21 etykiet jednostek i 19 dowodów. 31 lokalnych zmian, w tym doprecyzowanie przestrzeni, zależności PDE/DT, form Dolbeaulta, miary produktowej i zastosowania Baire'a. Oszacowanie Loomana–Menchoffa 8AM bez zmiany. Blob 82335b419a849c91613bae086a7d007a291f69df, raport audits/complex_analysis_i/2026-12-09-AZ1-12-repair-audit-01.md, statyka 22 etykiet, 19 dowodów, 51 odsyłaczy. Audyt naprawczy zakończony; pierwsza czysta stabilizacja 0/2. Bez aktywacji, CI szkicu i formalnych awansów. Następnie pierwsza stabilizacja.

### 09.12.2026 — AZ1-12, pierwsza czysta stabilizacja
PASS 1/2, R3 21/21, S3 21/21, 19/19 dowodów. Źródło bez zmian (82335b419a849c91613bae086a7d007a291f69df). Ponowny pełny odczyt i weryfikacja metody Loomana–Menchoffa ze źródłem Narasimhana §1.6. 32/32 kwalifikowanych wystąpień (31 celów, 16 plików), 19/19 lokalnych, 22 unikatowe etykiety, środowiska zbilansowane. Raport audits/complex_analysis_i/2026-12-09-AZ1-12-stabilization-01.md. Bez wykonawczego resolvera, kompilacji, formalnych awansów i zmian ITER6. Następnie druga czysta stabilizacja.

### 09.12.2026 — AZ1-12, druga czysta stabilizacja
PASS 2/2, R3 21/21, S3 21/21, 19/19 dowodów; źródło bez zmian (82335b419a849c91613bae086a7d007a291f69df). Odczyt styków DT-07/01, RTPC-03, PDE-07, GT-11 i AZ1-06; przypadki brzegowe LM oraz lokalna dokładność zweryfikowane. 22 unikatowe etykiety, 19 odsyłaczy lokalnych, 32 kwalifikowane wystąpienia, wcześniejsza weryfikacja celów zachowana. Raport audits/complex_analysis_i/2026-12-09-AZ1-12-stabilization-02.md. Bez kompilacji, aktywacji, formalnych awansów i zmian ITER6. Następnie sceptyczny odbiór 2+1.

### 09.12.2026 — AZ1-12, sceptyczny odbiór i przygotowanie integracji
Lokalne 2+1 PASS, R3 21/21, S3 21/21, dowody 19/19. Brak zmian TeX (82335b419a849c91613bae086a7d007a291f69df), brak samodzielnych przykładów. Statyka 22 etykiety, 32 kwalifikowane wystąpienia (31 celów), 19 lokalnych, 23 pliki sprawdzone pod kątem kolizji i bezpośrednich odsyłaczy powrotnych. Raport audits/complex_analysis_i/2026-12-09-AZ1-12-skeptical-01.md. Kandydat testu docs/pl/complex_analysis_materials/az1-integration/test_complex_analysis_i_ch12.py.in, blob 9b6a9972f8f8ad8002e7f4a487fd4ec607fe2349, raport audits/complex_analysis_i/2026-12-09-AZ1-12-integration-preparation-01.md; pozycja drukowana 11, stabilny AZ1-12. Bez aktywacji, wykonania testów, formalnych E3/DG-01 i zmian ITER6. Następnie aktywacja i CI.

### 09.12.2026 — AZ1-12, aktywacja
Aktywny na gałęzi kandydackiej jako rozdział drukowany 11, dokładny blob 82335b419a849c91613bae086a7d007a291f69df, test 9b6a9972f8f8ad8002e7f4a487fd4ec607fe2349. Książka i katalog 11 wejść, poprzednie 10 bez zmian. CI rozszerzone bez usuwania poprzednich kontroli, lokalne wpisy kandydackie uzgodnione. Raport audits/complex_analysis_i/2026-12-09-AZ1-12-activation-01.md. CI/PDF i formalne odbiory otwarte, bez zmian ITER6. Następnie odbiór techniczny i AZ1-13.

### 09.12.2026 — AZ1-13, przegląd materiałowy
Rozliczono §11 Błockiego, s. 29–31 (tw. 11.1–11.3) oraz AM2-08/09/11, AZ1-05/07/08/09/11. Cztery sekcje: pierścień zbieżności, istnienie rozwinięcia przez globalny wzór Cauchy'ego, jednoznaczność i oszacowania, różniczkowanie i pierwotna. W dowodzie używać wyłącznie wewnętrznych promieni; rozróżnić przypadki r=0, R=∞ i r≥R. Wzory na współczynniki bez powtarzania teorii AM II. Klasyfikacja osobliwości AZ1-14, residua AZ1-16. Raport audits/complex_analysis_i/2026-12-09-AZ1-13-material-review-01.md. Przydział drafts/pl/complex_analysis_i/13-szeregi-laurenta.tex; tworzenie 0/4, pełne archiwa otwarte. CI AZ1-12: 11/11 zestawów testów PASS, kompilacja w toku przy sprawdzeniu. Bez zmian ITER6. Następnie tworzenie sekcji 1–2.

### 09.12.2026 — AZ1-12, odbiór techniczny i kosmetyczna korekta
CI 48359305475 PASS, 11/11 zestawów testów, artefakt 16310398846, PDF 109 stron, stabilne AUX/TOC, 242/242 odsyłacze. Rysunek 3.2 naprawiony; odbiór wcześniejszych 10 rozdziałów PASS. Jedno ostrzeżenie 0,58522 pt w AZ1-12, dodano wyłącznie przerwę akapitową przed warunkiem R∩E=∅, treść po normalizacji białych znaków identyczna. Blob 360ad0e9d427630fa55ae1cd3c04f2f97b3b87c2, raport audits/complex_analysis_i/2026-12-09-AZ1-12-technical-review-01.md. Ponowny odbiór techniczny AZ1-12 otwarty. Bez powtarzania 2+1, formalnych awansów i zmian ITER6. Następnie tworzenie AZ1-13 sekcji 1–2.

### 09.12.2026 — AZ1-13, szkic sekcji 1–2
Tworzenie 2/4. Definicje pierścienia i szeregu Laurenta, promienie zbieżności, zbieżność normalna, wzór pierścieniowy i niezależność całek, twierdzenie Laurenta z pełnym dowodem i oszacowaniem współczynników. Blob d7b38dfd36f29fedef6d3fd28dc8e17b98002c98, raport audits/complex_analysis_i/2026-12-09-AZ1-13-draft-01.md, statyka 7 etykiet, 4 dowodów i 13 odsyłaczy. Bez aktywacji, audytów formalnych i zmian ITER6. Następnie sekcje 3–4.

### 09.12.2026 — AZ1-13, szkic sekcji 3–4
Tworzenie 4/4. Jednoznaczność współczynników przez całkowanie po okręgu, rozkład regularny/osobliwy z warunkiem granicy zero w nieskończoności (jednoznaczność przez Liouville'a), znikanie współczynników dla ograniczonych funkcji, różniczkowanie, całkowanie po drodze oraz kryterium pierwotnej a_{-1}=0 z lokalną poprawką logarytmiczną. Blob 5578276bd1e5adbc68f30c84b08a3f9a1c3048be, commit 562044b0365dfac3f0f8a46435978112cc3c99a1. Statyka: 4 sekcje, 13 unikatowych etykiet, 10 dowodów, 14 kwalifikowanych wystąpień, lokalne cele istnieją, środowiska zbilansowane. Bez aktywacji, wykonawczego resolvera, kompilacji i formalnych awansów; ITER6 bez zmian. Następnie przykłady i audyt naprawczy R3/S3.

### 09.12.2026 — AZ1-13, przykłady i pierwsze punktowe naprawy
Dodano 4 przykłady: trzy pierścienie funkcji 1/((z-1)(z-2)), exp(1/z), całki i pierwotna na trzech pierścieniach, pochodna exp(1/z). Rachunki sprawdzone przy tworzeniu, bez formalnego odbioru E3. Commit 35ef64300fad0973151f09e8f8607309969177f4; kontrola strukturalna 4 sekcje, 17 unikatowych etykiet, 10 dowodów, 4 przykłady, 16 lokalnych odsyłaczy z celami, 14 kwalifikowanych, środowiska zbilansowane. Następnie doprecyzowano holomorficzność F przed zastosowaniem twierdzenia o różniczkowaniu, uzgodniono L(γ) z AZ1-05 i sprawdzono hipotezy odsyłacza AZ1-11. Aktualny blob b4779a759ed6089bd64048a6ba5557f5da7a47ff, commit 64e054e331a26f42c6e18a6a5abb4584a70ac59f. Pełny audyt naprawczy, stabilizacje i odbiór techniczny otwarte; bez zmian ITER6 i aktywacji.

### 09.12.2026 — AZ1-13, pełny odczyt naprawczy R3/S3
Odczyt 4/4 sekcji, 12 etykietowanych jednostek teorii, 10 dowodów, 4 przykładów i tekstu ciągłego. 30 ukierunkowanych zastąpień, dodatkowo usunięto zbędną konwencję. Uzupełniono jednoznaczność już na pojedynczym okręgu przy jednostajnej zbieżności obu części, zgodność z Taylorem i lokalną pierwotną z logarytmem; typy, dziedziny, zakresy i odsyłacze doprecyzowane. Blob 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85, commit 009f4a5ad58c71f68124e4891db636a41d0f4b68. 17 etykiet zachowanych, 16 lokalnych i 21 kwalifikowanych wystąpień, statyka PASS. Raport audits/complex_analysis_i/2026-12-09-AZ1-13-repair-01.md. Bez stabilizacji, aktywacji, wykonawczego resolvera, CI/PDF, formalnych awansów i zmian ITER6. Następnie pierwsza czysta stabilizacja teorii oraz przykładów.

### 09.12.2026 — AZ1-13, pierwsza czysta stabilizacja
Teoria 12/12, dowody 10/10, przykłady 4/4 po pierwszym odczycie; R3/S3 bez nowych usterek wymagających zmian. Źródło niezmienione: 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85. Statyka PASS: 17 etykiet, 16 lokalnych i 21 kwalifikowanych wystąpień (13 celów potwierdzonych w 6 odczytanych źródłach); dla AZ1-09 i AM2-11 użyto udokumentowanych blobów, aktualna zgodność z ITER6 pozostaje otwarta. Raport audits/complex_analysis_i/2026-12-09-AZ1-13-stabilization-01.md. Bez aktywacji, wykonawczego resolvera, CI/PDF, pełnych archiwów, formalnych awansów i zmian ITER6. Następnie druga niezależna stabilizacja teorii i sceptyczny odbiór przykładów.

### 09.12.2026 — AZ1-13, druga stabilizacja teorii i sceptyczny odbiór przykładów
Teoria 12/12, dowody 10/10 po 2/2; przykłady 4/4 po 1+1. R3/S3 bez nowych usterek, źródło niezmienione 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85. Sprawdzono przypadki równych promieni, znaki wzoru pierścieniowego, normalną zbieżność i kryterium pierwotnej. Rachunki przykładów sprawdzono niezależnie analitycznie, uzupełniająco przez SymPy i kwadraturę trzech okręgów (nie jako dowód). Statyka 17 etykiet, 16 lokalnych i 21 kwalifikowanych wystąpień PASS. Raporty audits/complex_analysis_i/2026-12-09-AZ1-13-stabilization-02.md oraz audits/complex_analysis_i/2026-12-09-AZ1-13-examples-skeptical-01.md. Aktualne uzgodnienie zależności AM2-11/AZ1-09, sceptyczny odbiór teorii, pełne archiwa, wykonawczy resolver, CI/PDF i formalne awanse otwarte. Bez aktywacji i zmian ITER6. Następnie sceptyczny odbiór teorii 2+1 oraz przygotowanie integracji.

### 09.12.2026 — AZ1-13, sceptyczny odbiór teorii i przygotowanie integracji
Lokalne 2+1 PASS: 12/12 jednostek teorii, 10/10 dowodów, R3/S3 bez nowych usterek; przykłady 4/4 po wcześniejszym 1+1. TeX niezmieniony 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85. Aktualne 12 plików sprawdzonych, 13/13 kwalifikowanych celów (21 wystąpień), 16 lokalnych, 17 unikatowych etykiet, brak kolizji i bezpośrednich odsyłaczy powrotnych. AM2-11 identyczny na ITER6, AZ1-09 zgodny na gałęzi AZ I. Kandydat testu docs/pl/complex_analysis_materials/az1-integration/test_complex_analysis_i_ch13.py.in, commit 2f4f2c5d2c2766509e32ae8bb33c5533c2e913f5. Raport audits/complex_analysis_i/2026-12-09-AZ1-13-skeptical-01.md. Pozycja drukowana 12, stabilny AZ1-13. Bez aktywacji, wykonania testu, pełnych archiwów, formalnych E3/DG-01 i zmian ITER6. Następnie aktywacja i odbiór techniczny.

### 09.12.2026 — AZ1-13, aktywacja
Aktywny na gałęzi AZ I jako rozdział drukowany 12, stabilny ID AZ1-13, dokładny blob 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85, test 76e4a96e75089670b3c6821a0ca99c8fe439fb53. Książka i katalog 12 wejść; poprzednie 11 bez zmian. CI rozszerzone, kandydat rejestrów uzupełniony bez awansów. Raport audits/complex_analysis_i/2026-12-09-AZ1-13-activation-01.md. CI/PDF, pełne archiwa, centralne rejestry i uzgodnienie nowszego AZ1-12 otwarte. Bez zmian ITER6. Następnie odczyt CI i przegląd materiałowy AZ1-14.

### 09.12.2026 — AZ1-14, przegląd materiałowy
Rozliczono §12 Błockiego (s. 31–34, tw. 12.1–3) oraz aktualne AZ1-01/06/08/09/10/13. Cztery sekcje: definicja i klasyfikacja Laurenta, usuwalność, bieguny, osobliwości istotne i Casorati–Weierstrass wraz z charakterystyką granic sferycznych. Rachunek rzędów, nieskończoność i funkcje meromorficzne pozostają AZ1-15; residua AZ1-16; Picard AZ1-39. Ćwiczenie L² odnotowano bez włączania. Raport audits/complex_analysis_i/2026-12-09-AZ1-14-material-review-01.md. Przydział drafts/pl/complex_analysis_i/14-osobliwosci-izolowane.tex, tworzenie 0/4. CI AZ1-13 48374083307: 12/12 zestawów testów i shared-listings PASS, kompilacja jeszcze nieodebrana. Bez aktywacji, pełnych archiwów, formalnych awansów i zmian ITER6. Następnie tworzenie sekcji 1–2.

### 09.12.2026 — AZ1-14, szkic sekcji 1–2
Dodano definicję osobliwości izolowanej, klasyfikację przez część osobliwą Laurenta, niezmienniczość po zmniejszeniu promienia i twierdzenie Riemanna (5 warunków równoważnych, także (z-c)f(z)→0). Dwa dowody usuwalności: przez Laurent i niezależnie przez Goursata z punktem wyjątkowym i Morerę zastosowane do ciągłego przedłużenia (z-c)f(z), następnie podzielenie szeregu Taylora. Hipotezy odsyłaczy sprawdzone w aktualnych AZ1-06/08/09/13. Tworzenie 2/4, 5 etykiet, 3 dowody, 2 lokalne i 9 kwalifikowanych wystąpień, statyka szkicu PASS. Źródło drafts/pl/complex_analysis_i/14-osobliwosci-izolowane.tex, blob a8aa16f75168f03c58d247cdaa67b23381db81de, commit 3cf7613966cda12c62cb81702102fb9497d273dd. Bez aktywacji, audytów stabilizacyjnych, formalnych awansów i zmian ITER6. Następnie sekcje 3–4.

### 09.12.2026 — AZ1-14, szkic sekcji 3–4
Dopisano charakterystykę bieguna ustalonego rzędu (4 warunki równoważne), kryterium granicy modułu +∞, twierdzenie Casoratiego–Weierstrassa z odwrotnością, klasyfikację przez granice sferyczne oraz charakterystykę wszystkich wartości skupienia przy osobliwości istotnej. Dowody korzystają z AZ1-09/13 i twierdzenia Riemanna, bez teorii residuów, rachunku rzędów i Picarda. Tworzenie teorii 4/4; sekcje 1–2 niezmienione. Statyka szkicu PASS: 10 unikatowych etykiet, 8 dowodów, 20 lokalnych odsyłaczy z celami i 16 kwalifikowanych wystąpień (12 różnych celów), poprawne zagnieżdżenie środowisk. Blob a0a93a6c39c766a3df990d97473e863b178525e2, commit 90bf39f5c14ca0c7d6631748e2fc49f1be385afd. CI AZ1-13 48374083307 zakończony success, artefakt 16320351452 dostępny dla e42e7b6a302becdcc42feed36a656d849bc689c4; odbiór wizualny PDF jeszcze otwarty. Bez aktywacji AZ1-14, audytów stabilizacyjnych, formalnych awansów i zmian ITER6. Następnie przykłady klasyfikacji, a potem pełny audyt naprawczy R3/S3.

### 09.12.2026 — AZ1-14, przykłady i pełny odczyt naprawczy
Dodano 4 przykłady: (exp z-1-z)/z², biegun rzędu 3 po skróceniu, exp(1/z) z pomijaną wartością 0, sin(1/z) nieograniczona lecz bez granicy modułu +∞. Commit 7879a5af6d880248a7b56faa7b68f2dffd495ec7. Odczyt wszystkich 4 sekcji, 9 jednostek teorii, 8 dowodów, 4 przykładów i tekstu ciągłego, 18 lokalnych poprawek R3/S3: konteksty, jawny szereg Taylora, przesunięcie indeksu przy biegunie, odsyłacze i dziedziny. Blob 83e42709cd35b5bf7ae58f3d12383da12ad61dbe, commit 8714b0c11c82be100a9c50a58c03ac4c5884b53c. Statyka PASS: 14 etykiet, 27 lokalnych i 22 kwalifikowane wystąpienia, 18/18 różnych kwalifikowanych celów potwierdzonych w aktualnych 7 źródłach. Raport audits/complex_analysis_i/2026-12-09-AZ1-14-repair-01.md. Bez stabilizacji, aktywacji, wykonawczego resolvera, CI/PDF, pełnych archiwów, formalnych awansów i zmian ITER6. Następnie pierwsza czysta stabilizacja teorii i przykładów.

### 09.12.2026 — AZ1-14, pierwsza czysta stabilizacja
Teoria 9/9, dowody 8/8, przykłady 4/4 po pierwszym odczycie; R3/S3 bez nowych usterek wymagających zmian. Źródło niezmienione 83e42709cd35b5bf7ae58f3d12383da12ad61dbe. Statyka PASS: 14 etykiet, 27 lokalnych i 22 kwalifikowane wystąpienia, 18/18 celów w aktualnych 7 źródłach, brak kolizji z tymi źródłami i bezpośrednich kwalifikowanych odsyłaczy powrotnych AZ1-14. Raport audits/complex_analysis_i/2026-12-09-AZ1-14-stabilization-01.md. Bez aktywacji, wykonawczego resolvera, pełnych archiwów, CI/PDF, formalnych awansów i zmian ITER6. Następnie druga niezależna stabilizacja teorii i sceptyczny odbiór przykładów.

### 09.12.2026 — AZ1-14, druga stabilizacja teorii i sceptyczny odbiór przykładów
Teoria 9/9, dowody 8/8 po 2/2; przykłady 4/4 po 1+1. R3/S3 bez nowych usterek wymagających zmian, źródło niezmienione 83e42709cd35b5bf7ae58f3d12383da12ad61dbe. Niezależnie sprawdzono przypadki graniczne warunków usuwalności i rzędu bieguna, kwantyfikatory Casoratiego–Weierstrassa, granice sferyczne oraz ciągi realizujące wartości skupienia. Rachunki przykładów analitycznie i pomocniczo przez SymPy. Statyka PASS: 14 etykiet, 27 lokalnych i 22 kwalifikowane wystąpienia. Raporty audits/complex_analysis_i/2026-12-09-AZ1-14-stabilization-02.md oraz audits/complex_analysis_i/2026-12-09-AZ1-14-examples-skeptical-01.md. Bez aktywacji, wykonawczego resolvera, pełnych archiwów, formalnych E3/DG-01, CI/PDF i zmian ITER6. Następnie sceptyczny odbiór teorii 2+1 oraz przygotowanie integracji AZ1-14.

### 09.12.2026 — AZ1-14, sceptyczny odbiór teorii i przygotowanie integracji
Lokalne 2+1 PASS: 9/9 jednostek teorii, 8/8 dowodów, R3/S3 bez nowych usterek; przykłady 4/4 po wcześniejszym 1+1. TeX niezmieniony 83e42709cd35b5bf7ae58f3d12383da12ad61dbe. Odczyt wszystkich 12 aktywnych rozdziałów AZ I: 18/18 kwalifikowanych celów (22 wystąpienia), 27 lokalnych, 14 unikatowych etykiet, brak kolizji z wcześniejszymi rozdziałami i bezpośrednich kwalifikowanych odsyłaczy powrotnych AZ1-14. Kandydat testu docs/pl/complex_analysis_materials/az1-integration/test_complex_analysis_i_ch14.py.in, commit 4b7a6141f62d7c9179c0e74781c8cfc29f5cd236. Raport audits/complex_analysis_i/2026-12-09-AZ1-14-skeptical-01.md. Pozycja drukowana 13, stabilny AZ1-14. Bez aktywacji, wykonania testu, pełnych archiwów, formalnych E3/DG-01 i zmian ITER6. Następnie aktywacja i odbiór techniczny.

### 09.12.2026 — AZ1-14, aktywacja
Aktywny na gałęzi AZ I jako rozdział drukowany 13, stabilny ID AZ1-14, dokładny blob 83e42709cd35b5bf7ae58f3d12383da12ad61dbe, test 30568ebdaeb34a4e269d320f6c4e94b64c605abb. Książka i katalog 13 wejść; poprzednie 12 bez zmian. CI rozszerzone, kandydat rejestrów uzupełniony bez awansów. Raport audits/complex_analysis_i/2026-12-09-AZ1-14-activation-01.md. CI/PDF, pełne archiwa, centralne rejestry i uzgodnienie zaległych odbiorów AZ1-12/13 otwarte. Bez zmian ITER6. Następnie odczyt CI i przegląd materiałowy AZ1-15.

### 09.12.2026 — AZ1-15, przegląd materiałowy
Rozliczono §12 Błockiego (drukowane s. 32–34, trzy obejrzane strony) oraz aktualne AZ1-01/02/03/09/10/13/14. Cztery sekcje: funkcje meromorficzne i dwie karty sfery, rzędy i działania, osobliwości w nieskończoności, funkcje wymierne i charakterystyka holomorficznych odwzorowań sfery w sferę. Globalny iloraz funkcji holomorficznych pozostaje AZ1-36, residua AZ1-16, zasada argumentu AZ1-17, ogólne powierzchnie Riemanna AZ1-51. Raport audits/complex_analysis_i/2026-12-09-AZ1-15-material-review-01.md. Przydział drafts/pl/complex_analysis_i/15-funkcje-meromorficzne.tex, tworzenie 0/4. CI AZ1-14 48380077489 success dla 43a0d40fe4cc73dd48791b4441eb0ff4898269db, odbiór wizualny PDF i formalne rejestry otwarte. Pełne archiwa nadal otwarte. Bez aktywacji i zmian ITER6. Następnie tworzenie sekcji 1–2.

### 09.12.2026 — AZ1-15, szkic sekcji 1–2
Dopisano standardowe karty sfery i zgodność przejść, holomorficzność odwzorowań sferycznych, definicję meromorficzności, zasadę identyczności dla odwzorowań do sfery, trzy równoważne charakterystyki w płaszczyźnie (odwzorowanie sferyczne, dyskretny zbiór biegunów, lokalne ilorazy), lokalną faktoryzację z całkowitym wykładnikiem, definicję rzędu, ciało M(U), rachunek rzędów i pochodną. Jawna konwencja ord_c 0=+∞ tylko w nierównościach, działania przez jednoznaczne przedłużenia bez arytmetyki punktu ∞. Tworzenie 2/4, 12 etykiet, 7 dowodów, 10 lokalnych i 13 kwalifikowanych wystąpień (8/8 celów sprawdzonych), poprawne zagnieżdżenie środowisk. Źródło drafts/pl/complex_analysis_i/15-funkcje-meromorficzne.tex, blob 1e570ad86b575c204d58320c2f19d8370f6e5c49, commit 2190b0c4332b78fd436f3009b667de6dcab15467. Szkic, bez pełnego audytu R3/S3, aktywacji, formalnych awansów, CI/PDF i zmian ITER6. Następnie sekcje 3–4: osobliwości w nieskończoności i funkcje wymierne.

### 09.12.2026 — AZ1-15, szkic sekcji 3–4
Dopisano klasyfikację osobliwości w ∞ przez inwersję i odwrócenie indeksów Laurenta, warunki granic i przedłużenia meromorficznego, charakterystykę funkcji całkowitych (stałe, wielomiany, funkcje niewielomianowe), istnienie i jednoznaczność przedłużenia funkcji wymiernej, wzory na rzędy w C i ∞, twierdzenie o wymierności funkcji meromorficznych na sferze oraz bilans rzędów. Dowód wymierności przez skończoność biegunów, usunięcie ich wielomianem Q i charakterystykę wielomianów, bez residuów i zasady argumentu. Tworzenie teorii 4/4; sekcje 1–2 niezmienione. Statyka PASS: 19 unikatowych etykiet, 12 dowodów, 28 lokalnych i 24 kwalifikowane wystąpienia (17/17 różnych celów w aktualnych źródłach), poprawne zagnieżdżenie środowisk. Blob 123ff7749b0cb7599811017fa01ed6754ccc7c3f, commit 087d332e75b7fc7f848559b83c1d7119f3f36807. Bez aktywacji, pełnych archiwów, audytu naprawczego R3/S3, stabilizacji, formalnych awansów, CI/PDF i zmian ITER6. Następnie przykłady, a potem pełny audyt naprawczy.

### 09.12.2026 — AZ1-15, przykłady i pełny odczyt naprawczy
Dodano 6 przykładów: wspólne zera licznika i mianownika, rachunek rzędów, pochodne, trzy typy osobliwości w ∞, nieograniczony zbiór biegunów tangensa oraz bilans rzędów po skróceniu. Odczyt wszystkich 4 sekcji, 18 jednostek teorii, 12 dowodów, 6 przykładów; 24 lokalne poprawki R3/S3, w tym warunek F≠0 przy skończoności zer na zwartych, konteksty kart i oznaczeń E_R,W_R, utożsamienie M(sfera) z ciałem ilorazów wielomianów. Blob 5c044019f5c8e6e082d2ce3eae4dd53bbf3cafb0, commit 4e30c72c7568e579904d608a7110166e6f24ed52. Statyka PASS: 25 etykiet, 32 lokalne i 29 kwalifikowanych wystąpień, 21/21 różnych celów w 7 aktualnych źródłach. Raport audits/complex_analysis_i/2026-12-09-AZ1-15-repair-01.md. Bez stabilizacji, aktywacji, wykonawczego resolvera, pełnych archiwów, formalnych E3/DG-01, CI/PDF i zmian ITER6. Następnie pierwsza czysta stabilizacja teorii i przykładów.

### 09.12.2026 — AZ1-15, korekta terminologiczna
Zgodnie z dyspozycją autora: ang. chart = mapa (nie karta); transition map = zmiana współrzędnych. Stosować tę terminologię również w dalszych rozdziałach AZ I. W całym szkicu AZ1-15 zastąpiono 25 wystąpień odmienionych form słowa karta; nie pozostało żadne. Bez zmian matematycznych, wszystkie etykiety i odsyłacze zachowane. Commit b1930d484d2531a6b5ad2202ade8c659730ecc91, aktualny blob 82cda5deec76e7bfd3abb77f18cb5da41799bdf0. Raport odczytu naprawczego zachowuje historyczny blob; pierwszą stabilizację przeprowadzić na aktualnym. Bez aktywacji i zmian ITER6. Globalna kontrola terminologii poza AZ1-15 pozostaje otwarta.
