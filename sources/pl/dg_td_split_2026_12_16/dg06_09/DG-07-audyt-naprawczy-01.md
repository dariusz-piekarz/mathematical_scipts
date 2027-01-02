# DG-07 — audyt naprawczy, część 1/2 (02.01.2027)

## Zakres i świadectwo

- Właściciel: kontynuacja podstawowego DG. Odczyt `205d177a710c35bce1fa7e2c21a21f01fb33de23`, podstawa zapisu `e2bf0e8af6218c3524c65cbf3278d1be998b9415`. Zmiany między nimi dotyczą TCN, DG4-07, AZ2-09 oraz rejestrów; 9 wierszy DG01–09 planu nadrzędnego niezmienionych (również względem złożenia).
- Wejście `b53d3f84107e9c6ebf8fb08238d4c906677c0328`, wynik `91558075de8814ddc5ee580b2a51915f1e88050e` (`sources/pl/dg_td_split_2026_12_16/dg06_09/DG-07-koneksje-i-transport-rownolegly.tex`). Wstęp i sekcje 1–3, w. 1–911 wejścia, w. 1–1015 wyniku. 19 oznaczonych jednostek (3 definicje, 7 stwierdzeń, 1 lemat, 1 uwaga, 1 twierdzenie, 6 przykładów), 9 bloków proof, 3 ilustracje; tekst ciągły włącznie z rachunkami okręgu, prostej, naturalnością i dywergencją.
- Nie wykonano formalnego E3/DG-01 ani DK-01; ta część jest częścią jednego audytu naprawczego. Nie uruchomiono składu PDF. Kolejna część: w. 1016–1429, sekcja transportu i bibliografia, nieprzejrzane w tym audycie.
- Wszystkie 27/27 blobów zależności ze złożenia zgodne na odczycie, brak zmian tych ścieżek do podstawy zapisu. Global_detail_audit oraz example_detail_audit nadal potwierdzają RRZ13 i RTPC17 (dokładne zgodne reviewed_blob, E3/verified); DG12 nadal pending/E0. Inventory RTPC17 ma starsze pole blob, ale source_blob i oba rejestry audytowe zgodne z aktualnym źródłem. Bez awansu przez samą migrację.

## Odczyt i naprawy

| Zakres wejściowy | Jednostki i rezultat |
|---|---|
| 1–58 | Hipotezy globalne, notacja pól zgodna z DG03, uprzedzenie znaczenia symbolu transportu na schemacie. Określenie włókien jednoform dla wiązki rzeczywistej i zespolonej, działanie różniczki zespolonej na rzeczywistym wektorze, przypadek r=0. |
| 60–127 | Definicja i stwierdzenie lokalne: reguła Leibniza, typ lokalnej ramki i macierzy, prawo przejścia. Dowód ograniczenia koneksji przez odcięcie działa również na brzegu, bo DG05 daje względne funkcje odcinające. Odwracalność Q i kolumny bazowe dają jednoznaczność; odwrotne sklejenie jest zgodne z Leibnizem. |
| 133–169 | Istnienie: gładki lokalnie skończony podział jedności (DG05, pokrycie trywializujące), przedłużenia zerem z nośnikiem w ramce; suma daje pochodną. Różnica macierzy transformuje się sprzężeniem, co daje End-wartościową jednoformę. Dopisano regułę działania na sekcji. |
| 174–275 | Aksjomaty, lokalność, równoważność opisu na TM i opisu dwuliniowego, wzór we współrzędnych, reguła transformacji z dodatkową drugą pochodną. Dowody lokalności w obu argumentach i punktowej zależności w pierwszym; sprawdzono zmianę współrzędnych i sumowanie. |
| 277–336 | Torsja przed wykazaniem tensorowości, antysymetria, typ (1,2), zgodność z metryką również nieokreśloną; w obu różnicach znoszą się pochodne funkcji. Działanie afiniczne wszystkich tensorów i niepustość. Przykład prostej: c=0 jest konieczne i wystarczające (standardowa pochodna). |
| 338–437 | Trzy kroki Koszula: znaki nawiasów, punktowa jednoznaczność przez niezdegenerowanie oraz możliwość przedłużenia testowego pola, liniowość w Z i X, Leibniz w Y, gładkość przez G^{-1}, symetria/antysymetria odpowiednich sum. Dowód również dla metryki pseudoriemannowskiej. Usunięto nieokreślone nazwy metryk odłożonych do DG19 (bez utraty ich archiwalnych etykiet). |
| 439–523 | Rzut pochodnej dla gładko osadzonej podrozmaitości, dokładny typ D_XY, parametryzacja także przy brzegu. Składowe z drugiej pochodnej F znoszą się symetrycznie, składowe normalne nie wpływają na zgodność; gładkość rzutu w DG06/DG02. Okrąg: jednorodna prędkość, poprawny wektor normalny, rzut składowej stycznej; TikZ zachowany. |
| 525–630 | Wzór Christoffela dla LC; biegunowe: poprawione uzasadnienie zerowych składowych uwzględnia diagonalność G^{-1}, sprawdzono wszystkie kierunki pochodnej pola stałego, opisano ramkę ortonormalną z istniejącego TikZ. |
| 632–695 | Sfera: domena współrzędnych i promień dodatni, poprawne zanikanie składników, skala stała. Półprzestrzeń: metryki i zakres indeksów w dowolnym n, rachunek przez diagonalność, kontrola pionowego kierunku. |
| 697–790 | Kula: domena i dowolna dodatnia gładka funkcja konforemna. Dotychczasowy zapis pochodnej pola tylko wzdłuż krzywej przed definicją zastąpiono ograniczeniem gładkiego pola na całym dysku; kontrola obu składowych. Znikanie symboli w punkcie nie implikuje płaskości. Hiperboloida: dodatni t, pełne sprawdzenie równania geodezyjnej we wszystkich współrzędnych. |
| 792–837 | Naturalność pozostaje w pełniejszej wersji DG06 (przetransportowana koneksja, torsja i zgodność, jednoznaczność), bez powtórzenia. Dywergencja: pole endomorfizmów, typ i ślad; rozwinięcie wyznacznika i identyczność z lokalnym wzorem DG06. |
| 839–911 | Ramka ortonormalna dziedziczy metrykę riemannowską, nie wymaga komutowania; wzór Koszula ma właściwe znaki. Nil: dualna koframka, nawiasy i dokładne 27 składowych, zgodność i torsja. Nie dodano nowego przykładu. |

## Kontrole

- 41 operacji lokalnych; lista: Założenia globalne; Notacja motywacyjna; Typy rzeczywiste i zespolone; Lokalna ramka nad K; Przejścia i typ Q; Jednoznaczność macierzy; Indeksy pokrycia; Działanie różnicy; Typ koneksji afinicznej; Równoważność dwóch definicji; Torsja przed tensorowością; Typ i antysymetria torsji; Działanie afiniczne; Funkcje na prostej; Zgodność pseudo; Usunięcie nieokreślonych metryk; Punktowa jednoznaczność; K jako gładka jednoforma; Hipoteza podrozmaitości; Typ pochodnej otaczającej; Parametryzacja i brzeg; Okrąg i lokalne pole; Zakres wzoru Christoffela; Zera w biegunowych; Uzupełnienie istniejącej kontroli i rysunku; Sfera domena; Zera na sferze; Półpłaszczyzna; Półprzestrzeń n-wymiarowa; Pole w modelu; Domena kuli; Konforemna metryka; Naprawa typu pochodnej na średnicy; Domena hiperboloidy; Kompletna kontrola geodezyjnej; Dywergencja jako ślad; Ramka ortonormalna; Przypomnienie metryki Nil; Rachunek ortonormalności i nawiasów Nil; Pełne pokrycie Nil; Zgodne z DG03 oznaczenie \X(M).
- Symbolicznie (SymPy 1.14) 306 równości, wszystkie dokładnie spełnione: pełne symbole i ślady metryk biegunowej, sferycznej, górnej półprzestrzeni n=2,3,4, kuli i hiperboloidy n=2,3; 5 składowych geodezyjnej, 81 równości Koszula/torsji/zgodności Nil, pochodne pola w dysku i biegunowych, okrąg i reguła zmiany ramki. Kontrole pomocnicze, nie zastępują dowodów.
- 57/57 etykiet, 10/10 proof, 7/7 przykładów, 4/4 wpisów indeksu, 5/5 bloków TikZ identycznych bajtowo. Nie zmieniono wierszy od początku ostatniej sekcji do końca.
- 325 unikatowych etykiet DG01–07; 55/55 wcześniejszych zwykłych wystąpień odsyłaczy zachowanych, 8 nowych lokalnych, razem 63 (35 wewnętrznych, 23 do DG01–06, 5 do przypiętych przyszłych źródeł DG08/09). Trzy kwalifikowane odsyłacze bez zmian. Żadna z dawnych 15 etykiet rozliczonych poza DG07 nie została aktywowana. 
- Skanery z przypiętych wersji check_math_standards, check_chart_terminology, check_lebesgue_notation: zero wskazań dla kandydata, dwa dostępne self-test PASS. To nie jest formalny CI i nie zastępuje technicznego składu.

## Następny krok

Audyt naprawczy 2/2 od sekcji transportu (w. 1016). Następnie jeden wspólny E3/DG-01 i jeden wspólny S3/R3 z DK-01, izolowany odbiór techniczny i przekazanie centralne. DG01–06, DG4/TD4/TG3, rejestry i aktywny katalog bez zmian; formalne odbiory, resolver, docelowy CI/PDF i aktywacja pozostają otwarte.
