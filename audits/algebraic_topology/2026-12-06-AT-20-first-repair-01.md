# AT-20 — pierwszy audyt naprawczy, część 1 (2026-12-06)

Zakres przejęty do kontynuacji zgodnie z końcowym zaleceniem raportu AT-19 technical-acceptance-partial; nie znaleziono odrębnego planu lokalnego AT (poprzedni raport również to odnotował). Inne rozdziały pozostawiono bez zmian. AGENTS.md blob 472460113e65b28112545de63ea33256870b55a6; odczytano standardy DG-01, E3, terminologię, standardy CI, plan globalny, katalog i rejestry.

Źródło przed naprawą 2a83fccf9f7740d1443e908d8cb8212d8f9f01b3; po naprawie bf7cfb1955e0f4fab8eb20a0656e3aafb5c76ac8, commit 6facb1216da2bacc5959017233298a873bc95d0c.

## Zakres naprawiony
- Równanie energii i punkty graniczne: definicja zbiorów granicznych w dowodzie, niezmienniczość przez przesunięcie ciągu czasów i jawny argument ze zwartości dla zbieżności.
- Ograniczenie czasu: miara zbioru czasów, obcięcie do przedziału skończonego, równanie energii i przejście przez zbieżność monotoniczną.
- Istniejący przykład przepływu na torusie: zamieniono błędne utożsamienie domknięć rozmaitości stabilnych i niestabilnych. Stabilne v=0 i u=0, niestabilne u=pi i v=pi. Uzasadnienie monotoniczności i granic współrzędnych; skorygowano odpowiadające kolory w istniejącym listingu. Nie dodano nowych przykładów.
- Zwartość z dokładnością do łamania: wyodrębnienie podciągów czasów, wykazanie ograniczenia wartości punktów granicznych przez sąsiednie poziomy, oraz rozstrzygnięcie przypadku różnych punktów o tej samej wartości krytycznej. Przejście między rozłącznymi otoczeniami wymaga spadku energii co najmniej m*d; wybór dostatecznie długich ustalonych odcinków granicznych daje sprzeczność. Jawnie połączono klasy i ustalono oba końce przez lokalne sfery.

## Kontrole i niepokryty zakres
Źródłowa kontrola par środowisk: PASS; zachowano 12 etykiet i liczbę odsyłaczy (porównanie przed zapisem). W źródle 8 dowodów, 1 jawny przykład oraz rachunki i listing inline. Naprawiono zakres pierwszych sekcji; pozostałe jednostki jedynie wstępnie odczytane, bez zaliczenia. Szczególnie do sprawdzenia: wniosek o skończoności, lemat Lapunowa i przypadek zerowego wymiaru, operator Greena, hipotezy i status warunkowego twierdzenia o sklejaniu, źródło twierdzenia analitycznego, orientacje i rachunek znaków w przykładzie płaskiego torusa, zależności AT-18/DG-18, wykonanie wykresu. Nie przypisano żadnego czystego odczytu. CI i PDF nie zweryfikowano. Odbiór E3/DG-01 otwarty; stabilizacja 0/2. Brak lokalnego checkoutu i pełnej kontroli narzędzi CI.

Następnie: kontynuacja pierwszego audytu naprawczego AT-20 od wniosku o skończoności do operatora Greena, następnie sklejanie i orientacje. Nie otwierać ponownie zamkniętego 2+1 AT-19 bez zmiany jego zależności; techniczne bramki pozostają otwarte.
