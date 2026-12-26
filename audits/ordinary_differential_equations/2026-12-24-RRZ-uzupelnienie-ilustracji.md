# RRZ — uzupełnienie ilustracji statycznych i Plotly
Początkowa inwentaryzacja: 34/34 kanoniczne rozdziały zgodne z manifestem, 13 rysunków TikZ w RRZ-01–10 oraz 5 istniejących Plotly w RRZ-02,28,33,34. Użytkownik potwierdził, że liczba 1–3 na rozdział jest wyłącznie orientacyjna, a nadrzędnym kryterium jest wartość dydaktyczna. Nie usunięto żadnej wcześniejszej ilustracji (RRZ-02 miał cztery już przed zmianą); nie dodano rysunku na siłę do abstrakcyjnego RRZ-11.

## Nowe statyczne (10)
| Rozdział | Obiekt | Rysunek |
|---|---|---|
| 12 | rrz:ex:defective-matrix | rrz:fig:jordan-polynomial-factor |
| 13 | rrz:ex:noncommuting-exp-fails | rrz:fig:noncommuting-exponential |
| 15 | rrz:ex:euler-cauchy-oscillation | rrz:fig:logarithmic-oscillations |
| 16 | rrz:ex:frobenius-necessary-log | rrz:fig:frobenius-logarithm |
| 21 | Przepływ niezupełny i dziedzina składania | rrz:fig:maximal-flow-domain |
| 24 | Zakrzywiony wykres stabilny | rrz:fig:stable-curved-graph |
| 26 | Istnienie orbity okresowej w pierścieniu | rrz:fig:trapping-annulus |
| 27 | Trzy cykle i ich mnożniki | rrz:fig:three-cycles |
| 28 | Dwa warianty widłowe (porównanie trzech bifurkacji) | rrz:fig:scalar-bifurcation-branches |
| 30 | Sztuczny wzrost i sztuczne tłumienie oscylatora | rrz:fig:euler-stability-regions |

Rysunki znajdują się natychmiast po właściwych przykładach, z barierą float. Po usunięciu każdego wyłącznie dodanego bloku figure i bariery pozostałe treści porównano znak po znaku z pominięciem wyłącznie białych znaków; 10/10 PASS. 24 niezmienione rozdziały mają identyczne SHA256. Zachowano wszystkie etykiety, dowody, przykłady i dotychczasowe rysunki. Nie wykonywano ponownego audytu matematyki niezmienionych dowodów; sprawdzono nową deltę: wzory, zakresy, znaki pola radialnego, dziedzinę przepływu, otwarte brzegi obszarów stabilności, skale oraz zgodność rozrysowanych gałęzi z postaciami normalnymi. Rysunki 15,21,27 poprawiono po pierwszym odbiorze wizualnym (skala, wypełnienie obszarów wykluczonych, czytelna legenda).

## Nowe interaktywne (11)
RRZ-14 rezonans; 17 rozkład Floqueta; 18 funkcja Greena (powierzchnia 3D i przekrój); 19 funkcje własne trzech zagadnień brzegowych; 20 dwa rozwiązania zagadnienia Bratu; 22 trzy różne portrety przy tej samej linearyzacji; 23 wahadło z tłumieniem i energia; 25 rozmaitość centralna; 29 separatrysa wahadła; 31 adaptacja kroku; 32 dodatkowy mod schematu wielokrokowego. Rejestry tytułów i kotwic w preview.js nie duplikują poprzednich plików. 11/11 dokładnych kotwic i 11/11 wywołań rzeczywistej funkcji appendAtlasChapterPlots z atrapą DOM PASS, bez fallbacku na koniec rozdziału. Docelowo 23 statyczne i 16 interaktywnych, razem 39 (21 nowych).

## Rewalidacja delty
- Rzeczywiste funkcje JavaScript z HTML wykonano dla 2932 konfiguracji parametrów (pełne siatki parametrów, z próbą wąskiego widoku w atrapach DOM). Niezależne porównania wzorów i rozwiązań scipy/mpmath w ściśle ograniczonym zakresie: 36 103 porównania poszczególnych wartości węzłowych, m.in. porównania numerycznej trajektorii rezonansu, spirali, wahadła z tłumieniem, rozmaitości centralnej; największy błąd bezwzględny tych porównań 3,70e-8. Sprawdzono wartości na brzegu i skok pochodnej funkcji Greena, normalizację funkcji własnych, właściwą liczbę rozwiązań Bratu, niezmienniczość energii na poziomach wahadła, estymator błędu i rekurencję dodatkowego modu. Testy są odtwarzalne, nie zastępują dowodów.
- PDF: pięć przebiegów lokalnych (dwa po poprawkach), 269 stron, brak niezdefiniowanych odsyłaczy, powtórzonych etykiet i overfull h/vbox. Weryfikacja graficzna 10 stron z nowymi rysunkami i ponowne renderowanie stron zmienionych po pierwszym odbiorze. SHA256 256ba0db5e41564a1b9f7f173df1388c021a782bf07011da16132f53b0c8b162. Produkcyjny generator manifestu RRZ --check PASS na lokalnych identycznych plikach. Nie kompilowano niepowiązanych tomów.
- Lokalna przeglądarka Chromium nie jest wykonywalna; rozszerzono istniejący dedykowany test przeglądarkowy RRZ na 11 nowych ilustracji oraz desktop/mobile, wynik hostowany oczekuje.
- Poprawiono zastany brak domeny RRZ i konfiguracji generatora RRZ oraz synchronizację jego preambuły z książką (sprawdzenie AST i porównanie preambuły PASS). Nie zmieniano domen i preambuł innych skryptów.
- Zastany kontrakt routera oczekiwał grupy RRZ w routerach strukturalnych, mimo że RRZ ma własny zakresowy workflow push/PR, obejmujący skład i przeglądarkę. Dodano do testu jawny warunek analogiczny do AZ I, weryfikujący rzeczywiste ścieżki dedykowanego workflow, bez uruchamiania drugiej kompilacji. Celowany test wszystkich trzech routerów i pokrycia katalogu PASS na pobranych źródłach workflow. Nie zmieniano ich zakresów.
- Bramki CI i formalne przepisanie dokładnych blobów dziesięciu zmienionych źródeł w rejestrach centralnych pozostają do odbioru po zapisie; nie przypisujemy nowego CI PASS na podstawie poprzedniego odbioru RRZ.
