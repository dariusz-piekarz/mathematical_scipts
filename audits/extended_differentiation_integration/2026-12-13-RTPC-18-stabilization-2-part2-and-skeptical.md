# RTPC-18 — stabilizacja 2, sekcje 5–7 i sceptyczny odbiór (13.12.2026)

Kontynuacja raportu stabilization-2-part1. Odczyt AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DG-01, DK-01, E3, CI, standardu terminologicznego, planu globalnego, wpisów inwentaryzacji i rejestrów. Odrębny lokalny plan RTPC nieodnaleziony; zakres kontynuacji według poprzedniego raportu, bez zmiany innych rozdziałów. Odczytany HEAD 05c82e19fe65d9fb4eb2b77ae368f0d631ec9b2e, źródło 4ad7eaa5f0f741afe90a6b6664eb8477e5ce49df, identyczne z końcem stabilizacji 1 i partii 1 stabilizacji 2. Bez zmian źródła.

Porównanie blobów zależności z raportami poprzednich odczytów: RTPC-17 72208e8feab3dc4efc91b63307376c4ea37b93b6; AM2-07 13e140daaaa524211beae9b4283cf534bfff0951, AM2-17 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0, AM2-18 2b379ccb347a4134b74dba32e96bb8d3051a77ab, AM2-20 143531a9e67d455726f1647c4b9876e46f5cc620, AM2-21 38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4, AM2-22 890b2949ba6395aca7c68f1b2f55249ee5c568b5; FA-11 cb593cb1da27f83de06925d4bd3b02a64386f88d, FA-13 a929412e3ed8784163d6fd3101c468d518a836a3; LA-08 54e1301ee07faa6487020d5dc782dd4ab7f96266, AM1-24 03c805050d997f7be0ed0976e51a13b12e5ef838, DG-13 b4b63a78e859a905f7fb728a2bc930c16c8afc87. Wszystkie zgodne z wcześniejszymi raportami. Nie awansowano statusów zależności.

## Druga stabilizacja (odczyt sekcji 5–7, wiersze 715–1578)

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| thm:inverse15 | PASS | PASS | Jawny izomorfizm E→F, kula domknięta zawarta w U, q<1; przypadek zerowy przed dzieleniem przez normę odwrotności. Kontrakcja zachowuje kulę, punkt stały we wnętrzu; osobna otwartość obrazu, dolne oszacowanie daje Lipschitz g. Neumann i faktoryzacja w poprawnej kolejności; reszta rho(h)=o(||h||) i ||h||≤C||k||, ciągłość Dg. |
| cor:inverse-ck15 | PASS | PASS | Typy obu operatorów składania z A^{-1}; reguła łańcuchowa i gładkość odwracania dają indukcję od C¹ do C^m bez zmiany dziedziny, także m=∞. |
| thm:implicit15 | PASS | PASS | Norma maksimum i zupełność produktów, typy pochodnych częściowych; odwrotność pochodnej blokowej sprawdzona z obu stron. Dobór U0,V0 i wykresu w O; jednoznaczność na produkcie, odwracalność D_yF przez blokowy izomorfizm, ograniczona odwrotność, reguła łańcuchowa i regularność. |
| thm:inverse-derivatives15 | PASS | PASS | Rozwinięcie m+1 czynników odwrotności z jednostajną resztą w normie wieloliniowej; ograniczona liniowa część nad K. Wstawienie nowego indeksu i usunięcie go jako bijekcja, znak i kolejność czynników, symetria niezależna od przemienności. |
| thm:exp-derivatives15 | PASS | PASS | Iniekcje, przypadki m=0/n<m/n=m, oszacowanie szeregu i zupełność przestrzeni wartości; wzór przyrostu po ograniczeniu skalarów, ciągłość P_m i K-liniowość pochodnej. Jednostajna bezwzględna zbieżność rozwinięć na sympleksie, grupowanie bez permutowania operatorów, iterowane całki i wzór silniowy z indukcji, norma e^{||A||}. |
| rem:limits-inverse15 | PASS | PASS | Rozróżnienie potrzebnych w argumentacji własności zupełności i ciągłości Df; przykład AM2-21 dotyczy rzeczywiście różniczkowalnej funkcji bez lokalnej różnowartościowości, a zatem również nie wystarcza słabsze założenie o Gâteaux. Brak nieuzasadnionego przenoszenia argumentu do przestrzeni lokalnie wypukłych. |

Nienumerowane wprowadzenia sekcji 5–7: dyfeomorfizmy, pochodne częściowe, L, GL, potęgi, exp, Delta_m i t_0, definicja iterowanej całki Riemanna i granice — R3/S3 PASS. Ciągłość całek parametrycznych przez podstawienie do stałego przedziału, przypadki m=1, s=0, X={0}. Nie powtarzano stabilizacji przykładów.

Druga stabilizacja teorii 21/21, pierwsza teoria 21/21 i przykłady 6/6.

## Sceptyczny odczyt (odrębna kontrola hipotez, przypadków brzegowych i szczegółowości)

| Jednostka | R3 | S3 | Próba podważenia / wynik |
|---|---|---|---|
| def:multilinear15 | PASS | PASS | Wspólne ciało, m≥1, norma maksimum; supremum nie wymaga zwartości kul, skończoność wykazana w następnym stwierdzeniu. |
| prop:multi-banach15 | PASS | PASS | Skalowanie wyłącznie niezerowych argumentów; zupełność tylko F, punktowa granica ma wspólną majorantę i zbieżność normową. |
| rtpc:cor:symmetric-multilinear-banach | PASS | PASS | Ewaluacja ciągła, warunki symetrii przechodzą do granicy, również dla E={0}. |
| lem:currying15 | PASS | PASS | Obie strony nad tym samym ciałem, kolejność kierunków i równość norm z iterowanego supremum; odwrotna konstrukcja określona na całym E. |
| def:ck15 | PASS | PASS | Pochodna iterowana w punkcie wymaga otwartego otoczenia dla poprzedniego rzędu, nie klasy C^m; ustalona konwencja argumentów, C^0 i C^∞. |
| rtpc:prop:multilinear-polarization | PASS | PASS | Nad R i C znaki dają dokładnie nieparzyste k_j, suma m wymusza wszystkie równe 1; m=1 i zerowe kierunki nie stanowią wyjątków. |
| thm:schwarz15 | PASS | PASS | s,t mogą mieć dowolny znak, przy dzieleniu są niezerowe; prostokąt w U, nie zakłada się Fubiniego ani symetrii przed jej dowodem; granica jednostajna. |
| cor:symmetric-higher15 | PASS | PASS | Banach przestrzeni wartości D^{m-2}f, zamiana pierwszych dwóch i ostatnich m-1 daje wszystkie zamiany sąsiednie; nie zakłada się tezy indukcyjnej dla m. |
| prop:second-chain15 | PASS | PASS | f(U)⊂V, właściwe typy składania, kolejność h,k i operatorów, ciągłość w normie wieloliniowej, nie jedynie punktowo. |
| thm:taylor15 | PASS | PASS | Odcinek w U nie wymaga wypukłości U; pochodne krzywej, zupełność F, wagi i silnie. Lokalna reszta Peana z ciągłości w x, bez zwartości kul; h=0, m=1 i beta=1. |
| cor:taylor2-15 | PASS | PASS | M ogranicza D²f na całym odcinku; oszacowanie dotyczy reszty po pierwszym rzędzie, nie po drugim. |
| prop:extremum15 | PASS | PASS | Nie wymaga C² w otoczeniu: potwierdzona teza punktowego Taylora AM2-18. Dodatniość punktowa nie zastępuje jednostajnej, warunek wzrostu kwadratowego poprawnie daje 2kappa. E={0}, maksimum przez -f. |
| rtpc:cor:finite-dimensional-minimum | PASS | PASS | Zwarta niepusta sfera tylko w przypadku niezerowym skończenie wymiarowym; dodatnie minimum i skalowanie, przypadek zerowy osobno. |
| lem:neumann15 | PASS | PASS | Nieprzemienna algebra nie przeszkadza teleskopowaniu potęg tego samego operatora; obustronna odwrotność, q=0 i przestrzeń zerowa. |
| prop:inverse-operator15 | PASS | PASS | Faktoryzacja A(I+A^{-1}H), nieprzemienność; reszta kwadratowa i K-liniowość. Indukcja reguły składania używa m-1, nie m; zerowa przestrzeń oddzielnie. |
| thm:inverse15 | PASS | PASS | Brak zwartości kuli, wystarcza zupełność. Otwartość V0 dowiedziona przed różniczkowaniem g; różnowartościowość na domkniętej kuli, nierówność o wartości średniej na odcinku, bez dzielenia przez zero w przypadku trywialnym. |
| cor:inverse-ck15 | PASS | PASS | Df(g(y)) jest odwracalny dla całego V0, g klasy C¹ przed indukcją, właściwy kierunek składania i regularność także dla m=∞. |
| thm:implicit15 | PASS | PASS | Nie utożsamiono lokalnej jednoznaczności na produkcie z globalną; odwracalność bloku D_yF również poza punktem bazowym wykazana bez błędnego koła, przypadki zerowych przestrzeni dozwolone. |
| thm:inverse-derivatives15 | PASS | PASS | Wzór nie upraszcza iloczynów niekomutujących; reszta jednostajna na wszystkich kierunkach jednostkowych, liczba permutacji i znak wynikają z wstawiania indeksu. |
| thm:exp-derivatives15 | PASS | PASS | Majoranty działają na kulach niezwartych; dla m=0 ewaluacja na U bez stosowania lematu poza jego zakresem. Rzeczywista całka o wartościach w zespolonym L dopuszczalna; pochodna K-liniowa. Dla A=0 składnik n=m, konwencja 0^0; całka po sympleksie nie przestawia czynników. |
| rem:limits-inverse15 | PASS | PASS | Ograniczenia argumentu nie są przedstawione jako twierdzenie o nieistnieniu innych wersji. Cel przykładu AM2-21 zgodny z tezą. |
| ex:multi-poly15 | PASS | PASS | Użyto poprzedniego rachunku; nie zakłada symetrii B przed uproszczeniem, wyrazy reszty jednostajne po kierunkach, m=1 i wyższe zerowe pochodne. |
| ex:hessian15 | PASS | PASS | Rachunek odziedziczony: rzeczywisty iloczyn skalarny i operator sprzężony; symetryzacja S nie wymaga A=A*, reszta kwadratowa, stała druga pochodna. |
| ex:positive-hessian15 | PASS | PASS | Wykorzystano wcześniejsze obliczenia; A ograniczony i samosprzężony, zbieżność szeregu; ciągłość D²G również w zerze, ciąg kontrprzykładu dąży do zera, brak jednostajności. |
| ex:inverse-hilbert15 | PASS | PASS | v=0 oddzielnie, Df(0)=I, oszacowanie na całej kuli, lokalność kontra globalność, zastosowanie wersji C^∞. Rachunek zachowany. |
| ex:implicit-operator15 | PASS | PASS | Typy i norma maksimum, D_uF(0,g)=I, rozwiązanie na I i zgodność z szeregiem na I∩J z globalnej jednoznaczności dla t∈J; K=0 i E={0}. Indukcja po rzędach i m=0; bez powtarzania rachunku. |
| ex:noncommuting-exp15 | PASS | PASS | Z poprzedniej kontroli macierzy AH≠HA; zachowana kolejność całkowanych czynników i odróżnienie obu iloczynów. Przypadek AH=HA korzysta z komutowania potęg i prawa dodawania argumentów, X={0} oddzielnie. |

Wprowadzenia bez etykiet: lokalne konteksty i typy z sekcji 1–7 (normy i symetria, ekstremum i określoność, GL i potęgi, dyfeomorfizmy, produkty/pochodne częściowe, exp i całka iterowana) — R3/S3 PASS. Nie stwierdzono nowej koniecznej poprawki. Nie powtarzano wcześniej rozliczonych obliczeń przykładów ani audytów AM2.

## Kontrole statyczne i stan

7 sekcji, 21 jednostek teorii (w tym 18 środowisk proof), 6 przykładów; 28 różnych etykiet łącznie z etykietą rozdziału. Stos środowisk begin/end zrównoważony. 53 wystąpienia ref/eqref, wszystkie cele w rozdziale lub RTPC-17 (cztery różne etykiety ma2:thm:integral-increment, frechet-chain, frechet-bilinear, mean-value-inequality); 13 wystąpień atlasref, 12 różnych celów, każdy odnaleziony w aktywnym źródle zależności. Kontrola źródłowa nie zastępuje produkcyjnego resolvera ani kompilacji.

Sceptyczny odbiór merytoryczny: teoria 21/21, przykłady 6/6. R3/S3 27/27 jednostek formalnych oraz wprowadzenia bez etykiet. Formalne E3, DG-01 i techniczna akceptacja nadal otwarte; kanoniczny M/E linked, CI/PDF/S unknown, inwentaryzacja przechowuje starszy blob 44acc2d775ceb867b197cd140b1cb2be25278cc7. Nie awansowano rejestrów. Brak wykonawczego CLI i końcowego PDF w tej sesji.

Następnie: odbiór techniczny RTPC-18 w najmniejszym właściwym zakresie workflow RTPC/FSG, PDF, rozliczenie inwentaryzacji i formalizacja DK-01/E3/DG-01 na zgodnych wejściach. Bez kolejnego audytu matematycznego niezmienionego źródła. Potem RTPC-19 i przejęcie zgodnego materiału AM2 zgodnie z mapą zakresu.
