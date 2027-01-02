# Grupy Liego — plan prowadzony rozdział po rozdziale

GLR-01–14 są napisane i odebrane wspólnie na gałęzi roboczej. Skrypt nie jest aktywny w produkcyjnym katalogu ani Readerze; właścicieli źródeł nie zmieniano. Baza odczytu `cd55787f1c2c73c91b8135a7aaaf4a2d67949356`. Materiał algebraiczny zostaje w LIE, różniczkowy w DG; geometrie Kleina, rzutowe i Thurstona są poza tomem. Dalsza numeracja według osobno ustalonego planu; jej treści nie przesuwamy automatycznie do 01.

## GLR-01 — Grupy Liego i podstawowe grupy macierzowe

**Cel czytelnika.** Z podanej grupy macierzy umieć otrzymać rzeczywistą strukturę gładką, obliczyć wymiar i przestrzeń styczną przy jedynce oraz wskazać, który argument nie wymaga jeszcze twierdzenia o podgrupie domkniętej.

### Materiał już dostępny i decyzja

| Materiał | Zweryfikowany właściciel | Co robimy w GLR-01 |
|---|---|---|
| Definicja grupy i homomorfizmu gładkiego, translacje, GL nad R/C, O/SO, torus, postać SU(2) | `sources/pl/dg_td_split_2026_12_16/raw/GLR/R29-29-grupy-liego.tex`, blob `a543a0765ade880b52162f396701e2021580529a`, w. 14–165 | Przenieść treściowo tylko pierwszy blok, dostosować oznaczenia i zależności; archiwum zachować. |
| Równania klasycznych grup i tabele wymiarów | `sources/pl/dg_td_split_2026_12_16/raw/appendices/C-c-algebry_grupy_macierzowe.tex`, blob `b2188d7eef0a1f248bec3da2ef287142d732a78f`; SL w. 98–150, U/SU w. 263–357, Sp w. 358ff | Wykorzystać konkretne dane i rachunki, nie kopiować 15 sekcji. Z wyprzedzeniem oznaczyć, gdzie jest wymiar rzeczywisty, a gdzie zespolony. |
| Rozmaitości, wartości regularne, O(n), Tⁿ | DG-01 `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf`, `tw:przeciwobraz`, `prz:torus` | Podlinkować konstrukcję i wynik wartości regularnych; nie powtarzać wstępu do rozmaitości. |
| Wyznacznik i rachunek hermitowski | AL-06 `thm:lin6-laplace`, AL-12 `def:lin12-hermitowska` | Odsyłacze oraz jawna konwencja sprzężenia; bez powtarzania algebry liniowej. |
| Grupa abstrakcyjna, topologia grupy, składowa jedynki, twierdzenie o funkcji uwikłanej | AA-01, GRTOP-02/04, AM2-22 | Wiedza wejściowa; GRTOP ma oddzielnego kandydata, nie jest przesłanką techniczną do złożenia tego szkicu. |

### Pięć sekcji i własne uzupełnienia

1. **Definicja i pierwsze konstrukcje.** Z R29: gładkość działań i translacje. Dodać iloczyny, otwarte podgrupy i przypadek wymiaru zero z jawną przeliczalną bazą. Dyfeomorfizmy translacji dają identyfikację przestrzeni stycznych; nie wprowadzamy tu nawiasu.
2. **Macierze odwracalne i warunek wyznacznika.** Wykorzystać GL, dopisać pełny dowód regularności SL nad R i C z różniczki determinanty i jawnym argumentem na surjektywność; osobno rzeczywisty kowymiar 1 albo 2.
3. **Grupy ortogonalne i unitarne.** O/SO związać z DG-01. Dla U rozszerzyć ten sam argument o hermitowską przeciwdziedzinę i jawne rozwiązanie równania na różniczkę; dla SU zbadać determinantę U(n)→T i jej rzeczywistą surjektywną różniczkę. Dać tabelę przestrzeni stycznych i sprawdzić n=1.
4. **Przykłady geometryczne w toku.** Torus zestawić z odsyłaczem do DG-01; SU(2) opisać przez sferę S³, bez powtarzania pracy nad konstrukcją nakrycia SU(2)→SO(3).
5. **Rzeczywista grupa symplektyczna.** Jedno konkretne równanie zachowania formy i analogiczny dowód regularności, potrzebny geometrycznie. Na później: zespolona i zwarta grupa symplektyczna oraz pełne tabele; nie mylić oznaczeń Sp(2n,R) i Sp(n).

**Nie przenosić do rozdziału 01:** nawiasu, pól niezmienniczych ani Ad/ad (GLR-02), odwzorowania wykładniczego i BCH (GLR-03), twierdzenia o podgrupie domkniętej (GLR-04), gładkich grup rzutowych i ilorazów (GLR-05/06) ani nakrycia SU(2)→SO(3) (GLR-06). Nie zakładać żadnego z tych wyników w dowodach pierwszych przykładów.

**Stan:** GLR-01 przeszedł lokalny odbiór PDF i odsyłaczy (`aebe388e5a7a1e3557152dee1df01c1e3228e00e`); brak aktywacji produkcyjnej.

## GLR-02 — Pola lewoniezmiennicze i algebra Liego grupy

**Cel czytelnika.** Skonstruować nawias przy jedynce, wyprowadzić funktorialność i obliczyć działanie adjungowane oraz formę Maurera–Cartana przy ustalonej konwencji znaków.

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-02 |
|---|---|---|
| Identyfikacja z polami niezmienniczymi oraz komutator macierzy | Archiwum R29, blob `a543a0765ade880b52162f396701e2021580529a`, w. 166–396 | Wykorzystano dowód i rachunek macierzowy; rozbudowaną geometrię Nil zostawiono w jej właścicielu, samą grupę zaplanowano dla GLR-08. |
| Sprzężenie i różniczka homomorfizmu | To samo R29, w. 762–940 | Ujęto bez eksponenty: powiązanie pól nie wymaga dyfeomorfizmu, a przejście Ad → ad opiera się na lokalnym przepływie. |
| Nawias pól, przepływ, pochodna Liego | DG-02, blob `022574d4c9f8e5d5a2f8aa8f3a4bc0212d1f76b3` | Odsyłacze do istniejących definicji i twierdzeń; nie przedrukowujemy ich dowodów. |
| Formy różniczkowe i różniczka zewnętrzna | DG-10, blob `fd6563b1969cfbedf9fd9d0635786e2fec6c9661` | Odsyłacze; dopisano formę Maurera–Cartana i wyprowadzono równanie składowo. |
| Klasyfikacja i teoria abstrakcyjnych algebr Liego | Osobny skrypt LIE, np. LIE-01 `67d72215e00f3b20eb84e56bc9b530651f6e9a57` | Nie przenosimy klasyfikacji, teorii strukturalnej ani reprezentacji. |

**Kolejność:** pola lewoniezmiennicze → nawias i różniczka homomorfizmu → działanie adjungowane → forma Maurera–Cartana. Podgrupy jednoparametrowe, eksponenta i BCH pozostają w GLR-03.

**Stan:** zapisano szkic `drafts/pl/lie_groups/02-pola-lewoniezmiennicze-i-algebra-liego-grupy.tex`; cele pięciu odsyłaczy zewnętrznych i dwóch wewnętrznych sprawdzono w źródłach. Audyt naprawczy, E3/DG-01, S3/R3 z DK-01 i lokalny odbiór techniczny są zapisane. Zgodnie z decyzją autora GLR-03 zaczęto przed tym odbiorem. Archiwum pozostało bez zmian.

## GLR-03 — Podgrupy jednoparametrowe i odwzorowanie wykładnicze

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-03 |
|---|---|---|
| Podgrupy jednoparametrowe, zupełność, eksponenta, przykłady macierzowe i torus | R29, blob `a543a0765ade880b52162f396701e2021580529a`, w. 397–761 | Wykorzystano argument z jednolitego czasu istnienia i zestawiono obrazy domknięty oraz gęsty. Archiwum pozostaje bez zmian. |
| Istnienie, jednoznaczność i gładkość przepływu | DG-02, blob `022574d4c9f8e5d5a2f8aa8f3a4bc0212d1f76b3`, `thm:przeplyw` | Odsyłacz; gładkość eksponenty uzasadniono przepływem gładkiego pola na produkcie z przestrzenią parametrów. |
| Forma Maurera–Cartana i ad | GLR-02, blob `48bc62dbac7917abcaa22a635ed661f04adc4924` | Bez powtarzania ich teorii. Wyprowadzono różniczkę eksponenty i lokalny, zbieżny BCH. |
| Automatyczna gładkość ciągłych homomorfizmów | Brak tego dowodu w wykorzystanym bloku R29 | Dopisano argument dyadyczny dla prostej i współrzędne wykładnicze dla ogólnej grupy Liego. |

**Stan:** szkic `drafts/pl/lie_groups/03-podgrupy-jednoparametrowe-i-odwzorowanie-wykladnicze.tex` zapisany. Audyty matematyczne, E3/DG-01 i R3/S3 zapisane. Izolowany Reader: wszystkie cztery cele rozpoznane; skład i ogląd PDF zakończono, po odzyskaniu pakietu polskiego LaTeX-a. Twierdzenie o podgrupie domkniętej pozostaje w GLR-04.

## Rytm dalszych prac

Od GLR-05 w tym skrypcie po szkicu wykonujemy dwa odczyty naprawcze: pierwszy całościowy, drugi sceptyczny, nastawiony na kontrprzykłady i ukryte założenia. Potem wykonujemy jeden wspólny E3/DG-01 i jeden wspólny R3/S3 z kontrolą DK-01. Nie otwieramy ponownie wcześniejszych audytów wyłącznie ze względu na tę decyzję. Po domknięciu matematyki przechodzimy do następnego rozdziału; skład próbny i kontrola Readera mogą być domykane osobno i nadal są wymagane przed formalnym odbiorem. Zaległe R3/S3 i lokalny odbiór GLR-02 zostały domknięte po ósemce. Nic nie aktywowano w produkcji.

## GLR-04 — Podgrupy domknięte i podgrupy immersyjne

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-04 |
|---|---|---|
| Wzmianka o twierdzeniu Cartana, zastosowanie do (G/H) | Archiwum geometrii Kleina R29a, blob `bc49c861916db340f107af7e156b3bb0fda19f2e`, `thm:klein-iloraz-liego` | Wynik użyty z zewnątrz; nie przenosimy geometrii Kleina ani teorii ilorazu. |
| Eksponenta, zbieżny BCH, przykład torusa | GLR-03, blob `4c86e2021a1c4d884a479b5ab8a53ec7c0247993` | Wykorzystano wyniki bez powtarzania ich dowodów; torus służy wyłącznie do odróżnienia immersji od osadzenia. |
| Dowód twierdzenia Cartana i całkowanie podalgebry w obrębie grupy | Brak dowodów w wykorzystanym R29 i R29a | Napisano dowody: kierunki podgrupy, przekrój wykładniczy Cartana i atlas spójnej podgrupy immersyjnej. |

**Stan:** szkic `drafts/pl/lie_groups/04-podgrupy-domkniete-i-immersyjne.tex` zapisany. Zapisano audyt naprawczy, E3/DG-01 i R3/S3. Odbiór techniczny pozostaje osobno. Gładkość ilorazu i działania są przedmiotem GLR-05.

## GLR-05 — Działania gładkie i przestrzenie jednorodne

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-05 |
|---|---|---|
| Rząd odwzorowania orbity i identyfikacja ze zbiorem orbit | Archiwum R29a, blob `bc49c861916db340f107af7e156b3bb0fda19f2e`, `lem:klein-rzad-orbity`, `thm:klein-orbita-iloraz` | Wykorzystano ogólne narzędzia; geometria Kleina i późniejsze modele pozostają odrębne. |
| Stały rząd i lokalna postać submersji | DG-01, blob `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf` | Dwa dokładne odsyłacze, bez kopiowania dowodów analizy różniczkowej. |
| Twierdzenie o domkniętej podgrupie | GLR-04, blob `8f16fb9ae26466c8e07a1e11c68b2e55d34db0e4` | Zastosowano do stabilizatorów. Rozdzielono osadzoną podgrupę H od rozmaitości warstw G/H. |
| Konstrukcja gładkiego G/H (w R29a przytoczona z zewnątrz) | Archiwum R29a, `thm:klein-iloraz-liego` | Dopisano dowód z przekrojami wykładniczymi, atlasem ilorazu, jednoznacznością i trywializacją wiązki głównej. |
| Właściwość, orbity i iloraz | GRTOP-09 daje tło topologiczne na ITER6 | Rozdzielono immersję orbity, osadzenie przy działaniu właściwym i gładki iloraz całej przestrzeni przy działaniu wolnym i właściwym. Nie powtarzano topologicznego rozdziału GRTOP. |

**Stan:** szkic `drafts/pl/lie_groups/05-dzialania-gladkie-i-przestrzenie-jednorodne.tex` zapisany. Oba odczyty naprawcze, E3/DG-01 i R3/S3 zapisane; odbiór techniczny osobno. Nakrycia grupowe pozostają w GLR-06.

## GLR-06 — Nakrycia grupowe i ilorazy centralne

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-06 |
|---|---|---|
| Nakrycia, podnoszenie, nakrycie uniwersalne i grupy podstawowe okręgu oraz sfery | AT-04, blob `2f9c415001ae94d1a5b61d542f3aa7733f178f40` | Odsyłacze, nie powtarzamy topologicznych dowodów. |
| Nakrycie SU(2) → SO(3) | R29, blob `a543a0765ade880b52162f396701e2021580529a`, w. 941 i nast.; gładkie SU(2) z GLR-01 | Zachowano model kwaternionowy, porządek dowodu i jawne sprawdzenie lokalnego dyfeomorfizmu. Nie przenosimy ogólnej teorii grup spinowych z AL-27. |
| Iloraz przez podgrupę centralną | GLR-05, blob `8e6901b6b9feb09131328409a342fd839875b139` | Użyto atlasu gładkiego ilorazu i lokalnych przekrojów. |
| Struktura grupy na nakryciu uniwersalnym i nakrycia pośrednie | W R29 istnieją uwagi o przykładach, brak pełnego dowodu tego ciągu w wykorzystanym bloku | Dopisano konstrukcję działań przez podnoszenie, własność środka, identyfikację jądra z grupą podstawową i klasyfikację nakryć pośrednich. |
| SL(2,ℝ) i PSL(2,ℝ) | Wykorzystano ogólną teorię powyżej, bez przejmowania wykładu geometrii trójwymiarowej | Wyprowadzono jawne współrzędne QR, grupy podstawowe i indeks jąder; związek z modelami geometrycznymi pozostaje w osobnym skrypcie. |

**Stan:** szkic `drafts/pl/lie_groups/06-nakrycia-grupowe-i-ilorazy-centralne.tex` zapisany. Zapisano oba audyty naprawcze, E3/DG-01 i R3/S3; odbiór techniczny osobno.

## GLR-07 — Całkowanie homomorfizmów i algebr Liego

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-07 |
|---|---|---|
| Różniczka homomorfizmu i naturalność eksponenty | GLR-02 i GLR-03 | Wykorzystano do jednoznaczności na grupach spójnych i do kontroli rachunku na okręgu. |
| Podgrupa immersyjna związana z podalgebrą | GLR-04 | Zastosowano do wykresu homomorfizmu algebr; dopisano pełne przejście od wykresu do homomorfizmu grup Liego. |
| Kryterium podnoszenia i nakrycia grupowe | AT-04, blob `2f9c415001ae94d1a5b61d542f3aa7733f178f40`, i GLR-06, blob `bd7ac359de3381b2fe02a3423acd77ad61d6e086` | Bez powtarzania topologii. Dopisano dokładne kryterium zejścia homomorfizmu z nakrycia. |
| Twierdzenie Ado | LIE-21, blob `30750381649f75e60a4021df88bd50b8494d25b1`, cel `lie:thm:ado` | Jeden konkretny odsyłacz; bez przenoszenia dowodu. Dopisano zastosowanie do istnienia i jednoznaczności grupy jednospójnej oraz do jej centralnych ilorazów. |

**Stan:** szkic `drafts/pl/lie_groups/07-calkowanie-homomorfizmow-i-algebr-liego.tex` zapisany. Dwa audyty naprawcze, E3/DG-01 i R3/S3 zapisane; odbiór techniczny osobno. GLR-08 pozostaje rozdziałem o grupach nilpotentnych i rozwiązalnych.

## GLR-08 — Grupy nilpotentne, rozwiązalne i rozkład Leviego

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-08 |
|---|---|---|
| Algebraiczne szeregi i rozkład Leviego | LIE-02; LIE-20, blob `874dc9a53b47c5ff7da00e20798862e61823222a`, `lie:thm:levi-decomposition` | Nie przenosimy dowodu algebraicznego. Opisujemy przejście od algebr do spójnych grup i rolę domknięć szeregów. |
| BCH, podgrupy domknięte, nakrycia i całkowanie | GLR-03/04/06/07, ostatni blob GLR-07 `2c3f050bb80e45f4fb05f011055b2147161a7f2a` | Dopisano globalną eksponentę dla jednospójnej grupy nilpotentnej oraz globalny rozkład Leviego z przejściem przez iloraz centralny. |
| Grupa Heisenberga i Sol | Archiwum R29 i materiał 3D dotyczący modeli | Tylko prawo działania, algebra i szeregi grup Nil i Sol; bez powtarzania ich geometrii. |
| Przykład U(2) | Klasyczne grupy macierzowe z GLR-01 | Pokazano wspólny element centralny czynników mimo rozłączności algebr; bez klasyfikacji grup zwartych. |

**Stan:** szkic `drafts/pl/lie_groups/08-grupy-nilpotentne-rozwiazalne-i-rozklad-leviego.tex` zapisany. Dwa audyty naprawcze, E3/DG-01, R3/S3 i lokalny odbiór techniczny są zapisane. Zgodnie z decyzją autora powrót do GLR-02 wykonano po lokalnym odbiorze ósemki. Następny rozdział: GLR-09.

## GLR-09 — Zwarte grupy Liego, maksymalne torusy i grupa Weyla

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-09 |
|---|---|---|
| Unormowana miara Haara i uśrednianie | GRTOP-07 na aktualnym ITER6, blob `fc8b306d0c970d7c572534cb7703c98de491eb0a`; GRTOP-11 ma analogiczne uśrednianie dla reprezentacji | Odsyłacz do jednoznaczności miary i krótki rachunek dla Ad; nie powtarzamy teorii Haara ani Petera–Weyla. Przy izolowanym odbiorze na starszej bazie źródło GRTOP-07 trzeba pobrać z ITER6 po PR #84. |
| Koszul, Hopf–Rinow i Bonnet–Myers | DG-12 `f48e3bf423b972633da5ea1c541e955cacf11a0c`, DG-13 `f5709468c5d9b0cf15dd436f8feacd606f147a33`, DG-14 `9c37b778ec2f2723b6fee36def1ee5a7afc9af15` | Użyto do wzoru na geodezyjne metryki obustronnie niezmienniczej i zwartości jednospójnej realizacji półprostej. |
| Układy pierwiastków i grupy Weyla | LIE-01, blob `67d72215e00f3b20eb84e56bc9b530651f6e9a57` | Wyłącznie odsyłacz do algebrowej teorii; tu normalizator torusa, sprzężoność w grupie i krata okresów. |
| Nakrycia centralne, Lie III | GLR-06/07 | Rozwinięto globalną postać `(torus × zwarta grupa półprosta)/F` i dwie kraty wynikające z jądra nakrycia. |

**Stan:** szkic `drafts/pl/lie_groups/09-zwarte-grupy-liego-maksymalne-torusy-i-grupa-weyla.tex` zapisany. Dwa audyty naprawcze, E3/DG-01 i R3/S3 zapisane. Odbiór techniczny pozostaje osobno.

## GLR-10 — Rozkłady polarne, Cartana i Iwasawy

| Materiał | Zweryfikowany właściciel | Decyzja dla GLR-10 |
|---|---|---|
| Rozkład polarny, QR i wartości osobliwe | AL-15, blob `ebba5da8f3de2f328104ad2d69475c065b7b9af1`, trzy odsyłacze do istniejących twierdzeń | Nie kopiujemy ogólnych dowodów algebry liniowej. Wykorzystano je, aby wykazać gładkość i rozróżnić rozkłady grupowe. |
| Grupy macierzowe i twierdzenie Cartana o podgrupie domkniętej | GLR-01/04 | Wykorzystano do osadzenia grup zachowujących formę nieokreśloną i powiązania rozkładu z inwolucją. |
| (KAK), (KAN) i rozkład polarny w zastosowaniach | GLR-09 dostarcza kontekstu grup zwartych (blob `68e6c28b4f6927823e957526cad066adf6ca2290`) | Dopisano dowody dla SL(n,ℝ), O(p,q) i U(p,q), z jawnym rozróżnieniem jednoznacznego środkowego parametru KAK od jednoznacznego rozkładu KAN. |
| Blok hiperboliczny i dwuwymiarowy rachunek | Przykłady macierzowe dla późniejszej geometrii | Bez wykładu geometrii modelowej i rzutowej; ogólny rozkład Iwasawy grup półprostych zostaje poza tym rozdziałem. |

**Stan:** szkic `drafts/pl/lie_groups/10-rozklady-polarne-cartana-i-iwasawy.tex` zapisany. Następnie dwa audyty naprawcze. Rozdział GLR-11 zostaje właścicielem izotropii, metryk niezmienniczych i dalszych narzędzi na G/H.

## GLR-01–10 — celowana rewizja przejść dowodowych (2026-12-21)

Podstawa odczytu: `50a6ed53d84fb65edb391bff673fd816f7f13318`. Na życzenie autora przejrzano wszystkie 43 wyodrębnione dowody, uzasadnienia w tekście i przykłady. Nowe wyniki w GLR mają mieć uzasadnione przejścia; wcześniejsze wyniki mają dokładny odsyłacz i jawne zastosowanie, bez kopiowania ich dowodów. Zmieniono tylko wskazane miejsca; etykiet, twierdzeń i zakresu nie zmieniano. Nie nadawano certyfikatów produkcyjnych.

| Rozdział | Dowody | Wynik odczytu | Blob po rewizji |
| --- | ---: | --- | --- |
| GLR-01 | 4 | Regularność przeciwobrazu, grupy specjalne i przypadek symplektyczny; dokładny cel DG-01. | `5a7d58e22175d8d8148e8591726937882c61d3d3` |
| GLR-02 | 4 | Pola, nawias, różniczka homomorfizmu, Ad–ad i Maurer–Cartan; bez zmiany. | `8929d832d2faaaada4c07be93761fcd6bc169010` |
| GLR-03 | 4 | BCH: stopnie parametru, skąd biorą się nawiasy i dlaczego indukcja się zamyka. | `4a79646186bc04fb09af2f9825e991483badcbe2` |
| GLR-04 | 5 | Podgrupa immersyjna: wyprowadzenie zmiany współrzędnych zamiast samego wzoru. | `7b7f22349c918b3f0c714ae50b03a3b94288b4a8` |
| GLR-05 | 5 | Iloraz: kierunki porównania dwóch struktur i rachunek zgodności trywializacji z działaniem. | `388d6dd138febda4ef71ad73894f8cf6f39f8353` |
| GLR-06 | 4 | Nakrycia pośrednie: porównanie dwóch podniesień mnożenia; jądro sprzężenia kwaternionowego. | `ca7a60d339ce5f0d5e67bdac2bb27e277df1f288` |
| GLR-07 | 4 | Lie III: różniczka immersji, następnie różniczka nakrycia; dokładne odsyłacze do użytych twierdzeń. | `cc7faec1016b64cd7727f2c828775b3270afbb38` |
| GLR-08 | 3 | Indukcje w obu szeregach, lokalne tożsamości wielomianowe i mnożenie w rozkładzie Leviego; rachunek w Nil. | `376d424aa896f55cd092e5d2fabd2f4f15bc5a12` |
| GLR-09 | 5 | Koszul: trzy składniki, znak i przejście do koneksji; dokładny odsyłacz do wolności podgrupy i argument w przykładzie Weyla. | `6a76accc0449f0b0d688768f3064eae2a8cc55c5` |
| GLR-10 | 5 | Całka skalarna dla logarytmu, pochodna rezolwenty i jawna odwrotność rozkładu Cartana. | `f4455d6641c94d5a7750cd3206939407dccc0326` |

Nowy zewnętrzny odsyłacz w GLR-09 wskazuje istniejący dowód w AT-02 (`def:at-wolna-prezentacja`). W GLR-01 ponowiono istniejący cel DG-01, a nowe cele wewnętrzne w GLR-07 i GLR-10 już istnieją w tomie. Lokalna kontrola powtórzona dla zmienionych miejsc; zgłoszenie do produkcyjnego Readera i CI nie jest częścią tej rewizji. Podgląd 41-stronicowy wysłany przed rewizją pozostaje osobną migawką.

## GLR-11 — Izotropia i metryki niezmiennicze

**Cel:** uzyskać opis przestrzeni stycznej do (G/H), reprezentację izotropii, jądro działania oraz klasyfikację metryk (G)-niezmienniczych przez dane w punkcie bazowym. Przestrzenie jednorodne jako rozmaitości i wiązka główna pozostają w GLR-05; miary nie dowodzimy ponownie (GRTOP-07). Geometrie Kleina, geometrię rzutową i modele Thurstona pozostawiamy w odrębnych częściach.

**Źródło:** `drafts/pl/lie_groups/11-izotropia-i-metryki-niezmiennicze.tex`, blob `877b1a07116b912e67c3ab636b5cf66c98af3401`. Zależności: GLR-05 `388d6dd138febda4ef71ad73894f8cf6f39f8353` (gładki iloraz, przekroje, przykład sfery), GLR-02 `8929d832d2faaaada4c07be93761fcd6bc169010` (Ad–ad), GLR-01 `5a7d58e22175d8d8148e8591726937882c61d3d3` (zwartość grupy ortogonalnej); odsyłacze zewnętrzne do DG-01 i GRTOP-07.

- **Odczyt naprawczy 1:** obliczono różniczkę i jej przejście na iloraz; wyprowadzono (F_{gh}=F_g\rho(h)) i (F_{ag}=(d\lambda_a)F_g) bez utożsamiania przestrzeni stycznych; sprawdzono gładkość przez lokalny przekrój.
- **Odczyt naprawczy 2:** sprawdzono (H=G), (H=\{e\}) i niespójny stabilizator. Domknięcie obrazu bierzemy w (\mathrm{GL}(V)); zwartość samego (H) jest wystarczająca, ale nie jest warunkiem koniecznym. Nie zastępujemy niezmienniczości względem całego (H) niezmienniczością względem jego algebry. Dodatniość całki wynika z dodatniego minimum oraz z odwracalności wszystkich elementów zwartej grupy.
- **E3 / DG-01, odczyt lokalny:** przypadek sfery kontynuuje przykład GLR-05, z osobnym wymiarem jeden. Rachunek izotropii na (T_oS^n), polaryzacja i jednoznaczność metryki są jawne. Próbny Reader rozwiązał 10/10 odsyłaczy. Nie nadajemy formalnej bramki produkcyjnej.
- **R3/S3, odczyt lokalny:** sprawdzono typy (q,J,F_g,\rho), obie topologie użyte w dowodach i przypadek zerowej przestrzeni stycznej. Metryka i dopełnienie reduktywne mają różne założenia; dopełnienie nie musi być podalgebrą.

**Następnie:** GLR-12, podgrupy dyskretne i kraty. Bez integracji produkcyjnej.

**Korekta językowa GLR-01 (2026-12-21).** W dowodzie otwartości \(\mathrm{GL}(n,\mathbb K)\) zastąpiono niejasny skrót zdaniem: „Wyznacznik jest ciągły, więc zbiór macierzy o niezerowym wyznaczniku jest otwarty”. Bez zmiany znaczenia, hipotez i etykiet. Aktualny blob po korekcie: `f64a47fba7365bd8ed41c34ae53a3f69da087414`; tabela rewizji dowodowej wyżej opisuje wcześniejszą migawkę.

## GLR-01–11 — pełny przegląd językowy (2026-12-21)

Na życzenie autora odczytano rozdziały od początku do końca, łącznie z definicjami, twierdzeniami, dowodami i przykładami. Wyszukiwanie zwrotów służyło kontroli powtórzeń, nie zastępowało lektury. Poprawiono 96 miejsc: kalki, sztuczne skróty, zdania bez wyraźnego podmiotu oraz niejasne opisy kroków. Występujące w starszej migawce „niezerowość ciągłego wyznacznika jest warunkiem otwartym” poprawiono osobno przed tą rundą. Nie zmieniono tez, zestawu jednostek, etykiet ani celów odsyłaczy. Nie aktywowano żadnego rozdziału produkcyjnie.

| Rozdział | Poprawione miejsca | Blob po odczycie |
| --- | ---: | --- |
| GLR-01 | 10 | `24697547984b31f8c57c03cd5b16fa3584fc66d5` |
| GLR-02 | 5 | `8b9f98e276e7aef59fe8e8ccc00998165bf55ed4` |
| GLR-03 | 11 | `03e36f8238eab00d64c5dbcf4309ccbcaa6cba0a` |
| GLR-04 | 9 | `1a02a53f186ffd09d56733974963a4e357116b25` |
| GLR-05 | 7 | `6432448eef14be27ef6b7b78a3d23b21d45a6467` |
| GLR-06 | 8 | `47856b8dfc9a29062eaf70e9ed28cac47c49310c` |
| GLR-07 | 4 | `b052c653cf538c211b85ff16e63a112e433e1f69` |
| GLR-08 | 11 | `ed2aa0950350595357035008a7a8e915d010781f` |
| GLR-09 | 14 | `5f7ff3c04190092febf0d266b93f78f8d621f8dd` |
| GLR-10 | 9 | `3f518e050c2ece7e27d6aa293053f6197d662b79` |
| GLR-11 | 8 | `9f2319439aa28ae164f0adc7e654b6a92c36482c` |

Podstawa: `c3ce213b6eab53d48872a7642324d03a8a89597c`. Lokalna kontrola terminologii: 11 plików, 0 naruszeń. Izolowany Reader: 78/78 odsyłaczy, w tym 45 wewnętrznych i 33 zewnętrzne. Następnie powrót do GLR-12.

## GLR-12 — Podgrupy dyskretne i kraty

**Cel i właściciel:** GLR-12 dowodzi domkniętości, właściwości i nakrycia dla działania podgrupy dyskretnej oraz opisuje istnienie i jednoznaczność miary na lewym ilorazie. Z GLR-05 bierzemy gładki iloraz działania wolnego i właściwego, z GLR-06 podnoszenie i nakrycia, z GLR-08 prawo grupowe Nil; wynik Haara zostaje w GRTOP-07. W rozdziale nie klasyfikujemy krat ani modeli Thurstona.

**Źródło:** `drafts/pl/lie_groups/12-podgrupy-dyskretne-i-kraty.tex`, blob `10bd109fe433ac2915d0db4f05d0c08847c04c60`, na podstawie `ee0e59818ef16bff586ae754be6f87cf54e00d56`. Wejścia: GLR-05 `6432448eef14be27ef6b7b78a3d23b21d45a6467`, GLR-06 `47856b8dfc9a29062eaf70e9ed28cac47c49310c` i GLR-08 `ed2aa0950350595357035008a7a8e915d010781f`.

- **Audyt naprawczy 1:** osobno wykazano domkniętość i właściwość; nakrycie sprawdzono przez rozłączne lewe przesunięcia dziedziny. Podniesienie miary zdefiniowano przez zliczanie punktów włókna na rozłącznym podziale borelowskim.
- **Audyt naprawczy 2:** sprawdzono strony translacji, kolejność mnożenia końców podniesień dla nieabelowej Γ oraz przypadki grupy dyskretnej, trywialnego jądra i kraty nienormalnej. Wniosek o unimodularności rozdzielono dla miary skończonej i dla zwartego ilorazu, bez zakładania niezmienniczości lewej gęstości względem prawej translacji.
- **E3 / DG-01, odczyt lokalny:** obliczono półotwartą dziedzinę fundamentalną Nil, jednoznaczność na brzegu, oba jakobiany i komutator poza kratą. Kontrola na liczbach wymiernych: 64 000 sprawdzeń reprezentantów. Zwartości nie użyto w definicji kraty.
- **R3 / S3, odczyt lokalny:** sprawdzono domkniętość, działanie, miary i oznaczenia. Znaki w definicji funkcji modularnej związane jawnie z wyborem lewej gęstości. 
- **Odbiór techniczny lokalny:** Reader 10/10 odsyłaczy, terminologia 0 naruszeń, 51 stron tomu, GLR-12 na stronach 48–51 pliku, bez ostrzeżeń składu. Brak deklaracji formalnego CI produkcyjnego.

**Następnie:** GLR-13, grupy strukturalne w wymiarach trzy i cztery. Nie scalano do ITER6.

## GLR-13 — Grupy strukturalne w wymiarach 3 i 4

**Zakres i źródła:** jawne nakrycie kwaternionowe w wymiarze cztery, zgodność ze `Spin(4)`, działanie na częściach samodualnej i antysamodualnej oraz `Spin^c(4)` z charakterem wyznacznikowym. Wymiar trzy wykorzystuje stabilizator wektora i wcześniej dowiedzione nakrycie w GLR-06 (blob `47856b8dfc9a29062eaf70e9ed28cac47c49310c`). Konstrukcja Clifforda i ogólne grupy Pin/Spin zostają w AL-27 (blob `a9707a48758aed713e8fb96018e9d0701cd6ee62`). Podnoszenie przez nakrycie i jednospójność sfery przywołano dokładnie z AT-04. Struktury spinowe na rozmaitościach, przeszkody topologiczne i teoria wiązek w geometrii czterowymiarowej pozostają poza rozdziałem.

**Źródło:** `drafts/pl/lie_groups/13-grupy-strukturalne-w-wymiarach-3-i-4.tex`, blob `32994a9ae1a4277e0556465337785e7994e9667e`, na podstawie `c5392cdeac73d14ad59dd2d6cac30debaef02972`.

- **Audyt naprawczy 1:** grupa obrotów i surjektywność, pochodna kwaternionowego działania i przejście od topologicznej do gładkiej struktury. Rozpisano spójność dziedziny zdefiniowanej przez słowa parzyste w algebrze Clifforda, aby zastosowanie jednoznaczności nakryć nie pomijało założenia.
- **Audyt naprawczy 2:** niezależnie sprawdzono orientację bazy Hodge'a, kolejność prawego mnożenia oraz trzy różne jądra związane ze `Spin^c(4)`. Po zmianie orientacji nazwy obu przestrzeni własnych zamieniają się; tekst ustala orientację przed rachunkiem.
- **E3 / DG-01, odczyt lokalny:** rachunek na wszystkich parach bazowych i 17 496 dokładnych sprawdzeń kwaternionowych zgodnych z oboma wzorami na działanie. Wyprowadzono wszystkie znaki w tabeli, a nie tylko pierwszy wiersz.
- **R3/S3, odczyt lokalny:** sprawdzono dziedziny, przeciwdziedziny, identyfikacje metryczne i orientacje obu przestrzeni form, a także dobrze określone projekcje i wyznaczniki reprezentacji.
- **Odbiór techniczny lokalny:** 11/11 odsyłaczy w próbnym Readerze, 0 naruszeń terminologii i próbny tom GLR-01–13 ma 55 stron. Brak deklaracji CI produkcyjnego.

**Następnie:** wspólny odbiór skryptu GLR-01–13. Niczego nie scalano do ITER6.

## GLR-01–13 — wspólny odbiór lokalny

[Raport odbioru całego tomu](../../audits/lie_groups/2026-12-21-GLR-globalny-odbior-lokalny.md) zbiera zgodność zależności i oznaczeń oraz wyniki: 100/100 odsyłaczy, 55 stron i 13 rozdziałów. Następnie osobny odbiór produkcyjny; bez scalenia do ITER6.

## GLR-10 — plan rozszerzenia na spójne grupy półproste

**Zakres zatwierdzony do planowania.** Ogólne rozkłady Cartana i Iwasawy dla spójnej rzeczywistej grupy Liego \(G\) o półprostej algebrze \(\mathfrak g\) i skończonym centrum, z zastosowaniem do przestrzeni \(G/K\). Rozdział zachowuje obecne przykłady macierzowe i etykiety. Nie przenosimy klasyfikacji algebr rzeczywistych ani układów pierwiastków. Nie zmieniamy przyjętego tomu przed napisaniem i kontrolą rozszerzenia.

**Co jest już dostępne.**

| Potrzebny wynik | Właściciel i dokładny cel | Zastosowanie |
| --- | --- | --- |
| Inwolucja Cartana: istnienie i dodatniość formy \(B_\theta\) | LIE-23: § o istnieniu inwolucji, `lie:thm:cartan-involution-existence`, `lie:def:cartan-involution` | Wybór \(\theta\) bez ponawiania dowodu o formach zwartych. |
| Rozkład \(\mathfrak k\oplus\mathfrak p\), reguły nawiasów, sprzężenie operatorów \(\operatorname{ad}\) | LIE-23: `lie:prop:cartan-decomposition`, `lie:prop:cartan-adjoint` | Operator \(\operatorname{ad}H\) dla \(H\in\mathfrak p\) jest samosprzężony względem \(B_\theta\). |
| Potęgi dodatnio określonego automorfizmu zachowują nawias | LIE-23: `lie:thm:spectral-automorphism-powers` | Oba czynniki rozkładu polarnego w obrazie adjungowanym pozostają automorfizmami; różniczkujemy \(P^t\) w zerze. |
| Derywacje półprostej algebry są wewnętrzne | LIE-19: opis \(H^1(\mathfrak g,\mathfrak g)\) przez derywacje; LIE-20: `lie:cor:whitehead-one-descent` | Wprost otrzymujemy \(\operatorname{Der}(\mathfrak g)=\operatorname{ad}\mathfrak g\). Nie zakładamy domkniętości \(\operatorname{Ad}(G)\); wyprowadzamy ją z utożsamienia z \(\operatorname{Aut}(\mathfrak g)^\circ\). |
| Rozkład polarny i gładki logarytm, nakrycia, iloraz i metryka niezmiennicza | GLR-10 (dotychczasowe sekcje), GLR-04, GLR-06 i GLR-11 | Części \(G/K\) nie czynimy zależnością wcześniejszą niż GLR-11. W GLR-10 kończymy na strukturze gładkiej i inwolucji, a metrykę i symetrię riemannowską domykamy krótkim wnioskiem w GLR-11. |

Podstawa LIE-23: `cd8d99494c6eecad8f8e88a55a109be8aa9a9549`; LIE-20: `874dc9a53b47c5ff7da00e20798862e61823222a`. Nie znaleziono w sprawdzonych źródłach LIE i geometrii różniczkowej systematycznego bloku o pierwiastkach ograniczonych i rozkładzie \(KAN\) dla tej klasy grup. Negatywny wynik dotyczy tego zakresu, nie całego archiwum. Pełnej teorii układów pierwiastków ograniczonych nie potrzeba do samego rozkładu.

**Kolejność dowodów i blokady przewidziane z góry.**

1. **Grupa adjungowana i Cartan \(K\exp\mathfrak p\), ok. 3–4 str.** Zamkniętość \(\operatorname{Aut}(\mathfrak g)\) w \(\mathrm{GL}(\mathfrak g)\) odczytać z równań zachowania nawiasu. Pokazać dwa kierunki identyfikacji jej algebry z derywacjami: różniczkowanie równań oraz \(\exp(tD)\) zachowujące nawias z reguły Leibniza. Z Whiteheada i twierdzenia o funkcji odwrotnej dostać \(\operatorname{Ad}(G)=\operatorname{Aut}(\mathfrak g)^\circ\); jądro jest centrum, bo \(\exp\) lokalnie generuje grupę spójną. Dla automorfizmu \(A\) wyprowadzić \(A^*=\theta A^{-1}\theta\). Rozłożyć \(A=UP\), pokazać, że \(P^t\) jest automorfizmem, a \(\log P\) ma postać \(\operatorname{ad}X\) dla \(X\in\mathfrak p\). Odtworzyć jednoznaczne gładkie czynniki w \(G\) bez założenia, że \(G\) ma wierną reprezentację macierzową. \(K\) to przeciwobraz zwartego czynnika adjungowanego przez skończone nakrycie; pokazać, gdzie skończoność centrum daje zwartość. Maksymalność \(K\) względem zawierania: gdy zwarta podgrupa zawiera \(K\), dla \(k\exp X\) zawiera też \(\exp X\), którego nietrywialne potęgi są nieograniczone w obrazie adjungowanym w co najmniej jednym kierunku. Nie utożsamiać tego z mocniejszą tezą o sprzężoności wszystkich maksymalnych podgrup zwartych.
2. **Ograniczone przestrzenie pierwiastkowe, ok. 2 str.** Wybrać maksymalną abelową \(\mathfrak a\subset\mathfrak p\), jednocześnie diagonalizować przemienne samosprzężone \(\operatorname{ad}H\), \(H\in\mathfrak a\), i wyprowadzić regułę dodawania wag z Jacobiego. Rozłożyć przestrzeń o wadze zero na \(\mathfrak a\) i jej centralizator w \(\mathfrak k\). Dodatniość wybrać przez \(H_0\in\mathfrak a\) poza jądrami skończenie wielu niezerowych wag. Z parowania przez \(\theta\) udowodnić \(\mathfrak g=\mathfrak k\oplus\mathfrak a\oplus\mathfrak n\). Maksymalizacja iloczynu skalarnego względem zwartego \(K\) daje, że każdy element \(\mathfrak p\) jest sprzężony do \(\mathfrak a\), a stąd \(G=KAK\). Jednoznaczność reprezentanta w domkniętej komorze, jeżeli dodana, wymaga rozliczenia punktów osobliwych oraz działania grupy Weyla; nie wyprowadzać jej automatycznie z istnienia rozkładu.
3. **Globalne \(KAN\), ok. 3–4 str.** Uporządkować ortonormalną bazę wspólnych przestrzeni własnych według wartości w \(H_0\). Obraz \(A\) jest dodatnio diagonalny, a \(N\) górnotrójkątny unipotentny. Sprawdzić, że logarytm jest wielomianem na grupie unipotentnej i że iloczyn elementów z \(\exp(\operatorname{ad}\mathfrak n)\) pozostaje w tym zbiorze: lokalnie działa BCH, a na macierzach ściśle trójkątnych wszystkie rachunki są wielomianowe, więc tożsamość rozszerza się globalnie. Wyodrębnienie dodatniej przekątnej i następnie logarytmu dowodzi domkniętości \(AN\) w grupie odwracalnych macierzy i gładkości jednoznacznego rozkładu. W obrazie adjungowanym \(KAN\) jest otwarte (różniczka mnożenia i translacje) oraz domknięte (zwartość \(K\), domkniętość \(AN\)); spójność daje surjektywność, a ortogonalna dodatnio trójkątna macierz musi być jedynką. Przenieść wynik przez nakrycie: \(AN\) w obrazie jest dyfeomorficzne z \(\mathfrak a\times\mathfrak n\), więc jest jednospójne i podnosi się do jedynego homomorfizmu zachowującego jedynkę. Jądro nakrycia leży w \(K\). To rozdziela oba kroki: globalny rozkład w obrazie i jego przeniesienie na samą grupę \(G\).
4. **Most do \(G/K\), ok. 1–2 str. łącznie.** Z gładkiego rozkładu \(K\exp\mathfrak p\), po odwróceniu czynników, otrzymać \(\mathfrak p\cong G/K\) jako rozmaitości. Zdefiniować \(\Theta_G(k\exp X)=k\exp(-X)\) i pokazać, że jest automorfizmem: w obrazie adjungowanym jest sprzężeniem przez \(\theta\), a ewentualna różnica przy mnożeniu jest ciągłą funkcją do dyskretnego centrum, równą jedynce przy parze jedynek. W GLR-11 użyć istniejącego kryterium metryki niezmienniczej dla \(B_\theta|_{\mathfrak p}\), wykazać symetrię w punkcie bazowym i przenieść ją działaniem grupy. Twierdzenie o punkcie stałym Cartana, sprzężoność wszystkich maksymalnych zwartych podgrup i teoria krzywizny pozostają poza tym minimalnym rozszerzeniem; nie używamy ich do dowodu \(KAN\).

**Próg odbioru.** Około 9–13 stron po tym rozpoznaniu; nie jest to pomiar gotowego składu. Sprawdzić przypadek zwarty (\(\mathfrak a=\mathfrak n=0\)), istniejący przykład \(\mathrm{SL}(2,\mathbb R)\), nietrywialne skończone centrum oraz kontrast ze znanym z GLR-06 nakryciem o nieskończonym centrum. Rozliczyć odrębnie przejścia dla \(K\exp\mathfrak p\), \(KAK\) i \(KAN\); nie mylić danych \(A\) w dwóch ostatnich rozkładach. Dopiero po dwóch odczytach naprawczych, DG-01/E3 i R3/S3 skład i kontrola odsyłaczy. Sam plan nie zmienia rozdziałów ani gotowego podglądu GLR-01–13.

### GLR-10: pierwszy blok rozszerzenia — wykonanie

Źródło: `drafts/pl/lie_groups/10-rozklady-polarne-cartana-i-iwasawy.tex`, blob `0984ff57c3dde46d2f1838b8c6393433754c3109`. Dodano trzy nowe jednostki: grupa adjungowana jako składowa jedynki grupy automorfizmów, globalny rozkład Cartana oraz dyfeomorfizm i inwolucja na (G/K). Ogólna Iwasawa, pierwiastki ograniczone i metryka (G/K) pozostają do dalszych bloków.

- Odczyt naprawczy 1: sprawdzono algebrę grupy automorfizmów w obu kierunkach, użycie pierwszego lematu Whiteheada, identyfikację składowej jedynki, domkniętość obrazu adjungowanego i znak `(ad X)* = -ad(theta X)`.
- Odczyt naprawczy 2: sprawdzono niezależność od wiernej reprezentacji grupy, lift czynnika dodatniego bez wyboru dowolnego podniesienia, zwartość przeciwobrazu przy skończonym centrum, maksymalność (K) wśród zwartych podgrup względem zawierania i dowód multiplikatywności inwolucji przez dyskretne jądro. Przypadek zwarty sprowadza się do `p=0, K=G`; dla nakrycia o nieskończonym centrum nie wolno wnioskować o zwartości (K).
- DG-01/E3 oraz R3/S3, odczyt lokalny zmienionych fragmentów: uzasadniono oba kierunki w definicji derywacji, określono formę sprzężenia i wskazano, gdzie użyto każdej hipotezy. Próby macierzowe dla SL(2,R) kontrolują zgodność rozkładu w reprezentacji adjungowanej oraz zmianę (g) na (-g). Istniejące etykiety i przykłady zachowano.
- Zależności o nowych krawędziach: LIE-19 `cd88310719b98fd2386f6784a38ce08e8b934d7b`, LIE-20 `874dc9a53b47c5ff7da00e20798862e61823222a`, LIE-23 `cd8d99494c6eecad8f8e88a55a109be8aa9a9549`.
- Odbiór lokalny zmienionego bloku: 19/19 odsyłaczy GLR-10 (114/114 w próbnym tomie), terminologia 0 naruszeń, PDF 57 stron bez ostrzeżeń, obejrzano fizyczne strony 43–45. Nie scalano ani nie uruchamiano produkcyjnego odbioru nowego zakresu.

### GLR-10/11 — domknięcie zaplanowanego rozszerzenia

**Źródła po zmianie:** GLR-10 `abaf9671884486f597587e2c768e6936e7a0519a`; GLR-11 `d40bc61d19d7eac513165a492611d92a285cbe31`. W GLR-10 dodano minimalny rozkład ograniczonych przestrzeni pierwiastkowych, globalne (KAK) z jednoznacznością do działania skończonej grupy Weyla oraz globalne (KAN). W GLR-11 dodano metrykę na (G/K), symetrie punktowe i rachunek geodezyjnych. Nie klasyfikowano układów pierwiastków, nie dowodzono jednoznaczności punktu w domkniętej komorze ani sprzężoności wszystkich maksymalnych podgrup zwartych.

- **Odczyt naprawczy 1:** sprawdzono rozkład przestrzeni o wadze zero, regułę nawiasu, nilpotentność, domkniętość (AN) w grupie adjungowanej oraz argument rozkładu (KAN) przez otwartość i domkniętość. Przejście do (G) odbywa się z jednoznacznie odzyskanymi czynnikami (A) i (N); nie zakłada wiernej reprezentacji (G).
- **Odczyt naprawczy 2:** sprawdzono (mathfrak a=0), (mathfrak n=0), (Kcap AN) w obrazie adjungowanym i przypadek osobliwy w (KAK). Maksymalizacja w centralizatorze pozwala zastąpić dowolny element (K) elementem normalizatora również na brzegu. Osobno sprawdzono niezmienniczość metryki, niezależność symetrii punktowej od reprezentanta i wyzerowanie przyspieszenia przy odwróceniu parametru.
- **E3/DG-01 i R3/S3, odczyty lokalne:** pary (KAK), (KAN) i ich zakresy jednoznaczności są odróżnione. W 271 próbach dla SL(3,R) sprawdzono czynniki, dodatnią przekątną, trójkątność, wielomianowy logarytm i odtworzenie macierzy w obrazie adjungowanym. Odsyłacze: GLR-10 — 28, GLR-11 — 15, łącznie 128; graf bez odsyłaczy wprzód.
- **Odbiór techniczny lokalny:** próbny PDF ma **63 strony**, 13 rozdziałów i nie zgłasza ostrzeżeń składu. Kontrola terminologii dla obu zmienionych źródeł bez naruszeń. Nie uruchamiano produkcyjnego CI i nie scalano do ITER6.


### GLR-09/10 — ilorazy centralne i domknięta komora

**Źródła:** GLR-09 `29687c039bcb05545106f712e8b6ec7a3601a150`, GLR-10 `439314f4bd9ba634b5527e0b613735523585a358`. Dopisano wynik odwrotny dla zwartych postaci globalnych, kryterium równoważności jąder i zmianę kraty w skończonym ilorazie wraz z przykładem SU(3)/PSU(3). W GLR-10 wykazano sprzężenie dowolnej zwartej podgrupy do K oraz jednoznaczność środkowego parametru KAK w domkniętej komorze. Bez klasyfikacji układów pierwiastków.

- **Audyt naprawczy:** sprawdzono mnożenie podniesionego izomorfizmu, położenie D w torusie, ograniczenie podpoziomic funkcji śladu przez wyznacznik jeden i jednoznaczność minimum przez ścisłą wypukłość na rodzinach potęg. Dla komór sprawdzono znak w rachunku odbicia, spójność centralizatora torusa w zwartej grupie pomocniczej oraz przejścia przez ściany zawierające ustalony punkt. Argument uwzględnia przypadek bez pierwiastków, elementy osobliwe, wielokrotności pierwiastków i niespójne zwarte podgrupy.
- **E3/DG-01 oraz R3/S3, odczyty zmienionych jednostek:** indeks trzy wykazano rachunkiem wszystkich klas, wyróżniono działanie na przestrzeni stycznej od zmiany kraty i rozpisano przejście od stabilizatora otwartej komory do przypadku ściany. Testy lokalne: 867 rachunków klas dla krat, 289 orbit typu A2 i 288 kontroli tożsamości macierzowych dla sprzężenia zwartej podgrupy. Testy nie zastępują dowodów.
- **Odbiór lokalny:** PDF 66 stron bez ostrzeżeń, skorygowano końcowe łamanie GLR-10. Reader 140/140 (89 wewnętrznych, 51 zewnętrznych); 113 etykiet, bez duplikatów i odsyłaczy wprzód. Produkcyjne CI, Reader i scalenie do ITER6 nieuruchamiane.


### GLR-09 — klasyfikacja przez dane pierwiastkowe

**Źródło:** GLR-09 `b762d97a7dc59071952129012144990a434bde74`. Ustalono normalizację (M_G=(2\pi)^{-1}\ker(\exp_T)). Dowiedziono, że jądro wykładniczej po normalizacji dla jednospójnej grupy półprostej to krata współpierwiastków (Q^\vee), oraz że (\pi_1(G)\simeq M_G/Q^\vee) i (Z(G)\simeq P^\vee/M_G). Skonstruowano wszystkie dopuszczalne grupy z krat (Q^\vee\subset M\subset P^\vee), z uwzględnieniem centrum dodatniego wymiaru. W obie strony wykazano kryterium izomorfizmu danych i grup.
  
- **Zależności:** LIE-07 `43dbbf00fe7400f236690ebd5f09f913117a61dd` (prezentacja i istnienie Serre'a), LIE-12 `a24b2346d4fae23fcdaf43fe482e648879d18fd8` (istnienie modułów dominujących wag całkowitych), LIE-22 `715e2df0f9589dd045259a56acb3d77c54d02b25` (istnienie formy zwartej). Dowodów algebrowych nie przepisano; argumenty o grupach rozwinięto od podstaw na ich bazie.
- **Audyt naprawczy:** sprawdzono czynnik (2\pi), znak w odpowiednio znormalizowanej trójce \(\mathfrak{sl}_2\), całkowanie reprezentacji w obu kierunkach identyfikacji kraty, surjekcję na jądro nakrycia i dyskretność obrazu kraty w przypadku mieszanego centrum. W ostatnim dowodzie sprawdzono przenoszenie generatorów Serre'a i obu sprzężeń zwartych.
- **E3 i DG-01, R3/S3 (lokalnie, tylko nowe jednostki):** odróżniono kratę torusa od potencjalnie niedyskretnego (P^\vee), podano przypadek bez pierwiastków i rozpisano przykłady SU(3), PSU(3) i U(2). Test całkowitoliczbowy: 625 rozkładów klas w typie A2, postać Smitha dla A2 i U(2). 
- **Odbiór techniczny lokalny:** PDF 69 stron bez ostrzeżeń, obejrzano zmienione strony 41–44 pliku i następny początek rozdziału. Wszystkie 153 odsyłacze rozpoznane (98 wewnątrz tomu, 55 zewnętrznych), 119 unikatowych etykiet; bez odsyłaczy wprzód. Nie uruchamiano produkcyjnego CI ani nie scalano do ITER6.


### GLR-09–11 — kontrola szczegółowości nowych dowodów

- GLR-09: `5cafd447f4d9969563f7c88fe5d32ad3732777ae`
- GLR-10: `f8b9d0518b3f0e094c181ecde2696e715e200702`
- GLR-11: `c991d9c78b1229ae46852a65dfd2722476cdb419`

Odczyt nowych bloków po prośbie autora: klasyfikacja i grupa podstawowa, globalne rozkłady Cartana i Iwasawy, sprzężenie zwartych podgrup, domknięta komora Weyla oraz geometria przestrzeni jednorodnej. Bez rozszerzania twierdzeń i bez przepisywania dowodów LIE, GRTOP ani DG.

- GLR-09: rachunek normalizacji trójki, zastosowanie twierdzenia o wagach najwyższych, przeciwobraz jądra nakrycia i podniesienie pętli, skończony indeks z racjonalnej macierzy, dyskretność centralnego jądra oraz odtworzenie izomorfizmu przez generatory i sprzężenia. Przypadek bez pierwiastków jawnie wyłączono z kroku z generatorami.
- GLR-10: dopisano dodatniość średniej Haara i podstawienie w całce; rozwinięto różniczkę mnożenia przy jedynce i przeniesienie jej przez translacje. Nie znaleziono potrzeby dodania etapów w dowodach polarnego rozkładu Cartana ani jednoznaczności na ścianach.
- GLR-11: osobno obliczono odbicie geodezyjnej i przyspieszenie krzywej po zmianie parametru; porównanie obu daje zerowanie przyspieszenia.
- Odbiór lokalny: PDF 71 stron, 154/154 odsyłacze (98 wewnętrznych, 56 zewnętrznych), bez ostrzeżeń, bez odsyłaczy wprzód. Sprawdzono też rachunek normalizacji na dwudziestu skalowaniach trójki \(\mathfrak{sl}_2\). Tytuł GLR-12 pozostał bez zmian: iloraz jest przestrzenią nakrytą. Produkcyjne CI i ITER6 nietknięte.


### GLR-09–11 — drugi odczyt hipotez i oznaczeń

- GLR-09: `1abdad193153baac5077444f2bddd896b944a63e`
- GLR-10: `b8471da924bf5dc5d53974c6ff67afb45145b67a`
- GLR-11: `26cd371d6a9e73293d6ddc7d0c9de5971c01ed3f`

Sprawdzono osobno dowody i warunki ich zastosowania. Nie zmieniano tez. GLR-09: jawne wspólne przestrzenie własne, zespolenie i sprzężenie, normowanie, dziedziny izomorfizmów grupy podstawowej i centrum, parowanie danych oraz torus w nakryciu. GLR-10: zakres założeń w blokach KAK i KAN, zerowa przestrzeń wagowa, dziedziny funkcjonałów i baza wektorów własnych algebry. GLR-11: typy działania, automorfizmu, symetrii i przyspieszenia kowariantnego. Przypadki zerowego rzędu i pustych zbiorów pierwiastków pozostają jawne. Lokalnie 71 stron bez ostrzeżeń i 157/157 odsyłaczy (101 wewnętrznych, 56 zewnętrznych), bez scalenia. Kontrola pozostałych rozdziałów jest osobnym zakresem.


### GLR-01–13 — kontrola pełnego skryptu pod kątem hipotez, typów i pierwszych użyć

- GLR-01: `1080ae267054ed059fd9353fa54e99a4f0fbe67b`
- GLR-02: `c91820801ff64bdadbde562bc3f93a3a194f60f5`
- GLR-03: `fe4fa119017350601aff06195cd2c962f0bc281d`
- GLR-04: `e3089f7c2f3cc7ab2d5531c5df5c3aeef5dfddd0`
- GLR-05: `3a81963ab3565c1ec5e514938699f3a317307362`
- GLR-06: `f3f9e72edaacffdb92eb0055ef8e792b3b139cd3`
- GLR-07: `7db4f60225e2960d9dafbba6b72dd4ff318c72ea`
- GLR-08: `b2fb4220bd0f07e77389f01aaaaafa5c87799339`
- GLR-12: `b185729fdb20e8ae4ab0d394fdd9274b03e09b5d`
- GLR-13: `551efef1ece9669d5541feede21dcae8e59048cf`

Rozszerzono wcześniej wykonaną kontrolę GLR-09–11 na GLR-01–08 i GLR-12–13. W całym tomie zachowano 70 bloków dowodowych, 119 etykiet, nie zmieniono zakresu twierdzeń. Przejrzano treść twierdzeń, używane w nich hipotezy, dziedziny i przeciwdziedziny oraz uzasadnienia i przykłady poza blokami formalnymi. Wyniki zapożyczone pozostawiono pod istniejącymi odsyłaczami.

- GLR-01–02: grupy będące dziedziną i przeciwdziedziną homomorfizmu, różniczka jako odwzorowanie przestrzeni stycznych, przestrzeń macierzy hermitowskich, jawny typ mnożenia przy formie Maurera–Cartana.
- GLR-03–04: dziedziny dwóch współczynników formy, zupełność kuli funkcji użytej w argumentacji BCH, norma i podprzestrzeń w lemacie o granicach kierunków.
- GLR-05–06: podgrupa i topologia przestrzeni warstw, źródło lokalnego dopełnienia, jedynka grupy strukturalnej oraz jawne nakrycie uniwersalne w twierdzeniu o nakryciach pośrednich.
- GLR-07–08: typy różniczek i realizacji jednospójnej, dziedzina przeniesionego mnożenia BCH, dane działania w Sol i wskazanie, że centralne jądro przy rozkładzie Leviego jest jądrem konkretnego nakrycia uniwersalnego.
- GLR-12–13: topologia ilorazu, translacje, konwencja miary Radona, działanie na formach zadane przed twierdzeniem, orientacje i dziedziny oraz przeciwdziedziny obu odwzorowań Spin^c. W GLR-12 przestrzeń ilorazowa nadal jest przestrzenią nakrytą.
- Odbiór lokalny: 71 stron, skład bez ostrzeżeń, wszystkie 159 odsyłaczy (103 wewnętrzne, 56 zewnętrznych) mają rozstrzygnięte cele, bez duplikatów etykiet i zależności wprzód. Bez produkcyjnego CI i bez scalenia do ITER6.


### GLR-14 — podgrupy paraboliczne, flagi i rozkład Bruhata

Autor wybrał pełny wariant wraz z dowodami. Źródło: `drafts/pl/lie_groups/14-podgrupy-paraboliczne-flagi-i-rozklad-bruhata.tex`, blob `ac58a72d70ab7ef5eaa26561d714ed03512b8b30`. Zakres: spójne rzeczywiste grupy półproste o skończonym centrum; również przypadek rangi zero. Nie przenoszono geometrii Kleina ani ogólnej teorii rzutowej.

- Konstrukcja grup z domkniętej komory i identyfikacja ilorazu z jednorodną przestrzenią grupy zwartej. Klasyfikacja domkniętych nadgrup minimalnej parabolicznej: od pierwiastków zespolonych do rzeczywistej podalgebry oraz osobno od algebry do wszystkich składowych pełnej grupy. Równoważność z alternatywną konwencją zespolenia wskazano jako wynik źródłowy, bez wykorzystywania jej w dowodzie klasyfikacji nadgrup.
- Rozkład podgrupy przez centralizator i czynnik nilpotentny. Punkty stałe, istnienie granicy w osadzeniu Plückera, identyfikacja zbioru danej granicy z orbitą N oraz dowód gładkości i osadzenia komórki z jej wymiarem. Przykłady: proste, płaszczyzny i pełne flagi w SL(3,R), oraz ranga jeden z podwojonym pierwiastkiem w SU(2,1).
- Zależności sprawdzone lokalnie: LIE-04 `60631c157127233a44827c472ed5f17fa94b1344`, LIE-05 `b5b68e3ded6467214fa4012decc77bc2fb960f02`; ponadto LIE-01, LIE-22 i wcześniejsze GLR. Własności układu pierwiastków ograniczonych są jawnie przywołane za Knappem, §4, s. 22. Nie przywołano gotowego rozkładu Bruhata.
- Odczyt naprawczy i kontrola sceptyczna: odróżniono domkniętą komorę i ściany od jej wnętrza; uwzględniono reprezentantów niespójnych stabilizatorów, zerową rangę i wielokrotne pierwiastki. Rozpisano normalizator algebry, użycie ciągów korzeniowych i odtworzenie składowych pełnej grupy oraz warunki pozostawania trajektorii w dziedzinie współrzędnych.
- E3/DG-01, R3/S3: typy wprowadzono przed użyciem, wskazano domeny odwzorowań i lokalizację użytych twierdzeń. Testy pomocnicze SL(3,R): sześć klas, 162 sprawdzenia rang, 54 sprawdzenia wag, 125 parametryzacji otwartej komórki; sprawdzono też rzeczywiste krotności 2 i 1 dla SU(2,1). Testy nie zastępują dowodów.
- Odbiór lokalny: rozdział ma 9 stron, cały PDF 80 stron, skład bez ostrzeżeń. Sprawdzono układ stron 72–80 pliku. Reader 182/182 (120 wewnętrznych i 62 zewnętrznych), 23 odsyłacze w GLR-14, 134 unikatowe etykiety, bez zależności wprzód. Bez produkcyjnego CI i bez scalenia do ITER6.


### GLR-14 — ponowny odczyt przejść i pierwszych użyć

Źródło po doprecyzowaniu: `290fd8aa00d1730085a2a8564986f75e718db412`. Sprawdzono wszystkie jednostki nowego rozdziału; nie zmieniano tez ani konwencji podgrupy parabolicznej.
- Doprecyzowano przed użyciem działanie Ad i ad, przestrzenie wagowe, rzut na przestrzeń flagową, operator rzeczywistego sprzężenia i związek między podwójną warstwą a orbitą.
- W dowodzie komórek rozpisano stabilizator w N w obie strony, gładkość odwrotnego odwzorowania ilorazu oraz otoczenie, na którym osadzenie rzutowe daje topologię komórki. Uzupełniono też krok o normalizowaniu przestrzeni wagowych, przejście do iloczynu półprostego i identyfikację czynników macierzowych w przykładach macierzowych.
- Test dodatkowy: 124 granice prostych i 750 porównań stabilizatora pełnej flagi w SL(3,R) z opisem za pomocą skończonego logarytmu.
- Odbiór lokalny: PDF 81 stron bez ostrzeżeń, Reader 184/184 (122 wewnętrzne, 62 zewnętrzne); 25 odsyłaczy w GLR-14. Ostatnie 10 stron to rozdział 14. Wcześniejsze rozdziały i etykiety bez zmian.

## Kandydat do ITER6

Baza: `0dee0269524601a5f3e3007bafe823ff86f0023f`. Zarejestrowano tom GLR 01–14 w katalogu i Readerze.
Osiemnaście kwalifikowanych odsyłaczy skierowano na ich kanoniczne identyfikatory LA i TOP bez zmiany etykiet twierdzeń ani ich użycia. Dwa rysunki w GLR-04 i GLR-05 sprawdzono w składzie tomu (82 strony). Kompilacja produkcyjna i scalenie nie są potwierdzone.
