# HA-24 — drugi odczyt matematyczny, część 1

Blob cf7baee8bc5a0f317e4a38bbfd83c920a82ceb62 (2666 wierszy). Odczyt kontrolny przez tego samego asystenta, odrębny od pierwszego audytu; nie jest recenzją zewnętrzną. Źródło pozostawiono niezmienione.

Zakres: wprowadzenie, podsekcje 1–4, 2 definicje, 7 dowodów, oraz ponowna kontrola dwóch ostatnich poprawek przykładów.

- prop:ha-bf-diagonal: norma jest określona dzięki rekonstrukcji HA23; Tonelli stosuje się do nieujemnych składników, również gdy suma jest nieskończona.
- lem:ha-bf-test-decay: symbol theta_j ma czynnik 2^{2Lj}; po pomnożeniu przez 2^{-2Lj}|xi|^{2L} daje psi_j. Dla j≥3 wszystkie indeksy pomocnicze są dodatnie, dla j≤2 użyto ograniczoności L^r, w tym r=∞.
- prop:ha-bf-tempered-bound: F^{-1}R=F i RF=F^{-1}, stąd transpozycja symbolu m(-xi). Sprawdzono rzeczywistą punktową tożsamość symboli z HA23, rekonstrukcję po testach, rząd seminormy 2L i dobór L przy dowolnym s.
- thm:ha-bf-banach: granica po testach definiuje ciągły funkcjonał z jednolitą seminormą, granice bloków w Lp identyfikują się z blokami granicy. Skończone podciągi i następnie supremum/zbieżność monotoniczna dają pełną normę, także dla q=∞. Nie użyto nieprawdziwej gęstości L² w L∞.
- cor:ha-bf-bessel: hipotezy twierdzenia HA23 sprawdzone, indywidualne bloki w Lp wynikają z funkcji kwadratowej, p=2 z przekątnej.
- lem:ha-bf-maximal-density: skończony wybór rozłącznych kul z powiększeniem 3B; przy y∈B kula 4R wokół y zawiera 3B. Stała 4^d/t, następnie 2·4^d r·2^{r−1}/(r−1). Sprawdzono przypadki w=0 i E_t pusty lub cała przestrzeń. Tonelli w mierze o gęstości w, bez potrzeby wcześniejszej skończoności.
- thm:ha-bf-vector-maximal: dla q=p skalarna nierówność, dla q<p funkcja normująca w∈L^{(p/q)'} z normą 1, dla p<q<∞ faktoryzacja g_j^θ H^{1−θ}=|f_j| i suma g_j^p=H^p; dla q=∞ monotoniczność M. Sprawdzono wszystkie cztery przypadki, niezależność stałej od liczby bloków oraz przejście do ciągu nieskończonego.
- ex:ha-bf-shifted-partition: poprawione majorowanie ciągu jest teraz zgodne z użyciem monotoniczności i trójkąta.
- ex:ha-bf-zygmund-lacunary: ponownie sprawdzono nowy rachunek różnic rzędu k. Przy h=2^{-n}e_1/k, j≤n, argument cosinusa mieści się w [0,1] i całka daje co najmniej 1/2. Po podzieleniu przez |h|^k ogon ma ograniczenie k^k/(1−2^{-k}); dla ustalonego k dolne ograniczenie n/2 minus stała dąży do ∞. Poprawne dla k=1 i dowolnego d≥1.

W tym zakresie nie wykryto nowej luki matematycznej wymagającej zmiany. Pozostały podsekcje 5–9 w drugim odczycie, PDF aktualnego blobu oraz finalna stabilizacja. CI 46304837433: preflight, graf i testy migracji PASS; kompilacja w toku w chwili kontroli. Nie przyznano E3.
