# AM2-37, AM2-39, AM2-40 — częściowy odbiór interaktywny (04.12.2026)

Odczytano źródła z bieżącej gałęzi, zgodne z reviewed_blob przed poprawkami. Lokalnie odtworzono dziesięć listingów w Pythonie, Plotly 6.5.2, zachowując dane, stany suwaków i argumenty aktualizacji, upraszczając styl. Wygenerowano wszystkie dziesięć HTML. Asercje numeryczne PASS po dostosowaniu początkowej zbyt ciasnej tolerancji dla sumy pola przy n=2; błąd aproksymacji nie jest błędem implementacji.

AM2-37: po 19 podziałów dla aproksymacji pola i masy. Sprawdzono indeksy trójkątów, skończoność danych oraz malejący błąd względem sumy referencyjnej 256x256. Błędy pola dla n=2,4,20: 0.033660,0.008394,0.000333; masy: 0.179709,0.045306,0.001806. Sprawdzono równanie sfery i torusa. Dla am2_37_surface_projection trzy aktualizacje tytułu bez wyjątków. Dla am2_37_density oryginalny tytuł zanikał, poprawka title.text PASS 3/3.

AM2-39: 146 stanów strumienia, wartości F.n w [-1,1], całka zgodna z sign*(cos(alpha)-sin(alpha)); oba znaki iloczynu skalarnego pola z jednostkową styczną okręgu. Oryginalne tytuły zanikały, poprawione wywołania PASS 3/3 dla strumienia i 2/2 dla cyrkulacji.

AM2-40: 73 kąty Stokesa, poprawna geometria czaszy i wartości pi*sin(rho)^2*(c_alpha.n); 29 położeń symboli pola Gaussa przy stałej kuli i jednostkowych kierunkach; 73 kąty Greena z numeryczną całką po elipsie dla pola R_alpha(-y/2,x/2), zgodne z 1.5*pi*cos(alpha); 289 stanów pola liniowego dywergencji i rotacji, ślad macierzy 2a, składowe pola zgodne z (ax-by,bx+ay). Skala strzałek w rysunkach graficzna, zgodna z opisem. Dla Stokesa, Greena i divcurl oryginalne tytuły zanikały, poprawione wywołania PASS po 3/3. Dla Gaussa trzy wywołania restyle bez wyjątku, tytuł stały zgodnie z opisem.

Chromium/Playwright: wszystkie dziesięć dokumentów zainicjalizowało Plotly. WebGL niedostępny. Sześć wykresów z błędną aktualizacją tytułu: poprawione argumenty title.text przeszły łącznie 17/17 prób na świeżych dokumentach, bez pageerror. Przeprowadzono bezpośrednie wywołania API, nie pełne testy fizycznej obsługi suwaków ani ponowną generację wszystkich zmienionych źródeł.

Poprawki zapisano:
- AM2-37: 48cf567d0811eb92ff5d2b42f85bea264b8449ee; blob 8ca83dcef74ac7f1574d8b4e04cb83a90fb5b8ad -> e886a18cc614497a832e5e5fd648d9a740e65947.
- AM2-39: 0e46ec7ff6a108bd25d56ebc20eb534d4892fa8e; blob 8ce5c4f9876058510b48dc0a1dd72443a11e047b -> e2a11ead989e16691e7e56d36efa7d8bb2425c9f.
- AM2-40: b1b98f5d81f2ce2aca863262f09304ac3d2c4334; blob 3496c9d56c723db8d6ce20d283e4be8345322b6a -> 589009f1b761c8139e03620ac0b8c0dd5dd98b28. Dodano także tytuły początkowe Stokesa i divcurl zgodne z aktywnym stanem.

Wyłącznie zmiany prezentacyjne tytułów, bez zmian matematyki, etykiet i odsyłaczy. Aktualny CI/PDF, integracja czytnika i WebGL pozostają otwarte. Nie nadawano E3. Konieczna jeszcze kontrola analogicznego wzorca w AM2-20,22,23,29–31 i ewentualnie innych listingach (test na świeżym dokumencie).
