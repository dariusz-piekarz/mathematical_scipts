# Plan rozdzielenia DG, TD, DG4, TD4, TG3 i GK

**Decyzja 16.12.2026:** geometria Kleina należy do osobnego tomu geometrii klasycznej GK. Pozostałe granice są propozycją do zatwierdzenia. Rozpoznanie na ITER6 na podstawie katalogu, spisów sekcji aktywnych źródeł i odzyskanych rozdziałów. Bez audytu matematycznego, edycji aktywnych źródeł, kompilacji i formalnych odbiorów.

## 0. Zasady i stan wejściowy

- Aktywny DG ma 20 rozdziałów. Odzysk z review/rozdzialy-matematyka: 19 rozdziałów oraz zaplecze, commit 288a1b24247837b33c366a8324b80e7e28562060. [Manifest odzysku](../../sources/pl/differential_geometry_review_2026_12_16/manifest.json).
- Oznaczenie DG01–DG20 w kolumnie źródeł oznacza dotychczasowe aktywne rozdziały. R21–R36, R29a, R30a/R30b to historyczne prefiksy plików, **nie aktywne identyfikatory ani historyczna kolejność wyświetlania**. Docelowe numery poniżej są robocze; nie zmieniają istniejących etykiet. Nazywam GEOMETRIC_MEASURE_THEORY skrótem GMT roboczo.
- Wariant dla wymagających dużych zasobów: najpierw podział i mapa właścicieli, potem odzysk i migracja, następnie tylko braki realne. Nie kopiować tekstów pomiędzy tomami. Źródła już aktywne pozostają aktywne do atomowego odbioru docelowych treści i aliasów. Poniższe plany nie znaczą, że wymienione luki zostały potwierdzone semantycznie.
- [Plan globalny](PLAN_GLOBALNY_BIBLIOTEKI_MATEMATYCZNEJ.md): zatwierdzony kierunek podziału, § GK zawiera 27 rozdziałów; plan osobnych GLR, GSK, GM, ORB, TG3 i GAZ zostaje zachowany. GK obejmuje R29a, nie DG; R30a/R30b kierujemy do planowanego TG3 zamiast TD. To uszczegóławia wcześniejszą propozycję archiwum.

## 1. DG — Geometria różniczkowa (20 proponowanych rozdziałów)

| Nr roboczy | Zakres | Istniejące źródła / zależności | Dyspozycja |
| --- | --- | --- | --- |
| DG-01 | Rozmaitości gładkie, mapy, brzeg, odwzorowania, przestrzenie styczne i kostyczne | DG01; TO05/09/15; AM2-21–25 | Zachować, wydzielić zagadnienia globalne z TD. |
| DG-02 | Wiązki wektorowe, przejścia, podwiązki, przekroje, wiązka normalna | DG01/04/16; AT13 | Rozwinąć istniejące podstawy, klasyfikacja homotopijna w AT13. |
| DG-03 | Pola wektorowe, przepływy, nawias, pochodna Liego | DG02 | Zachować; rachunek ODE odsyłać do skryptu równań. |
| DG-04 | Pola tensorowe, formy, rachunek Cartana | DG03/10; LA08–11 | Liniowa algebra w LA; DG właściciel lokalnych pól, cofnięć, d i kontrakcji. |
| DG-05 | Orientacja, całkowanie form, Stokes; kohomologia de Rhama jako pomost | DG10; AM2-38–40; AT09 | Jeden dowód abstrakcyjnego Stokesa w DG; AM2 dowód euklidesowy, AT09 zachowuje porównanie kohomologii i Mayera–Vietorisa. |
| DG-06 | Metryki riemannowskie i pseudo-riemannowskie, energia, objętość | DG11; LA09/12/13; GMT03–05 | Zachować; ogólna miara Hausdorffa i wzory pola/koobszaru w GMT/AM2. |
| DG-07 | Koneksje na wiązkach, koneksja Leviego-Civity, transport | DG12; DG01 | Rozwinąć ogólną teorię koneksji, związek z wiązką styczną. |
| DG-08 | Geodezyjne, odwzorowanie wykładnicze, Hopf–Rinow, miejsce cięcia | DG13 | Zachować; metryczne uogólnienia w GM. |
| DG-09 | Tensor krzywizny, Ricci, geometria powierzchni, Theorema Egregium | DG14 | Zachować rachunki; GK korzysta z modeli bez duplikowania tensorów. |
| DG-10 | Wariacja energii, pola Jacobiego, punkty sprzężone i porównania | DG14 | Uzupełnić wyłącznie wyniki niepokryte (Cartan–Hadamard, Rauch, Bonnet–Myers, Bishop–Gromov i zakres Toponogova). |
| DG-11 | Holonomia, rozkład de Rhama, izometrie i symetrie metryk | DG14; R29/R29a; TO24; GLR plan; GK | Zachować holonomię; GLR właściciel grup i działań, GK program Kleina; tylko obliczenia gładkie w DG. |
| DG-12 | Geometria podrozmaitości: druga forma podstawowa, Gauss–Codazzi–Ricci, krzywizna średnia | DG01/14/16; AM2-25/27 | Rozwinąć osadzone podrozmaitości metryczne, TD właściciel twierdzeń o zanurzeniach i otoczeniach. |
| DG-13 | Wiązki główne, połączenia główne, krzywizna, równania strukturalne | DG01/12; R27/R29; AT13 | Uzupełnić pomost GLR–DG, nie powtarzać klasyfikacji wiązek. |
| DG-14 | Chern–Weil, klasy charakterystyczne w postaci form i Chern–Gauss–Bonnet | R27; DG14/17; AT11/13; ALG07 | Importować; AT zachowuje definicje topologiczne i własności klas, ALG klasy algebraiczne. |
| DG-15 | Hodge, Laplace–de Rham, Bochner i wzory Weitzenböcka | R28; RRC09–18; AF/OP; AT09 | Importować część ogólnowymiarową; RRC właściciel eliptyczności ogólnej. |
| DG-16 | Spin, spinory geometryczne, wiązki Clifforda, operator Diraca i indeks | DG04; R28; LA25–28; OP/RRC | Przenieść liniowy formalizm do LA poprzez odsyłacze; zachować i rozwinąć geometryczne konstrukcje, rozkład 4D do DG4. |
| DG-17 | Podstawy geometrii zespolonej, hermitowskiej i Kählera | DG01; R28; AT26–29; ALG09–10; plan AZII/AZIII/GAZ | DG właściciel gładkiej metryki, formy Kählera i tożsamości geometrycznych; złożona teoria analityczna w AZ/GAZ. |
| DG-18 | Potok Ricciego w dowolnym wymiarze, DeTurck, ewolucje, kryterium przedłużenia | R30; DG14; RRC14/20 | Importować; chirurgia i zastosowania w 3D do TG3; uogólnienia analityczne w RRC. |
| DG-19 | Geometria pseudo-riemannowska i modele czasoprzestrzeni | DG11–14 | Zachować istniejące obliczenia Lorentza, Schwarzschilda, Kerra, FLRW; nie budować pełnego kursu fizyki. |
| DG-20 | Pomosty: formy symplektyczne i kontaktowe, rozkłady całkowalne i foliowanie | DG02/10; LA09/11; GSK/ORB plan | Tylko fundamenty potrzebne do czytania DG; Frobenius po sprawdzeniu pokrycia; pełna teoria GSK/ORB. |

## 2. TD — Topologia różniczkowa (15 proponowanych rozdziałów)

| Nr roboczy | Zakres | Istniejące źródła / zależności | Dyspozycja |
| --- | --- | --- | --- |
| TD-01 | Wartości regularne i krytyczne; twierdzenie Sarda | DG15; AM2-21–25 | Importować, nie powtarzać dowodów twierdzeń o rzędzie. |
| TD-02 | Transwersalność, z parametrami i brzegiem | DG15; AT18/31 | Importować pełne gładkie twierdzenia, AT31 pozostaje przypomnieniem. |
| TD-03 | Zanurzenia, immersje, twierdzenia Whitneya | DG01/16; AM2-25; AT31 | Zachować rozróżnienia i hipotezy; DG podstawowe lokalne definicje. |
| TD-04 | Wiązki normalne, otoczenia tubularne, kołnierze, izotopie i obramowania | DG16; AT18; GT18/20 | Importować konstrukcje; teoria węzłów w GT. |
| TD-05 | Stopień, znaki przecięcia, orientowane wartości regularne i indeks | DG17; AT11/20/22 | TD gładkie konstrukcje; AT właściciel dualności, Lefschetza i Poincarégo–Hopfa. |
| TD-06 | Funkcje Morse'a, lemat Morse'a, twierdzenie Reeba, uchwyty | DG18; AM2-20/26; GT14/15 | Importować; GT dyskretna teoria Morse'a i grafy Reeba. |
| TD-07 | Przepływ gradientowy i Morse–Smale; geometria przestrzeni trajektorii | DG18; AT19/21 | Uzgodnić pełne dowody: AT zachowuje kompleks i obecną analizę dla homologii; TD geometryczne zastosowania, bez kopii AT21. |
| TD-08 | Kobordyzmy, rozkład i rachunek uchwytów | DG19; AT18/36; GT25 | Importować geometrię uchwytów; AT właściciel widm, grup i formalnych praw grupowych. |
| TD-09 | h-kobordyzm, trik Whitneya i granice wysokowymiarowe | DG20 | Importować. |
| TD-10 | Torsja Whiteheada i s-kobordyzm | R21; AA07/15–17; CAT22–25; AT34 | Importować; ogólna algebra K1 tylko w zakresie potrzebnym, uzgodnić przyszłego właściciela K-teorii. |
| TD-11 | Chirurgia geometryczna i odwzorowania normalne | R22; AT18; DG16 | Importować wraz z rysunkiem i dokładnym zakresem wymiaru. |
| TD-12 | Formy kwadratowe, grupy L, przeszkoda chirurgiczna | R23; LA09; AA15–18 | Importować część chirurgiczną; nie dublować ogólnych modułów i form. |
| TD-13 | Ciąg dokładny chirurgii i zbiory struktur | R24; AT13/18 | Importować; jawnie kategorie i założenia lokalne. |
| TD-14 | Klasyfikacja powierzchni i twierdzenie Poincarégo w wymiarach wysokich | R25; AT04–06; GT11 | Importować; osobny zakres wymiaru 5; TG3 właściciel wymiaru 3, TD4 wymiaru 4. |
| TD-15 | Sfery egzotyczne, sfery Milnora i gładkie struktury | R26; AT11/18/36 | Importować i wskazać znane ograniczenia oraz wyniki zewnętrzne. |

## 3. DG4 — Geometria różniczkowa czterowymiarowa (12 proponowanych rozdziałów)

| Nr roboczy | Zakres | Istniejące źródła / zależności | Dyspozycja |
| --- | --- | --- | --- |
| DG4-01 | Algebra i geometria 2-form samodualnych i antysamodualnych | R28; GT28; LA09/11; DG Hodge | Scalić nakładanie na poziomie jednostek. |
| DG4-02 | Rozkład krzywizny w wymiarze 4, operator krzywizny, tensor Weyla | DG14; R28/R34 | Uzupełnić specyficzne 4D luki, nie powtarzać Riemanna. |
| DG4-03 | Metryki Einsteina, Kählera i hiper-Kählera, holonomia 4D | DG14; AT29; ALG06/08/10 | Uzupełnić geometrie specjalne; ALG właściciel klasyfikacji algebraicznej powierzchni. |
| DG4-04 | Spin i Spin^c, wiązki spinorowe, mnożenie Clifforda | DG04; R28; GT28/30; LA26–27 | Przejąć geometrię 4D, nie algebrę liniową. |
| DG4-05 | Dirac, Lichnerowicz, indeksy i wzory charakterystyczne | R28; GT29/30; DG Hodge; RRC/OP | Przejąć 4D wzory i indeks kompleksów; twierdzenia głębokie ze statusem zewnętrznym. |
| DG4-06 | Twistory w geometrii czterowymiarowej | LA28; DG geometria zespolona | LA: podstawy liniowe, DG4: wiązka twistorowa, geometria i integrabilność. |
| DG4-07 | Yang–Mills, koneksje, energia i instantony | R34; DG Chern–Weil | Importować teorię geometryczną; uzupełnić brakujące podstawy gauge. |
| DG4-08 | Analiza przestrzeni moduli instantonów: cechowanie, eliptyczność, zwartość | R34; RRC09–18; RTPC17–28 | Rozpoznać brakujący materiał; nie deklarować pełnego dowodu twierdzeń Uhlenbeck/Donaldson bez opracowania. |
| DG4-09 | Równania Seiberga–Wittena, wymiar oczekiwany, oszacowania spinorów | GT28–30; R36 | Przejąć istniejące źródła, scalić GT29 i 30 na poziomie nakładających się wyników. |
| DG4-10 | Przekrój Coulomba, kompleks deformacyjny, zwartość i transwersalność | GT29–30; RRC; RTPC | Przejąć argumenty analityczne z GT30, zachować zakres hipotez. |
| DG4-11 | Orientacje, zliczanie rozwiązań, ściany/komory, niezmienniki gauge | GT28–30; R34 | Właściciel konstrukcji niezmienników; TD4 korzysta z twierdzeń. |
| DG4-12 | Związek z geometrią symplektyczną i zespoloną; most do klasyfikacji | GT32; ALG06–10; AT29; GSK plan | Uzgodnić geometrię niezmienników; wyniki Taubesa w zakresie faktycznie pokrytym; przykłady topologiczne TD4. |

## 4. TD4 — Topologia różniczkowa czterowymiarowa (14 proponowanych rozdziałów)

| Nr roboczy | Zakres | Istniejące źródła / zależności | Dyspozycja |
| --- | --- | --- | --- |
| TD4-01 | TOP, PL, DIFF i podstawy rozmaitości czterowymiarowych | R31/33; GT22; TD | Importować. |
| TD4-02 | Formy przecięcia, parzystość, unimodularność, sygnatura, E8 | R31; GT22/23; AT11/29; LA09 | TD4 geometria i klasyfikacja form, AT parowania ogólne; zachować dowody bez powielania. |
| TD4-03 | Uchwyty czterowymiarowe, diagramy Kirby'ego, przesunięcia i rozdmuchania | R31; GT22/25; ALG05/06 | Przejąć istniejące rachunki; algebraiczne rozdmuchanie ALG. |
| TD4-04 | Plumbing, grafy ważone, formy splecenia brzegu | GT23/24; R36 | Przejąć część 4D, TG3 zachowuje struktury Seiferta. |
| TD4-05 | Dyski Whitneya i uchwyty Cassona | R32 | Importować, rozróżnić twierdzenie o zanurzaniu dysku i twierdzenie o uchwycie Cassona. |
| TD4-06 | Klasyfikacja Freedmana i niezmiennik Kirby'ego–Siebenmanna | R33; GT22/23/31 | Importować najpełniejszą wersję; zachować rozróżnienie wyników przytoczonych i dowiedzionych. |
| TD4-07 | Przeszkody Donaldsona, formy i niezmienniki gładkie | R34; GT23; DG4 gauge | Najpełniejszą część analityczną do DG4, TD4 konsekwencje i hipotezy. |
| TD4-08 | Egzotyczne R4, sumy przy końcu i konstrukcje Gompfa | R35 | Importować, jawne granice twierdzeń. |
| TD4-09 | Kontrakcja wymierna Cp i Cp,q | GT26/27; R36 | Przejąć oba rozdziały i pełne rachunki grupy, brzegu i formy. |
| TD4-10 | Chirurgia wzdłuż węzła: sklejenia, K3 i formuła Fintushela–Sterna | GT33; R36 | Przejąć; GT zachowuje niezmienniki węzłów, DG4 konstrukcję SW. |
| TD4-11 | Rozmaitości symplektyczne/algebraiczne jako źródła przykładów | ALG06/08/10; GT31/32; AT29; GSK | Wykorzystać istniejące przykłady i klasy kanoniczne, bez tworzenia drugiej teorii powierzchni. |
| TD4-12 | Konstrukcja Parka: typ homeomorfizmu i egzotyczność | GT31/32 | Przejąć oba rozdziały, nie dowodzić od nowa stosowanych twierdzeń. |
| TD4-13 | Węzły jako brzegi powierzchni w B4, genus, slice/ribbon | GT22; GT18/19 | GT zachowuje teorię węzłów, TD4 tylko geometrię 4D i skutki. |
| TD4-14 | Synteza konstrukcji i ograniczenia klasyfikacji w wymiarze 4 | GT34; R36 | Połączyć prezentacje; nie powtarzać ich rozdziałów jako osobnej teorii. |

## 5. TG3 — Topologia geometryczna wymiaru 3 (8 proponowanych rozdziałów)

| Nr roboczy | Zakres | Istniejące źródła / zależności | Dyspozycja |
| --- | --- | --- | --- |
| TG3-01 | Trójrozmaitości, triangulacje, rozkład Heegaarda, powierzchnie | GT16/18; TD; AT | Pokrycie do sprawdzenia. |
| TG3-02 | Rozkład pierwszy, twierdzenia o sferze i pętli, kompresja | GT20/21; R30b | Uzupełnić tylko luki; precyzyjnie rozliczyć wyniki zewnętrzne. |
| TG3-03 | Uzupełnienia węzłów i splotów, chirurgia Dehna, przestrzenie soczewkowe | GT20; GT23 | GT pozostaje właścicielem węzłów; TG3 rozmaitości i sklejenia. |
| TG3-04 | Rozwłóknienia Seiferta, izotropia i geometria baz | GT24; R30b; ORB | Przejąć teorię 3D; ogólne orbifoldy w ORB. |
| TG3-05 | Rozkłady JSJ, grafy grup, topologia rozmaitości Hakena | GT21; R30b | Przejąć odpowiednie części, GT zachowuje ogólne grafy grup. |
| TG3-06 | Osiem geometrii Thurstona, sztywność i hiperboliczne wypełnienia | R30b; GT20; GK/GM | Przejąć; GK modele klasyczne, GM teoria metryczna. |
| TG3-07 | Potok Ricciego z chirurgią i Poincaré w wymiarze 3 | R30a; R30; DG potok Ricciego | Importować; głębokie wyniki Perelmana ze sprawdzonym zakresem, bez fikcji pełnego dowodu. |
| TG3-08 | Geometryzacja i dalsze związki z topologią kontaktową i 4D | R30b; GT20/21/24; GSK; TD4 | Importować końcowy argument, nie dublować GK i DG4. |

## 6. GK — Geometria klasyczna (27 rozdziałów zgodnie z istniejącym planem)

Nie zaczynać tomu od abstrakcyjnej teorii Liego: zachować szkolno-akademicką kolejność i pełne kursy geometrii. R29a rozdzielić według pięciu części metrycznych/afiniczno-rzutowej i syntezy; techniczne twierdzenia o gładkości działań/ilorazów pozostają w GLR i DG. Wprowadzać spojrzenie Kleina stopniowo, zamykając tom pełną syntezą. Nie odtwarzać twierdzeń ogólnych analizy, topologii i algebry.

| Nr | Blok | Istniejące źródła |
| --- | --- | --- |
| 01–05 | Aksjomatyka, trójkąty, punkty i proste szczególne, wielokąty, okręgi | AA03/25/26; LA12/13; AM1; AZ1-01/04 |
| 06–11 | Pola, trygonometria, przekształcenia i konstrukcje, geometria analityczna, stereometria, zadania | AM2-33–40; LA09/12/13; AA teoria ciał i Galois; GT11/AT05 |
| 12–13 | Afiniczna i kartezjańska; wprowadzenie wspólnej perspektywy Kleina | R29a (euklidesowa/afiniczna); LA01–09; ALG01 tylko dla porównania |
| 14–17 | Hiperboliczna: modele, trójkąty, powierzchnie, stereometria | R29a (dysk Poincarégo); AZ1-04/26; DG11/13/14; TG3 zastosowania |
| 18–20 | Sferyczna, trygonometria, pola, stereometria | R29a (sfera); DG11/14; LA12 |
| 21–23 | Eliptyczna, model ilorazowy i porównania | R29a (przestrzeń rzutowa/sfera); TO24; AT04; DG |
| 24–26 | Rzutowa: syntetyczna, konfiguracje, współrzędne i stożkowe | R29a; LA25; ALG02, ALG16; AZ1-04 |
| 27 | Program erlangeński Kleina: grupy, stabilizatory, niezmienniki i porównanie modeli | R29a jako rdzeń, TO24, AA03, GLR; geometryczne zastosowania DG/TG3 |

## 7. Mapa właścicieli skryptów istniejących

| Źródło historyczne / aktywne | Właściciel docelowy i reguła |
| --- | --- |
| DG01–02 | DG rdzeń. |
| DG03–04 | LA08–11 i LA25–28 zachowują algebrę liniową, DG pola tensorowe/wiązki; DG4 specjalizacja. |
| DG05 | AA/AP, most do chirurgii tylko tam, gdzie konieczny. |
| DG06 | CAT22–25, AT03 dla zastosowań; żadnego drugiego kursu. |
| DG07–09 | AT04–07 i 30/32–33; zachować lokalne przykłady rozmaitości. |
| DG10 | DG rachunek na abstrakcyjnych rozmaitościach i Stokes, AT09 kohomologia, AM2-38–40 euklidesowy rachunek. |
| DG11–14 | DG; GMT03–05/AM2-34–37 miary, GM metryczne uogólnienia, GK geometrię modelową syntetycznie. |
| DG15–16 | TD globalne twierdzenia, DG lokalne definicje; GT węzły. |
| DG17 | AT11/13/20/22 ogólna dualność, klasy i indeks; TD gładkie przecięcie; DG Chern–Weil; TD4 formy 4D. |
| DG18–20 | TD, AT18–21 homologia i kobordyzmy uogólnione, GT14/15 dyskretne i grafowe zastosowania. |
| R21–26 | TD (chirurgia i sfery egzotyczne). |
| R27–28 | DG (Chern–Weil, Hodge/Bochner), DG4 (4D, Dirac). |
| R29 | GLR, z odsyłaczami do TO24, LIE01–27, AA/REP i ME23. |
| R29a | GK, części geometryczne metod GLR/DG tylko w ich własnym zakresie. |
| R30 | DG, RRC20 analityczna teoria równań parabolicznych. |
| R30a–30b | TG3. |
| R31–33, R35 | TD4. |
| R34 | DG4 geometria/analiza, TD4 przeszkoda topologiczna i konsekwencje. |
| R36 | TD4/DG4 tylko unikatowe jednostki, GT22–34 podstawowe źródło rozbudowanej treści. |
| GT20/21/24 | TG3 zastosowania geometryczne; GT teoria węzłów, splotów i grafów grup. |
| GT22/23/25–27/31–34 | TD4, a w GT zachować wyniki właściwie dotyczące węzłów/grafów i odsyłacze do TD4. |
| GT28–30 | DG4 jako właściciel analitycznej konstrukcji niezmienników SW, TD4 stosuje wynik. |
| LA25–28 | Grassmanniany, Clifford, Pin/Spin/spinory, twistory liniowe. Nie przepisywać. |
| AT26–29, ALG06–10 | Hodge strukturalny i algebraiczny/topologiczny, powierzchnie, rozdmuchania, przecięcia; DG metryka i analiza; DG4/TD4 zastosowania. |
| RRC07–20, DT22–23, AF/OP, RTPC17–29 | Ogólny warsztat analityczny. Nie przenosić pełnych kursów do geometrii; uzupełniać tylko specyficzne zastosowania na rozmaitościach i wiązkach. |
| ORB / GM / GSK / GAZ (planowane) | Odrębni właściciele zaawansowanej teorii; DG jedynie podstawy wspólne. |

## 8. Kolejność prac przy ograniczonym limicie

1. Zatwierdzić program i granice sześciu tomów; GK zachowuje 27 rozdziałów z planu globalnego, R29a jest materiałem źródłowym.
2. Sporządzić mapę jednostka/etykieta → właściciel dla DG03–10/15–18 i R29a, AT09/11/13/18–22 oraz GT20–34. Najpierw identyfikować tożsame lub uzupełniające się fragmenty; nie rozbierać aktywnego AT i GT zanim mapa i aliasy będą gotowe.
3. Wydzielić DG i TD. Najpierw odzysk R27/28/30 i R21–26; wykorzystać istniejące dowody audytów tylko w granicach tych samych blobów i zależności. Pozostałe luki rejestrować, a nie uzupełniać przy okazji.
4. Złożyć kandydatów DG4 i TD4 z R31–36 i GT22–34 (w tym 28–30 do DG4); rozliczyć głębokie twierdzenia jako pełne dowody, przytoczone twierdzenia lub otwarte luki zależnie od rzeczywistej treści.
5. TG3 z R30a/30b i GT20/21/24, GK z R29a i istniejącego planu 01–27; GLR otrzymuje R29. Zachować zależności i uniknąć cyklu: podstawowe DG przed GLR, podstawy GLR przed zaawansowanym DG i GK, DG przed TD/DG4, TD i DG4 przed niektórymi zastosowaniami TD4, DG i podstawy GK przed TG3. GK elementarne części mogą być tworzone niezależnie.
6. Po migracji uzupełnić tylko zatwierdzone, realne braki, zgodnie z bieżącym uproszczonym trybem użytkownika: jeden audyt naprawczy, jeden odbiór E3/DG-01, jeden odczyt R3/S3; zachować historyczne dowody, nie nadawać PASS bez dowodów. Odbiory techniczne zakresowe i centralna integracja, bez kompilacji niezwiązanych skryptów. Przed aktywacją rozliczyć etykiety, manifesty i rejestry wymagane aktualnymi standardami; historyczne pliki zostają dostępne do potwierdzenia pokrycia.

**Status:** plan zakresu, nie audyt pokrycia pojedynczych twierdzeń. Nie rozpoczęto rozbudowy matematycznej, nie zmieniono aktywnego katalogu, nie uruchomiono CI ani PDF. Liczby rozdziałów są robocze i mogą ulec zmianie według rzeczywistej objętości migracji. 

## 9. Realizacja — etap 1 (16.12.2026)

Zakres zatwierdzony poleceniem rozpoczęcia. Utworzono [pakiet DG/TD](../../sources/pl/dg_td_split_2026_12_16/README.md): 39 źródeł, 265 wykrytych sekcji, 20 kopii surowych rozdziałów i rysunek. 122 pliki źródłowe rozpoznano na przypiętej bazie, bez audytu matematycznego. Kolejka: DG05–06 → AA/AP/CAT/AT03; rozliczyć różnice oznaczonych jednostek oraz zachować niepowiązany materiał. Brak aktywacji; katalog i formalne statusy bez zmian.

### Etap 2 — DG05–06, 16.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/dg05_06/README.md): 113 środowisk z mapą właścicieli, 17 zabezpieczonych wycinków i 3 rysunki, bez aktywacji. DG06: 40 trafień AT03 po etykiecie/tytule, z czego 39 z deltą; 13 kandydatów bez trafienia. Nie oznacza to 13 nowych twierdzeń. Następnie DG07–09, AT04–06 i GT07. Różnice wymagające formalnej migracji nie otrzymują automatycznego PASS.

### Etap 3 — DG07–09, 16.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/dg07_09/README.md): 128 jednostek, 100 trafień AT04–06 (3 identyczne w całości, 97 z różnicą), 28 kandydatów bez trafienia (zabezpieczone wycinki), 11 rysunków. Właściciele ogólnej teorii: AT04–06; grafy GT02/06/07. W szczególności osobno rozliczyć ogólny wzór grupy transformacji nakrycia, lokalną homologię brzegu i przykład dwóch komórek w DG09. Brak uprzedzającego PASS i aktywacji; następnie DG10/17 z rozliczeniem AT09/11/13/20/22 i AM2-38–40.

### Etap 4 — DG10/17, 16.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/dg10_17/README.md): 88 jednostek, 75 trafień z różnicą (AT09/11), 13 kandydatów DG17 bez dokładnego trafienia (zachowane wycinki), 10 rysunków, 23 zakresy sekcji. Odczytano zgodność blobów istniejących odbiorów AT i AM2. Właściciele docelowi: DG04/05 abstrakcyjny rachunek, AM2-38–40 rachunek euklidesowy, AT09/11/13/18/20/22 teoria topologiczna, TD05 gładkie przecięcie i względna klasa Eulera, TD11/TD4-02 zastosowania chirurgiczne; R27/R28 geometria klas i Hodge. Brak aktywacji i nowych PASS. Następnie DG03–04 z LA08–11/25–28, rozdzielenie liniowych Grassmannianów i Clifforda od geometrii wiązek oraz spinorów.

### Etap 5 — DG03/04, 16.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/dg03_04/README.md): 105 jednostek (47 liniowych z ręcznym przypisaniem LA, 14 geometrycznych DG03, 44 odpowiedniki DG04 w LA25–27), 38 wycinków, 14 rysunków. LA25 zachowuje Grassmanniany i podstawy, DG02 zastosowania; LA26/27 zachowują algebrę Clifforda, Pin/Spin i spinory liniowe, docelowy DG16 struktury i pola spinorowe; R28/GT28–30 kontynuacja. LA28 twistory liniowe, DG4 wiązka twistorowa. Osiem aktualnych blobów LA08–11/25–28 różni się od reviewed_blob; zapisano porównanie 199 jednostek na przypiętych historycznych źródłach, bez nadania PASS. Następnie DG15/16 i DG18–20: rozdzielenie TD od DG i AT/GT, rozliczenie Sarda, transwersalności, Morse’a, kobordyzmów oraz chirurgii.

### Etap 6 — DG15/16/18–20, 16.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/td15_20/README.md): 138 jednostek, 36 zakresów sekcji, 30 rysunków, 55 jawnych odsyłaczy do jednostek w przeczytanym korpusie. Potwierdzono zgodność 11 surowych źródeł DG15/16/18–20 oraz R21–26; przygotowano mapę złożenia 15 kandydatów TD. TD zachowuje dowody geometryczne Morse’a i rachunku uchwytów wykorzystywane przez AT19/21; GT14/18 pozostają właścicielami grafów Reeba i teorii węzłów. R21–26 zachowane w całości bez automatycznego uznania audytów. Brak aktywacji i nowych PASS. Następnie R29/R29a: osobne GLR i GK, klasyczne geometrie oraz program Kleina.

### Etap 7 — R29/R29a, 16.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/r29_29a/README.md): 49 jednostek, 79 etykiet, 14 sekcji i 8 rysunków. Zabezpieczono oba pełne źródła; GLR otrzymuje gładką teorię grup i działań (LIE zachowuje teorię algebraiczną), GK 27 rozdziałów zgodnie z programem klasycznych geometrii i syntezą Kleina. R29a pokrywa części GK12/13/14/18/26/27, nie cały tom; DG08/11 otrzymuje metryki jednorodne i struktury (G,X), ORB ogólną teorię orbifoldów. Rozliczono 10 jawnych celów z R30b oraz pochodzenie aktualnych rejestrów (nie nadano PASS). Bez aktywacji i zmian katalogowych. Następnie R27/R28/R30 — DG, DG4 i rozliczenie AT/ALG/RRC.

### Etap 8 — R27/R28/R30, 16.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/r27_28_30/README.md): 79 jednostek, 9 figur, 34 zakresy, 206 etykiet, 236 wystąpień odsyłaczy; 143 cele per źródło mają kandydatów w 68 przeczytanych źródłach, 5 nazw wymaga rozstrzygnięcia przestrzeni DG/AT. Rozdzielono R27 → DG14, R28 → DG15/16, DG4-01/05 oraz nieaktywny kandydat dodatku DG19 (zastosowania fizyczne), R30 → DG18. R27 zależy od TD02/06 w dowodzie CGB; R28 i R30 mają jawne wejścia analityczne (alternatywa eliptyczna, Getzler, quasiliniowa teoria paraboliczna, Hamilton–Shi), których nie utożsamiono z istniejącymi twierdzeniami RRC. GT28 ma odpowiednik harmonicznego rozkładu formy przecięcia; ASD i SW zachowują odrębne operatory. Wszystkie linie trzech źródeł przydzielono bez luk i bez przecinania jednostek/dowodów; surowe bloby identyczne z archiwum. Bez aktywacji i nowych PASS. Następnie R31–36 z GT22–34, DG4/TD4 oraz warunkowe wejścia Donaldsona/Freedmana.

### Etap 9 — R31–36 i GT22–34, 17.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/r31_36_gt22_34/README.md): 380 jednostek, 161 dowodów, 55 zakresów, 364 etykiety; 397 wystąpień odsyłaczy (280 celów per źródło, 4 wieloznaczne na poziomie różnych blobów). Wszystkie zakresy bez luk i przecięć jednostek/dowodów. Zabezpieczono sześć źródeł R31–36. Rozdzielono geometrię ASD i SW (DG4), topologię form, plumbing, Kirby’ego, Freedmana, Donaldsona, wymiernych kontrakcji i chirurgii (TD4), teorię brzegu i Seiferta (TG3). GT29–30 mają jedną kolejność składania z rozliczeniem wzajemnych odsyłaczy; GT24 rozdzielono między TG3-04 i TD4-04. Zachowane jawne zewnętrzne wejścia analityczne i geometryczne. GT22–34 bez nowych PASS, bez aktywacji i zmian katalogowych. Następnie TG3: R30a/R30b, GT20/21/24 oraz dodatki A–C.

### Etap 10 — TG3 i dodatki A–C, 17.12.2026

[Pakiet rozliczenia](../../sources/pl/dg_td_split_2026_12_16/tg3_appendices/README.md): 8 źródeł, 28 zakresów, 154 jednostki (GT24: 23 powtórnie ujęte wyłącznie w celu potwierdzenia mapy etapu 9), 43 dowody, 26 wpisów zewnętrznych A. 141 etykiet, 216 wystąpień odsyłaczy; 157 celów per źródło w 97 źródłach, 14 wieloznacznych na poziomie blobów. Bez luk i rozcinania środowisk. Zabezpieczono R30a/R30b oraz dodatki A–C. R30a → TG3-07, R30b → TG3-02/03/04/06/08 i ORB, GT20 → TG3-02/03/06 i GT (własna teoria węzłów), GT21 → TG3-02/05; mapa GT24 bez zmian. Rozliczono powiązania z AT03/05, GT07/17, GLR i GK, pozostawiając jawne zewnętrzne wejścia oraz luki TG3-01/02 (Heegaard, twierdzenie o sferze). Dodatek A: dystrybucja 26 wejść wg właścicieli; B: AT05/TD06; C: GLR. GT20/21/24 E0 i oczekujący DG-01, bez nowych PASS. Następnie uzgodnienie globalnej mapy etapów 1–10 i pierwszy nieaktywny kandydat DG-01–03.
