# AZ1-27 — druga stabilizacja, partia 1/3

11.12.2026. Wejście dd06677ec3ac57595acb188f7ce9b36955ab7f4d, źródło 36f80c73dc9607692892084528bd825f78ac022e. Sekcje 1–3, w. 1–585, sześć dowodów. Odczyt aktualnych standardów, planu, inwentaryzacji i lokalnego kandydata. Niezależny odczyt na blobie po pierwszej stabilizacji, nie przeniesienie statusu z poprzedniej rundy.

| Jednostka | R3 | S3/DG-01 |
|---|---|---|
| Kontekst i definicje | PASS: U nie musi być spójny, granica skończona, topologia podprzestrzeni, równociągłość punktowa | PASS: metryki, typy i kolejność kwantyfikatorów; pusty K |
| Normalność a względna zwartość | PASS: wymierne koła pokrywają U; lokalna zwartość i sigma-zwartość spełniają GT-14/18; metryka ograniczona; oba kierunki, domknięcie w O(U), pusty przypadek | PASS: argument aproksymacji 1/n, skończone sieci i wspólny promień kul dla pokrycia, bez domniemanej zupełności otoczenia |
| Montel, pogrubienie i oszacowanie | PASS: infimum dla E niepustego, funkcja odległości 1-Lipschitz, dodatnie minimum od dopełnienia, osobno U=C, L zwarte, koła domknięte w U, Cauchy z n=1, odcinek w pogrubieniu | PASS: M wspólne na L, całka wzdłuż drogi z AZ1-05, ciągłość f' i Newton–Leibniz, delta dodatnia także M=0 |
| Montel, Ascoli i przekątna | PASS: K niepusty zwarty metryczny, C Banacha, punktowo względnie zwarte wartości, GT-12 dla zwartego domknięcia; rosnące indeksy, zgodność granic, Weierstrass bez wcześniejszego założenia ciągłości granicy | PASS: jawne typy i pusty K_m, wyczerpanie wszystkich zwartych, obie implikacje |
| Vitali | PASS: E ma punkt skupienia w obszarze, zbiór zgodności granic zawiera E, AZ1-09 stosuje się do f i g; dalszy podciąg sprzeczny z supremum oddalonym od zera | PASS: konstrukcja indeksów, hipoteza dziedziczona przez podciągi |
| Wniosek o zbieżności punktowej z lokalnym ograniczeniem | PASS: singletony zapewniają jednoznaczność bez spójności, holomorficzność z Montela; dowolny podciąg ma dalszy o tej samej granicy | PASS: sprzeczność z niejednostajną zbieżnością na konkretnym zwartym |
| Baire | PASS: E_m domknięte nawet przy nieprzeliczalnej F, U=sum E_m; G=sum wnętrz; V niepusty otwarty w C lokalnie zwarty Hausdorffa, dopełnienia otwarte gęste w V o pustym przecięciu; G otwarty gęsty, koła z definicji pozostają w G | PASS: nie mieszamy ograniczoności punktowej i lokalnej, ograniczenie do G z lokalnym wspólnym M |
| Wniosek o granicy punktowej | PASS: zbieżny ciąg w C ograniczony punktowo, G z poprzedniego twierdzenia, Montel/wniosek stosuje się na niespójnym G | PASS: wynik dotyczy G, nie całego U |

W tej partii nie stwierdzono nowych defektów R3/S3. Źródło pozostawiono identyczne bajtowo. Nie dodano przykładów. Sprawdzono rzeczywiste deklaracje Cauchy'ego AZ1-08 w. 496–513, zasady identyczności AZ1-09 w. 549–558, całki i oszacowania AZ1-05 w. 94–105, 182–198, Baire'a GT-14 w. 57–60, GT-18 w. 176–184 oraz GT-12 w. 430–461. Uzasadnienie odwrotnej implikacji zwartości ciągowej jest w sekcji 1, nie wymaga odsyłacza do późniejszych sekcji. Globalne przypisanie właściciela pełnej równoważności nadal otwarte.

## Kontrola statyczna zależności
19 wystąpień kwalifikowanych, 18 różnych celów w 11 rozdziałach; wszystkie deklaracje istnieją:
- chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex — 99a844b81bb8d224104e155350ca3988dcb67e85 — AZ1-01::az1:sec:domains
- chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex — 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0 — AZ1-02::az1:ch:complex-differentiability, AZ1-02::az1:thm:complex-real-differential
- chapters/pl/general_topology/18-przestrzenie-odwzorowan-i-topologia-zwarto-otwarta.tex — 763d3fc7d3cd54aebbed88657e7de20f9310ee48 — GT-18::def:topog-odwzorowania-Ck, GT-18::thm:topog-odwzorowania-zwarto-otwarta-jednostajna, GT-18::thm:topog-odwzorowania-metryka-wyczerpanie
- chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex — d65646d3192f9a5a5396e7f7d8767c84af357ffe — AZ1-11::az1:def:compact-uniform-convergence, AZ1-11::az1:thm:weierstrass-holomorphic-limit
- chapters/pl/general_topology/14-zwartosc-lokalna.tex — fc84b40531bbf07ba5348f90323e168edf2abae1 — GT-14::thm:topog-lokalna-wyczerpanie, GT-14::thm:topog-baire-lokalnie-zwarte
- chapters/pl/general_topology/12-przestrzenie-jednostajne.tex — 13597073db07742089b82ae3fc9878733dea5e88 — GT-12::lem:topog-jednostajne-zwarta-ciagowa
- chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex — 364977f823fb630b0b4527625b960e003c1d8ba8 — AZ1-08::az1:thm:cauchy-estimates, AZ1-08::az1:thm:cauchy-higher-derivatives
- chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex — 7e8832a7597bcdcaaddbc15163292db7c4708b11 — AM1-30::ma1:thm:newton-leibniz
- chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex — 6222a5802e34522ed653c221130382be4ec78243 — AZ1-05::az1:def:contour-integral, AZ1-05::az1:thm:contour-estimate
- chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex — bce44feeb5fff3640a7fc6fd72257a80d284d540 — AM2-19::ma2:thm:ascoli-compact
- chapters/pl/complex_analysis_i/09-analitycznosc.tex — a4d65eb2a4b36b2d7c34be313b291b8da818c559 — AZ1-09::az1:thm:identity-principle
Całość 1615 wierszy, 25 unikatowych etykiet, 27/27 celów lokalnych, 46 kwalifikowanych wystąpień (28 różnych celów), zgodne środowiska. Druga stabilizacja 1/3, 6/14 dowodów, 585/1615 wierszy. Pełne rundy 1/2. Bez aktywacji, wykonawczego resolvera, CI/PDF, pełnego skanu archiwów, aktualnego uzgodnienia ITER6 i formalnych awansów.

Następnie druga stabilizacja sekcji 4 — dwa dowody, niezależna kontrola R3/S3.