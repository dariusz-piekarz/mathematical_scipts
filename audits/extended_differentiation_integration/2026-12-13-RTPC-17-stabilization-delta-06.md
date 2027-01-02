# RTPC-17 — stabilizacja delty 6 (13.12.2026)

Przydział RTPC-17, kontynuacja delty 5; baza e158e86f9c6a61302499d511b281af7e75ab4bd3; źródło 72208e8feab3dc4efc91b63307376c4ea37b93b6, bez zmian. AGENTS, standardy DG-01, DK-01, E3, CI, terminologia, plan globalny, pilotaż i rejestry odczytane. Porównano siedem istotnych blobów zależności z deltą 4: wszystkie zgodne. 47 środowisk, w tym 36 jednostek teorii i uwag oraz 11 przykładów; 24 dowody. Nie otwierano odebranych jednostek ani rachunków AM2.

## Odrębny sceptyczny odbiór — 9 jednostek teorii i 2 przykłady

| Jednostka | R3 | S3 | Kontrola sceptyczna |
|---|---|---|---|
| prop:chain-fails14 | PASS | PASS | Ciągłość globalna f wynika z niezerowego mianownika poza zerem i oszacowania AM2 w zerze; gładka krzywa nie ma stałego kierunku. Wartość pochodnej złożenia różna od zera nie przeczy regule Frécheta, której hipotezy nie są spełnione. |
| thm:l1-gateaux14 | PASS | PASS | Ogon ma wspólne oszacowanie dla obu znaków t, granica liniowa i ograniczona; niezerowość każdej współrzędnej konieczna. Przyrosty zmieniają znak jednej współrzędnej, są niezerowe i mają normy dążące do zera, więc brak Frécheta nie wynika z nieciągłości normy. |
| lem:ftc-banach14 | PASS | PASS | Jednostajna ciągłość zapewnia Cauchy'ego dla dowolnych znakowanych podziałów przez wspólne rozdrobnienie; zupełność nie jest zastępowana samą ograniczonością. Hahn–Banach stosowany do rzeczywistej przestrzeni, twierdzenie skalarne do ciągłej krzywej z pochodną we wnętrzu; końce nie wymagają przedłużenia. |
| thm:hilbert-norm14 | PASS | PASS | Re części liniowej jest konieczna w przypadku zespolonym; norma nie jest różniczkowalna w zerze dla niezerowego H, ale kwadrat normy jest; H=0 nie stanowi kontrprzykładu. Pierwiastek stosowany tylko dla dodatniej wartości. |
| def:complex-differentiability14 | PASS | PASS | Granica po z zespolonym nie jest ograniczona do osi rzeczywistej; warunek reszty dotyczy wszystkich przyrostów; operator C-liniowy, ograniczony i jednoznaczny, w E=0 jedyny zerowy. |
| thm:scalar-curve-derivative14 | PASS | PASS | Banach–Steinhaus na X' i Y, nie na nieznanej przestrzeni granic; jeden ciąg wystarcza do wykazania ograniczoności D, ale pełne granice są konieczne do wniosku. D nie musi leżeć w J_X(X), refleksywność tylko warunkiem wystarczającym. |
| def:bastiani14 | PASS | PASS | Lokalna wypukłość i Hausdorff jawne; wspólna ciągłość po (x,h) nie oznacza ciągłości w normie operatorowej, której tu nie ma. Otwartość daje lokalną dziedzinę ilorazu dla każdego kierunku. |
| rtpc:prop:bastiani-comparison | PASS | PASS | W kierunku Fréchet→Bastiani wystarcza ciągłość normy operatorowej, a w przeciwnym skończona baza i ograniczone funkcjonały współrzędnych; nie zakłada się zupełności F. Wymiar zerowy i pusta dziedzina nie naruszają wyniku. |
| uwaga końcowa | PASS | PASS | Nie wyciąga nieuprawnionej implikacji między normowym a lokalnie wypukłym rachunkiem; rzeczywiste odesłanie do RTPC-22 na zgodnym blobie. |
| ex:quadratic-energy14 | PASS | PASS | Samosprzężoność zapewnia rzeczywiste wartości energii i poprawne sprzężenie wyrazów mieszanych. Dolna granica koercji nie jest zakładana dla samego gradientu, lecz dla minimizatora; rozdzielono domkniętość obrazu z zupełności od gęstości z jądra sprzężonego, także H=0. |
| ex:weak-not-norm-derivative14 | PASS | PASS | Iloraz dla obu znaków t jest e_n, indeks dąży do nieskończoności, każdy ciąg współrzędnych reprezentanta Riesza dąży do zera. Norma ilorazu zawsze 1, więc nie może zbiegać do jedynego kandydata zero; ciągłość krzywej tylko w zerze. |

9/9 teorii ukończyło 2+1, 2/2 przykładów ukończyły 1+1. Z poprzednimi raportami 11/11 jawnych przykładów ma odbiór merytoryczny. Nie ponawiano rachunków.

## Druga stabilizacja pozostałych 14 jednostek

| Jednostka | R3 | S3 | Odczyt |
|---|---|---|---|
| def:gradient14 | PASS | PASS | Rzeczywista struktura zespolonego H ma identyczną normę, jest zupełna, rzeczywisty funkcjonał Df(x) reprezentowany przez jedyny wektor; nie stosujemy zespolonej reprezentacji do R-liniowego funkcjonału. |
| prop:weak-to-strong-derivative14 | PASS | PASS | Ciągłość normowa v,w daje całkowalność na zwartych odcinkach; ciągłość skalarnej pochodnej i ewaluacji uzasadnia Newtona–Leibniza; oszacowanie reszty dla h obu znaków, bez zakładania ciągłości normowej krzywej. |
| uwaga po thm:l1-gateaux14 | PASS | PASS | Kontekst E,N,e_n z bezpośrednio poprzedzającego dowodu; x_n=0 daje |t|/t i brak granicy dwustronnej, nie myli się z przypadkiem niezerowych współrzędnych. |
| prop:sum-linear14 | PASS | PASS | Obie reszty w F, ograniczone operatory, liniowość kombinacji i złożenia; dla afinicznego q reszta dokładnie zero; nie potrzeba Banacha. |
| thm:chain14 | PASS | PASS | k ma normę O(||h||), więc wchodzi do kuli reszty g; przypadek k=0 osobno, BA ograniczony; nie potrzeba ciągłości pochodnych w otoczeniu. |
| thm:bilinear14 | PASS | PASS | Dwuliniowość i oszacowanie C dają resztę B(h,k) rzędu kwadratowego w normie maksimum; pochodna pary ma tę samą normę produktu, reguła łańcuchowa stosowalna. |
| def:c1-14 | PASS | PASS | Zbiór otwarty, Df istnieje w każdym punkcie, norma operatorowa na L(E,F), brak wymogu zupełności. |
| thm:mean-value14 | PASS | PASS | Ciągłość Df i krzywej na odcinku, końce z pochodnymi jednostronnymi, zupełność F; nierówność normy całki wynika z sum Riemanna i granicy. |
| ma2:thm:mean-value-inequality | PASS | PASS | Odcinek domknięty w U, ciągłość na nim, różniczkowalność we wnętrzu, niezależny lemat RTPC-19; nie utożsamia się oszacowania z wektorowym twierdzeniem Lagrange'a. |
| ma2:cor:derivative-lipschitz | PASS | PASS | V wypukły, dla każdej pary cały odcinek w V, ciągłość w końcach wynika z różniczkowalności; w drugiej tezie wybór kuli z otwartości i ciągłości Df, nie ze zwartości. |
| ma2:thm:linear-approximation-bound | PASS | PASS | g(z)=f(z)-Az na U, pochodna różnicy na V, zastosowanie wniosku Lipschitza; odsyłacz do prop:sum-linear14 poprawny merytorycznie, omyłkowa nazwa rodzaju środowiska pozostaje uwagą redakcyjną. |
| ma2:cor:quadratic-remainder | PASS | PASS | Wzór całkowy stosowany z F Banacha, oszacowanie różnicy pochodnych wzdłuż odcinka wystarcza; h=0 osobno, stała 1/2 z całki t. |
| thm:continuous-gateaux14 | PASS | PASS | D_G ciągły w normie operatorowej; pochodne krzywej, również jednostronne, dają ciągłość krzywej; supremum różnicy D_G na odcinku maleje do zera niezależnie od kierunku h. |
| rtpc:thm:gateaux-point-continuity | PASS | PASS | Istnienie D_G w otwartej kuli, ciągłość tylko w p; skorygowana krzywa ma pochodną we wnętrzu i ciągłość na końcach, lemat RTPC-19 bez całki i zupełności. |

Dwa odrębne lokalne czyste odczyty (delta 5 i 6) pozostałych adaptacji; nie jest to ponowny audyt identycznych bloków AM2. 14 jednostek gotowych do odrębnego sceptycznego potwierdzenia.

## Pokrycie i tekst ciągły

Na 36 jednostek teorii/uwag: 22 odebrane merytorycznie (17 ścieżek lokalnych/historycznych 2+1 oraz 5 zachowanych identycznych jednostek teorii AM2), pozostałe 14 po dwóch czystych odczytach. 11/11 jawnych przykładów odebranych (10 lokalnych i 1 identyczny AM2).

Rachunek optymalności 1/2: lokalny czysty odczyt zgodności hipotez. Dla L>0 funkcja kwadratowa na R ma Df(s)h=Lsh, w p=0 Df(0)=0; reszta dokładnie Lh²/2, zatem mniejsza uniwersalna stała nie wystarczy. Zachowano obliczenie. Podpis rysunku: proste odpowiadają ustalonym kierunkom w R², parabola y=x² jest właśnie drogą z przejętego kontrprzykładu AM2; obraz ma poprawny kontekst matematyczny, ale wizualny odbiór PDF otwarty. Norma operatorowa z początku rozdziału: wspólne ciało K, domknięta kula jednostkowa, E=0; zachowano odczyt delty 2, ten odczyt potwierdza zgodność z dalszymi zastosowaniami. Wniosek o globalnej ciągłości Gâteaux w przestrzeniach unormowanych po twierdzeniu punktowym: poprawny przez zastosowanie w każdym p, bez zupełności; nie zastępuje Banachowej wersji wzoru całkowego. Nie przypisano jeszcze pełnego odbioru ciągłego tekstu.

## Technika

Na 5286620: 49120021255 FA-14 migrated PASS (wyłącznie historyczne regresje matematyczne, brak artefaktu PDF), 49120021275 regresje migracji PASS, 49120021321 resolver completed/success, 49120021317 terminologia gradacji success, 49120027074 failure. Nie ustalono przyczyny drugiego przebiegu, nie przypisano jej RTPC. Nie uruchomiono ponownie kosztownych wspólnych bramek. Bez zmian źródła, nadal 57 etykiet. Brak wizualnego PDF i pełnego formalnego E3/DG-01.

Następnie: wyłącznie odrębny sceptyczny odbiór ostatnich 14 jednostek i domknięcie czterech kontekstów tekstu ciągłego (norma operatorowa, optymalność, podpis, globalny wniosek); potem właściwa kompilacja RTPC i PDF, przekazanie do centralnego odbioru. Nie otwierać 11/11 jawnych przykładów i 22/36 już rozliczonych jednostek teorii ani AM2.
