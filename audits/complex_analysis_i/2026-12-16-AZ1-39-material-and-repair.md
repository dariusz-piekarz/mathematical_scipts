# AZ1-39 — przygotowanie i jeden audyt naprawczy

16.12.2026. Baza merytoryczna: kandydat AZ1-38 98328076e43f649e0ea9bd0265a2c44e1f64abf5 (PR #82, aktywacja oczekuje na rozliczenie bramki AP-16). Zakres wg decyzji użytkownika: 39, bez 40–46. Plan przewiduje następnie stabilne identyfikatory 47–50. Rozdział nieaktywny.

## Rozliczenie właścicieli

AZ1-14: Casorati–Weierstrass, usuwalność; AZ1-27: normalność sferyczna, Marty, granice do sfery, Montel dla rodzin lokalnie ograniczonych; AZ1-28: Bloch i Landau; AZ1-38: wzrost funkcji całkowitych; AZ1-19: laplasjan złożenia i harmoniczność logarytmu modułu; AZ1-01/03/04/10: metryka sferyczna, gałąź główna logarytmu, przekształcenia Möbiusa, maksimum modułu. Nie powtarzamy tych dowodów. Przegląd nazw aktualnych archiwów (27 ścieżek) nie wskazał materiału AZ; wyniki wyszukania nazw Schottky/Picard/Phragmén w domyślnej gałęzi nie wskazały gotowej jednostki. To celowana kwerenda, nie kompletna historia Git. Wybrane rozwiązanie: elementarna dodatnia funkcja pomocnicza i argument porównawczy z laplasjanem; unikamy przyjmowania twierdzenia o uniformizacji lub odwzorowania pokrywającego.

## Przygotowanie: 4/4 sekcje

1. Funkcje pomijające wartości — jawna waga, oszacowanie pochodnej typu Ahlforsa–Schwarza.
2. Twierdzenia Montela i Schottky'ego (wersja nieilościowa), lemat o sferycznych granicach funkcji skończonych.
3. Małe i wielkie twierdzenie Picarda, warianty meromorficzne.
4. Zasada Phragména–Lindelöfa w sektorze, związek z rzędem całkowitej, przykład ostrości.

## Audyt naprawczy (jedyny)

- Waga: dopisano pełne obliczenie laplasjanu radialnego i granic przy obu punktach oraz nieskończoności; zachowano jawne stałe dodatnie i przeliczono potęgi. Uściślono nazwę funkcji pomocniczej (nie jest samodzielnie metryką).
- Argument porównawczy: dziedzina G, odrębne punkty krytyczne, maksimum ilorazu na kole domkniętym, przejście t↑R; przypadek funkcji stałej nie wymaga osobnego dzielenia przez pochodną.
- Montel: trzy RÓŻNE wartości, przekształcenie Möbiusa i jednostajna ciągłość odwrotności na zwartej sferze. Lemat o granicy: najpierw oszacowanie na każdym zwartym zbiorze bez biegunów, później wykluczenie bieguna z maksimum modułu. Ujednolicono nazwę metryki ze źródłem AZ1-01 (sferyczna).
- Schottky: argument przez sprzeczność, próg A≥0, 0<r<1; jawna zależność M tylko od A,r, bez obietnicy optymalnej wartości.
- Picard: w wersji wielkiej zamiast samej gęstości użyto normalności po przeskalowaniu na ustalony pierścień i maksimum na sąsiednich pierścieniach; osobno wersja meromorficzna i hipoteza braku przedłużenia do sfery. Promienie ściśle maleją, argument g zawsze w dziedzinie. Usunięcie finite exceptions przez zmniejszenie koła opisane jawnie.
- Phragmén–Lindelöf: kąt <2π, logarytm główny na obróconym sektorze, przedłużenie potęgi do wierzchołka, M=0 obsłużone przez M+η. Poprawiono odsyłacz do definicji rzędu i dodano odsyłacz do dokładnego oszacowania AZ1-38. Skrócono nagłówek sekcji dla składu.

Bilans: 12 jednostek formalnych, 11 dowodów, 1 przykład, 13 etykiet. Wszystkie 15 atlasref zweryfikowane bezpośrednio w aktywnych źródłach kandydata, wszystkie lokalne ref rozwiązane statycznie. Izolowana kompilacja draftmode z uproszczonym preambułą i atrapą atlasref: 2 przebiegi PASS, bez overfull i niezdefiniowanych odsyłaczy w końcowym logu. To nie jest produkcyjna walidacja.

## Zależności (bloby)
- AZ1-01 `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex` — `99a844b81bb8d224104e155350ca3988dcb67e85`
- AZ1-03 `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex` — `6a7235de1819226b60878f91af8cbda40b2aefe2`
- AZ1-04 `chapters/pl/complex_analysis_i/04-przeksztalcenia-mobiusa.tex` — `059e3ade09bfe6f1c89a98e166491d271a61fd65`
- AZ1-10 `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` — `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`
- AZ1-14 `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex` — `83e42709cd35b5bf7ae58f3d12383da12ad61dbe`
- AZ1-19 `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex` — `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf`
- AZ1-27 `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex` — `36f80c73dc9607692892084528bd825f78ac022e`
- AZ1-38 `chapters/pl/complex_analysis_i/38-funkcje-calkowite.tex` — `027731538aa77ff1f88fa6b10207f5f4f4e926a8`

SHA256 nieaktywnego źródła: 4ef95e1e95357dc21dcbfc8cb6a089fa89ed83ed6c3432088afeeb7a794700a2.
