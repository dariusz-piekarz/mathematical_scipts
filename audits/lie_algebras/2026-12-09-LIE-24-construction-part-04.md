# LIE-24 — tworzenie grupy 4 (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex`, commit 4227c06f8f6ba97b49c125a918c21ff4b2f19c2c, blob 7a859e804cfba15c486c40e20dfc1422ec58b117. Grupy 1–3 zachowane bez zmian merytorycznych. Ukończono 4/5 grup.

## Nowy materiał

- Rekurencyjne nawiasowanie Lyndona b(w), istnienie i jednoznaczność dzięki krótszym czynnikom standardowego rozkładu.
- Trójkątne rozwinięcie b(w) w bazie słownej T(V), jawne wymnożenie obu iloczynów, zachowanie wielostopnia, współczynnik 1 przy w, pozostałe słowa większe od w; uwzględniono charakterystykę dwa. Niezależność przez najmniejszy indeks słowny w skończonym nośniku.
- Uporządkowane iloczyny P_w z faktoryzacji Chen–Fox–Lyndon. Trójkątność przez pierwszy zmieniony czynnik o tej samej długości; rozpinanie przez indukcję zstępującą w skończonej składowej tensorowej, niezależność przez najmniejszy niezerowy współczynnik. Puste słowo daje jedynkę.
- Baza Lyndona L(V): uzupełnianie do bazy osobno w skończenie wymiarowych składowych L_n(V), porządek PBW odwrócony na części Lyndona i dowolna ustalona kolejność pozostałych elementów według stopni i pozycji. PBW i izomorfizm U(L(V))→T(V) dają sprzeczność przy dowolnym dodatkowym wektorze. Bazy składowych wielostopnia i długości przez jednorodność i niezależność. Bez wzoru Witta i bez kołowej zależności.

## R3/S3 przy pisaniu, bez odrębnego odbioru

Jawne K, V, X, W(X), L(V), T(V), b, P_w, współczynniki, indeksy, wielostopnie, uzupełnienia C_n, porządek na B i odwzorowania obwiedni. Skończoność alfabetu potrzebna do zstępującej indukcji i skończoności składowych; dowolne ciało, puste X, stopień zero, puste rodziny. Nie przenoszono porządku leksykograficznego na dowolne kombinacje liniowe. Nie dodano przykładów.

## Kontrola źródła i zależności

Sześć dotychczasowych bezpośrednich zależności zgodnych z poprzednim odczytem. Dodatkowo odczytano AL-01 `chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex`, blob c23cdc57f12d5737669fab1ef4cbd558e4bd9424, thm:lin-uzupelnianie-skonczone; hipoteza skończonego rozpinania spełniona osobno w każdym L_n(V). Odczytano ponownie twierdzenie lie:thm:pbw na zgodnym blobie LIE-18: wymaga liniowego porządku bazy, nie dobrego porządku.

Kontrola statyczna źródła: 29 różnych etykiet, 16 dowodów, 44 wystąpienia ref, 28 różnych celów (16 zewnętrznych znalezionych w odczytanych źródłach, 12 lokalnych), zrównoważony stos środowisk. Pełny resolver i skan archiwów, walidator matematyczny, CI/PDF/P2, DK-01 i formalne odbiory otwarte. Bez aktywacji i zmian rejestrów produkcyjnych oraz manifestów.

Następnie grupa 5 — formalna tożsamość iloczynowa, wzór Witta z odwracaniem Möbiusa, przypadki d=0,1 i jednorodne prezentacje. Potem audyt naprawczy całego rozdziału. Integracja LIE-18–23 niezależnie.
