# AZ I — końcowy audyt spójności uzgodnionego tomu (43/43)

17.12.2026. Baza odczytu `477e0c03887093e903b2999b7c2e97c7ee60ec8e`, drzewo `04f86e870c42b30f3bcb788889b951879622e2e3`, 10068 wpisów, bez obcięcia. Zakres użytkownika: 01–39,47–50, czyli 43 pozycje dydaktyczne (stabilne ID; 40–46 wyłączone). Poprzedni formalny odbiór `ec4e5ea602c616980da7ff765eb08c3a5451e681`. Bez dodatkowych rund matematycznych. Wykorzystano świadectwa `2026-12-16-AZ1-43-final-scope.md` oraz `2026-12-15-AZ1-global-consistency-37.md`.

## Zgodność katalogu i wcześniejszych świadectw

- Master, books.json, manifest i cztery rejestry: identyczna kolejność 43/43; 43/43 aktualne bloby źródłowe w E3, DG-01 i inwentaryzacji; lokalne kopie wszystkich 43 źródeł identyczne z drzewem. SHA256 i rozmiary manifestu 43/43. E3 i DG-01 43/43. CI/PDF i resolver zakresowy zachowane.
- 414 wcześniejszych przypisań S: 375 identycznych, 37 zmienionych tylko przez master, 2 inne zmienione. Wszystkie 37 wcześniejszych blobów rozdziałów bez zmian. Trzy historyczne bloby mastera 7ac90714ec1df59072953c05566dc7db5e9cb94f, 6c937d73db89de5068a3908d726ba513c86fdbc4, d208a9b406e7ab92f6222b2e2e5f624dfa00819e odtwarzalne bajtowo z aktualnego `0c3790b472ac2231adcdfd4dc153131dd4ab0119` przez usunięcie tylko odpowiednio 8, 7, 6 dodanych inputów. Nie zmieniono wcześniejszej kolejności.
- AZ1-12 → RTPC-03: 8e17a40b15e2d5a461a8f089388c51553dfbc8e2 → 0290f3f5869c016a050375b8bacdf0b34ce5da17. `rtpc:thm:ac-lebesgue` identyczne; w dowodzie dodano uzasadnienie granicy miary na półprostej przez ciągłość z dołu i skończoność. Zastosowanie do części rzeczywistej i urojonej funkcji lipschitzowskiej (AZ1-12 w. 1122) zachowuje wszystkie hipotezy i wniosek. Brak zmiany w AZ I.
- AZ1-32 → ALG-04: 5cdf0480e2d47e7ce0b15d62f3a41a6bdc76e8e5 → e21bc360346f01fa53ff216487b6ef694849feb3. `def:stalk` identyczna bajtowo; zastosowanie do kiełków funkcji holomorficznych na współśrodkowych kołach (w. 29,54) zgodne. Rozróżnienie źdźbła i kiełka zachowane.

## Graf jawny i kolejność

939 unikalnych etykiet, 1115 odsyłaczy lokalnych bez braków, 1436 atlasref, w tym 401 do zewnętrznych rozdziałów (68 identyfikatorów), 1035 wewnętrznych (270 różnych krawędzi między rozdziałami). Produkcyjny indeks i resolver zakresowy wcześniej odebrane: 0 nierozwiązanych, 0 niejednoznacznych. Lokalna kontrola oparta na aktualnych 43 źródłach. Wszystkie 270 krawędzi kierują do wcześniejszej pozycji dydaktycznej; 12 pozornych odwołań „w przód” według samych ID (07→08/10/11,19→28) jest do rozdziałów położonych wcześniej w masterze. Wewnątrz tomu graf jawny acykliczny. Nie utożsamiamy cyklu między skryptami na poziomie odsyłaczy tematycznych z cyklem dowodów. Zachowano wcześniejsze indywidualne kontrakty semantyczne i uzupełniono rozliczenia nowych rozdziałów.

| ID | Etykiety | Ref lokalne | Atlasref | Cele w rozdziale | Jawni właściciele | Dodatkowe kontrakty |
|---|---:|---:|---:|---:|---:|---:|
| AZ1-38 | 26 | 39 | 16 | 15 | 6 | 7 |
| AZ1-39 | 13 | 12 | 15 | 15 | 8 | 3 |
| AZ1-47 | 12 | 4 | 17 | 17 | 8 | 6 |
| AZ1-48 | 11 | 7 | 15 | 14 | 8 | 4 |
| AZ1-49 | 14 | 11 | 17 | 14 | 8 | 6 |
| AZ1-50 | 15 | 3 | 25 | 23 | 9 | 7 |

Suma przyrostu: 91 etykiet, 76 odsyłaczy lokalnych, 105 atlasref, 98 przypisań kwalifikowanych celów (78 różnych), 47 przypisań jawnych właścicieli, 33 dodatkowych kontraktów, 86 wszystkich przypisań włącznie z masterem. Każdy z 78 celów sprawdzono w rzeczywistym pliku właściciela (dokładnie jedna etykieta). Cztery zewnętrzne źródła nowych odsyłaczy (AA-10, HA-06, AM1-09, AM1-35) identyczne z aktualnym drzewem. Jawne zależności AZ1-47 uzupełnione o AZ1-07 (indeks, w. 463). Brak nowej krawędzi w kierunku późniejszej pozycji.

## Właściciele i dodatkowe zależności

- AZ1-38: wzrost funkcji całkowitych, nie mylić z rzędem w punkcie AZ1-15; Weierstrass AZ1-36 pozostaje właścicielem ogólnej faktoryzacji i dzielnika, Hadamard ogranicza wykładnik przy skończonym rzędzie. Podstawowe narzędzia rzeczywiste rozliczone poniżej.
- AZ1-39: Picard, Schottky, Phragmén–Lindelöf; AZ1-27 zachowuje normalność sferyczną i Marty'ego, AZ1-14 Casorati–Weierstrass, AZ1-19 harmoniczność. Argument nie zależy od uniformizacji ani wyłączonych rozdziałów 40–46.
- AZ1-47–50: AM1-35 właściciel teorii rzeczywistej (Gamma/Beta, dzeta/eta, całka Gaussa, całki i funkcje Jacobiego, pozostałe specjalne); AZ I właściciel przedłużeń zespolonych. HA-06 właściciel tożsamości theta Gaussa wykorzystywanej w AZ1-48 (normalizacja exp(-π n²t)); AZ1-49 theta Jacobiego z parametrem w górnej półpłaszczyźnie i analityczna krata. ALG-04/19 właściciel odrębnego ujęcia algebraicznego i torusów/odmian abelowych. AZ1-50 korzysta z AZ1-33, Gamma/Beta AZ1-47 oraz dzeta AZ1-48, nie powiela ich i nie przyjmuje wyłączonych rozdziałów.
- Kontrola dokładnych powtórzeń tytułów twierdzeń/lematów/definicji/wniosków/stwierdzeń w jednej linii: jeden wspólny tytuł „Lokalna całkowalność” (AZ1-21 i 22); treści i hipotezy rozłączne: funkcja subharmoniczna oraz podwójna całkowalność bezwzględna jądra logarytmicznego względem miary, nie zbędny duplikat.

Dodatkowe kontrakty wynikające z raportów i odczytu użyć (konkretne bloby przypisane w S):
- AZ1-38: AM1-07 — podciąg z ciągu zer w domkniętym kole (Bolzano–Weierstrass), własności potęg rzeczywistych; AM1-15 — osiąganie kresów maksimum i minimum na zwartych zbiorach; AM1-19 — logarytm rzeczywisty i porównania wzrostu; AM1-09 — szeregi dodatnie i kryterium porównawcze w wykładniku zbieżności; AM1-30 — średnie i całkowanie jednostajnie zbieżnego szeregu w dowodzie oszacowania współczynników; AM1-32 — całkowalność niewłaściwa logarytmu przy zerach brzegowych; AM2-05 — kontrakt iloczynów ogólnych (właściciel AZ1-36 dla wersji holomorficznej).
- AZ1-39: AM1-15 — ekstrema ciągłej funkcji na domkniętym kole i zwartym pierścieniu; AM1-19 — logarytm i potęgi dodatnie w funkcji pomocniczej; AM2-17 — druga pochodna złożenia i znak laplasjanu w maksimum wewnętrznym, wersja realna; holomorficzny kontrakt AZ1-19.
- AZ1-47: AM1-15 — ekstrema Re z na K; AM1-19 — potęga dodatniej podstawy i porównanie wzrostu; AM1-09 — porównania szeregów i suma harmoniczna; AM1-31 — całkowanie przez części i podstawienie na obciętych przedziałach; AM1-32 — granice ogonów i całki niewłaściwe; AM1-33 — jednostajne kryteria całek z parametrem, holomorficzność AZ1-11.
- AZ1-48: AM1-15 — minimum części rzeczywistej na zwartym K; AM1-19 — własności potęg i porównanie wykładnicze; AM1-32 — całki niewłaściwe na obu końcach; AM1-33 — jednostajne ogony całkowe na zwartych zbiorach parametrów.
- AZ1-49: AM1-09 — zbieżność szeregów porównawczych, geometrycznych w theta; AM1-19 — wykładnicza i trygonometryczna w theta; AM1-15 — ekstrema na zwartym zbiorze i prostokącie fundamentalnym; AM1-32 — całki niewłaściwe przy końcach w wyznaczaniu okresów; AM1-31 — podstawienie przy rzeczywistych całkach eliptycznych; AZ1-07 — całki po cyklach i indeks w konstrukcji pierwiastków meromorficznych.
- AZ1-50: AM1-09 — kryterium ilorazowe i szereg geometryczny; AM1-19 — potęgi dodatnie i wzrost wykładniczy; AM1-32 — całki niewłaściwe w reprezentacjach Eulera i polilogarytmów; AM1-33 — jednostajne ogony całkowe przy parametrach; AM2-11 — różniczkowanie szeregów potęgowych i współczynniki; AZ1-08 — wzór Cauchy'ego użyty przy przejściu w rzędzie Bessela; AZ1-32 — kontekst przedłużania analitycznego poprzez AZ1-33.

## Archiwa i historia

- Bieżące `archive/pl`: 27/27 plików tekstowych zeskanowano na aktualnych blobach, kwerenda nazw i struktur formalnych dla tematów ostatnich rozdziałów oraz szerzej dla terminów AZ. Brak etykiet az1 w archiwum. Trafienia: pięć historycznych wersji ALG-04 i ALG-19, grupa Picarda (nie twierdzenia Picarda), krzywe eliptyczne nad ciałem, wymierne funkcje na krzywej rodzaju 1, residua meromorficznych form na powierzchni i wielowymiarowy wzór Cauchy'ego. Porównanie z aktualnym ALG-04: odpowiednie sekcje istnieją, zakres jest odrębny od funkcji eliptycznych na C i analizy jednej zmiennej. Nie przenosimy tych wyników do AZ I.
- `drafts/pl/complex_analysis_i`: 20/20 wcześniejszych szkiców odczytano, wszystkie ich etykiety są obecne w odpowiadających aktywnych rozdziałach; brak osieroconych etykiet. To kontrola migracji zakresu, nie ponowny odczyt historycznych dowodów.
- Historię ścieżek na sprawdzanym ITER6 przejrzano od aktywacji: 17 commitów aktywnych rozdziałów i 12 commitów szkiców, brak commitów ścieżki archive/pl/complex_analysis_i (API, pierwsza strona do 100). Nie wykryto rezygnacji z uzgodnionego aktywnego rozdziału. Celowana historia nie jest skanem wszystkich historycznych gałęzi i nie obejmuje każdego usuniętego bloba. Użytkownik świadomie wyłączył AZ1-40–46; nie są traktowane jako luki w aktualnym tomie.

## Formalizacja i ograniczenia

S 43/43 w uzgodnionej skróconej procedurze: przyrostowe świadectwa zachowane jako historia, 2 zmienione kontrakty rewalidowane, 6 ostatnich rozdziałów wpisano z konkretnymi zależnościami. Nie zmieniano źródeł i nie ponawiano CI/PDF, E3/DG-01 ani matematyki. Nie twierdzimy, że wyczerpano wszystkie historyczne gałęzie ani wszystkie możliwe niejawne użycia wyników; kontrola obejmuje zinwentaryzowane istotne kontrakty, jawny graf, bieżące archiwa i historię ścieżek na ITER6. Niezależne blokady techniczne DG/AP z raportu odbioru nie są PASS biblioteki i nie blokują zakresu AZ I zgodnie z AGENTS.

**AZ I — uzgodniony zakres zakończony.** 43 aktywne rozdziały, 576 stron, E3/DG-01 i S w zakresie tomu 43/43. Nie aktywować AZ1-40–46 bez nowej decyzji użytkownika.

Uzgodnienie rodzica zapisu: `477e0c03887093e903b2999b7c2e97c7ee60ec8e` → `494548a6ca3043b260fee6ae4519912cc86b586a`, 16 plików innej kolejki (DG/RTPC), brak zmian źródeł AZ I, zależności zapisanych w rejestrze S/R/CI i rejestrów. Zmiany niezwiązanych właścicieli zachowane.
