# ALG-16 — sceptyczny odbiór merytoryczny E3 i DG-01

Data: 2026-12-05.
Szkic: drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex
Blob: be2c6dc74a77c5958f813b2b8f46c142f45676f7.
Zakres: 14 sekcji, 34 bloki proof, 14 przykładów oraz argumenty i obliczenia poza proof. Odbiór wykorzystuje wcześniejsze pełne odczyty i ponownie kontroluje krytyczne przejścia, zamiast powtarzać identyczny audyt. Pierwszy odczyt stabilizacyjny obejmował dwie odebrane korekty redakcyjne, drugi był bez zmian. Stabilizacja merytoryczna 2/2; w ścisłym sensie pełny odczyt bez jakiejkolwiek zmiany 1/2.
Raporty domknięcia: 2026-12-05-ALG-16-stabilization-clean-01-part-04.md (31b33a0a8fa686b3296d7c2b6a77917f7d9ce006); 2026-12-05-ALG-16-stabilization-02-part-04.md (b9cf6717a8444730b5ffad1c437401eb7f8285b4).

## E3 — próby podważenia przykładów
| Etykieta ga:ex: | Kontrola | Wynik |
|---|---|---|
| proj-weighted-charts | wykładniki w obu lokalizacjach, niezależność jednomianów po usunięciu mianowników; tu=1 | PASS |
| proj-weighted-twist-multiplication | na D_+(y) stopień 1 wymusza nieparzystą potęgę x i ujemną lub zerową potęgę y; x jest generatorem, lecz x²=uy; u nieodwracalny w punkcie u=0 | PASS |
| proj-double-point-saturation | I nasycony przez pierwszość y i y∤x; J nie zawiera y², lecz S_+y²⊂J; lokalny nilpotent odróżnia nasycenie od radykału | PASS |
| proj-veronese-conic | jądro AC−B² z niezależności jednomianów o wykładniku B równym 0 lub 1; pokrycie A,C także w charakterystyce 2; prawidłowe skręcenie O(2) | PASS |
| proj-hilbert-hypersurface | d>0, n>=1; współczynnik d/(n−1)! również przy n=1; wzory dla d=2,3 bez założenia gładkości | PASS |
| proj-hilbert-saturation | w stopniu 2 różne wymiary, od stopnia 3 te same dwa jednomiany; wielomian 2 | PASS |
| proj-hilbert-euler-plane-curve | z dokładnego ciągu h^0=1, h^1=0 lub 1; dodatnie wartości b_i sumują się do d w bazie H²(O(-d)); h^q=0 dla q>=2 | PASS |
| proj-degree-veronese | stopień e^d, także d=0; zależność od zanurzenia, nie od samego schematu | PASS |
| proj-degree-conic-tangent | V=0 daje dwa zredukowane punkty, U=0 jeden punkt z k[t]/(t²); styczność potwierdzona parametrem, także char 2 | PASS |
| proj-generated-not-very-ample | trywialny snop generowany, lecz mapy stałe; O(2) bardzo obfity, lecz podukład x²,y² nie daje zanurzenia w żadnej charakterystyce | PASS |
| proj-ample-projective-space | d<0 wykluczone przez brak sekcji; d=0 przez stałość; d>0 przez Veronese; P^0 osobno | PASS |
| proj-point-tangent-separation | t²,t³ wyznaczają t, poza mapą jeden punkt o innym obrazie; różniczki znikają w t=0 również char 2 i 3 | PASS |
| proj-vanishing-not-ample | H^q(O)=0 dla q>0 nie wystarcza: H¹(O(-2))=k dla wszystkich potęg trywialnej wiązki | PASS |
| proj-section-ring-p1 | drugi Veronese zachowuje Proj, ale zmienia skręcenie; dla O pierścień k[z] i Proj=Spec k | PASS |

Istniejące przykłady i obliczenia mają pełne uzasadnienia. Możliwym rozszerzeniem dydaktycznym jest przykład obfitego snopa, który nie jest bardzo obfity, np. O(p) dla gładkiego punktu w nieskończoności krzywej cuspidalnej y²z=x³; nie jest to luka w dowodzie ani błędny istniejący przykład. Nie dodano go na tym etapie, ponieważ użytkownik preferuje brak nadmiarowych przykładów; można rozważyć przy późniejszym materiale o krzywych. Nie ma konieczności nowego rysunku dla rachunków pierścieniowych; wizualny odbiór składu PDF nadal obowiązuje.

## DG-01 — sceptyczne sprawdzenie przejść o największym ryzyku
- Sekcje 1–4 (9 proof): w korespondencji ideałów pierwszych kryterium potęgowe działa bez dziedziny; przy sumie wykładniki 2d pozwalają rozłożyć każdy składnik na iloczyn elementów stopnia zero. W przejściach map kryterium zerowania wykorzystuje potęgę g, nie skracanie przez dzielnik zera. Dokładność przejścia do snopów i jawny odwrotny homomorfizm tensorowy działają również dla r ujemnego. Veronese obejmuje dowolne stopniowane moduły, nie tylko standardowe stopniowanie. Nasycenie wykorzystuje skończoność generatorów stopnia jeden, nie noetherowskość bazy; argument wspólnego wykładnika obsługuje nilpotenty i puste mapy. Jednoznaczność nasyconego ideału nie zakłada równości samych ideałów przed nasyceniem.
- Sekcje 5–8 (14 proof): przesunięcie K(-1) i znak w równaniu szeregu prawidłowe. Sekcje globalne dla dużych stopni: jądro A_+-torsyjne i surjekcja z H¹ jądra przedstawienia; przypadek P^0 nie wymaga błędnej identyfikacji ujemnych stopni z H^0. Filtracja pierwsza zapewnia dodatniość współczynników wiodących niezerowych składników. Indukcja dla chi najpierw obejmuje dziedziny danego stopnia za pomocą ilorazu o mniejszym stopniu, potem dowolny moduł przez addytywność; nie ma kolistości. Jednorodna normalizacja wykorzystuje nieskończoność ciała, a nie gładkość; rozszerzenia całkowite map zachowują wymiar także przy nilpotentach i zmianie do algebraicznego domknięcia. Stopień jest dodatnią całkowitą różnicą skończoną. W przekroju unikanie pierwszych z filtracji wystarcza do injektywności w wysokich stopniach; jądro znika jako snop, niekoniecznie jako moduł. W wymiarze zero długość ważona stopniem ciała reszt nie wymaga rozdzielczości rozszerzenia.
- Sekcje 9–12 (9 proof): mapy zadane sekcjami sklejają się także na nieafinicznych otwartych; izomorfizm snopa jednoznaczny przez generatory. Segre jest lokalnie surjekcją pierścieni na każdej mapie celu; wykres zamknięty przez rozdzieloność. Kryterium obfitości ma wspólny próg dla skończenie wielu reszt modulo e, nie tylko dla wielokrotności e. Kryterium punktowo-styczne: najpierw właściwość, potem skończoność przez ominięcie całego włókna hiperpłaszczyzną, nie przez samą injektywność punktową. Twierdzenie ALG-14 o skończoności nad noetherowskim R ma właściwe hipotezy. Dwa zastosowania Nakayamy mają skończenie generowane moduły; pierwszy eliminuje nilpotenty włókna, drugi kojądro mapy pierścieni. W lemacie Koszula nie zakłada się płaskości F; homotopia działa poza punktem, homologia wsparta w punkcie jest acykliczna, ciąg injekcji dochodzi do zera B^{-n}. Wierna zmiana ciała i dokładność kompleksu Čecha zapewniają zejście generowania. Kryterium Serre'a wykorzystuje wyłącznie skończenie wiele skręceń przez A^{-j} i wcześniej dowiedzione kryterium generowania, bez kolistości.
- Sekcje 13–14 (2 proof): zgodność dużych stopni wystarcza bez standardowego stopniowania; kontrakcja punktów i lokalizacje działają nawet przy nilpotentach. W pierścieniu sekcji nasycenie I gwarantuje injekcję B→R^(e) we wszystkich stopniach, nie tylko w dużych. Skończoność modułów reszt wynika z noetherowskości i skończenie wielu skończenie wymiarowych składowych, bez wcześniejszego założenia skończoności R. Kanoniczność sprawdzona przez ilorazy sekcji, a O(1) odtworzono przez dwie kolejne bardzo obfite potęgi, bez błędnego założenia generowania R w stopniu jeden.
- Statycznie: 73 unikatowe etykiety, 43 lokalne wystąpienia odsyłaczy bez braków, 18 kwalifikowanych wystąpień / 12 celów, zrównoważone środowiska. Cele zewnętrzne sprawdzone w odczytach stabilizacyjnych. Test grafu zależności pozostaje osobną kontrolą.

## Wynik
E3 merytorycznie PASS (14/14). DG-01 merytorycznie PASS (34/34 i argumenty poza blokami proof). Sceptyczne potwierdzenie zakończone bez koniecznych poprawek, bez zmian TeX i bez nowych przykładów.
Nie nadano formalnego E3 ani DG-01: rejestry wymagają potwierdzonych CI i PDF. Następny etap: integracja szkicu w tomie II, aktualizacja manifestów i rejestrów z odpowiednimi statusami oczekującymi, kompilacja, CI oraz kontrola wizualna. Globalny audyt spójności ALG pozostaje odrębny.
