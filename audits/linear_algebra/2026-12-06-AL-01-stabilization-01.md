# AL-01–04 — pierwszy odczyt stabilizacyjny AL-01, 06.12.2026

Kontynuacja 2026-12-06-AL-02-04-example-and-notation-repair.md. AL-01: źródło 4b7321ad2b793b54e511bf42e7a52bebe1c10f03, bez zmian między odczytem linii 1–350 w poprzedniej iteracji a odczytem linii 350–1779 w bieżącej. Pierwszy odczyt 1/2, bez koniecznych poprawek; nie jest to odbiór sceptyczny ani formalny.

## AL-01 — pokrycie
- Początek: aksjomaty, skracanie w grupie przy dowodzie przemienności również w charakterystyce 2, konsekwencje aksjomatów, kryterium podprzestrzeni, przestrzenie współrzędnych, funkcji, wielomianów i ciągów, zmiana ciała, moduł, równania jednorodne i afiniczne (poprzednia iteracja).
- Podprzestrzenie: przecięcie rodziny pustej i niepustej, suma rodziny skierowanej (warunek niepustości), suma dwóch podprzestrzeni, argument minimalnego pokrycia nad ciałem nieskończonym (r=2 oraz r>2), kontrprzykład F2, suma algebraiczna. Dwa schematy TikZ sprawdzono na poziomie źródła i podpisów, nie renderu.
- Przestrzeń rozpięta: suma pusta, minimalność, monotoniczność, idempotencja, rozdzielenie składników sumy bez powtórnego liczenia przecięcia, przykład płaszczyzny.
- Niezależność: indeksy parami różne, nośniki, równoważność jednoznacznego zapisu i kryterium niedależenia do rozpiętości pozostałych, skończony charakter, dołączanie spoza przestrzeni rozpiętej, przypadek powtarzanych wartości, przykłady R2 i F2.
- Skończone bazy: usuwanie generatorów, Steinitz z indukcją po pozycjach oraz r=0/m=0, równość mocy baz, uzupełnianie, kryteria bycia bazą, równoważności skończonej wymiarowości, wymiar podprzestrzeni z przypadkiem zerowym. Bazy standardowe i macierzy, współrzędne w bazach niestandardowych i wielomianowych, zależność od ciała.
- Bazy Hamela: ciągi i wielomiany, łańcuchy niezależnych podzbiorów (w tym łańcuch pusty), dwie konstrukcje Zorna i ich hipotezy, wybór dwóch baz z generatorów, przestrzeń K^(I) oraz liniowość, iniektywność i surjektywność odwzorowania współrzędnych, przypadek I pustego, uwaga o aksjomacie wyboru, charakteryzacje bazy.
- Rekurencja Fibonacciego: domknięcie, dowolne dane początkowe, indukcja jednoznaczności, baza i wymiar 2; podsumowanie zależności.

## Kontrola zmienionych fragmentów AL-02–04
AL-02 ab54587bc9f30cafef8b61d0d73afab87ffd3b8c: sprawdzono trzy poprawione przykłady (suma prostych, parzystość potęg także w charakterystyce 2, iloraz przez stałe). AL-03 738c2db95e6006ea7e1007e46ef70e70fc141298: sprawdzono rachunek liniowości trzech współrzędnych i oba rozkłady dla projekcji. AL-04 fb0ed0ff3289ea5f789f2893a9345be9cd05b845: sprawdzono objaśnienie transpozycji w definicji iloczynu macierzy przez kolumnę, w tym pustą sumę n=0. Bez dalszych zmian w tych fragmentach. Nie zaliczono całych odczytów stabilizacyjnych AL-02–04: pełna kontrola zależności i nieformalnych rachunków nadal otwarta.

## Kontrole strukturalne
Wszystkie 89 wystąpień ref/eqref/pageref w czterech źródłach ma cel w ich zbiorze etykiet: AL-01 28, AL-02 18, AL-03 19, AL-04 24. Struktura środowisk PASS dla każdego pliku. Zachowano łącznie 199 etykiet, 72 dowody i 47 bloków przykładów. Zewnętrzne zależności AL-01: AA-16 blob c0ccd6903a604d28fa98c2e536dae5643c2561ef i LST-26 blob a67f45006dcf0a40cdb5d8b7b6f7b7d2947fa4d2 bez zmian; wszystkie cztery cele istnieją. Kontrola istnienia odsyłaczy nie zastępuje globalnego audytu logicznego.

Pozostaje drugi odczyt AL-01 i odrębne potwierdzenie sceptyczne, dokończenie odbiorów AL-02–04, CI i PDF. Nie zmieniano źródeł, nie dodano przykładów. Formalnie E3 i DG-01 nadal 0/25.