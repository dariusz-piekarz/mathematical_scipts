# AZ I — świeży kandydat centralny

13.12.2026. Baza ITER6 b47b42a8b0c355ce1f4ae0807078955d5bfbac81, drzewo c0442f5943318a6a2ec1075c0ba0aabc09e30479. Źródło lokalne 4464cf9cc1fad2c7545b73e0989e438f362168c0, drzewo 0b6ad507ae522e918d01dcb60da4df79d3e87b20. Porównanie całych nieuciętych drzew: 534 ścieżki zakresu AZ I, 3 istniejące identyczne, 531 nowych, zero kolizji ścieżek zakresu. Gałąź lokalna 604 commity naprzód, 2738 wstecz wobec przypiętej bazy; nie scalano starej gałęzi w całości.

Przeniesiono 527 niezmienionych blobów zakresu AZ I, 28 aktywnych rozdziałów bajtowo identycznych z odebranym kandydatem. Trzy lokalne pliki (plan, kandydat, workflow) rozszerzono tylko o centralny etap; nie przeniesiono historycznego requestu CI wskazującego nieaktualną migawkę. Zachowano archiwa, raporty i szkice jako ślady historii, nie jako dodatkowe aktywne źródła. Nie zmieniono żadnego rozdziału poza AZ I.

Pięć katalogów/rejestrów: dodany tylko wiersz complex_analysis_i z 28 rozdziałami w kolejności drukowanej, wcześniejsze wpisy bez zmian, formalne statusy nie awansowane automatycznie. W bieżących plikach aplikacji dodano tylko mapowanie AZ1 w parserze (2 wpisy), generatorze i teście synchronizacji preambuł; zachowano aktualne pozostałe zmiany ITER6. W aliasach zaproponowano 21 kwalifikowanych migracji AM2-12 → AZ1-03, z zachowaniem etykiet. Wszystkie 21 istnieje w historycznym archiwum 521e6759d66da03ec403c7adf3875abc88ba1a58 oraz AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; żaden klucz nie ma obecnie właściciela AM2-12 ani konfliktu z istniejącą konfiguracją. Wymaga produkcyjnego resolvera i kontroli importerów; brak automatycznego PASS. Nowy wyzwalacz PR dedykowanego CI utrzymuje wszystkie 28 zestawów, trzy przebiegi i bramki.

AZ1-24: źródło a0473e57cee7ab3d64278ef11914cdaf242cf7de, odbiór lokalny CI/PDF 49038164734/16644250522, 35/35 dowodów, 45/45 jednostek; nie powtarzać audytów. Zależności zewnętrzne na świeżej przypiętej bazie:
- ME-20: 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c (identyczny)
- ME-12: f19810777ce1c0780a1ccb53636b76199a9ffa0f (identyczny)
- ME-22: cc46a9d4b50bf67e0ebc5fe7581157a88255287f (identyczny)
- ME-08: f3b6b0a687891c507585dabd9738ef8acad83c7b (identyczny)
- AM2-12: 4c045857c6b12f5ae86d896cf9a75e273532003b (poprzednio c846bf7f73a59bfed77b980705875842e55d5fc4)
- ME-21: 87a497048f3ffde0bffb4898d00dfe6e92eb80be (identyczny)
- PDE-19: aaebb2a942633c56d5a512aa5b02dc2726b119a6 (identyczny)
- PDE-09: 30091fad12a19e8bc03c3067f84f30c847e43dfe (identyczny)
- DT-01: 4ffef9134b31be75daf4d26c07d4baf70ab90448 (identyczny)
- FA-13: a929412e3ed8784163d6fd3101c468d518a836a3 (identyczny)
AM2-12 ma wcześniej udokumentowaną zgodność kontraktu używanego twierdzenia Stone'a–Weierstrassa; pozostałe różnice, jeżeli wystąpią, rozliczyć wyłącznie w rzeczywistych stykach. Żadnego automatycznego PASS na nowej migawce.

Pozostaje jeden centralny odbiór PR: produkcyjny resolver i regresje, dedykowany CI z aktualnym parserem i zależnościami, formalizacja rejestrów na istniejących dowodach, pełna historia archiwalna/importerzy, polityka manifestu i uzgodnienie lokalnych decyzji metrycznych bez nadpisywania aktualnego standardu. Nie powtarzać odebranej matematyki. Nie zmieniono ITER6.
