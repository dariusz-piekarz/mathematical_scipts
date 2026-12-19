# RTPC-27 — sceptyczny odbiór sekcji 7, partia 5 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; podstawa ITER6 52feca30f5699f9bba2cffa92ba80467c2e38d84; źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 3332–3492. Raport naprawczy 0b455723983f22efc65c07d7d41ec4688fe35683, pierwsza stabilizacja b10f86b3023ab422ae91f2f4b72b27dd8421b820, druga stabilizacja d2ecee02bc6c643ad19a46fe3d50afaf520fff09. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c; bloby standardów i planu zgodne z poprzednim punktem. Aktualny blob identyczny z drugą stabilizacją.

| Jednostka | R3 | S3 | Sceptyczny odbiór |
|---|---|---|---|
| prop:birkhoff-seminorm15b | PASS | PASS | PASS (2+1) |
| Uwaga o jądrze półnormy i przypadku ośrodkowym | PASS | PASS | PASS (2+1) |

Hipotezy przestrzeni z miarą i Banacha zgodne z RTPC-23/24; przestrzeń funkcji Birkhoffa jest liniowa z działaniami punktowymi, bez utożsamiania funkcji prawie wszędzie. Hierarchia zapewnia słabą mierzalność i całkowalność skalarną; ograniczoność Q_f wynika z twierdzenia o całce Dunforda, a jego norma operatorowa jest dokładnie q(f). Nieujemność, jednorodność nad R i C oraz nierówność trójkąta uzasadnione. Warunek q(f)=0 oznacza zerowanie całek modułów skalaryzacji z kuli jednostkowej, przez skalowanie również wszystkich pozostałych funkcjonałów; odpowiada zerowaniu każdej skalaryzacji prawie wszędzie, bez wspólnego zbioru wyjątkowego. Z własności półnormy wynika liniowość jądra; dwie nierówności trójkąta zapewniają niezależność normy ilorazowej od reprezentanta. Dodatnia określoność wynika dokładnie z dzielenia przez jądro. Nie zakłada się zupełności ilorazu.

Istnienie i liniowość całek po każdym E wynikają z RTPC-23. Reprezentacja Pettisa i supremum po kuli jednostkowej funkcjonałów normujących dają oszacowanie normy całki przez q(f). Zastosowanie do f-g, gdy klasy są równe, daje niezależność całki od reprezentanta; operator T_E jest liniowy i ma normę co najwyżej 1, także dla ilorazu zerowego oraz E pustego. Typy przestrzeni, operatorów i obu rodzajów klas rozróżnione.

Uwaga: funkcja zerowa prawie wszędzie należy do jądra, lecz odwrotna inkluzja nie zachodzi w ogólności, co potwierdza istniejący przykład t↦e_t; wykorzystano wcześniejsze rozliczenie bez ponawiania rachunków. W ośrodkowym niezerowym X sfera jednostkowa jest ośrodkowa jako podzbiór przestrzeni metrycznej. Funkcjonały normujące gęsty ciąg na sferze istnieją także nad C; podane oszacowanie dolne i górne daje równość supremum modułów z normą na sferze, przez jednorodność również na całej przestrzeni. Dla X zerowej wystarczy funkcjonał zerowy. Przeliczalna suma mierzalnych zbiorów wyjątkowych pozostaje zbiorem miary zero, więc f znika prawie wszędzie. W przypadku ośrodkowym iloraz istotnie pokrywa się z przestrzenią klas względem równości prawie wszędzie.

Zależności zgodne: RTPC-23 39db9c77e4311609e37f6a24a9940400621965af, RTPC-24 46d373f8d6d110f224173456cf8a666173ca177d, FA-06 4979dd42f42c84bc97491a79baff40933fc080a5. 7/7 różnych jawnych celów odsyłaczy rozpoznano źródłowo na podstawie bieżącego tekstu i zgodnych wcześniejszych odczytów, w tym cztery lokalne. Jedna etykieta, jeden dowód, jedna uwaga; stos środowisk zbilansowany.

Rejestry i inwentaryzacja zgodne z poprzednim punktem: audit_registry e95a92bdde4f8d0cd52973f4f08c889e7a209137, global_library_inventory 1deb72582abc1ec39260ceee144f60eae62b734b, example_detail_audit fd0aa5adc4a5b2b33d6e98fb0c02ff5e29854283, global_detail_audit d59356875d946e62d0a42fc1ef1e808ad268d114. Bez nowych defektów, zmian źródła, przykładów, rejestrów, wykonawczego resolvera i CI/PDF. Formalne E3/DG-01 otwarte.

Sekcja 7 partia 5: 2/2 jednostki, 1/1 dowód; sekcja 7 ogółem 10/15 jednostek, 5/8 dowodów, 2/3 przykładów. Sceptyczny odbiór RTPC-27: 42/60 jednostek, 34/49 teorii, 26/39 dowodów, 8/11 formalnych przykładów. Sekcje 1–6 zakończone.

**RTPC-27 — Następnie:** sceptyczny odbiór sekcji 7, partia 6 — aproksymacja funkcjami prostymi w półnormie skalarnej, zbieżność operatorów całkowania, zwartość operatorów i istniejąca uwaga. Bez ponawiania wcześniejszych partii i historycznych rachunków.
