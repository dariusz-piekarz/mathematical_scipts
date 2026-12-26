# RTPC-18 — ekstrema związane: stabilizacja 1 i rewalidacja przejęcia (15.12.2026)

Baza bfb9ff5b7aa2075cffaeda7dbcb17fca3f310482. Szkic e423656a193997f20c66413475d93495b947a303 (528 wierszy), identyczny z końcem audytu naprawczego. Odczyt AGENTS, DG-01, DK-01, E3, CI, standardów terminologicznych, planu globalnego, czterech rejestrów i aktualnego szkicu. Bez zmian źródła i bez powtarzania siedmiu odebranych sekcji RTPC-18.

## Zgodność podstawy
Drzewo bfb9ff5 bez obcięcia potwierdza zgodność wszystkich sześciu źródeł: AM2-01 d59f49a4be995e49ad0414898c1f0ba57d5d4f52, AM2-20 143531a9e67d455726f1647c4b9876e46f5cc620, AM2-26 e792f0da26ad9484ec2c053e6c8bc79c9a08817b, FA-11 cb593cb1da27f83de06925d4bd3b02a64386f88d, RTPC-17 cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1, RTPC-18 4ad7eaa5f0f741afe90a6b6664eb8477e5ce49df. Odczytano deklaracje użytych wyników. Rejestry global_detail_audit i example_detail_audit potwierdzają DG-01 verified oraz E3 accepted AM2-26 na dokładnym blobie. Nie przenosi się automatycznie statusów formalnych na RTPC-18. Kanoniczne rejestry RTPC-18 nadal pending/E0, CI/PDF/S unknown, inwentarz wskazuje starszy blob. Nie modyfikowano rejestrów.

## Pierwszy czysty odczyt nowej teorii
| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| rtpc:thm:lyusternik-graves (w. 253–333) | PASS | PASS | FA-11::thm:open-mapping11 stosowalne do Banacha: A ciągła surjekcja. Dla a>0 podnoszenie v daje Ah=v, norma h <=2/a razy norma v, bez liniowego wyboru. Dla v=0 h=0, obejmuje Y={0}. Z ciągłości DG i otwartości U jednolite oszacowanie na kuli o promieniu 2r; różnica H=G-A ma pochodną DG-A. RTPC-17 ma2:thm:mean-value-inequality stosowalne na odcinku w kuli, h=0 osobno. Indukcja: x0 w kuli r, e0 poprawnie zdefiniowana; przed ewaluacją G(x_{n+1}) suma korekt < r/2 gwarantuje x_{n+1} w kuli 2r; błąd kolejny <= e_n/2. Zupełność E i bezwzględna zbieżność korekt dają z w kuli, ciągłość G daje G(z)=y; C=2M0 i eta=r/(4M0) zgodne. Otoczenia V,W uzyskane przez ciągłość w p i nierówność trójkąta; definicja regularności metrycznej przed twierdzeniem. Brak założenia dopełnialności lub liniowego prawego odwrotnego. |
| rtpc:thm:lagrange-surjective (w. 334–400) | PASS | PASS | Dla ustalonego h w K, h!=0, G(p+th)=o(|t|) w normie Y. Dla obu znaków t zachodzą obie lokalne hipotezy poprzedniego twierdzenia; z_t-p=th+o(|t|), z_t dopuszczalne i dąży do p. Z jawnej reszty Frecheta rho, normy przyrostu O(|t|) oraz ograniczoności Df(p) wynika rozwinięcie f(z_t)-f(p); podział przez t o przeciwnych znakach daje Df(p)h=0, maksimum przez -f. Nie wymaga klasy C1 funkcji celu ani ciągłego wyboru z_t. K domknięte, norma ilorazowa dobrze określona, ell niezależny od reprezentanta i ograniczony przez normę Df(p); FA-11::cor:quotient-open11 daje izomorfizm E/K na Y, składanie z odwrotnością zapewnia ciągłość lambda, surjekcja zapewnia jednoznaczność. Przypadki K={0}, Y={0} ujęte. Nie wnioskuje się o istnieniu gładkiej parametryzacji. |

Nowe wprowadzenie bez etykiety, w. 236–252: metryczna regularność ma poprawnie określony p, otoczenia V,W, dodatnią stałą i wszystkie kwantyfikatory. Definicja odległości do zbioru z inf pustego zbioru oraz typ prawego operatora odwrotnego poprawne. R3/S3 PASS, pierwsza stabilizacja wraz z nową teorią.

## Jednorazowa rewalidacja delty z AM2-26
Nie ponawiano rachunków historycznych przykładów ani całych dowodów, a sprawdzono przeniesione sformułowania, konteksty i zmienione zastosowania.
| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| rtpc:def:constrained-extremum | PASS | PASS | E,Y,U,f,G,M ustalone dla sekcji, ścisłość ma właściwy kwantyfikator i wyłączenie p; przypadek izolowanego p obejmuje definicja. |
| rtpc:def:split-regular-equality | PASS | PASS | Rozdzielenie surjekcji i rozszczepienia, domknięte dopełnienie, topologiczna suma prosta; skończony Y i surjektywność w akapicie o dopełnieniu jawne. |
| rtpc:prop:equality-chart | PASS | PASS | K,L Banacha, T|L bijekcja, FA-11::cor:bounded-inverse11 daje ograniczoną odwrotność; H na otwartym zbiorze produktu, thm:implicit15 ma właściwe hipotezy i regularność s, wykres i ciągła odwrotność przez P_K, krzywe do E. |
| rtpc:thm:lagrange-split | PASS | PASS | Złożenie na otwartym A, prop:extremum15 ma właściwy przypadek min/max, Dsigma inkluzja, ograniczona odwrotność T|L oraz TR=I, jednoznaczność i niezależność dopełnienia. Lagrangian stacjonarny na E, nie tylko K. |
| rtpc:cor:lagrange-finite | PASS | PASS | def:gradient14 stosowalne w rzeczywistej przestrzeni Hilberta R^n, rząd m daje surjekcję, m=0 ujęte, rozróżnienie funkcjonału ell i wektora lambda. |
| rtpc:ex:singular-constraint | PASS | PASS | Przejęty przykład zachowuje dane i rachunek; zmieniony wniosek nie sugeruje konieczności rozszczepienia. |
| rtpc:thm:constrained-second-split | PASS | PASS | Kontekst M przywrócony, sigma klasy C2 na K, prop:second-chain15 daje właściwe typy i zanikanie składnika stacjonarnego, prop:extremum15 zapewnia c/4; oszacowanie sigma daje c/16, ciągła odwrotność lokalizuje punkty M, K={0} i maksimum ujęte. |

Nienumerowane fragmenty przejęte: dopełnialność przy skończonym Y (AM2-01::ma2:thm:finite zapewnia oszacowanie współrzędnych; rzut RT oraz oba składniki, przypadek Y={0}), konwencja funkcji Lagrange'a, uwaga o skończenie wymiarowym K (dokładnie argument z dowodu rtpc:cor:finite-dimensional-minimum), kontrprzykład dodatniej określoności bez jednostajności (lokalny ex:positive-hessian15 ma zgodne dane i wynik, U=E i dopełnienie jawne). R3/S3 PASS. Nie powtarzano zaakceptowanych obliczeń AM2-26/RTPC-18. Delta 7/7 oznaczonych jednostek oraz właściwych wprowadzeń odebrana, nie wymaga następnych stabilizacji bez nowych istotnych zmian.

## Stan
Pierwsza stabilizacja dwóch nowych twierdzeń i definicji metrycznej regularności: PASS. Brak nowej koniecznej poprawki. Druga stabilizacja i sceptyczny odbiór wyłącznie nowej teorii otwarte. Rewalidacja delty AM2 zakończona lokalnie. Brak aktywacji, formalizacji E3/DG-01, produkcyjnego resolvera, CI/PDF. Globalny S i kwerenda pozostałych luk pozostają otwarte. Nie powtarzać wcześniejszych siedmiu sekcji.
