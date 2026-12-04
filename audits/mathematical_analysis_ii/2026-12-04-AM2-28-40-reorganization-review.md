# AM2-28–40 — kontrola restrukturyzacji i spójności (04.12.2026)

Migawka źródeł: `d1c9afa62aae01d41e9c067bc3baa78ec6a9732b`. Zakres: naprawy przejść, zależności, wybranych dowodów i przykładów oraz kontrola techniczna. Nie jest to pełny niezależny odbiór E3 ani pełny audyt 2+1; nie zaliczamy odczytów naprawczych jako czystych. Nie rozszerzać liczby przykładów bez zgody; proste rachunki mogą pozostać krótkie.

| Rozdział | Blob w migawce | Zakres dotychczasowej kontroli naprawczej |
|---|---|---|
| AM2-28 | `d59c7d256e5147ecf6ab35f9b0456a958ebf274d` | Kryterium Jordana, zgodność sum Riemanna i Darboux, objętość pod wykresem; przykład kwadratu z usuniętym punktem. |
| AM2-29 | `7ae6e234a5474244f9f2dcf4d6830d974758027a` | Definicja całki, przedłużenie zerem, zgodność Riemann–Lebesgue, twierdzenia graniczne, wzór warstwowy; rozróżnienie poziomic i zbiorów nadpoziomowych. |
| AM2-30 | `bd92a476b7eb2f748d73a593e904bfd81feaf474` | Przekroje, Fubini, Tonelli, podstawienie poza zbiorem zerowym, wybrane przykłady i współrzędne biegunowe, walcowe i sferyczne. |
| AM2-31 | `adc916d37abddad1d6dfd826486a79e47c84c88f` | Wyczerpania, kryterium całkowalności, wzór radialny, osobliwości wzdłuż podrozmaitości. |
| AM2-32 | `07af47da4b4b335537959cc34751f5794e7e550d` | Ciągłość, różniczkowanie, majoranty i ogony, zmienne dziedziny, transport objętościowy. |
| AM2-33 | `a26108f3d7d9223e77efdc4387940136e7551685` | Cavalieri, afiniczna zmiana środka masy, wybrane momenty, Pappus–Guldin; doprecyzowanie R>0 w przykładach. |
| AM2-34 | `67738ab00cc2e4722d587ea2cce4bfe4298070f0` | Wzór na pole z krotnością, borelowskość i jakobian Grama; przykład z zanikającym rzędem. |
| AM2-35 | `4a912ee90f9be60215e952b9809b778a04a7687b` | Prostowalność i parametryzacja długością łuku, krotność. |
| AM2-36 | `28a24e1e5f713a9bdbafa47738910b8b66398fb2` | Całki pierwszego rodzaju, zmiana parametryzacji, masa drutu i krotność. |
| AM2-37 | `8789192d704e7dee6bf51f06dbdcacb96b57b0c4` | Całki powierzchniowe, koobszar dla funkcji ze znakiem, wzór radialny i wybrane momenty. |
| AM2-38 | `a68f5f015780aefe0814c9ed5df5b533d412693a` | Orientacja, forma objętości, krotność ze znakiem i reguła orientacji brzegu. |
| AM2-39 | `244ee4acaa0363699d072e136d495c4fdfa02b08` | Całki skierowane, homotopia i zachowanie całek po drogach; przejście od pracy do strumienia. |
| AM2-40 | `ea888721e5f7189260d5453af9aafaa56cc93456` | Dowód lokalny i globalny Stokesa, Gauss, Reynolds, Green, naroża i składanie; całkowalność na ścianach. |

## Dowody techniczne

- 116 formalnych przykładów, 336 unikalnych etykiet w AM2-28–40; statycznie brak powielonych etykiet i niezbilansowanych środowisk. 69 różnych odsyłaczy zewnętrznych sprawdzonych wcześniej w źródłach docelowych.
- 7271e37: test położenia czterech przeniesionych wykresów. 65da3c8: naprawa 68 celów aliasów. ee8e302: trzy dodatkowe aliasy AM2-39 → AM2-36. f15d0bd: test właścicieli aliasów. 69218ff: test przychodzących odsyłaczy kwalifikowanych.
- Job 144973957365 (run 47313156432, f15d0bd): 1351 PASS, 12 SKIP; indeks 703 rozdziałów, 16635 etykiet, brak nierozwiązanych i niejednoznacznych odsyłaczy. Testy położenia wykresów i właścicieli aliasów PASS. Nowszy test przychodzących odsyłaczy jeszcze wymaga potwierdzenia.
- Run 47311847600: kompilacja książki PASS, kontrola wszystkich rysunków TikZ w toku w chwili odczytu. PDF nie został jeszcze odebrany wizualnie.
- Starszy job 144973956892: błąd testu tytułu wykresu Greena przy zerowej rotacji (ujemne zero po zaokrągleniu). Bieżące źródło normalizuje wartości bliskie zeru; ponowny test przeglądarkowy pozostaje wymagany.

## Otwarte

Pełne odczyty wszystkich jednostek dowodowych i przykładowych, w tym tekstu nieoznaczonego, oraz dwa czyste audyty i osobne sceptyczne potwierdzenie na zgodnych blobach i zależnościach. Licznik udokumentowanych pełnych czystych audytów w tej partii: 0/3. Nie utożsamiać kontroli indeksu i CI z oceną matematyczną. Końcowy PDF oraz aktualne CI muszą zostać odebrane przed E3 lub statusem verified.
