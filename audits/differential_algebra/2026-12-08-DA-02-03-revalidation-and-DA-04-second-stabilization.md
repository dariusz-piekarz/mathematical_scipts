# DA-02–03 — rewalidacja; DA-04 — drugi odczyt stabilizacyjny

Stan odczytu d08f49cb69f49815bd7da77fc61171d8c75aed2c; naprawy df2037d946f10a082de2318197b7d52ec44736c3; gałąź da-r3-s3-01-04-repair-20261208. Bloby po naprawach: 01: 514cb2133ee72baa5a64d9fa89b1173a8512949a; 02: d6e54d234be6b40d971b64cdc09662ce69fe6ed6; 03: 0c384503e9fa064088a23385c84a22a188a3118b; 04: b9becc9072d02e0b0c46b2510b1955f412fc8df1. Odczytano AGENTS, DK-01, plan i rejestry. Na ITER6 w stanie d1fd1e5d73a435a36b2ecceb5f10a0c699421a70 bloby DA-01–04: 01: 88b323410312d10d60d9fd39bf99ce2b6f4002b7; 02: 70b4f9096006590df3196ad5151792cabf5f5bb6; 03: 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f; 04: bf0dd0d54eb63cb980365a2e8722c443555b3d1b. Nie zmieniano ITER6.

## DA-02 — drugi czysty odczyt pięciu jednostek teorii

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| da:thm:differential-ideal-quotient | PASS lokalny | PASS lokalny | D na ilorazie, jedyność, rzutowanie, ideał jądra |
| da:def:differential-polynomial | PASS lokalny | PASS lokalny | unia pierścieni, niezależne zmienne, skończony nośnik |
| da:thm:differential-polynomial-universal | PASS lokalny | PASS lokalny | formalne pochodne, zgodność phi_N i D_A, jedyność |
| tekst o rzędzie, stopniu i separancie | PASS lokalny | PASS lokalny | P niestały, r=0, stopień, separant w określonym pierścieniu |
| da:st:differential-evaluation-kernel | PASS lokalny | PASS lokalny | pierwszość, właściwe jądro, obie inkluzje V_L |

5/5 bez zmian na blobie d6e54d234be6b40d971b64cdc09662ce69fe6ed6, tym samym lokalnie 13/13 teorii po drugiej stabilizacji. Odczytano również da:ex:linear-differential-equation; bez zmian, zachowano historyczne rachunki, bez formalnego awansu 1+1.

## DA-03 — rewalidacja pięciu jednostek

| Jednostka | R3 | S3 | Ustalenie |
|---|---|---|---|
| aa:def:liouville-form | PASS lokalny | PASS lokalny | n nieujemne całkowite, kwantyfikacja v,u_j,c_j |
| aa:def:liouville-polynomial-part i uzasadnienie | PASS lokalny | PASS lokalny | przestrzeń funkcji właściwych i zera, bezpośrednio jednoznaczność i F-liniowość |
| aa:lem:liouville-polynomial-parts | PASS lokalny | defekt | przy h=0 lub p=1 wyrażenie (Dp)/p-dh może być zerowe; doprecyzowano zgodnie z definicją funkcji właściwej |
| aa:lem:liouville-log-descent | PASS lokalny | PASS lokalny | m=0 (P∈F), m=1, m≥2 i sprzeczność z brakiem nowych stałych |
| aa:tw:liouville-elementary-integration | PASS lokalny | PASS lokalny | indukcja malejąca j∈{1,...,r}, n=0 i r=0, generatory, stałe |

4/5 bez zmian, jedna korekta terminologiczno-semantyczna bez zmiany matematyki i sformułowania lematu. Drugi czysty odczyt czterech jednostek i potwierdzenie korekty lematu pozostają otwarte.

## DA-04 — drugi odczyt teorii

Odczyt całego pliku 1068 wierszy na blobie b5079b888914b4526208b5773de6aba908306255. Zależności DA-01 i DA-03: algebraiczne przedłużenie, ślad i norma, kryterium wykładnicze stałych, definicja elementarności, postać Liouville'a, części wielomianowe. Warunki stosowania zgodne; w szczególności nie utożsamiamy całej pochodnej logarytmicznej z jej częścią wielomianową. Dalsza kontrola zależnych rozdziałów i pełnego resolvera pozostaje otwarta.

| Jednostka | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | ciało, D, f, motywacja |
| lokalna interpretacja | PASS lokalny | PASS lokalny | regularny punkt wzoru i wieża bez nowych stałych |
| aa:def:hyperexponential | PASS lokalny | PASS lokalny | t niezerowe, L/F, dodatkowe założenia |
| aa:lem:exp-polynomial-constant-field | PASS lokalny | defekt | zerowa pochodna logarytmiczna u stałego też dopuszczona, część wielomianowa zero |
| aa:uw:hyperexponential-obstructions | PASS lokalny | PASS lokalny | h=0, h=1/x, przypadek algebraiczny |
| aa:tw:hyperexponential-criterion | PASS lokalny | defekt | N,j jawnie, tylko części wielomianowe pochodnych logarytmicznych |
| aa:tw:laurent-hyperexp-criterion | PASS lokalny | defekt | części wielomianowe, przestępność odwrotnego generatora nad bazą i to samo ciało stałych |
| aa:lem:simple-pole-obstruction | PASS lokalny | PASS lokalny | h regularne, s z biegunem prostym, dwa przypadki r |
| aa:lem:polynomial-degree-obstruction | PASS lokalny | PASS lokalny | brak biegunów, h niestałe, s≠0, stopnie |
| aa:uw:pole-obstruction-edge | PASS lokalny | PASS lokalny | konieczność regularności h |
| aa:tw:gaussian-nonelementary | PASS lokalny | PASS lokalny | przestępność t, stałe, s=1, h=-2x |
| aa:tw:sine-integral-nonelementary | PASS lokalny | PASS lokalny | zarodki, t=e^{ix}, Laurent i biegun prosty |
| aa:tw:logarithmic-integral-nonelementary | PASS lokalny | PASS lokalny | t=e^x, biegun prosty, podstawienie x=e^u |
| wstęp eliptyczny | PASS lokalny | PASS lokalny | algebraiczność y, Dt/t w bazie, ograniczenie kryterium |
| aa:lem:elliptic-charts | defekt szczegółowości | defekt | dowód zanurzenia K w lokalnych ciałach zarodków we wszystkich trzech przypadkach; niezerowość obrazów |
| aa:lem:elliptic-no-poles | PASS lokalny | PASS lokalny | obie karty, inwolucja, rzędy, A i B |
| aa:lem:elliptic-regular-form | PASS lokalny | PASS lokalny | formy w trzech lokalnych współrzędnych |
| aa:tw:elliptic-integral-nonelementary | PASS lokalny | defekt | P i z jawnie, typ g, N=0 zakończony sprzecznością, zakres nu,j |
| aa:uw:elliptic-residue-warning | PASS lokalny | defekt | odwołanie do oznaczeń dowodu, nie sformułowania |
| podsumowanie | PASS lokalny | PASS lokalny | dwa mechanizmy nieelementarności |

14/20 teorii bez zmian, 6/20 naprawione (13 zamian). Pięć przykładów odczytano kontekstowo: hyperexp-positive-controls, gaussian-erf-value, sine-integral-dirichlet, li-ei-definitions, rational-primitive; bez nowych zmian i bez odrębnego odbioru 1+1. Nie powtarzano historycznych rachunków. Zachowano dokładne sekwencje etykiet, środowisk i odsyłaczy w DA-03–04.

Pozostaje rewalidacja DA-03 i sześciu jednostek DA-04, sceptyczny odbiór oraz uzgodnienie zależności dalszych rozdziałów i odbiór przykładów. Bez formalnego DK-01/E3/DG-01, CI/PDF, aktualizacji manifestu/rejestrów i scalenia. DA-13 pozostaje odroczony.
