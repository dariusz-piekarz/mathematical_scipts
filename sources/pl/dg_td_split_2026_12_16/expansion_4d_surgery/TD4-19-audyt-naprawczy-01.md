# TD4-19 — pojedynczy audyt naprawczy, część 1 (20.12.2026)

Baza odczytu `9de99385ba1dd09c3143f7259a39c4ec4835a164`, baza integracji `4321b480bc0d0e8f5fd82bd4d60062839da8277b`.
Blob przed `0a455c20e201abd2ddcd53147c35cc1e60e0f070`, po `09f3eee7799b86b261952f82fb554bc38240fff8`.

Zakres: sekcje 1–6 (wstęp, rozkład, diagram kropkowany, domknięcie, ruchy, Heegaard, definicja i Euler trisekcji). Odczyt wszystkich 25 jednostek, 14 dowodów i jednego przykładu w tym zakresie; sekcje 7–10 i ich 12 jednostek pozostają do drugiej partii tego samego audytu.

| Etykieta | Odczyt / korekta |
|---|---|
| `def:td4-handle-decomposition` | Precyzyjny typ zanurzenia jako dyfeomorfizmu na obraz; orientacje stóp i indeksy 0–4. |
| `thm:td4-one-extrema` | Graf spójny dzięki łączności części przyczepianych dla i≥2; drzewo, 0/1 i dualizacja. Uzupełniono argument wspólnego poziomu uchwytów tego samego indeksu. |
| `def:td4-one-handlebody` | Rozłączne stopy sumy wzdłuż brzegu, konwencja a=0, orientacje. |
| `st:td4-handlebody-boundary` | Typ bryły i brzeg; wyjaśniono model CW dla rozmaitości z brzegiem przez homotopijną niezmienniczość sklejenia, bez stosowania wprost wyniku o zamkniętej M. |
| `def:td4-dotted-kirby` | Trywialny U, ramowania całkowite L, kropki nie są zerami uchwytowymi. |
| `st:td4-carved-disk` | Model wycięcia dysków równoległych do brzegu, poprzeczność dysków do S³, E×S¹ i zerowe nachylenie długości. |
| `thm:td4-kirby-realization` | Zachowano transport pogrubień; dopisano lokalny dowód zastąpienia torusa w ∂V_a, aby nie rozszerzać bez uzasadnienia twierdzenia GW-22 o brzegu kuli. |
| `thm:td4-laudenbach-poenaru` | Wejście zewnętrzne (Laudenbach–Poénaru). Znak orientacji i niezależność identyfikacji θ. |
| `thm:td4-kirby-closing` | Odwrócenie górnego bloku, sklejenie φ, ψ; wzór f=ψ⁻¹φ, identyczność na W; ranga H₁ przez MV. |
| `cor:td4-kirby-complete-data` | Realizacja i rozpoznanie brzegu Y_c, nie wniosek z samej homologii. |
| `st:td4-kirby-basic-invariants` | Formuła Eulera i van Kampen; jawne przeniesienie L_j do ∂V_a, wybór drogi i normalne domknięcie relatorów. |
| `ex:td4-kirby-cancelling-pair` | Kropka i meridian Hopfa: geometryczne jedno przecięcie; a=b=1,c=0; χ=2, π₁=1, rozpoznanie z pary znoszącej. |
| `def:td4-two-equivalences` | Dwie różne relacje: dyfeomorfizm brzegu i rozmaitości zamkniętej. |
| `st:td4-kirby-slides` | Przesunięcia równych indeksów i przeniesienie wszystkich późniejszych danych; nie mylić z samym działaniem na abelianizacji. |
| `st:td4-kirby-cancellations` | Wymiary sfer sumują się do 3, jedno przecięcie geometryczne w pasie i przeniesienie danych. |
| `st:td4-kirby-zero-stabilization` | Odseparowany 0: Y_{c+1}, S²×D² i para 2/3. Jawne uporządkowanie nowego 2 na końcu bloku i znoszącego 3 na początku. |
| `st:td4-kirby-blowup-boundary-only` | Odseparowany ±1 zachowuje Y_c, ale χ rośnie o 1; zgodny zakres GW-25. |
| `thm:td4-cerf` | Zewnętrzne twierdzenie Cerfa w wersji uchwytowej; doprecyzowano brak oznaczeń końcowego dyfeomorfizmu i wskazano potwierdzony adres notatek. |
| `def:td4-handlebody3` | Model trójwymiarowej bryły i powierzchni rodzaju g, χ=1−g. |
| `def:td4-cut-system` | Dyski schludnie zanurzone (poprzeczność), krzywe proste zamknięte, g=0. |
| `st:td4-cut-reconstruction` | Orientacja oznaczonego brzegu i produktu; odwrócenie rozkładu, rdzenie i współrdzenie, Smale jako wejście do jedyności domknięcia kulą. |
| `def:td4-heegaard-diagram` | Jawnie użyto Σ i −Σ dla dwóch zorientowanych brył, sklejenie antyorientacyjne. |
| `st:td4-heegaard-rank` | Van Kampen dla 2/3 i ograniczenie rangi H₁(Y_k), k≤g. |
| `def:td4-trisection` | Orientowalność powierzchni centralnej, cykliczny porządek sektorów; zgodna definicja MSZ 1.1. |
| `thm:td4-trisection-euler` | Włączenia i wyłączenia dla zgodnych triangulacji, χ=2+g−Σk_i; wskazano omyłkę znaków w uw. 3.12 MSZ v1. |

## Weryfikacja wejść
- Laudenbach–Poénaru, *A note on 4-dimensional handlebodies*, DOI:10.24033/bsmf.1741; również Moussard, arXiv:2412.10210.
- S. Fushida-Hardy, notatki z wykładu C. Manolescu, https://web.stanford.edu/~cm5/4Mnotes.pdf, tw. 2.7.1 oraz 2.7.2; Cerf, nie klasyczna równoważność chirurgii brzegu.
- S. Smale, *Diffeomorphisms of the 2-sphere*, Proc. AMS 10 (1959), 621–626.
- Meier–Schirmer–Zupan, arXiv:1507.06561v1, definicja 1.1 i uwaga 3.12. W tej ostatniej autorzy zapisali wzór z odwróconymi znakami g i sumy k_i; niezależny dowód przez włączenia i wyłączenia daje poprawny wzór.
- 13 przypiętych źródeł: SHA zgodne; sprawdzono 15 różnych celów kwalifikowanych, w tym aktualne przyporządkowanie przez catalog/books.json i prefiksy resolvera (DG, GW, TOP). Równoległe zmiany AZ/HA nie kolidują z zakresem TD4.
- Wszystkie 48 etykiet zachowane w tej samej kolejności, 50/50 lokalnych i 18/18 kwalifikowanych odsyłaczy źródłowo; nawiasy i środowiska zbilansowane. Sekcje 7–10 są bajtowo niezmienione. Cały rozdział: 2072 wierszy, 37 jednostek, 18 dowodów, 4 przykłady.

Bez formalnego E3/DG-01 i R3/S3, aktywacji ani produkcyjnego CI/PDF/resolvera. Następnie część 2 tego samego audytu: sekcje 7–10.
