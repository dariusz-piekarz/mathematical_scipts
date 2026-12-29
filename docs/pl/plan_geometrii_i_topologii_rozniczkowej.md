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

## 2. TD — Topologia różniczkowa (22 proponowane rozdziały, w tym 15 pierwotnych)

| Nr roboczy | Zakres | Istniejące źródła / zależności | Dyspozycja |
| --- | --- | --- | --- |
| TD-01 | Wartości regularne i krytyczne; twierdzenie Sarda | DG15; AM2-21–25 | Importować, nie powtarzać dowodów twierdzeń o rzędzie. |
| TD-02 | Transwersalność, z parametrami i brzegiem | DG15; AT18/31 | Importować pełne gładkie twierdzenia, AT31 pozostaje przypomnieniem. |
| TD-03 | Zanurzenia, immersje, twierdzenia Whitneya | DG01/16; AM2-25; AT31 | Zachować rozróżnienia i hipotezy; DG podstawowe lokalne definicje. |
| TD-04 | Wiązki normalne, otoczenia tubularne, kołnierze, izotopie i obramowania | DG16; AT18; GT18/20 | Importować konstrukcje; teoria węzłów w GT. |
| TD-05 | Stopień, znaki przecięcia, orientowane wartości regularne i indeks | DG17; AT11/20/22 | TD gładkie konstrukcje; AT właściciel dualności, Lefschetza i Poincarégo–Hopfa. |
| TD-06 | Funkcje Morse'a, lemat Morse'a, twierdzenie Reeba, uchwyty | DG18; AM2-20/26; DGR-08/09 | Importować; DGR zachowuje dyskretną teorię Morse'a i grafy Reeba. |
| TD-07 | Przepływ gradientowy i Morse–Smale; geometria przestrzeni trajektorii | DG18; AT19/21; DGR-09/10 | Uzgodnić pełne dowody: AT zachowuje kompleks i obecną analizę dla homologii; TD geometryczne zastosowania, bez kopii AT21; dyskretne kompleksy w DGR. |
| TD-08 | Kobordyzmy, rozkład i rachunek uchwytów | DG19; AT18/36; GT25 | Importować geometrię uchwytów; AT właściciel widm, grup i formalnych praw grupowych. |
| TD-09 | h-kobordyzm, trik Whitneya i granice wysokowymiarowe | DG20 | Importować. |
| TD-10 | Torsja Whiteheada i s-kobordyzm | R21; AA07/15–17; CAT22–25; AT34 | Importować; ogólna algebra K1 tylko w zakresie potrzebnym, uzgodnić przyszłego właściciela K-teorii. |
| TD-11 | Chirurgia geometryczna i odwzorowania normalne | R22; AT18; DG16 | Importować wraz z rysunkiem i dokładnym zakresem wymiaru. |
| TD-12 | Formy kwadratowe, grupy L, przeszkoda chirurgiczna | R23; LA09; AA15–18 | Importować część chirurgiczną; nie dublować ogólnych modułów i form. |
| TD-13 | Ciąg dokładny chirurgii i zbiory struktur | R24; AT13/18 | Importować; jawnie kategorie i założenia lokalne. |
| TD-14 | Klasyfikacja powierzchni i twierdzenie Poincarégo w wymiarach wysokich | R25; AT04–06; GT11 | Importować; osobny zakres wymiaru 5; TG3 właściciel wymiaru 3, TD4 wymiaru 4. |
| TD-15 | Sfery egzotyczne, sfery Milnora i gładkie struktury | R26; AT11/18/36 | Importować i wskazać znane ograniczenia oraz wyniki zewnętrzne. |
| TD-16 | Niezmienniki normalne i teorie struktur w DIFF/PL/TOP | R24 ustala [X,G/O], działanie i ciąg; R33 wprowadza KS w 4D; AT13 klasyfikacja wiązek, AT18 widma Thoma | P1: Włókna G/O, G/PL, G/TOP, TOP/PL, PL/O; stabilna fibracja sferyczna i przeszkoda do redukcji; struktury względne, relacje pomiędzy zbiorami struktur, przykład kuli/sfery; nie rozciągać wysokowymiarowego ciągu na DIFF4. |
| TD-17 | Chirurgia algebraiczna: kompleksy Poincarégo, L-teoria i odwzorowanie assembly | R23 formy i formacje, dekoracje s/h, Shaneson–Ranicki, Tate/Rothenberg; AT03/34/33 homologia i metody stabilne | P1: Symetryczne i kwadratowe kompleksy Poincarégo, stożek łańcuchowy odwzorowania normalnego, cobordyzm algebraiczny, L-widmo i ciąg algebraiczny; assembly jako odwzorowanie homologii uogólnionej, jawne wersje dekoracji i skręcenia orientacji. Nie powtarzać tabeli i dowodów Walla. |
| TD-18 | Realizacja i rozszczepianie chirurgiczne, pary Poincarégo i przeszkoda całkowita | R22–24 geometria i normalny kobordyzm, realizacja Walla oraz przypadek względny już obecne | P1: Obstrukcja całkowita Ranickiego dla homotopijnych kompleksów Poincarégo i rozróżnienie istnienie/klasyfikacja; dzielenie wzdłuż podrozmaitości, przeszkody rozszczepienia, naturalność względem brzegu. R24 455–541 zachować jako podstawę względną, uzupełnić rzeczywiste nowe przypadki; wyraźnie kategorie i wymiary, nie stosować ogólnego kryterium w 4D. |
| TD-19 | Zmodyfikowana chirurgia Krecka i typ normalny | R24 klasyczna chirurgia o ustalonym typie homotopijnym; AT13 teoria przeszkód | P1: Normalny k-typ, normalne k-wygładzenie, kobordyzm nad B, przeszkody monoidu i stabilizacja; przykład typ normalny spin/non-spin, przejście do stabilnej klasyfikacji 4D tylko z właściwymi twierdzeniami. |
| TD-20 | Chirurgia przy grupie podstawowej i klasyfikacja sztywności | R21 Whitehead, R23 grupa Z, Tate, dekoracje; AT34 homologia grup | P2: K- i L-assembly rozróżniać, przeszkody Nowikowa (wyższe sygnatury), Borel (sztywność asferyczna), warunkowe konsekwencje Farrell–Jones dla określonych grup; dwa jawne obliczenia zamiast deklarowania hipotez jako twierdzeń. |
| TD-21 | Chirurgia metryk i dodatnia krzywizna skalarna | DG-09 ogólna geometria, R28 Lichnerowicz, GT32 przeszkoda SW | P1: Twierdzenia Gromova–Lawsona/Schoena–Yau w adekwatnym zakresie, lokalny model metryki w kowymiarze co najmniej trzy, obramowania i wymiar; nie wnioskować o dodatniej krzywiźnie dowolnej chirurgii 4D lub torusów. Spin i przeszkoda indeksowa; DG4-18 szczególne 4D. |
| TD-22 | Chirurgia ekwiwariantna i parametryczna — pomost | AT35 ogólna topologia działań, TD-01/02 transwersalność parametryczna, R21 s-kobordyzm | P2: Stabilizatory, warstwy izotropii, normalne dane ekwiwariantne; parametry, rodziny i pseudoizotopie jako dalszy moduł. Nie tworzyć pełnego drugiego kursu K-teorii; każde twierdzenie tylko z zakresem rzeczywiście opracowanym. |

## 3. DG4 — Geometria różniczkowa czterowymiarowa (18 proponowanych rozdziałów, w tym 12 pierwotnych)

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
| DG4-13 | Nierówności adjunkcji i klasy podstawowe | GT28 409–508, GT32 69–216/464–748 oraz ALG06 adjunkcja algebraiczna | P0: Rozróżnić wzór adjunkcji symplektycznej i nierówność SW dla gładkich powierzchni, dokładne warunki genus, kwadrat klasy, b2+, komory i klasy podstawowe; zastosowania do minimalnego rodzaju, bez duplikacji ALG. |
| DG4-14 | Sklejanie i formuły transformacji niezmienników Donaldsona i SW | R34 warunkowy argument moduli; GT28–30 analityczne podstawy, GT26/27 i GT33 stosują twierdzenia zewnętrzne | P1: Cylindryczne końce, analiza Fredholma na końcach, parametry i orientacje, gluing; formule rozdmuchania, sumy włóknistej, transformacji logarytmicznej Morgan–Mrowka–Szabó oraz wymiernej kontrakcji nadać dokładne hipotezy i oddzielić ich przytoczenie od dowodu. Nie utożsamić Uhlenbecka z analityką abelową. |
| DG4-15 | Geometria symplektyczna 4D: struktury prawie zespolone, krzywe i minimalność | DG4-03,12; ALG06–10, przyszły GSK | P0: Orientacja symplektyczna, klasa kanoniczna i c1, podstawy krzywych pseudoholomorficznych, sfery wyjątkowe, minimalność, formuła dla sumy symplektycznej; GSK/GAZ właściciel ogólnej teorii, tutaj konsekwencje w 4D. Wybór twierdzeń Taubesa i Ushera wymaga lokalnej kontroli. |
| DG4-16 | Spin, Furuta 10/8 i stabilna homotopia niezmienników | R28/DG4-04–05, AT33 stabilna homotopia, AT35 ekwiwariantność | P1: Indeks Diraca, symetria Pin(2), oszacowania 10/8 wraz z warunkami, ograniczenia 11/8 (nie twierdzenie), idea przybliżenia skończenie wymiarowego i Bauer–Furuta jako dalsza teoria, nie fikcyjne pełne dowody. |
| DG4-17 | Brzeg i niezmienniki Floera | GT23/26/27 formy splecenia, TG3 przypadki brzegowe, DG4-08/10 | P2: Względne niezmienniki gauge i kojarzenie z brzegiem, idea instanton/monopole lub Heegaard Floer, d-niezmienniki i przeszkody wypełnienia; wybór jednej teorii do opracowania, nie trzy pełne kursy naraz. TG3 właściciel trójwymiarowej topologii. |
| DG4-18 | Przeszkody metryczne w wymiarze 4 | R28 Bochner/Lichnerowicz, GT32 dodatnia krzywizna skalarna, DG4-07–13 | P1: Dodatnia krzywizna skalarna a indeks i klasy podstawowe, wzory krzywizny Weyla i Euler/sygnatura, ograniczenia dla metryk Einsteina (Hitchin–Thorpe i zakres równości), konkretne przykłady; TD-21 właściciel ogólnego twierdzenia chirurgii metryk. |

## 4. TD4 — Topologia różniczkowa czterowymiarowa (23 proponowane rozdziały, w tym 14 pierwotnych)

| Nr roboczy | Zakres | Istniejące źródła / zależności | Dyspozycja |
| --- | --- | --- | --- |
| TD4-01 | TOP, PL, DIFF i podstawy rozmaitości czterowymiarowych | R31/33; GT22; TD | Importować. |
| TD4-02 | Formy przecięcia, parzystość, unimodularność, sygnatura, E8 | R31; GT22/23; AT11/29; LA09 | TD4 geometria i klasyfikacja form, AT parowania ogólne; zachować dowody bez powielania. |
| TD4-03 | Uchwyty czterowymiarowe, diagramy Kirby'ego, przesunięcia i rozdmuchania | R31; GT22/25; ALG05/06 | Przejąć istniejące rachunki; algebraiczne rozdmuchanie ALG. |
| TD4-04 | Plumbing, grafy ważone, formy splecenia brzegu | GW-23/24; TGRF-13/16; R36 | TD4 część geometryczna 4D; grafy, macierze i formy splecenia w TGRF-16; TG3 struktury Seiferta. |
| TD4-05 | Dyski Whitneya i uchwyty Cassona | R32 | Importować, rozróżnić twierdzenie o zanurzaniu dysku i twierdzenie o uchwycie Cassona. |
| TD4-06 | Klasyfikacja Freedmana i niezmiennik Kirby'ego–Siebenmanna | R33; GT22/23/31 | Importować najpełniejszą wersję; zachować rozróżnienie wyników przytoczonych i dowiedzionych. |
| TD4-07 | Przeszkody Donaldsona, formy i niezmienniki gładkie | R34; GT23; DG4 gauge | Najpełniejszą część analityczną do DG4, TD4 konsekwencje i hipotezy. |
| TD4-08 | Egzotyczne R4, sumy przy końcu i konstrukcje Gompfa | R35 | Importować, jawne granice twierdzeń. |
| TD4-09 | Kontrakcja wymierna Cp i Cp,q | GW-26/27; TGRF-16; R36 | Przejąć residualną geometrię kontrakcji; rachunki grafowe, łańcuchy, brzeg i formy splecenia zachować w TGRF-16. |
| TD4-10 | Chirurgia wzdłuż węzła: sklejenia, K3 i formuła Fintushela–Sterna | GT33; R36 | Przejąć; GT zachowuje niezmienniki węzłów, DG4 konstrukcję SW. |
| TD4-11 | Rozmaitości symplektyczne/algebraiczne jako źródła przykładów | ALG06/08/10; GT31/32; AT29; GSK | Wykorzystać istniejące przykłady i klasy kanoniczne, bez tworzenia drugiej teorii powierzchni. |
| TD4-12 | Konstrukcja Parka: typ homeomorfizmu i egzotyczność | GT31/32 | Przejąć oba rozdziały, nie dowodzić od nowa stosowanych twierdzeń. |
| TD4-13 | Węzły jako brzegi powierzchni w B4, genus, slice/ribbon | GW-22; TWZ-19 | TWZ zachowuje teorię węzłów, TD4 tylko geometrię 4D i skutki. |
| TD4-14 | Synteza konstrukcji i ograniczenia klasyfikacji w wymiarze 4 | GT34; R36 | Połączyć prezentacje; nie powtarzać ich rozdziałów jako osobnej teorii. |
| TD4-15 | Chirurgie torusów i transformacje logarytmiczne | GT33 19–469 (knot surgery, nie ogólna wymiana T²×D²); R36 266–409 | P0: Dane brzegowe, orientacja, obramowanie, prymitywne nachylenie, π1/H1, χ/σ, konkretne przykłady T⁴ i S⁴, spin i parzystość, regularne włókna/cusp, round handles i formuły DG4-14. Materiał przygotowany w etapach 11–12; etap 13 — wspólny odczyt E3/DG-01, formalizacja otwarta. |
| TD4-16 | Sumy włókniste i symplektyczne, chirurgia Luttingera | GT33 wzmianka o sumie włóknistej; GT31 eliptyczna powierzchnia; ALG06–10 | P0: Wymiana otoczeń powierzchni, warunek przeciwnych liczb samoprzecięcia, dane identyfikacji normalnej, van Kampen i Mayer–Vietoris, wzory χ/σ i rim tori; warunki Gompf/McCarthy–Wolfson, następnie specyficzne obramowania lagranżowskiego i chirurgia Luttingera. Nie nazywać dowolnego sklejenia symplektycznym. |
| TD4-17 | Rozwłóknienia Lefschetza, monodromia i powierzchnie eliptyczne | GW-31/33, GW-65 (aktywny); ALG06/08 powierzchnie | P0: Lokalny model węzła osobliwego, dodatni skręt Dehna, relacje monodromii, uchwyty i Euler, E(n), sumy włókniste, transformacje logarytmiczne i przykłady Dolgacheva; ALG zachowuje klasyfikację algebraiczną. Przed aktywacją uzgodnić wspólne jednostki z GW-65 i zachować oba unikatowe zakresy. |
| TD4-18 | Korki Akbuluta, skręcenia Glucka i wymiana z brzegiem | R35 egzotyczne R⁴, GT25 rachunek Kirby’ego, TD4-05/06 | P0: Kontraktowalne wypełnienia i dyfeomorfizmy brzegu, cork i plug rozdzielnie, twierdzenie korka w granicach właściwych hipotez, co zachowuje homeomorfizm, obliczenie po skręceniu Glucka wzdłuż sfery o trywialnej wiązce normalnej; nie rozstrzygać gładkiego Poincarégo w 4D. |
| TD4-19 | Trisekcje, diagramy i zamknięta teoria Kirby’ego | GW-25 zawiera twierdzenie o chirurgicznych prezentacjach brzegu 3D; TD-08 uchwyty; TGRF-14/15 grafy diagramów | P0: Pełna reprezentacja zamkniętych 4-rozmaitości przez 0/1/2/3/4-uchwyty, ruchy i stabilizacje z rozróżnieniem brzegu, trisekcje Gay–Kirby, diagramy i χ=2+g−k_1−k_2−k_3, przykłady S⁴, CP², S²×S²; istnienie i stabilna jednoznaczność jako osobne zewnętrzne wejścia. |
| TD4-20 | Topologiczna chirurgia 4D z nietrywialną grupą podstawową | R32 disk embedding i dobre grupy, R33 po prostu spójna klasyfikacja; TD-12/13 Wall n≥5 | P1: π1 i moduł π2, ekwiwariantna forma przecięcia nad Z[π], w2-typ i dane normalne, zakres dobrych grup Freedmana–Quinna, topologiczna chirurgia i 5-wymiarowy s-kobordyzm z 4-brzegami; osobno gładka niemożność przeniesienia. Zastosowania do wybranych π (np. Z po dokładnym rozliczeniu); bez ogólnej klasyfikacji wszystkich grup. |
| TD4-21 | Powierzchnie i 2-węzły w 4D, rim surgery i konkordancja | GT22 i TD4-13 slice/ribbon; GT33 knot surgery, DG4-13 adjunkcja | P1: Otoczenia normalne powierzchni, grupa dopełnienia, genus minimalny i względne przeszkody, knotted surfaces, 2-węzły/spinning, rim surgery z hipotezami, egzotyczne zanurzenia versus egzotyczna przestrzeń całkowita. |
| TD4-22 | Stabilizacja, homotopijne typy i klasyfikacja gładka/topologiczna | R33, R35, GT34 synteza; TD-19 zmodyfikowana chirurgia | P1: Stabilizacja S²×S², stabilność form i znane twierdzenia Wall oraz Kreck w ich zakresach, rozróżnienie homeomorfizmu, dyfeomorfizmu, h-kobordyzmu i stabilnej równoważności; 4D Poincaré gładki jako problem, nie wniosek z Freedmana. |
| TD4-23 | Geografia rozmaitości czterowymiarowych i konstrukcje rodzin | TD4-09–12,15–18; ALG06/08, DG4-13/15/16 | P1: χ, σ, c1²=2χ+3σ w prawie zespolonym przypadku, χ_h=(χ+σ)/4 w odpowiednim zakresie, spin i ograniczenia Furuta, minimalność, symplektyczne/niesymplektyczne przykłady, porównanie K3, E(n), Park, Dolgachev. Przegląd wykonalności bez obietnicy klasyfikacji geografii. |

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

## 10. Rozszerzenie programu 4D i chirurgii (17.12.2026)

Decyzja użytkownika: rozszerzyć część czterowymiarową i uzupełnić brakujące elementy chirurgii. Nie zmieniamy dotychczasowych roboczych identyfikatorów TD-01–15, DG4-01–12 i TD4-01–14 ani rozliczeń etapów 1–10. Dodano 22 propozycje, z czego P0 (niezbędne rozszerzenie konstrukcyjne): 7, P1 (druga kolejka): 12, P2 (zaawansowane, po decyzji o zakresie): 3. Liczby rozdziałów są planem, nie liczbą zaakceptowanego materiału.

### Rozpoznanie punktu wejścia
- R22 §1–7 (17–1766), R23 §1–8 (16–3201), R24 21–644 są już znacznie rozbudowane: geometria chirurgii, normalne odwzorowania, jądra poniżej i w środku, formy kwadratowe, formacje, dekoracje s/h, Rothenberg, kryterium Walla parzyste i nieparzyste, realizacja i ciąg dokładny z brzegiem. Nie zaczynać ich od początku. Potwierdzić przy złożeniu wąskie luki w objaśnieniach zewnętrznych wejść. Nowe TD-16–22 rozwijają normalne typy, algebraiczną/zmodyfikowaną chirurgię, struktury i zastosowania, nie zastępują istniejącego TD-09–15.
- R31–36 i GT22–34 mają bardzo dobry materiał wyjściowy: formy, Freedman i Casson, Donaldson i analiza SW, plumbing, Kirby, wymierna kontrakcja i Park, knot surgery. Brak pełnego rozdziału o ogólnej chirurgii torusa, sumach włóknistych, cork/Gluck, trisekcjach, Lefschetz i Luttinger. W sprawdzonym korpusie nie znaleziono pełnych odpowiedników rozszerzeń; pojedyncze wzmianki lub użycia zewnętrznych twierdzeń nie są pokryciem. Nie jest to dowód nieobecności w całym repozytorium.
- GT25 664–792 opisuje równoważność chirurgicznych prezentacji 3D, nie kompletność zamkniętego 4D rachunku uchwytów. GT33 19–469 rozwija szczególne knot surgery, nie ogólną operację z wymianą kopii T²×D². GT28–32 daje bazę adjunkcji i przeszkód gauge, nie gluing ani wszystkie nierówności i względne niezmienniki.
- Wymiar 4: topologiczna chirurgia z dobrymi grupami i gładka chirurgia nie są wymienne; klasyfikacja Freedmana przy jednospójności, ograniczenia Donaldsona/Furuta/SW oraz operacje wycinania i sklejania mają różne hipotezy. Nie przenosić automatycznie h/s-kobordyzmu lub twierdzenia Walla z n≥5 do DIFF4. W wymiarze 4 operacje torusów/sfer z kowymiarem 2 nie są automatycznie objęte twierdzeniem o chirurgii metryk dodatniej krzywizny skalarnej.

### Porządek składania, nie nowa numeracja
1. P0: TD4-15 (torusy i obliczenia), TD4-16 (suma wzdłuż powierzchni, Luttinger), TD4-17 (Lefschetz/monodromia), TD4-18 (korki, Gluck), TD4-19 (trisekcje, 4D Kirby); równolegle matematycznie zależne DG4-13 i DG4-15. Przy fizycznym złożeniu TD4-19 po TD4-03, TD4-15/16/17 przed TD4-10, DG4-13/15 przed zastosowaniami w TD4-12/21. Identyfikatory pozostają robocze, kolejność i odsyłacze będą ustalone przed aktywacją. Nie powstanie cykl definicji (ogólne twierdzenie o sklejeniu poprzedza szczególne konstrukcje).
2. P1: TD-16/17/18/19/21 → TD4-20/21/22/23 i DG4-14/16/18 (uzgodnić już przyjęte twierdzenia); zdejmować zależności w istniejących tomach zamiast przepisywać.
3. P2: TD-20/22 i DG4-17, rzeczywisty zakres Floera/assembly/ekwiwariantności po ocenie gotowości podstaw. Nie blokują ukończenia konstrukcyjnego P0.
4. Uzgodnienie map etapów 1–10 i rozpoczęcie DG-01–03 pozostaje otwarte; użytkownik nadał pierwszeństwo rozszerzeniu 4D/chirurgii. Najpierw scalać jedną partię nowych wyników z istniejącymi właścicielami, potem jeden audyt naprawczy, jeden E3/E4 i DG-01, jeden S3/R3; zakresowy CI/PDF i resolver dopiero dla przygotowanej aktywacji. Nie powtarzać audytów niezmienionych materiałów ani nie nadawać PASS szkicom.

### Źródła do dalszej pracy
Wskazówki źródłowe, nie odbiory twierdzeń: [Larson, surgery on tori](https://arxiv.org/abs/1502.06834); [Gay–Kirby, trisecting 4-manifolds](https://arxiv.org/abs/1205.1565); [Kirby, corks and h-cobordisms](https://arxiv.org/abs/math/9712231); [Fintushel–Stern, surfaces and rim surgery](https://arxiv.org/abs/dg-ga/9705009); [Ranicki, algebraic surgery](https://era.ed.ac.uk/items/fa9b98bc-bf23-4804-aa88-46f6086331f0); [Kreck, surgery and duality](https://annals.math.princeton.edu/articles/12457); [Manolescu, 4-manifold invariants](https://web.stanford.edu/~cm5/4D.pdf). Rozdziały głębokich teorii wymagają sprawdzenia hipotez właściwych publikacji, nie tylko tych wskazówek.

### Etap 11 — pierwszy materiał P0: TD4-15
[Szkic nieaktywny](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex): obramowanie, orientacja, prymitywne nachylenie, realizacja i niezależność liniowego sklejenia rel W, van Kampen (wypchnięcie przez epimorfizm), H1, χ/σ, liczby Bettiego oraz rachunki dla T⁴ i torusa w S⁴. Addytywność sygnatury Nowikowa jest jawnym wejściem (jak w GT33); teoria spin, regularne włókna i round handles pozostają otwarte. Brak nowego formalnego audytu i kompilacji, bez aktywacji. Następnie TD4-15: spin i parzystość po sklejeniu oraz szczególne obramowania i transformacje regularnych włókien; potem TD4-16.

### Etap 12 — TD4-15: spin, włókna wielokrotne, uchwyty okrągłe
[Szkic nieaktywny](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex) i [odczyt naprawczy](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-audyt-naprawczy.md): 22 jednostek, 12 środowisk proof, 23 etykiet. Uzupełniono warunek przedłużania spin na meridianie, zależność od H¹(W;F₂), kryterium parzystości i przykład z 2-torsją, lokalny model włókna wielokrotnego, odrębne wyniki cusp/fishtail oraz względny ślad transformacji przez uchwyt okrągły. Wyniki Larson i Baykur–Sunukjian jawnie przytoczone jako wejścia zewnętrzne, nie nowe dowody. Bez aktywacji i zmian formalnych rejestrów. Właściciel: kontynuacja DG/TD, wyłączny zakres TD4-15; następnie wspólny E3/DG-01, następnie S3/R3, techniczny odbiór przy aktywacji. TD4-16 pozostaje następny w P0.

### Etap 13 — TD4-15: wspólny merytoryczny odczyt E3/DG-01
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-E3-DG01.md): 22 jednostki, 12 dowodów, cztery przykłady i rachunki w tekście; 1068 wierszy, 9 kwalifikowanych odsyłaczy z celami. Uzupełniono dowód generatora meridianu, formę przecięcia z brzegiem, rekonstrukcję nakrycia spinowego i wzory odwrotności; bez zmiany konkluzji, bez ponawiania poprzednich rozdziałów. LA27 — niezgodność aktualnego blobu z historycznym reviewed_blob; kontrakty wybranych wyników sprawdzone, uzgodnienie właściciela przed formalizacją. Wyniki Larson, Wu, Nowikowa i Baykur–Sunukjiana jawne wejścia zewnętrzne. Bez zmian katalogu, formalnych statusów ani CI/PDF. Następnie TD4-15: jeden wspólny S3/R3; techniczny odbiór i aktywacja w ramach refaktoru.

### Etap 14 — TD4-15: wspólny merytoryczny odczyt S3/R3
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-S3-R3.md): 22/22 jednostki S3 i 22/22 R3 po doprecyzowaniu typów, hipotez i oznaczeń; 1141 wierszy, 12 dowodów, 23 etykiety, 18 lokalnych odsyłaczy i 9 atlasref. Porównanie historycznego i obecnego blobu LA27 potwierdza zgodność kontraktów używanych przez TD4-15; formalny status właściciela pozostaje bez zmian. Wyłącznie lokalny odbiór merytoryczny; brak aktywacji, formalnych wpisów i CI/PDF/resolvera. Następnie zakresowy odbiór techniczny i przygotowanie aktywacji; TD4-16 następny w P0.

### Etap 15 — TD4-15: izolowana technika i przygotowanie aktywacji
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-odbior-techniczny.md): podgląd skompilowany z preambuły DG i drukowego atlasref LA, latexmk PASS po korekcie wyłącznie nagłówka, kontrola wizualna 13/13 stron PDF, 18/18 lokalnych i 9/9 kwalifikowanych celów. Końcowy blob `aed90f83dfb718f807ef12c991e8924746fd3394`. TD4 nie ma jeszcze mastera ani aktywnych wpisów; zaplanowano atomową aktywację i produkcyjny odbiór, zachowując istniejące GT/AT. Bez formalnego PASS i kolejnego globalnego CI/resolvera. Przydział merytoryczny TD4-15 zwolniony; następny TD4-16 (P0), rozpoznanie istniejących źródeł i przygotowanie nowego materiału.

### Etap 16 — TD4-16: przygotowanie
[Szkic nieaktywny](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex) i [rozpoznanie](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-rozpoznanie.md): 1280 wierszy, 20 jednostek, 15 dowodów i dwa przykłady. Rozpisano normalne dane sumy, van Kampen i Mayer–Vietoris, χ/σ, iloraz torusów obrzeżnych przy określonych hipotezach, symplektyczny model Gompfa, przytoczenie McCarthy'ego–Wolfsona oraz lokalną chirurgię Luttingera. Właściciel kontynuacja DG/TD, wyłączny TD4-16; odsyłacze do TD4-15 pozostają robocze do wspólnej aktywacji. Bez audytów i formalizacji, bez CI/PDF. Następnie jeden audyt naprawczy TD4-16.

### Etap 17 — TD4-16: jeden audyt naprawczy
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-audyt-naprawczy.md): 20 jednostek i 15 dowodów, 1469 wierszy, 21 zachowanych etykiet. Doprecyzowano definicję i izotopijny reprezentant Luttingera, zgodność normalnych modeli, twierdzenie McCarthy’ego–Wolfsona, jądro torusów obrzeżnych oraz argumenty topologiczne i oba przykłady; bez nowych jednostek. 15/15 lokalnych ref, 14/14 różnych kwalifikowanych celów (TD4-15 roboczy). Wszystkie 16 poprzednich źródeł bez zmiany, dodano odsyłacze DG15 i TOP07. Nieaktywny szkic, bez CI/PDF, resolvera i formalnych statusów. Następnie jeden wspólny E3/DG-01. Właściciel: kontynuacja DG/TD, wyłączny zakres TD4-16.

### Etap 18 — TD4-16: wspólny E3/DG-01
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-E3-DG01.md): 20 jednostek, 15 dowodów, 2/2 przykłady i 12 bloków rachunków/konstrukcji w tekście ciągłym. 1567 wierszy, 21 zachowanych etykiet. E3 i DG-01 rozliczone osobno; bez ponawiania arytmetyki przykładów. Uzupełniono klasyfikację wiązek, gładkość pierwiastka polarnego, rzeczywistą klasę Thoma, zgodne J, oba pullbacki szyjki, znak generatora MW i centrowanie w Luttingerze. 16/16 lokalnych ref i 16/16 różnych kwalifikowanych celów (TD4-15 we wspólnej aktywacji). 18 poprzednich źródeł bez zmiany, nowa zależność AT13. Bez formalnych statusów ani CI/PDF i resolvera. Następnie jeden S3/R3 TD4-16. Właściciel: kontynuacja DG/TD, wyłączny zakres TD4-16.

### Etap 19 — TD4-16: wspólny merytoryczny odczyt S3/R3
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-S3-R3.md): 20/20 S3 i 20/20 R3 oraz sześć sekcji tekstu ciągłego, 1668 wierszy, 15 dowodów, dwa przykłady, 21 etykiet, 18/18 lokalnych ref i 16/16 różnych kwalifikowanych celów. Jawne typy i hipotezy, punkty bazowe, forma względna, skala pól, dane MW i Luttingera. Zachowano wcześniejszy E3/DG-01 i 19 źródeł; bez aktywacji, formalizacji oraz CI/PDF/resolvera. Następnie zakresowy podgląd techniczny TD4-16 jak w TD4-15, później wspólna aktywacja TD4.

### Etap 20 — TD4-16: izolowany odbiór techniczny i przekazanie
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-odbior-techniczny.md): latexmk PASS po dwóch końcowych przebiegach, PDF 16/16 stron wizualnie sprawdzonych, 21/21 AUX, 18/18 lokalnych odsyłaczy i 16/16 różnych kwalifikowanych celów (2 tymczasowe TD4-15). Źródło `db92bd7d0336471335c365e6b3b731da5fe60e69` i 19 zależności bez zmian. Przydział merytoryczny zwolniony, TD4-15/16 w kolejce wspólnej aktywacji. Bez formalnego odbioru i globalnego CI/resolvera. Następnie TD4-17 (P0), rozpoznanie źródeł Lefschetza, monodromii i powierzchni eliptycznych.

### Etap 21 — delta terminologiczna i rozpoznanie TD4-17
[Delta TD4-15/16](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-16-delta-terminologiczna.md), [rozpoznanie TD4-17](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozpoznanie.md). TD4-15/16: poprawiono pięć i trzy wystąpienia zgodnie z obowiązującym standardem „rozwłóknienie”, z jednorazową lokalną kontrolą i izolowanym latexmk PASS; 13 i 16 stron, sześć zmienionych stron obejrzanych, pozostałe 23 identyczne pikselowo. Bloby `e09e6f3267e4b3143cd05e653d547217deb6932d`, `21583003c5ade726c9691d1a839eb0f56e7788ce`; wcześniejsze dowody zachowane, produkcyjna aktywacja nadal otwarta. TD4-17: rozpoznano źródła TOP07/19/26/27/29, GT22/24/25/31/33/34, ALG05/06/08/10, DG18/19, R36 oraz TD4-15/16. Właściciel: kontynuacja DG/TD, wyłącznie TD4-17. Następnie przygotowanie rozdziału, zaczynając od lokalnego modelu i monodromii.

### Etap 22 — TD4-17: przygotowanie części 1
[Źródło](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-przygotowanie-01.md): 726 wierszy, 13 jednostek, 9 dowodów, trzy sekcje, jeden przykład torusa. Definicja dodatniego rozwłóknienia, Ehresmann, transport geometryczny, lokalny dysk i cykl zanikający, iloraz włókna, trywializacja dopełnienia modelu, dobrze określony skręt Dehna, jawne sklejenie monodromii i znak Picarda–Lefschetza. 14/14 lokalnych ref i 3/3 kwalifikowanych celów sprawdzone źródłowo; bez audytu, formalnego statusu, aktywacji i CI/PDF. Następnie faktoryzacje, drogi wyróżnione i model uchwytu z obramowaniem względnym −1.

### Etap 23 — TD4-17: przygotowanie części 2
[Źródło](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-przygotowanie-02.md): łącznie 1469 wierszy, 24 jednostki, 15 dowodów, 5 sekcji, 2 przykłady; delta 743 wiersze, 11 jednostek i 6 dowodów. Drogi wyróżnione, relacja monodromii nad sferą, ruchy Hurwitza (z macierzowym przykładem), obramowanie włóknowe, jawny rachunek znaku −1 uchwytu, realizacja nad dyskiem i domknięcie nad sferą, sekcja i potęga skrętu brzegowego. 28/28 lokalnych ref i 6/6 kwalifikowanych celów sprawdzone źródłowo (GW-22 jest identyfikatorem kanonicznym grafów i węzłów). Bez ponawiania części 1 i bez formalnych audytów, aktywacji lub CI/PDF. Następnie Euler, grupa podstawowa nad dyskiem i sferą, kontrola sekcji i meridianu.

### Etap 24 — TD4-17: przygotowanie części 3
[Źródło](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-przygotowanie-03.md): łącznie 2037 wierszy, 33 jednostki, 20 dowodów, 6 sekcji, 5 przykładów; delta 568 wierszy, 9 jednostek, 5 dowodów i trzy przykłady. Homologia względna i Euler nad dyskiem, Euler nad zamkniętą bazą, grupa podstawowa nad dyskiem oraz sferą z dodatkową centralną klasą meridianu, przypadek sekcji i kryterium jednospójności. Przykłady: jeden cykl na torusie, rozdzielający cykl rodzaju dwa, regularne rozwłóknienie Hopfa razy okrąg bez sekcji. 44/44 lokalnych i 13/13 kwalifikowanych odsyłaczy źródłowo; 20 poprzednich blobów rozpoznania bez zmian, cztery nowe źródła TOP. Bez ponawiania poprzednich części, formalnych audytów, aktywacji i CI/PDF. Następnie rozwłóknienia rodzaju jeden i E(n).

### Etap 25 — TD4-17: przygotowanie części 4
[Źródło](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-przygotowanie-04.md): łącznie 2809 wierszy, 42 jednostki, 27 dowodów, 8 sekcji, 6 przykładów; delta 772 wiersze, 9 jednostek i 7 dowodów. Grupy klas odwzorowań torusów, relacja łańcuchowa, model alternujący, E(1) z pęku kubików, E(n) przez rozgałęzioną zmianę bazy i sumy wzdłuż torusów, niezmienniki i dopełnienie włókna, sekcje, wiązka kanoniczna i K3, klasyfikacja Moishezona–Livnégo. 70/70 lokalnych i 22/22 kwalifikowanych odsyłaczy źródłowo; 24 przypięte zależności bez zmian. Bez formalnych audytów, aktywacji, CI/PDF. Następnie transformacje logarytmiczne i powierzchnie Dolgacheva.

### Etap 26 — TD4-17: przygotowanie części 5 i domknięcie szkicu
[Źródło](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-przygotowanie-05.md): łącznie 3854 wiersze, 56 jednostek, 37 dowodów, 10 sekcji, 7 przykładów; delta 1045 wierszy, 14 jednostek i 10 dowodów. Transformacje logarytmiczne wielu regularnych włókien, grupa dopełnienia i po sklejeniu, niezmienniki, dokładna podzielność klasy włókna, model holomorficzny, wiązka kanoniczna i parzystość formy, powierzchnie Dolgacheva z rozdzieleniem typu topologicznego i gładkiego. 108/108 lokalnych i 33/33 kwalifikowanych odsyłaczy źródłowo; 24 przypięte bloby zależności bez zmian. Przygotowanie zakończone; bez formalnych audytów, aktywacji, CI/PDF. Następnie jeden audyt naprawczy całego TD4-17, a po nim wspólne E3/DG-01 i S3/R3, zgodnie ze skróconą procedurą.

### Etap 27 — TD4-17: pojedynczy audyt naprawczy, partia 1
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-audyt-naprawczy-01.md): sekcje 1–6, 33/56 jednostek, 20/37 dowodów i 5/7 przykładów oraz tekst ciągły. Doprecyzowano parametry cyklu, gładkość i względne izotopie, wyróżnione łuki, obramowania, model pary z włóknem, źródła i meridian. 111/111 lokalnych i 33/33 kwalifikowanych odsyłaczy źródłowo; 24/24 zależności bez zmian; wszystkie etykiety zachowane. Sekcje 7–10 bez zmian i jeszcze nieprzejrzane w tej rundzie. Następnie kontynuacja tego samego audytu naprawczego w sekcjach 7–10 (23 jednostki), bez powtarzania pierwszej partii i bez formalizacji lub CI/PDF.

### Etap 28 — TD4-17: zakończenie jednego audytu naprawczego
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-audyt-naprawczy-02.md): sekcje 7–10, 23 jednostki, 17 dowodów, dwa przykłady oraz tekst ciągły. Uzupełniono hipotezy i uzasadnienia E(n), prymitywność klasy włókna, dane sklejenia, gładko-holomorficzne porównanie kołnierzy oraz zakres twierdzeń klasyfikacyjnych. Źródło `0c6c467b39d47205543440a72d7bbde972174d62`, 4001 wierszy w zapisie źródłowym; 57 etykiet, 113/113 lokalnych i 33/33 kwalifikowanych wystąpień odsyłaczy źródłowo; 24/24 zależności bez zmian. Łącznie 56/56 jednostek, 37/37 dowodów, 7/7 przykładów, 10/10 sekcji, bez ponawiania partii 1. Audyt naprawczy zakończony, szkic nieaktywny; nie nadano formalnych statusów ani nie uruchomiono CI/PDF. Następnie jeden wspólny E3/DG-01, jeden wspólny S3/R3 i odbiór techniczny oraz wspólna aktywacja.

### Etap 29 — TD4-17: wspólny odczyt E3/DG-01
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-E3-DG01.md): odczyt merytoryczny całego rozdziału, 56/56 jednostek, 37/37 dowodów, 7/7 przykładów i tekst ciągły. Uzupełniono argument przepływu w dowodzie uchwytowym, zakres klasyfikacji rozwłóknień, szczegóły lokalne pęku, adjunkcji i działania kraty oraz przesłanki zastosowań w przykładach. Bez nowych jednostek lub ponawiania zweryfikowanych rachunków. Blob `02c8a8a8ec342ea94d58153121aa2cd2b9a57343`: 4089 wierszy w zapisie źródłowym, 57/57 etykiet, 123/123 lokalnych i 34/34 kwalifikowanych wystąpień odsyłaczy źródłowo; 24/24 przypięte zależności zgodne. E3 i DG-01 mają oddzielne świadectwa merytoryczne, formalne statusy nadal otwarte. Następnie jeden wspólny S3/R3, następnie odbiór techniczny i wspólna aktywacja.

### Etap 30 — TD4-17: wspólny odczyt S3/R3
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-S3-R3.md): 56/56 jednostek S3, 56/56 R3, 10/10 sekcji, 37 zachowanych dowodów i 7 przykładów. Doprecyzowano dziedziny, hipotezy, znaki i konwencje, zwłaszcza dla konstrukcji uchwytowej, sekcji, pęków i transformacji logarytmicznej. Blob `b2014aa408023686a366762d3341bf56041bef65`: 4138 wierszy, 57/57 etykiet, 129/129 lokalnych oraz 34/34 kwalifikowanych odsyłaczy źródłowo; 24/24 zależności bez zmian. Poprzedni odczyt E3/DG-01 zachowany z lokalnym rozliczeniem delty; bez ponawiania matematyki lub rachunków. Wszystkie odczyty merytoryczne lokalne zakończone, nadal bez aktywacji i formalnych statusów. Następnie izolowany odbiór techniczny, PDF i resolver oraz wspólna aktywacja.

### Etap 31 — TD4-17: izolowany odbiór techniczny
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-odbior-techniczny.md): latexmk PASS (3 przebiegi), kontrola układu 38/38 stron, 57/57 AUX, 129/129 lokalnych ref, 34/34 kwalifikowanych wystąpień (30 różnych celów), zgodność 24 przypiętych zależności. Bez zmian źródła, ponawiania matematyki, produkcyjnego CI/resolvera i formalnych statusów. TD4-15–17 we wspólnej kolejce aktywacji; następnie TD4-18 (P0), rozpoznanie.

### Etap 32 — TD4-18: rozpoznanie i przygotowanie części 1
[Rozpoznanie](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-rozpoznanie.md), [raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-przygotowanie-01.md): 456 wierszy, 12 jednostek, 7 dowodów, trzy sekcje i przykład. Brzeg części kontraktowalnej, przedłużenia mapy, grupa podstawowa i forma przecięcia, korek/plug, skręcenie Glucka, zachowanie grup i przykład zmiany parzystości. 13/13 etykiet, 12/12 lokalnych i 7/7 kwalifikowanych odsyłaczy źródłowo. Bez audytów, aktywacji i CI/PDF. Następnie konkretny korek, twierdzenie dekompozycyjne, plug i nieprzedłużalność mapy Glucka.

### Etap 33 — TD4-18: przygotowanie części 2 i domknięcie szkicu
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-przygotowanie-02.md): 1001 wierszy, 25 jednostek, 15 dowodów, 3 przykłady, 7 sekcji. Typ Mazura, korek W1, dekompozycja h-kobordyzmu, TOP-przedłużanie, plug W1,2 i rachunek form, nieprzedłużalność mapy Glucka, izotopia kwadratu i sfera trywialna. Głębokie twierdzenia i geometria diagramów przytoczone ze wskazanych źródeł; 26 etykiet, 31/31 lokalnych i 11/11 kwalifikowanych odsyłaczy źródłowo. Bez audytów, aktywacji i CI/PDF; następnie jeden audyt naprawczy.

### Etap 34 — TD4-18: jeden audyt naprawczy
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-audyt-naprawczy.md): 25/25 jednostek, 15/15 dowodów, 3/3 przykłady, 7/7 sekcji. Uzupełniono mapy sklejenia, dualność i formę przecięcia, kołnierze, sferę pasa, hipotezy względne, dekompozycję, ciąg MV i model Glucka. 1089 wierszy, 26/26 etykiet, 33/33 lokalnych i 11/11 kwalifikowanych odsyłaczy źródłowo, wszystkie 23 zależności zgodne. 68750 rachunków kontrolnych formy pluga PASS. Bez nowych jednostek, formalizacji, aktywacji ani CI/PDF. Następnie jeden wspólny E3/DG-01.

### Etap 35 — TD4-18: jeden wspólny E3/DG-01

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-E3-DG01.md): odczyt całych 25 jednostek, 15 dowodów, 3 przykładów, 7 sekcji i tekstu ciągłego. Doprecyzowano kołnierze, kompleks uchwytowy, formuły MV, hipotezy przykładów i kontrakcję kwaternionową. 1215 wierszy, 26/26 etykiet, 33/33 lokalnych oraz 14/14 kwalifikowanych odsyłaczy źródłowo (13 różnych celów). Zgodność 23 dotychczasowych zależności, przypięto 2 nowe; wykorzystano wcześniejsze 68 750 rachunków bez ich ponawiania. Odbiór lokalny, bez formalizacji, aktywacji i CI/PDF. Następnie jeden wspólny S3/R3.

### Etap 36 — TD4-18: jeden wspólny S3/R3

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-S3-R3.md): lokalny DK-01 zakończony, oddzielnie 25/25 R3 i 25/25 S3, 7/7 sekcji z tekstem ciągłym; 15 dowodów i 3 przykłady zachowane. Uzupełniono typy, kontekst sklejeń, orientacje, parametry i warunki dekompozycji. 1336 wierszy, 26/26 etykiet, 39/39 lokalnych oraz 18/18 kwalifikowanych odsyłaczy źródłowo; 25 zależności niezmienionych. Bez powtarzania E3/DG-01 i bez CI/PDF, formalizacji oraz aktywacji. Następnie izolowany odbiór techniczny i wspólna aktywacja.

### Etap 37 — TD4-18: izolowany odbiór techniczny
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-18-odbior-techniczny.md): latexmk PASS (2 końcowe przebiegi), 13 stron A4 przejrzanych w miniaturach, 26/26 AUX, 39/39 lokalnych oraz 18/18 kwalifikowanych wystąpień odsyłaczy źródłowo (17 różnych celów, jeden roboczy TD4-17), 25/25 zależności zgodnych. Skrócono wyłącznie tytuł stwierdzenia usuwając przepełnienie; blob `016bfea1b6cdb8cbf23b754921d6d292607eac24`. Bez ponawiania matematyki oraz bez produkcyjnego CI/resolvera, formalnych statusów i aktywacji. TD4-15–18 w kolejce wspólnej aktywacji, przydział merytoryczny TD4-18 zwolniony. Następnie TD4-19 (P0): rozpoznanie trisekcji, diagramów i zamkniętej teorii Kirby’ego.

### Etap 38 — TD4-19: rozpoznanie źródłowe
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-rozpoznanie.md): 48 plików TeX i 5 dokumentów routingu; rozliczono istniejący rachunek DG-18–20, chirurgię 3D GW-20/25, uchwyty GW-22, archiwa R32/R36 i szkice TD4-17/18. W sprawdzonym zakresie brak systematycznego domykania diagramów 4D i trisekcji; wskazano wejścia Laudenbacha–Poénaru, Gay–Kirby oraz Meiera–Schirmera–Zupana. Bez zmiany źródeł i formalnych statusów. Przydział: kontynuacja DG/TD, wyłącznie TD4-19. Następnie część 1 — uporządkowany rozkład na uchwyty, diagramy kropkowane i domykanie.

### Etap 39 — TD4-19: przygotowanie części 1
[Źródło](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-trisekcje-diagramy-i-zamknieta-teoria-kirbyego.tex), [raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-przygotowanie-01.md): 777 wierszy, 12 jednostek, 7 dowodów, 3 sekcje, 1 przykład. Uporządkowanie i redukcja skrajnych uchwytów, bryły 1-uchwytowe, diagramy kropkowane, brzeg przez chirurgię, twierdzenie Laudenbacha–Poénaru, domknięcie, Euler i π1 oraz przykład pary znoszącej. 17/17 lokalnych i 14/14 kwalifikowanych odsyłaczy źródłowo; 13 zależności zgodnych. Bez audytów, aktywacji i CI/PDF. Następnie część 2: ruchy zamkniętej teorii Kirby’ego, rozkłady Heegaarda i trisekcje.

### Etap 40 — TD4-19: przygotowanie części 2
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-przygotowanie-02.md): 1475 wierszy, 25 jednostek, 14 dowodów, 6 sekcji; delta 698 wierszy i 13 jednostek, część 1 bez zmian. Ruchy Kirby’ego dla zamkniętych 4D i brzegów 3D rozdzielone, geometryczne znoszenie 1/2 i 2/3, wejście Cerfa, bryły 3D, układy dysków i diagram Heegaarda, trisekcje i wzór Eulera. 36/36 lokalnych i 18/18 kwalifikowanych odsyłaczy źródłowo; 13 zależności zgodnych. Bez audytów, aktywacji i CI/PDF. Następnie część 3: diagramy trisekcji, związek z uchwytami, istnienie i stabilizacje, modele S⁴, CP², S²×S².

### Etap 41 — TD4-19: przygotowanie części 3 i zakończenie szkicu
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-przygotowanie-03.md): 2022 wiersze, 37 jednostek, 18 dowodów, 4 przykłady i 10 sekcji. Diagramy i odtwarzanie szkieletu, zgodne uchwyty, istnienie i stabilna jednoznaczność, ruchy diagramów, przykłady S⁴, CP² i S²×S². 50/50 lokalnych i 18/18 kwalifikowanych odsyłaczy źródłowo; 13 zależności zgodnych. Uzgodniono nieaktualne pole listy P0 dla TD4-17 z wcześniej zapisanym odbiorem. Bez audytów, aktywacji i CI/PDF. Następnie jeden audyt naprawczy TD4-19.

### Etap 42 — TD4-19: audyt naprawczy, część 1
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-audyt-naprawczy-01.md): sekcje 1–6, 25/37 jednostek, 14 dowodów, jeden przykład; doprecyzowano m.in. argument CW z brzegiem, lokalny model dołączenia 2-uchwytu, przeniesienie splotu i orientacje Heegaarda. Całość 2072 wierszy; 48/48 etykiet, 50/50 lokalnych i 18/18 kwalifikowanych odsyłaczy źródłowo; 13/13 zależności zgodnych. Sekcje 7–10 niezmienione i oczekują na drugą partię tego samego audytu. Bez formalizacji, aktywacji i CI/PDF.

### Etap 43 — TD4-19: zakończenie jednego audytu naprawczego
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-audyt-naprawczy-02.md): sekcje 7–10, 12/12 jednostek, 4 dowody i 3 przykłady. Doprecyzowano orientacje diagramu, pogrubienie szkieletu, model stabilizacji, uchwyty i przykłady CP²/S²×S². Łącznie 37/37 jednostek, 18/18 dowodów, 4/4 przykłady, 10/10 sekcji, 2184 wiersze; 48/48 etykiet, 51/51 lokalnych i 18/18 kwalifikowanych odsyłaczy źródłowo, 13/13 zależności zgodnych. Sekcje 1–6 niezmienione. Bez formalizacji, aktywacji i CI/PDF. Następnie jeden E3/DG-01.

### Etap 44 — TD4-19: wspólny E3/DG-01
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-E3-DG01.md): lokalnie E3 4/4, DG-01 37/37, 18 dowodów i tekst ciągły 10/10 sekcji. Uzupełniono modele radialne i model przecięcia pary kropka–meridian, konwencje nachyleń i orientację diagramu oraz uzasadnienia CW; poprawiono dwa zapisy przecięcia zbiorów. 2253 wiersze, 48/48 etykiet, 53/53 lokalnych i 19/19 kwalifikowanych wystąpień źródłowo, 13/13 zależności zgodnych. Blob `36e8e3f19a54682eb61fdff9f8d40b351bdca407`. Bez ponawiania rundy naprawczej, bez formalnych statusów, aktywacji i CI/PDF. Następnie jeden S3/R3.

### Etap 45 — TD4-19: wspólny S3/R3 (DK-01)
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-S3-R3.md): lokalnie R3 37/37, S3 37/37, tekst ciągły 10/10 sekcji, 18 dowodów i 4 przykłady zachowane. Uściślono typy splotów i obramowań, identyfikacje brył, kompletne układy cięcia, rozkłady Heegaarda, kontekst trisekcji, indeksy i reguły przeniesienia regularnego otoczenia; bez zmiany wcześniejszych rachunków. 2371 wiersze, 48/48 etykiet, 68/68 lokalnych i 19/19 kwalifikowanych odsyłaczy źródłowo, 13/13 zgodnych zależności. Blob `e38f1bf8c1e8d7a4a7a2d59f8a703d0e18727d47`. Jednorazowa lokalna rewalidacja delty E3/DG-01 PASS. Bez formalizacji, aktywacji i CI/PDF. Następnie izolowany odbiór techniczny, później wspólna aktywacja.

### Etap 46 — TD4-19: izolowany odbiór techniczny
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-19-odbior-techniczny.md): latexmk PASS, 22 strony A4 przejrzane w miniaturach, 48/48 AUX, 68/68 lokalnych oraz 19/19 kwalifikowanych wystąpień odsyłaczy źródłowo (15 różnych katalogowych celów), 13/13 zależności zgodnych. Trzy korekty językowo-składowe usunęły cztery przepełnienia; blob `8fe92a0e9ff4e5e968c69604f1cc6415b3f3669d`. Bez ponawiania matematyki oraz bez produkcyjnego CI/resolvera, formalnych statusów i aktywacji. TD4-15–19 w kolejce wspólnej aktywacji; przydział merytoryczny TD4-19 zakończony. Następnie rozliczenie P0 DG4-13/15 i przygotowanie skoordynowanej aktywacji.

### Etap 47 — DG4-13/15: rozpoznanie P0 i przygotowanie DG4-13 (część 1)
[Raport rozpoznania](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-15-rozpoznanie.md): 24 źródła TeX i 6 manifestów/raportów; klasy podstawowe i komory w GW-28–32, adjunkcja algebraiczna w ALG-06, formalizm przecięć TOP-11, suma symplektyczna TD4-16 i modele E(n) TD4-17. DG4-13 właściciel adjunkcji symplektycznej i nierówności SW, DG4-15 właściciel szczególnych konsekwencji symplektycznych, minimalności i formuł kanonicznych. Ustalono wejścia Thoma/Ozsváth–Szabó i Ushera; bez ponawiania historycznych audytów. [Szkic DG4-13](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-nierownosci-adjunkcji-i-klasy-podstawowe.tex), [raport części 1](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-przygotowanie-01.md): 343 wiersze, 6 jednostek, 4 dowody, 2 sekcje; 7 etykiet, 4/4 lokalnych i 6/6 kwalifikowanych odsyłaczy źródłowo; blob `ebe5fe2b5e17ae97d951f0b4f2f689ffd9e77b2d`. Wyłączny przydział: kontynuacja DG/TD, DG4-13. Następnie część 2 (klasy podstawowe, nierówność SW, minimalny rodzaj), następnie skrócona procedura audytowa. DG4-15 po DG4-13. Bez aktywacji, statusów formalnych i CI/PDF.

### Etap 48 — DG4-13: przygotowanie zakończone
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-przygotowanie-02.md): klasy podstawowe i typ prosty SW, komory b₂⁺=1, nierówności adjunkcji dla nieujemnego i ujemnego samoprzecięcia, minimalny rodzaj, pełne symplektyczne twierdzenie Thoma i zastosowania K3/E(n). 773 wiersze, 17 jednostek, 8 dowodów, 6 sekcji, 18 etykiet, 14/14 lokalnych i 19/19 kwalifikowanych wystąpień odsyłaczy źródłowo; 10/10 zależności niezmienionych; blob `bcce6461ded9f6df0408423871d505e411193fa5`. Bez ponawiania historycznych audytów, bez statusów formalnych, aktywacji i CI/PDF. Następnie jeden audyt naprawczy DG4-13, E3/DG-01, S3/R3, izolowany odbiór techniczny. DG4-15 potem.

### Etap 49 — DG4-13: audyt naprawczy zakończony
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-audyt-naprawczy.md): odczyt 17/17 jednostek, 8/8 dowodów i tekst ciągły 6/6 sekcji. 29 grup lokalnych napraw (embedding bez samoprzecięć, konwencja PD, wybór i homotopia J, przedłużenie metryki, klasy charakterystyczne, orientacja homologiczna, komory i zastosowania K3/E(n)), bez nowych przykładów. 877 wierszy, 18 etykiet, 14/14 lokalnych i 22/22 kwalifikowanych wystąpień odsyłaczy źródłowo, 10/10 zależności zgodnych. Blob `452b83d9316957e6390154e30d6a94bd3c6cfbd0`. Bez ponawiania audytu naprawczego, bez formalizacji, aktywacji i CI/PDF. Następnie jeden wspólny E3/DG-01.

### Etap 50 — DG4-13: wspólny E3/DG-01 (merytoryczny)
[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-E3-DG01.md): lokalnie direct E3 5/5 zastosowań i DG-01 17/17 jednostek, 8/8 dowodów, tekst ciągły 6/6 sekcji. 14 lokalnych grup uzupełnień, w tym jawny odsyłacz do Bézouta (ALG-02); 10 dotychczasowych zależności zgodnych i 1 nowa jawna. 926 wierszy, 18 etykiet, 15/15 lokalnych i 24/24 kwalifikowanych wystąpień odsyłaczy źródłowo. Blob `73d57b9396cba7a6b226de94e4903cc902bdb272`. Bez ponawiania audytu naprawczego, bez formalizacji, aktywacji i CI/PDF. Następnie wspólny S3/R3 (DK-01).

### Etap 51 — DG4-13: wspólny S3/R3 (DK-01)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-DK01.md): R3 17/17, S3 17/17, tekst ciągły 6/6 sekcji, konteksty 8/8 dowodów. Doprecyzowano typy, kwantyfikatory i oznaczenia (PD, J, c₁, Spinᶜ, dane komory, klasy powierzchni i modele); lokalna rewalidacja delty E3/DG-01 PASS, 11/11 zależności niezmienionych. 1002 wierszy, 18 etykiet, 15/15 lokalnych i 24 kwalifikowane wystąpienia odsyłaczy źródłowo. Blob `685e70d3edf35c972a129a31fbe4c4a5295bf888`. Bez ponawiania matematyki, formalizacji, aktywacji ani CI/PDF. Następnie izolowany odbiór techniczny DG4-13; DG4-15 potem.

### Etap 52 — DG4-13: izolowany odbiór techniczny

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-odbior-techniczny.md): latexmk PASS, 10 stron A4 przejrzanych po renderowaniu; 18/18 AUX, 15/15 lokalnych i 24/24 kwalifikowane odsyłacze źródłowo (20 katalogowych i 4 robocze TD4-17), 11/11 zależności zgodnych. Blob `685e70d3edf35c972a129a31fbe4c4a5295bf888` bez zmian. Usunięto wyłącznie lokalny problem konfiguracji TeX/fontów. Merytoryczny przydział DG4-13 zakończony. Rozdział nieaktywny do wspólnej aktywacji i produkcyjnego CI/resolvera/formalizacji; wcześniej przygotowanie DG4-15. Bez ponawiania historycznych audytów.

### Etap 53 — DG4-15: przygotowanie, część 1

[Szkic](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-geometria-symplektyczna-krzywe-i-minimalnosc.tex), [raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-przygotowanie-01.md): definicja krzywych pseudoholomorficznych, tożsamość energia–pole, powierzchnie symplektyczne i zgodne J, dodatniość przecięć, jednoznaczność obrazu w klasie o ujemnym kwadracie, sfery wyjątkowe, kryterium minimalności, K3 i minimalność gładka/algebraiczna/symplektyczna. 466 wierszy, 10 jednostek, 6 dowodów, 3 sekcje, 11 etykiet, 7/7 lokalnych i 14/14 kwalifikowanych odsyłaczy źródłowo; blob `be7e168c2034db3155e2d38259d0b704094d4fc1`. Wyłączny przydział DG4-15. Bez formalizacji, aktywacji i CI/PDF. Następnie część 2: liczba kanoniczna sumy symplektycznej i twierdzenie Ushera, następnie skrócona procedura audytowa.

### Etap 54 — DG4-15: przygotowanie zakończone

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-przygotowanie-02.md): wzór liczbowy K² przy sumie symplektycznej i zależność pełnej klasy od danych sklejenia (ograniczenia na składniki i dokładność Mayera–Vietorisa), trzy przypadki twierdzenia Ushera, relatywna minimalność rozwłóknień i modele E(n). 938 wierszy, 17 jednostek, 11 dowodów, 6 sekcji, 18 etykiet, 15/15 lokalnych i 29/29 kwalifikowanych odsyłaczy źródłowo; 8 bezpośrednich zależności. Blob `33bf361adf57454bdf30c5abae2daae7abab66d5`. Bez ponawiania historycznych audytów, formalizacji, aktywacji i CI/PDF. Następnie jeden audyt naprawczy DG4-15, E3/DG-01, S3/R3, izolowany odbiór techniczny.

### Etap 55 — DG4-15: audyt naprawczy zakończony

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-audyt-naprawczy.md): odczyt 17/17 jednostek, 11/11 dowodów i tekst ciągły 6/6 sekcji. 21 lokalnych grup napraw: stopień lokalny przecięcia, orientacje i parowania, klasy kanoniczne i ograniczenia, relatywna minimalność, argument Ushera i identyfikacja włókien E(n). 1027 wierszy, 18/18 etykiet, 15/15 lokalnych i 29/29 kwalifikowanych odsyłaczy źródłowo; 8/8 zależności niezmienionych. Blob `b69dbf79f0574bfb0a8a58661e01499ae22a0481`. Bez ponawiania historycznych audytów, formalizacji, aktywacji i CI/PDF. Następnie jeden wspólny E3/DG-01.

### Etap 56 — DG4-15: wspólny E3/DG-01 (merytoryczny)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-E3-DG01.md): E3 6/6 zastosowań, DG-01 17/17 jednostek, 11/11 dowodów, tekst ciągły 6/6 sekcji. 10 lokalnych grup uzupełnień (lokalny znak, hipotezy sumy, przypadki Ushera i E(n)); 1075 wierszy, 18/18 etykiet, 15/15 lokalnych i 30/30 kwalifikowanych wystąpień odsyłaczy źródłowo; 8/8 przypiętych zależności niezmienionych. Blob `095d2747efa2dc7ad599d84aab7f5e650edd8bf6`. Bez ponawiania audytu naprawczego, bez formalizacji, aktywacji i CI/PDF. Następnie wspólny S3/R3 (DK-01).

### Etap 57 — DG4-15: wspólny S3/R3 (DK-01)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-DK01.md): R3 17/17, S3 17/17, tekst ciągły 6/6 i konteksty 11/11 dowodów. 53 lokalnych grup doprecyzowań (hipotezy, typy, orientacje, kwantyfikatory, dane sumy, rozwłóknienia i klasy E(n)). Jednorazowa lokalna rewalidacja delty E3/DG-01 PASS. 1165 wierszy, 18/18 etykiet, 15/15 lokalnych i 30/30 kwalifikowanych odsyłaczy źródłowo; 8/8 zależności zgodnych. Blob `2ec3033a1a1b354fd6527549a392b4351e7e6489`. Bez ponawiania matematyki, formalizacji, aktywacji i CI/PDF. Następnie izolowany odbiór techniczny DG4-15.

### Etap 58 — DG4-15: izolowany odbiór techniczny

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-odbior-techniczny.md): latexmk PASS, 12 stron A4 przejrzanych po renderowaniu, 18/18 AUX, 15/15 lokalnych oraz 30/30 kwalifikowanych wystąpień odsyłaczy źródłowo (7 katalogowych i 23 robocze DG4/TD4), 8/8 zgodnych zależności. Blob `2ec3033a1a1b354fd6527549a392b4351e7e6489` bez zmian. Jeden nieblokujący Underfull hbox, sprawdzony wizualnie. Zakończono lokalny przydział DG4-15. DG4-13/15 i TD4-15–19 gotowe do uzgodnienia wspólnej aktywacji P0. Bez ponawiania matematyki, bez produkcyjnego CI/resolvera i formalizacji na tym etapie.

### Etap 59 — P0: rozliczenie zmian po podziale GW (26.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/P0-preflight-po-podziale-GW-2026-12-26.md): 7/7 blobów szkiców zgodnych; 31/106 zmienionych przypiętych par zależności (15 plików), 154/154 kwalifikowanych wystąpień źródłowo (97 celów). 75/75 etykiet usuniętych z dawnych plików GW odnaleziono w aktywnych TGRF/TWZ (47 i 28); 23/23 odsyłacze zmienionych plików do tych nowych tomów mają cele źródłowe. TGRF-13/15/16 i DGR-08–10 rozliczone jako właściciele pomocniczy; bez wymuszonych dopisków. Odbiory nowych tomów zachowane na podstawie raportu GW z 26 XII. Blokada wstępnej aktywacji: nakładanie się aktywnego GW-65 z TD4-17 oraz niejawne zastosowania zmienionych zależności, w szczególności GW-31. Następnie mapa jednostek GW-65/TD4-17, rozliczenie delty i przygotowanie kandydata produkcyjnego DG4/TD4. Bez ponawiania matematyki, kompilacji, formalnych awansów i aktywacji.

### Etap 60 — P0: mapa jednostek GW-65 / TD4-17 i delta GW-31

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/P0-mapa-GW65-TD417-2026-12-26.md): 20/20 etykiet GW-65 przypisanych w propozycji wspólnego właściciela TD4-17, 57 etykiet szkicu do zachowania i 3 rysunki GW-65. Rozdzielono hipotezę różnych wartości krytycznych od wariantu wielu węzłów w jednym włóknie oraz wersję uchwytową dla powierzchni z brzegiem. Dwa z dwóch zastosowań zmienionego GW-31 w TD4-17 zachowują kontrakty; odczytano 16 residualnych GW, 13 odsyłaczy z GW-28/31/33/66. Wskazano warunek niezależności dowodu E(1) od konstrukcji Parka. Właściciel proponowany, nie aktywowany; nie zmieniono TeX, rejestrów i formalnych statusów ani nie uruchomiono CI/PDF. Następnie uzgodnienie kanonicznego właściciela, złożenie nieaktywnego kandydata TD4-17 z GW-65, zachowanie etykiet i przygotowanie migracji P0.

### Etap 61 — TD4-17/GW-65: złożenie nieaktywnego kandydata

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-GW65-zlozenie-kandydata-2026-12-26.md), [kandydat](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-kandydat-scalony-z-GW65.tex): blob `ea1703397ee3eddc10823f97d44881b6d802b340`. 77/77 etykiet, 3/3 oryginalnych rysunków, 143/143 lokalnych odsyłaczy, 38/38 kwalifikowanych wystąpień (34 cele), 13 sekcji. Zachowano odrębne kontrakty dla kilku węzłów nad jedną wartością oraz uchwytów dla włókna z brzegiem; scalono dowód pęku kubików, przeniesiono geometrie włókien osobliwych i usunięto dowodową zależność E(1) od Parka. Izolowany latexmk PASS, 44 strony A4, 77/77 AUX; wszystkie miniatury i trzy strony z grafiką obejrzane, brak blokujących ostrzeżeń. Przydział: kontynuacja DG/TD, tylko kandydat. Aktywny GW-65 i szkic historyczny TD4-17 niezmienione; brak produkcyjnego CI/resolvera i formalnych awansów. Następnie jeden odczyt naprawczy delty scalenia, bez otwierania niezmienionych jednostek.

### Etap 62 — TD4-17/GW-65: audyt naprawczy delty scalenia

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-GW65-audyt-naprawczy-delty-2026-12-26.md): 32 lokalne grupy napraw w zmienionych kontraktach i dowodach; model z brzegiem, perturbacja wartości krytycznych, geometria symplektyczna, pęki i ogólne kubiki, grafy włókien, dopasowane dyski i przejście do Parka. 5011 wierszy, 77/77 etykiet, 152/152 lokalnych odsyłaczy źródłowo, 39 wystąpień kwalifikowanych (35 celów), 3/3 rysunki TikZ identyczne. Blob `176125517cdfca7848c69f069a964a396dea598a`. Bez ponawiania historycznych audytów, nowych przykładów, formalizacji, aktywacji ani nowego CI/PDF. Następnie jeden wspólny E3/DG-01 delty kandydata, potem S3/R3 i izolowany odbiór techniczny.

### Etap 63 — TD4-17/GW-65: wspólny E3/DG-01 delty scalenia

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-GW65-E3-DG01-delty-2026-12-26.md): lokalny direct E3 11/11 grup rachunkowych (w tym przykład monodromii IV*) i DG-01 11/11 grup zmienionych jednostek, dowodów i tekstu ciągłego. 20 lokalnych grup uzupełnień, w szczególności model względny z brzegiem, Bézout, rekurencja łańcucha, dwa cykle ostrza przecinające się raz i znak normalnej dysku. 17/17 dotychczasowych zależności zgodnych i 1 nowa jawna (ALG-02); 5161 wierszy, 77/77 etykiet, 159/159 lokalnych odsyłaczy, 41 kwalifikowanych wystąpień (37 celów), 3/3 rysunki bez zmian. Blob `218b22a44849db870947b81f1578e8b36b77df79`. Wyłącznie lokalny wynik merytoryczny, bez ponawiania historycznych audytów, formalizacji, aktywacji ani nowego CI/PDF. Następnie wspólny S3/R3 (DK-01) delty, potem izolowany odbiór techniczny.

### Etap 64 — TD4-17/GW-65: wspólny S3/R3 (DK-01) delty scalenia (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-GW65-DK01-delty-2026-12-27.md): R3 22/22 i S3 22/22 grup zmienionych jednostek i tekstu ciągłego, 60 lokalnych grup doprecyzowań; jednokrotna lokalna rewalidacja E3/DG-01 zmienionych sformułowań i zastosowań PASS merytoryczny. 18/18 zależności zgodnych, 5360 wierszy, 77/77 etykiet, 164/164 lokalnych odsyłaczy, 42 kwalifikowane wystąpienia (37 celów), 3/3 ilustracje identyczne. Blob `c56337c824c7bb2cf4c2e85c0ced7488d2d55e8d`. Bez ponawiania historycznych audytów, formalizacji, aktywacji i CI/PDF. Następnie izolowany odbiór techniczny końcowego bloba, potem przygotowanie produkcyjnej migracji P0.

### Etap 65 — TD4-17/GW-65: izolowany odbiór techniczny (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-GW65-odbior-techniczny-2026-12-27.md): izolowany latexmk PASS, 48 stron A4, przegląd wszystkich stron i szczegółowa kontrola trzech rysunków oraz poprawionej formuły. Jedyna zmiana techniczna: tekstowe indeksy koniec/początek w trybie matematycznym; blob `b797b54508854d00dcf1bba552c8ebacca8103f3`. 77/77 etykiet AUX, 164/164 lokalnych, 42/42 kwalifikowanych wystąpień źródłowo (37 celów), 22/22 zgodne przypięte źródła; trzy nieblokujące Underfull hbox. Bez ponawiania matematyki, formalizacji, aktywacji i produkcyjnego CI/resolvera. Następnie przygotowanie migracji P0 siedmiu rozdziałów, wspólnego właściciela TD4-17 i przekierowania GW-65.

### Etap 66 — migracja pozostałości GW do TD4/DG4/TG3 (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/migracja-residualnego-GW-etap-66-2026-12-27.md), [mapa źródłowa](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/migracja-residualnego-GW-2026-12-27.json): aktualne 16/16 residualnych GW, 104 zakresy, 254/254 etykiety, 27 TikZ. Pięć nowych tomów pozostaje bez zmian. Złożono nieaktywne TD4-09 (GW-26/27; `6191fb44c4596244720e0124b9cfd34b669627e1`) i TD4-10 (GW-33; `09f0770effd4fba26e89256d485e731b4d441fa7`): 48/48 etykiet, 40/40 lokalnych i 22/22 kwalifikowane wystąpienia źródłowo, 5/5 rysunków identycznych. Łącznie z TD4-17 kandydaci obejmują 4/16 residualnych źródeł i 68/254 etykiet. Zarejestrowano przyszłych właścicieli, nie aktywne aliasy; osobno otwarte warianty R36 i przyszły DG4-09. Bez awansu statusów i CI/PDF. Następnie jedna kontrola delty TD4-09/10, rozliczenie R36, dalej TD4-12 (Park) i pozostałe źródła w mapie. Właściciel: kontynuacja DG/TD.

### Etap 67 — TD4-09/10: rozliczenie R36 i rewalidacja delty (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-09-10-R36-rewalidacja-delty-2026-12-27.md), [mapa](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/migracja-residualnego-GW-2026-12-27.json): R36 12/12 etykiet rozliczonych (7 fizycznie przeniesionych, 5 z określonym przyszłym właścicielem i otwartą kotwicą), bez kopiowania grafowego rachunku C_p z TGRF-16; zachowano alternatywny fragment dowodu MV i historyczne tezy kontrakcji/FS. TD4-09 blob `a7183f14aaf435700d835aa52e72806ca9bb0ac8`: 28/28 etykiet, 23/23 lokalnych, 15/15 kwalifikowanych źródłowo; TD4-10 blob `0e1f04245adae361606ef9a4cb028b642ec8a955`: 27/27, 23/23, 12/12; 5/5 TikZ identyczne i 16/16 residualnych źródeł zgodnych. Lokalna kontrola delty zakończona, brak nowego CI/PDF i formalnych awansów; nie otwierano niezmienionych dowodów. Następnie złożenie TD4-12 z GW-31/32, później rozliczenie brakującego pokrycia i techniki kandydatów przed aktywacją.

### Etap 68 — TD4-12: złożenie kandydata z GW-31/32 (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-12-GW31-32-zlozenie-kandydata-2026-12-27.md), [kandydat](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-12-kandydat-konstrukcja-parka.tex): blob `17846ef3bb2ab5b0674809643e3c6b9818548878`. Jeden rozdział (7 sekcji, 6 podsekcji), 39/39 etykiet historycznych, 6/6 oryginalnych TikZ, 31/31 lokalnych i 20/20 kwalifikowanych wystąpień źródłowo (16 celów). Uzgodniono opis dowodu prostej spójności dopełnienia z GW-31 i kwalifikowane odsyłacze do TD4-09/17 oraz przyszłych DG4; TG/TWZ bez zmian. Łącznie 6/16 residualnych źródeł, 107/254 etykiet i 14/27 TikZ w nieaktywnych kandydatach. Bez formalnych awansów, produkcyjnego resolvera i CI/PDF. Następnie odczyt naprawczy delty i domknięcie brakującego pokrycia GW-31, bez ponawiania zgodnego zakresu GW-32; potem wspólne bramki i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 69 — TD4-12: audyt naprawczy GW-31 i delty scalenia (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-12-GW31-32-audyt-naprawczy-delty-2026-12-27.md): 28 lokalnych grup napraw, m.in. definicja konfiguracji i meridianu, dane geometryczne Parka, prosta spójność dopełnienia, jawny rachunek klas, orientowane sklejenie, wzór c_1^2 oraz zgodność ograniczeń kanonicznych struktur Spin^c. Niezależny rachunek dokładny macierzy i klas PASS. Blob `183c26688f2e6bf8ac16aa9668df88f649fa41fc`: 1933 wierszy, 39/39 etykiet, 6/6 TikZ bez zmian, 32/32 lokalnych, 24/24 kwalifikowanych wystąpień źródłowo (18 celów). Odczyt naprawczy całego GW-31 i dotkniętych kontraktów GW-32, bez ponawiania niezmienionych dowodów GW-32. Bez formalnego awansu, CI/PDF, aktywacji i produkcyjnego resolvera. Następnie wspólny E3/DG-01 brakującego pokrycia GW-31 oraz delty GW-32, potem S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 70 — TD4-12: wspólny E3/DG-01 GW-31 i delty GW-32 (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-12-GW31-32-E3-DG01-delty-2026-12-27.md): direct E3 13/13 grup GW-31 (5 jawnych przykładów) oraz 2 grupy delty GW-32; DG-01 7/7 grup GW-31 i 4 grupy zmienionych kontraktów GW-32. 33 lokalne grupy napraw (m.in. immersja vs. zanurzenie, pełne mapy rozdmuchania, geometria redukcji chirurgii, odsyłacz do TWZ-03, precyzja UCT/MV, klasy Spin^c i źródła użytych twierdzeń). Nowe dokładne kontrole PASS, wcześniejsze rachunki etapu 69 zachowane bez powtarzania. Blob `8647dd1e172aafe6f2a2984d697a1ff17eb42dac`: 2049 wierszy, 39/39 etykiet, 6/6 TikZ bez zmian, 33/33 lokalnych, 29/29 kwalifikowanych wystąpień źródłowo (23 celów). Transytywny odsyłacz TGRF-16 do GW-25 rozliczyć w przyszłym TD4-03. Merytoryczny wynik lokalny, bez formalnego awansu, CI/PDF, aktywacji i produkcyjnego resolvera. Następnie wspólny S3/R3 z DK-01 brakującego zakresu, później odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 71 — TD4-12: wspólny S3/R3 z DK-01 (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-12-GW31-32-DK01-delty-2026-12-27.md): 46/46 zakresów jednostkowych R3 i S3 lokalnie PASS (w tym tekst ciągły), 43 grupy doprecyzowań. Zachowano historyczne odbiory GW-31/32; uzupełniono brakujące pełne pokrycie DK-01 zamiast ponawiać odebrane dowody. Blob `d94cb9d328298995c93e657d2ebd934e55acbe8d`: 2118 wierszy, 39/39 etykiet, 6/6 TikZ bez zmian, 38/38 lokalnych, 29/29 kwalifikowanych wystąpień źródłowo (23 cele), 10/10 przypiętych źródeł. Bez nowych formalnych statusów, aktywacji i produkcyjnego resolvera/CI/PDF. Następnie izolowany odbiór techniczny TD4-12; otwarte zależności DG4 i przyszła trasa GW-25 do TD4-03. Właściciel: kontynuacja DG/TD.

### Etap 72 — TD4-12/GW-31/32: izolowany odbiór techniczny (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-12-GW31-32-odbior-techniczny-2026-12-27.md): latexmk PASS, 21 stron A4, wszystkie strony i 6/6 rysunków obejrzane (2, 3, 8, 9, 17, 20). Jedna korekta językowa bez zmiany matematyki (obraz homomorfizmu ma indeks 49); blob `5eda9c6ff80081c57ac907264b216a9b190476b9`. 39/39 etykiet AUX, 38/38 lokalnych, 29/29 kwalifikowanych źródłowo (23 cele), 10/10 zgodnych zależności, 6/6 bloków TikZ bez zmian. Dwa nieblokujące Underfull hbox, 0 błędów/ostrzeżeń/Overfull, lokalne skanery PASS. Bez publikacji PDF, aktywacji i formalnych statusów; do centralnego odbioru po rozliczeniu właścicieli DG4 i TD4-03. Następnie rozliczenie jednostek GW-28–30 do DG4 i TD4 według mapy, bez ponawiania odebranych dowodów. Właściciel: kontynuacja DG/TD.

### Etap 73 — GW-28–30: mapa DG4/TD4 i pierwsze fundamenty SW (27.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-GW28-30-etap-73-mapa-i-fundamenty-2026-12-27.md): 17 rozłącznych zakresów, 62/62 etykiet GW przypisanych, 14/62 fizycznie przeniesionych do nieaktywnych kandydatów DG4-01, DG4-04, DG4-09 i fragmentu TD4-02. Połączono R28 z GW-28 bez dublowania dowodu (5 etykiet i 1 identyczny TikZ); kotwica R36 `sec:sw-wprowadzenie-cztery` fizycznie w DG4-09. 24/24 unikatowe etykiety kandydatów, 11/11 lokalnych i 11/11 kwalifikowanych źródłowo (4 przyszłe kotwice), środowiska zbilansowane. Pozostałe 48 etykiet i 4 TikZ GW oczekują; nadal 6/16 pełnych źródeł residualnych. Bez produkcyjnej aktywacji, formalnego awansu, CI/PDF. Następnie DG4-10/11, później DG4-12/14 i TD4-14; uzgodnienie istniejących DG4-13/15 i GW-66. Właściciel: kontynuacja DG/TD.

### Etap 74 — DG4-10/11: teoria analityczna, orientacje i komory (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-10-11-GW29-30-zlozenie-2026-12-28.md): DG4-10 blob `4b6756d32bb6b300509fe003c2114d4735427bd9`, 25/25 etykiet GW, 1 TikZ; DG4-11 blob `fbd2742de33841ac703856b5eab97f4465720710`, 15/15 etykiet GW + 1 nowa, 2 TikZ. Połączono dowody przekroju, zwartości i regularności bez koła zależności; zachowano warunkowy lokalny model ściany i jawnie cytowaną generyczną surjektywność Diraca. 40/40 historycznych etykiet, 25/25 lokalnych, 20/20 kwalifikowanych wystąpień źródłowo, 3/3 oryginalne rysunki bez zmian. GW-29/30 złożone w DG4-09/10/11, 54/62 etykiet i 3/4 TikZ GW-28–30; 8/16 całych źródeł residualnych. Bez produkcyjnego resolvera, formalnych statusów ani CI/PDF. Następnie DG4-12/14 i TD4-14, uzgodnienie DG4-13/15, TD4-09 oraz GW-66; audyt naprawczy delty i brakującego pokrycia. Właściciel: kontynuacja DG/TD.

### Etap 75 — GW-28: klasy podstawowe, kontrakcja wymierna i rozróżnianie struktur (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-12-14-TD4-14-GW28-domkniecie-zrodel-2026-12-28.md): DG4-12, DG4-14 i fragment TD4-14; 8/8 pozostałych etykiet GW-28, 1/1 oryginalny TikZ, 3/3 lokalnych i 30/30 kwalifikowanych wystąpień źródłowo (29 fizycznych, 1 kontekstowy przyszły cel TG3-08 z GW-66). DG4-13: 10 zmienionych i 1 nowy odsyłacz, 18/18 etykiet i dowody zachowane; DG4-15 i TD4-09 bez zmian. GW-28–30: 62/62 etykiet, 4/4 TikZ; 9/16 całych źródeł residualnych, 169/254 etykiet, 18/27 TikZ. Bez formalnego odbioru nowych jednostek, produkcyjnego resolvera, CI/PDF. Następnie GW-34 → TD4-14, włączenie fragmentu GW-28 i rozliczenie kotwicy R36; audyt naprawczy delty i brakującego pokrycia. Właściciel: kontynuacja DG/TD.

### Etap 76 — TD4-14: synteza GW-34, GW-28 i R36 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-14-GW34-GW28-R36-zlozenie-2026-12-28.md), [kandydat](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-14-kandydat-synteza-konstrukcji.tex), blob `5b87df7a1f13e02b0d8e03b4d3a49ae8543a9dfa`: 21/21 etykiet (19 GW-34, 1 GW-28, 1 R36), 6/6 lokalnych i 46/46 kwalifikowanych wystąpień źródłowo (39 celów), 3/3 TikZ identyczne. Skrócono powielane dowody przez jawne zastosowania wyników TGRF-16, TD4-09/10/12 i DG4, zachowując szczegółowy rachunek indeksów krat; fragment GW-28 włączono do syntezy, usuwając redundantny nieaktywny plik. R36: 9/12 kotwic fizycznych, trzy otwarte w TGRF-16. Łącznie 10/16 całych źródeł residualnych, 188/254 etykiet i 20/27 TikZ. GW-34 wymaga brakującego E3/DG-01/DK-01; bez formalnych awansów, produkcyjnego resolvera, CI/PDF. Następnie audyt naprawczy TD4-14 i delty GW-28–30, dalej pozostałe GW-20/22–25 i GW-66. Właściciel: kontynuacja DG/TD.

### Etap 77 — TD4-14: audyt naprawczy (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-14-GW34-GW28-audyt-naprawczy-2026-12-28.md): cały kandydat TD4-14 (GW-34 + fragment GW-28), 46 grup napraw: typy i hipotezy plumbingu/wymian, indeksy krat, klasyfikacja, porównanie struktur Spin^c i komór, hipotezy Taubesa/FS, notacja. Dokładne kontrole p=2–40 i n=1–40 bez rozbieżności; rachunek Parka PASS. Blob `b6477ea8ae74637500b74f836a3ba0a1ee15a3ea`, 1124 wierszy, 21/21 etykiet, 10/10 lokalnych i 59/59 kwalifikowanych wystąpień (48 celów), 3/3 TikZ identyczne. Bez ponawiania dowodów macierzystych i nowych przykładów, bez formalnego awansu, CI/PDF i aktywacji. Następnie audyt naprawczy delty GW-28–30 i brakującego pokrycia DG4/TD4-02; potem wspólne E3/DG-01. Właściciel: kontynuacja DG/TD.

### Etap 78 — DG4-01/04/09 i TD4-02: audyt naprawczy fundamentów SW (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-01-04-09-TD4-02-GW28-30-audyt-naprawczy-2026-12-28.md): 52 lokalne grupy napraw delty GW-28–30 i R28/R36 (gwiazda Hodge'a, struktura Spin^c i skręcenia, klasy charakterystyczne przy torsji, normalizacja i cechowanie SW, indeks i zanik w komorze małych perturbacji). Bloby: DG4-01 `e51487c54509507a9d56fe1ea4053b0bdca51a48`, DG4-04 `7e89acb32b5f7ebb8e6ce9bdf60d57e9c85d1f4a`, TD4-02 `a381c3519798d1b3e8ea5663b411cda3c10b0b07`, DG4-09 `ef2a43cc0cab03b199f966faffce0916b3e803c6`. 24/24 etykiety, 12/12 lokalnych, 18/18 kwalifikowanych wystąpień źródłowo; 1/1 identyczny TikZ R28. Kontrole dokładne: 3 identyczności Clifforda, 9 indeksów X_k, parzystość 1764 podstawienia bez rozbieżności. Bez nowych przykładów, formalizacji, produkcyjnego resolvera, CI/PDF i aktywacji; 10/16 źródeł residualnych, 188/254 etykiet i 20/27 TikZ. Następnie audyt naprawczy DG4-10/11, DG4-12/14 i zmienionych odsyłaczy DG4-13, później wspólne E3/DG-01. Właściciel: kontynuacja DG/TD.

### Etap 79 — DG4-10/11: audyt naprawczy delty GW-28–30 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-10-11-GW28-30-audyt-naprawczy-2026-12-28.md): 82 lokalne grupy napraw (DG4-10: 39, DG4-11: 43), w tym lokalny model ilorazu, skale Sobolewa/Fredholma, zwartość rodzin, orientacje i parametryczna transwersalność, jawny dobór połączenia z surjektywnym Dirakiem przy przejściu przez ścianę. Bloby DG4-10 `927855db8e9f2be6126ec737ae28ad8bd73900b0`, DG4-11 `ba1811e17d9325cc7816291bcdaa1b80c8ba8388`. 41/41 etykiet (40 GW), 37/37 lokalnych i 37/37 kwalifikowanych wystąpień źródłowo; 36/36 przychodzących w sześciu kandydatach, 3/3 oryginalne TikZ identyczne. Macierz symbolu: 2401 podstawień bez rozbieżności. Bez nowych przykładów, awansu formalnego, CI/PDF i aktywacji. Stan migracji 10/16 źródeł, 188/254 etykiet i 20/27 TikZ. Następnie DG4-12/14 i zmienione odsyłacze DG4-13, później wspólne E3/DG-01 delty DG4/TD4-02/TD4-14. Właściciel: kontynuacja DG/TD.

### Etap 80 — DG4-12/14 oraz delta odsyłaczy DG4-13 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-12-14-13-GW28-audyt-naprawczy-2026-12-28.md): 30 grup napraw (13+16+1), w tym zanik PSC, konkretne struktury kanoniczne i sprzężone, orientacje sklejenia, rozkład formy przecięcia, kongruencje i pełny rachunek E(4). Bloby DG4-12 `95172a55ea6bc612a1706e406fa039a7a2332531`, DG4-14 `fc679dcb1fccd0b36f048f0dcf9bdd2d84a5fec7`, DG4-13 `29a35eadb4a4ef46514f308fe714e081272b39e9`. 27/27 etykiet, 18/18 lokalnych, 39/39 kwalifikowanych źródłowo w zakresie (38 fizycznych, 1 przyszły TG3-08); 11/11 odsyłaczy delty DG4-13 z zachowanymi dowodami. 201+347 dokładnych kontroli bez rozbieżności. Bez nowych przykładów, formalizacji, CI/PDF i aktywacji; 10/16 źródeł, 188/254 etykiet, 20/27 TikZ. Następnie: Wspólny E3/DG-01 delty i brakującego pokrycia DG4-01/04/09/10/11/12/14, TD4-02/14 oraz zmienionych kontraktów DG4-13; następnie S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 81 — wspólny E3/DG-01 delty fundamentów DG4-01/04/09 i TD4-02 (28.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-01-04-09-TD4-02-E3-DG01-delty-2026-12-28.md): 6 grup E3 (4 jawne przykłady i 2 rachunki tekstowe), materiałowy DG-01 delty i brakującego pokrycia czterech kandydatów; 39 grup napraw, m.in. argument przejść Spin^c, Wu/UCT, Clifford, znaki formy przecięcia, pełne kroki indeksu i mała perturbacja w dwóch normach. Bloby DG4-01 `2dec6bac83201eb9cbf8d5266a86d445d6e88f27`, DG4-04 `cdd650cc49491876114c22e086c9ba656504ceb3`, DG4-09 `94829937057465759f998d753013bb620b185da8`, TD4-02 `163b27f977afc2d5801972d7997ef8b82295f327`. 24/24 etykiety, 13/13 lokalnych, 20/20 kwalifikowanych źródłowo, 41/41 przychodzących, 1/1 TikZ R28 identyczny. Historia GW-28–30 i rachunki etapu 78 zachowane; bez nowych przykładów, formalizacji, CI/PDF i aktywacji. Dalszy wspólny E3/DG-01 delty DG4-10/11, następnie DG4-12/14 i odsyłacze DG4-13, oraz brakujące pełne pokrycie TD4-14 (GW-34). Po zakończeniu: wspólny S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 82 — wspólny E3/DG-01 delty DG4-10/11 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-10-11-E3-DG01-delty-2026-12-29.md): 9 grup E3 (4 jawne przykłady i 5 rachunków/zastosowań w tekście), materiałowy DG-01 delty obu kandydatów; 29 grup napraw, m.in. przekrój Sobolewa, zwartość, skończeniewymiarowa regularność rodzin, model i orientacja brzegu. Bloby DG4-10 `ba09dd2f436c38c5400f23e6a1538578de6d8ddc`, DG4-11 `fc6672ad8cd336c29ddeea5c22d334d095239b1e`. 41/41 etykiet, 38/38 lokalnych, 37/37 kwalifikowanych źródłowo, 52/52 przychodzących, 3/3 TikZ identyczne. Bez nowych przykładów, powtarzania rachunków, formalizacji, CI/PDF i aktywacji; 10/16 źródeł, 188/254 etykiet, 20/27 TikZ. Następnie: Wspólny E3/DG-01 delty DG4-12/14 i 11 zmienionych odsyłaczy DG4-13, następnie brakujące pełne pokrycie TD4-14 (GW-34). Dalej wspólny S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 83a — wspólny E3/DG-01 delty DG4-12 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-12-E3-DG01-delty-2026-12-29.md): 3 grupy E3 (rachunki/zastosowania w tekście, bez nowych przykładów), materiałowy DG-01 delty jednego rozdziału; 11 grup napraw, m.in. torsja, konkretne struktury Taubesa, zanik PSC i jawny dobór zgodnego J wzdłuż regularnego włókna. Blob DG4-12 `88c755a34c03ff8ee94b9753ead2ac052d7fe5be`. 4/4 etykiety, 2/2 lokalne, 15/15 kwalifikowanych źródłowo (14 fizycznych, 1 przyszły TG3-08), 3/3 przychodzące. Bez formalizacji, CI/PDF i aktywacji; 10/16 źródeł, 188/254 etykiet i 20/27 TikZ. Następnie: Etap 83, część 2: E3/DG-01 delty DG4-14, następnie 11 zmienionych odsyłaczy DG4-13; później pełne brakujące pokrycie TD4-14 (GW-34). Dalej S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 83b — wspólny E3/DG-01 delty DG4-14 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-14-E3-DG01-delty-2026-12-29.md): 5 grup E3 (2 jawne przykłady i 3 rachunki w tekście), materiałowy DG-01 delty jednego rozdziału; 22 grup napraw, m.in. typ kwadratów klas, orientacje, zgodność struktur, MV i Q, kongruencja i kompletność E(4). Blob DG4-14 `0d55ad11ef651f4c10be2d1d272e956c313c1528`. 5/5 etykiet, 3/3 lokalne, 13/13 kwalifikowanych źródłowo, 3/3 przychodzące. Bez nowych przykładów, powtarzania testów numerycznych, formalizacji, CI/PDF i aktywacji; 10/16 źródeł, 188/254 etykiet i 20/27 TikZ. Następnie: Etap 83c: jednorazowy odczyt 11 zmienionych odsyłaczy DG4-13 i dotkniętych kontraktów; następnie pełne brakujące pokrycie TD4-14 (GW-34). Dalej S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 83c — odczyt delty odsyłaczy DG4-13 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-delty-odsylaczy-E3-DG01-2026-12-29.md): 11/11 zmienionych lub dodanych odsyłaczy zgodnych z aktualnymi kontraktami, 14 pozostałych nieponawianych; trzy doprecyzowania (dane struktur a równania, konkretne struktury Taubesa i 2-torsja, wymiar i znaki komór przy b₂⁺=1). Blob DG4-13 `8627435c3f0db0f0245b623243c920da2a3982b3`. 18/18 etykiet, 15/15 lokalnych, 25/25 kwalifikowanych zachowanych, wszystkie 8 dowodów identyczne. Bez nowych przykładów, powtarzania odebranych dowodów, formalizacji, CI/PDF i aktywacji; 10/16 źródeł, 188/254 etykiet i 20/27 TikZ. Następnie: Etap 84: TD4-14 — brakujące pełne pokrycie E3/DG-01 GW-34 oraz delta GW-28, w razie potrzeby w częściach; następnie S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.

### Etap 84a — TD4-14, wspólny E3/DG-01 część 1/3 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-14-E3-DG01-czesc-1-2026-12-29.md): 5 grup E3 (1 jawny przykład i 4 rachunki/zastosowania), odczyt materiałowy do uwagi o całkowitej homologii włącznie; 17 grup napraw (minory, ułamek, metabolizer, orientacje, MV, PD/UCT, bilans wymierny i całkowity). Blob `77f6b2a6f14ec4496780b03ed41786e43e82209b`. 21 etykiet, 11/11 lokalnych, 23/23 kwalifikowanych w części 1, 3/3 TikZ identyczne; pozostałe dwie części źródła bez zmian. Zachowane historyczne dowody i rachunki, znane transytywne GW-20/25 jeszcze otwarte, bez nowych przykładów, formalizacji, CI/PDF i aktywacji; 10/16 źródeł, 188/254 etykiet, 20/27 TikZ. Następnie: Etap 84b — TD4-14 od stwierdzenia prop:tg-syn-integral-index do końca sekcji sec:tg-syn-freedman (indeksy, chirurgia wzdłuż węzła, grupa fundamentalna, Park, K3), następnie 84c: niezmienniki SW, delta GW-28, schemat i granice. Właściciel: kontynuacja DG/TD.

### Etap 84b — TD4-14, wspólny E3/DG-01 część 2/3 (29.12.2026)

[Raport](../../sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-14-E3-DG01-czesc-2-2026-12-29.md): 6 grup E3 (1 jawny przykład i 5 rachunków/zastosowań); odczyt od indeksów krat przez chirurgię wzdłuż węzła i grupę fundamentalną do końca sekcji Freedmana (Park i K3). 14 grup doprecyzowań. Blob `5fed61c6d65b8ac97250a38bdd7f646404965cdc`. 21/21 etykiet, 14/14 lokalnych, 16/16 kwalifikowanych w części 2, 3/3 TikZ identyczne; prefiks i część 3 bez zmian. Bez powtarzania odebranych rachunków, nowych przykładów, formalizacji, CI/PDF i aktywacji. Migracja 10/16 źródeł, 188/254 etykiet, 20/27 TikZ. Następnie: Etap 84c — TD4-14: niezmienniki Seiberga–Wittena, delta GW-28, schemat hipotez i granice syntezy; następnie S3/R3 z DK-01 i odbiór techniczny. Właściciel: kontynuacja DG/TD.
