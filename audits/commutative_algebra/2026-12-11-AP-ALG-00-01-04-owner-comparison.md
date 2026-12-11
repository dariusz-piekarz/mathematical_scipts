# AP — porównanie właścicieli ALG-00/01/04 z AA

AP-owner; migawka dc05c462c7839e3c22c6ec2fbf3ef593e3205796. Projekt v2; odczyt strukturalny trzech pełnych źródeł (9925 wierszy, 161 etykiet, 132 bloki proof według inwentaryzacji 01–02), celowany odczyt tez i dowodów, porównanie z mapami 134 etykiet AA-12–14/22–24. Nie jest to ponowny pełny audyt wszystkich dowodów, pełna mapa wszystkich etykiet ALG ani wykonana migracja. Aktualne bloby identyczne z inwentaryzacją 01–02. Dwie początkowe próby odczytu AA-16/18 pod nieprawidłowymi nazwami zakończyły się 404; ścieżki ustalono z drzewa, właściwe źródła odczytano. Bez zmian źródeł matematycznych.

## Odbiory

| ALG | Aktualny blob i reviewed_blob E/M | E/M | Liczba przykładów wg E | CI/PDF wpis | Reviewed_blob CI/PDF |
|---|---|---|---:|---|---|
| 00 | 5da4153f9802f312fe4c2dc03408e3f5863beace | E3/verified | 28 | pass/pass | 0e710805ecbbe1d5130cc1f4b23683f2e65dcab4 |
| 01 | 4ec44141b30fb14f5920038d2b1f2737068cef99 | E3/verified | 27 | pass/pass | 686bffdb8beaa1ced08cef374189c581b526ac1c |
| 04 | ae439f8c70f08db07b339bf94118b71202a7ca52 | E3/verified | 48 | pass/pass | f41dfeca18ed712e032b1c87d5374f7d71e3a789 |

Rejestry E/M na aktualnych źródłach, techniczne PASS zapisane na starszych blobach — nie przypisywać tych PASS migracji. Dowody E: 2026-12-07-ALG-00-example-and-technical-acceptance.md, 2026-12-07-ALG-01-example-acceptance.md, 2026-12-07-ALG-04-final-technical-acceptance.md; M: 2026-12-07-ALG-00-10-registry-reconciliation.md, 2026-12-04-ALG-01-E3-DG01-review.md. Nie stwierdzono pełnego nowego DK-01 na podstawie samych rejestrów. Nie ponawiano E3/DG-01.

## Decyzje projektowe na poziomie jednostek

Zakresy wierszy są lokalizatorami grup, nie automatycznymi granicami wycinania. Stare etykiety zachować aż do uzgodnienia pełnego zakresu i aliasów. Jeżeli teza składa się z kilku części, nie przekierować do węższego wyniku. Wersje alternatywnych dowodów zachować w historii i rozważyć ich utrzymanie w jednym miejscu, bez powielania kanonicznych twierdzeń. Poniżej 42 grup decyzji (część obejmuje kilka etykiet oraz jednostki bez etykiet).

| ALG | Wiersze / lokalizator | Etykieta / grupa | Właściciel proponowany | Cel / decyzja | Zakres i uzasadnienie |
|---|---|---|---|---|---|
| 00 | 1026–1063 | tw:pierwiastek | AP-01 | aa:tw:radical-ideal + aa:st:nilradical-reduced | Scalić pełną tezę, nie aliasować tylko do pierwszej części. Dowód dwumianowy i kryterium ilorazu pokryte przez AA-12. |
| 00 | 1305–1338 | st:eval-point | AP-08 | zachować | Teleskopowanie w wielu zmiennych i pełne jądro ewaluacji; algebraiczny składnik dowodu Nullstellensatz. ALG zachowuje interpretację punktu. |
| 01 | 543–582 | lem:acc | AP-03 | aa:tw:noetherian-acc | Równoważność ACC i skończonego generowania; zachować przypadek ideału zerowego. |
| 01 | 583–630 | tw:hilbert-basis | AP-03 | aa:tw:hilbert-basis | Ta sama teza, inna organizacja dowodu: stabilizacja L_d zamiast wyboru generatorów L i ograniczenia D. Zachować pełny argument jako wariant do decyzji, nie drugi niezależny kanoniczny wynik. |
| 01 | 631–656 | wn:noetherian-polys | ALG-01 / AP-03 | aa:wn:hilbert-finite-vars + zastosowanie ALG | AA ogólniej dla noetherowskiego R i n=0. ALG dowodzi istnienia skończonego podzbioru pierwotnych równań S_0, nie tylko dowolnych nowych generatorów. Historyczna etykieta pozostaje przy pełnej tezie mieszanej. |
| 01 | 829–872 | lem:frac-construction | AA-19 | aa:lem:fractions-equivalence + aa:tw:fractions-field | Porównać zakres konstrukcji i etykietę z AA-19 przed skróceniem; nie przenosić ogólnej teorii ciał ułamków do AP. |
| 01 | 902–933 | lem:independence-algebraic | AA-21 | aa:lem:transcendence-maximal (kandydat) | Sprawdzić dokładną równoważność tezy przed przekierowaniem; ogólny wynik pozostaje AA. |
| 01 | 934–959 | lem:integral-finite | AP-07 | aa:tw:integral-finite-type-finite-module | Zachować jawny ograniczony zbiór monomów i redukcję wszystkich potęg. |
| 01 | 960–992 | lem:determinant-integral | AP-07 | aa:lem:integrality-determinant | Szczególny przypadek B skończonego jako moduł; zachować identyczność adj(C)C i kontrolę pierścienia zerowego z AA. |
| 01 | 993–1006 | lem:field-integral | AP-07 | aa:lem:integral-maximal (pomocniczy składnik) | Wyodrębnić równanie dla odwrotności jako samodzielny lemat lub zachować cel wewnątrz dowodu, potrzebny Zariskiemu. |
| 01 | 1007–1036 | lem:localization-not-field | AP-08 | zachować | Dowolne ciało, r≥1; s=1+t_1d, argument modulo (s). AA-22 zawiera pokrewny przykład jednowymiarowy, nie zastępuje wielowymiarowej tezy. |
| 01 | 1037–1094 | tw:zariski-lemma | AP-08 | zachować | Pełny dowód dla dowolnego ciała, algebra skończonego typu będąca ciałem jest skończonym rozszerzeniem. Wykorzystuje niezależność, oczyszczanie mianowników, całkowitość i poprzedni lemat. |
| 01 | 1110–1130 | lem:maximal-exists | AP-03 | aa:lem:noether-max-ideal-family | Zachować zastosowanie ACC do rodziny właściwych ideałów nad I, alternatywa dla ogólnego argumentu Zorna. |
| 01 | 1131–1150 | lem:extension-trivial | AP-08 | zachować | Wniosek z lematu Zariskiego i algebraicznego domknięcia ciała. |
| 01 | 734–767; 1151–1188; 1260–1276 | tw:weak-NS; tw:strong-NS | AP-08 | zachować | Zachować tezy wraz z odległymi dowodami (dokładne granice bloków w źródle). Lokalnie zdefiniować V_k i I_k(X); nie używać geometrii afinicznej jako przesłanki. |
| 01 | 1189–1211 | wn:maximal-point | AP-08 | zachować | Istnienie i jednoznaczność punktu nad algebraicznie domkniętym k; wykorzystać pełne jądro ewaluacji. |
| 01 | 1220–1259 (blok lem:rabinowitsch) | lem:rabinowitsch | AP-08 | zachować | Dowód przez 1-tf, słabą wersję NS i oczyszczenie mianowników; nie mylić z algorytmem Gröbnera. |
| 01 | 1309 i nast. | tw:radical-correspondence | ALG-01 | zachować | Bijekcja ideałów radykalnych i zbiorów algebraicznych z odwróceniem inkluzji; wykorzystuje silny NS oraz korespondencję geometryczną. Rysunek pozostaje ALG. |
| 04 | 61–165 | def:loc; st:loc-popr; tw:loc-up | AP-02 | aa:def:localization; aa:tw:localization-well-defined; aa:tw:localization-universal | ALG dopuszcza 0∈S i konstruuje pierścień zerowy; AA definiuje S tak samo, ale główna konstrukcja zakłada 0∉S. Nie zawężać zakresu ALG; jawnie rozliczyć przypadek zerowy i konwencję homomorfizmów unitalnych. |
| 04 | 194–230 | tw:Ap-local | AP-02 | aa:tw:localization-at-prime | Kryterium jednostek i jedyny ideał maksymalny zachować, lokalne przykłady geometryczne pozostają ALG. |
| 04 | 269–304 | tw:idealy-loc | AP-02 | aa:tw:prime-local-correspondence + aa:tw:krull-localization-primes | Bijekcja rozszerzenia i kontrakcji; AP dodatkowo zachowuje i odzwierciedla inkluzje. Dla 0∈S oba zbiory pierwszych są puste. |
| 04 | 405–445 | tw:loc-exact (definicja modułu bez etykiety) | AP-02 | zachować | Lokalizacja dowolnego modułu i homomorfizmu oraz dowód dokładności przez u g(m)=0. Dobre określenie działań modułowych wymaga pokrycia DK-01 przy integracji. |
| 04 | 469–520 | tw:noeth-mod | AP-03 | aa:tw:noether-submodules-fg + dodatkowy argument | Zachować własność rozszerzeń 0→N→M→Q→0, ACC na przecięciach i obrazach; nie wynika z samej tezy o skończonym generowaniu podmodułów. Uzgodnić AA-16 definicje ACC/DCC. |
| 04 | 521–562 | lem:nakayama; wn:generatory-local | AP-04 | aa:tw:nakayama-local; aa:tw:nakayama-minimal-generators | AA ma dodatkową wersję Jacobsona, wersję podmodułową i nie wymaga noetherowskości dla minimalnej liczby generatorów. Zachować pełny zakres. |
| 04 | 594–694 | (tensor, płaskość; bloki bez etykiet) | AA-18 / ALG-04 | aa:def:flat-module i ogólny tensor | Ogólna konstrukcja pozostaje AA-18; geometria i dotychczasowe przykłady pozostają ALG, dopóki nie uzgodni się pokrycia. |
| 04 | 731–779 | tw:lokalizacja-plaska | AP-06 | zachować | Naturalny izomorfizm M⊗_A S⁻¹A≅S⁻¹M; obie mapy, niezależność od reprezentanta, dokładność. AA-18 aa:tw:frac-flat tylko szczególny przypadek. |
| 04 | 818–875 | tw:integrality-module | AP-07 | aa:lem:integrality-determinant | Równoważność dla A[b] pokryta przez mocniejszy warunek skończonego podmodułu stabilnego przez b i zawierającego 1. Zachować transpozycję macierzy według konwencji generatorów. |
| 04 | 898–951 | prz:normalizacja-ostrza | AP-07 definicja / AP-09 przykład | aa:prz:integral-cusp-normalization | AA-24 zawiera dodatkowy dowód niegłówności ideału i wymiaru, oba mają pełny rachunek jądra i domknięcia. Porównać z ALG-03, pozostawić geometryczną interpretację. |
| 04 | 953–979 | (prymarność i pierwszy pierwiastnik) | AP-10 | aa:def:primary-ideal; aa:lem:primary-radical-prime | Zbieżność definicji i dowodu; uzgodnić słownictwo pierwotny/prymarny. |
| 04 | 1005–1054 | tw:primary-kx | AP-10 | zachować | Rozkład ideału (f) w k[x], CRT, potęgi nierozkładalnych i r=0. Nie jest ogólnym Laskerem–Noetherem. |
| 04 | 1075–1133 | tw:noether-norm | AP-08 | aa:tw:noether-normalization + zachować wariant liniowy | AA obejmuje dowolne ciało i niezerową algebrę niekoniecznie dziedzinę. ALG ma odwracalną liniową zmianę zmiennych, ważną dla dalszych zastosowań; nie usuwać jako mechanicznego duplikatu. |
| 04 | 1155–1164 | (wymiar Krulla) | AP-09 | aa:def:krull-dimension | Uzgodnić konwencję pustego spektrum, pierścienia zerowego i wysokości, nie zmieniać bez porównania. |
| 04 | 1202–1216 | lem:integral-field | AP-07 | lem:field-integral (ALG-01) + aa:lem:integral-maximal | Ten sam argument odwrotności, jeden samodzielny wynik pomocniczy z dwiema historycznymi etykietami. |
| 04 | 1217–1303 | tw:lying-over; tw:incomparability; tw:going-up | AP-07 | aa:tw:integral-lying-over; aa:tw:integral-incomparability; aa:tw:integral-going-up | AA dla dowolnych rozszerzeń całkowitych pierścieni przemiennych z jedynką, ALG ogranicza do dziedzin. Zachować ogólniejsze tezy, przypadek ilorazów i lokalizacji. |
| 04 | 1304–1326 | wn:dim-integral | AP-09 | aa:cor:integral-dimension | AA ogólniejsze; zachować obie nierówności i przypadek nieograniczonych łańcuchów. |
| 04 | 1327–1390 | tw:dim-trdeg | AP-09 | aa:tw:polynomial-krull-dimension + aa:cor:finite-type-dimension | AA dowolne ciało i niezerowe algebry, trdeg tylko dla dziedzin. ALG dodatkowo dowodzi ścisłego spadku trdeg po ilorazie przez niezerowy pierwszy ideał; zachować ten argument jako kandydat na osobną jednostkę bez dodawania nowej tezy bez zgody. |
| 04 | 1438–1454 | lem:param-local | AP-18 | zachować jako konsekwencję AP-04 | Minimalny generator m; nie utożsamiać samego kryterium z pełną równoważnością DVR. |
| 04 | 1455–1514 | tw:dvr | AP-17 | zachować | Noetherowska lokalna dziedzina z niezerowym głównym m. Dowód przecięcia potęg przez ACC, rozkładu t^n u, ideałów i wartościowania. Nie wymaga pełnego Artin–Reesa ani regularności. |
| 04 | 1515–1538 | wn:krzywa-dvr | ALG-04 | zachować | Geometryczne zastosowanie do gładkiej krzywej, zależy od AP-17/18. |
| 04 | 1793–1848 | ga:def:prime-spectrum; (rachunek D(f)) | AP-01 | zachować | Topologia, kontrawariantność, bazowość i quasi-zwartość D(f), kryterium pierwiastnika. Zastąpić dowód przez lokalizację w tym miejscu wcześniejszym AA-12 o przecięciu pierwszych, aby nie wymagać AP-02; lokalizacyjny wariant zachować jako późniejszy. |
| 04 | 2735–2784 | st:kahler | AP-22 | zachować po porównaniu ALG-12/22 | Uniwersalna derywacja, prezentacja przez J^T, relacje df_i. Snop różniczek i dywizor kanoniczny pozostają ALG. |
| 04 | 4703–4790 | tw:affine-cech-exact | AP-02 | zachować | Dokładność wykrywana przez lokalizacje pierwsze; pełny kontrahujący homotopijny rachunek znaków, przypadek q=0 i augmentacji. Wydzielić czysto algebraiczną różniczkę z 4570–4620, bez zależności od snopów. Znikanie kohomologii Čecha w ALG. |

## Granice pozostałego materiału

ALG-00: ogólne pierścienie i ideały, ilorazy, CRT, arytmetyka, wielomiany i UFD pozostają własnością AA-09/10/11, zgodnie z raportem inventory-01; zachować przykłady geometryczne i dydaktyczny most. W szczególności nie kasować niezależnego argumentu Bézouta ani przypadków wielomianowych przed uzgodnieniem z AA. ALG-01: przestrzeń afiniczna, topologia punktów k^n (nie Spec), pierścienie współrzędnych, nierozkładalność, regularne morfizmy, składowe i geometryczna korespondencja pozostają ALG; skończone rodziny pierwotnych równań i geometryczne przykłady zachować. ALG-04: po wydzieleniu algebraicznego rdzenia zachować snopy, przestrzenie upierścienione, schematy, krzywe, dywizory, Picarda, kohomologię, Riemanna–Rocha, Serre'a, krzywe eliptyczne, residua (także wielowymiarowe), dualność i geometryczne zastosowania. Nie przenosić całych sekcji tylko na podstawie nagłówka; etykiety sekcji mieszanych pozostają przy historycznym zakresie do rozliczenia.

## Krytyczne zależności przed migracją

1. AP-01: dowód kryterium pokrycia D(f) z przecięcia ideałów pierwszych, bez zależności wstecznej od lokalizacji AP-02; lokalizacyjna wersja dowodu ALG-04 może pozostać później. Nie utożsamiać topologii Spec z topologią k^n.
2. AP-02: zachować lokalizację względem 0∈S jako pierścień i moduł zerowy. Dokładność i kompleks lokalizacji nie wymagają noetherowskości. W kompleksie należy jawnie wprowadzić iterowane lokalizacje, różniczkę, d²=0, skończone produkty, kryterium zerowości i argument homotopijny. Nie odsyłać dowodowo do ALG-04 kohomologii snopów.
3. AP-07/08: pełny lemat o całkowitości ciała nad podpierścieniem, potem lemat Zariskiego, słaby NS, maksymalne ideały punktów, Rabinowitsch, silny NS. V_k i I_k zdefiniować lokalnie, bez zależności od geometrycznej korespondencji. AA-12 uwaga geometryczna powinna mieć odsyłacz lekturowy, nie dowodowy do późniejszego AP-08. Wariant liniowy normalizacji nie zastępuje wersji trójkątnej i odwrotnie.
4. AP-09: zachować argument ścisłego spadku trdeg w łańcuchach, nie uznać go za automatycznie zbędny po przejęciu dowodu AA-24. AP-10: pełny przypadek k[x] już istnieje; ogólny rozkład prymarny pozostaje luką. AP-17: główny m→DVR niezależny od późniejszego kryterium regularności AP-18; w AP-18 umieścić przejście od minimalnej liczby generatorów do m głównego, nie wywoływać cyklu. AP-22: porównać konstrukcję różniczek z ALG-12/22.

## Ograniczenia i następny krok

Nie wykonano pełnej indywidualnej mapy 161 etykiet ALG (zwłaszcza mieszanych sekcji, niezbadanych odbiorców i etykiet pozostających w ALG), nie uruchamiano resolvera, CLI, CI/PDF ani testów importów. Nie zmieniano statusów, aliasów ani TeX. Przed rzeczywistą migracją: pełna mapa wybranych jednostek z dokładnymi granicami bloków (również dowody oddalone od tez, w szczególności ALG-01), uzgodnienie aliasów historycznych i właścicieli, identyczności tez i argumentów na aktualnych blobach. Następnie analogiczne porównanie ALG-16/17/18 według numeracji v2 (AP-06,10,13–21), z uwzględnieniem ALG-15 i kolejności Artin–Rees/Hilbert–Samuel/wysokość/Koszul. Dopiero potem atomowy plan przenoszenia i testy.
