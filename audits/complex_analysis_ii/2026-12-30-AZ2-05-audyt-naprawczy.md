# AZ2-05 — pełny audyt naprawczy

Data 30.12.2026. Właściciel AZ2-owner, wyłączny przydział: `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex`, niniejszy raport i plan AZ II. Baza odczytu `323b84f5370426926867507d3e089cb7d06b949b`, uzgodniony rodzic `36efb887f664d711eef1d3006193a31a90ee0a10`. Wejście `bb689f48091563105df56880d259a7350bce22f0` (805 wierszy), wyjście `0c817026b234395735a4f06ea8599bae62ea9964` (1024 wiersze).

## Pokrycie i naprawy

Odczyt wszystkich 5 sekcji, 5 definicji, 5 stwierdzeń, 1 twierdzenia, 7 dowodów, 3 przykładów oraz tekstu ciągłego, wraz z wprowadzeniem i końcowym rozgraniczeniem zakresu. Poniżej zakresy semantyczne odczytu (etykiety w przestrzeni `az2:`).

| Jednostka / zakres | Stwierdzone braki, rozliczenie |
|---|---|
| `sec:canonical-bundle`, wprowadzenie i `def:tangent-complex-structure`, dowód | Uściślono dziedziny zmian map, transport mnożenia zespolonego i zgodność przez różniczkę. |
| `def:holomorphic-line-bundle-local`, tekst przed i po | Sprawdzono kontrakt trywializacji i odwrotność; uzasadniono holomorficzność jawnych zmian dwóch zmiennych przez lokalne szeregi potęgowe. |
| `prop:canonical-bundle` i dowód | Doprecyzowano trywializacje, oba warunki zgodności na potrójnych przecięciach, aksjomaty topologii, otwartość dziedzin trywializacji, ciągłość rzutowania, Hausdorffa i przeliczalną bazę. |
| `sec:types-differentials`, `def:form-types`, `prop:type-decomposition`, dowód i Wirtinger | Sprawdzono typy i znaki, rozpisano oba rachunki dla J, gładkość składowych z jednoznacznego zapisu lokalnego. |
| `def:holomorphic-meromorphic-differential` i tekst za nią | Wskazano pokrycie mapami, charakterystykę lokalną, konstrukcję rozszerzenia rodziny na wszystkie mapy i zgodność przez regułę łańcuchową. |
| `prop:differential-order-closed` i dowód, rzędy i różniczka funkcji | Uzasadniono otwartość i domkniętość zbioru zerowych kiełków przez zasadę identyczności; sprawdzono ujemne rzędy, zamkniętość po złożeniu współczynnika z mapą i zgodność meromorficznych pochodnych. Wskazano wcześniejszą definicję ciała funkcji. |
| `sec:periods`, definicja całki, `def:period-primitive` | Rozpisano pokrycie przedziału, podział, zmianę parametru z warunkiem kawałkami gładkiej drogi, stałe odcinki i sklejanie. |
| `thm:holomorphic-primitive-periods` i dowód, konstrukcja całkowa | Uzasadniono równoważność dwóch rzeczywistych warunków na okresy i holomorficzną pierwotną. Dodano lokalny wzór różnicy wartości na wypukłej mapie; sprawdzono jednospójność i stałą addytywną. |
| `prop:homology-period-map` i dowód, okresy zwartej powierzchni | Uściślono hipotezy porównania gładkich i ciągłych łańcuchów, rozkład na części rzeczywiste, znaki brzegu sympleksu podziału, niezależność klasy i przejście współczynników. Rozpisano oba kierunki zanikania okresów na bazie i przypadek g=0. |
| `sec:residues`, lokalne residuum | Sprawdzono mały okrąg, współczynnik Laurenta oraz przesłankę homologiczną dowodu ALG-04: homotopia przez niezerowe mnożniki do dodatniego okręgu w jednej przekłutej mapie. Nie przeniesiono definicji ani twierdzenia właściciela. |
| `prop:pullback-residue-order` i dowód, przypadki zerowy/stały | Rozpisano meromorficzność złożenia nad biegunem, stopień lokalny, lokalnie jednostajną zbieżność rozwinięcia, jednoznaczność wykładnika -1 i niezmienniczość residuum. |
| Globalna suma residuów, różniczka logarytmiczna i zasada argumentu | Zweryfikowano hipotezy twierdzenia ALG-04, skończoność zer i biegunów, poprawne zastosowanie do df/f; przypadek funkcji stałej niezerowej i wyłączenie identycznie zerowej. |
| `ex:sphere-differentials` | Rozpisano zmianę mapy, globalność różniczki, oba bieguny dz/z, residua oraz oszacowanie Liouville'a. |
| `ex:torus-periods` | Rozpisano zmiany lokalnych podniesień, sklejanie i lokalne cofnięcie, rachunek całki kawałkami i holomorficzny iloraz; wniosek o wymiarze 1. |
| `ex:hyperelliptic-differentials` | Uściślono P, Q, dane, zgodność na części afinicznej, obie parzystości, obliczenie wykładnika i usunięcie bieguna nad nieskończonością; liniowa niezależność z wielomianu. |

Bez nowych formalnych wyników, przykładów ani nowych właścicieli. Wszystkie 20 etykiet zachowane; bez zmian tez i danych. ALG-04 zachowuje własność twierdzenia o sumie residuów; aktualny formalny odbiór tego właściciela jest nadal otwarty (ta sama blokada co w raporcie przygotowawczym).

## Rachunki (jednorazowa kontrola na zgodnych danych)

- Sfera: z=w^(-1), dz=-w^(-2) dw, residuum 0, rząd -2; dz/z=-dw/w, residua 1 oraz -1. Liouville: f(z)=-z^(-2)g(1/z), więc f jest ograniczona i dąży do zera.
- Torus: współczynnik 1, pochodna podniesienia t↦tλ_j+μ jest λ_j; suma przyrostów daje dokładnie λ_j. Nieznikająca θ daje holomorficzny iloraz, stały na zwartym torusie.
- Model hipereliptyczny: 2w dw=P'(z)dz; przy prostym pierwiastku P' nie znika. Po zmianie z=u^(-1), w=v u^(-m), wykładnik m-j-2 jest nieujemny dla j≤g-1=m-2. Dla parzystego n współczynnik v jest niezerowy nad u=0; dla nieparzystego n po podstawieniu 2v dv=(Q+uQ')du mianownik ma wartość 1. Niezależność g form wynika z zerowania wielomianu na otwartym kole. Nie twierdzimy jeszcze, że wymiar wynosi g w ogólności.
- Dodatkowy test symboliczny: sfera 5/5, wykładnik cofnięcia 492/492 par (e=1..12, j=-20..20), dla n=3..100 obie parzystości i wszystkie przewidziane j — bez błędów. Test pomocniczy, nie zastępuje dowodu. Dalsze audyty nie mają powtarzać zgodnych rachunków bez konkretnej przyczyny.

## Zależności i statyka

- ALG-04: `35888fbcc5b7415a0c06d763b76573ee37be49d3` — zgodny z przygotowaniem.
- AZ1-02: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` — zgodny z przygotowaniem.
- AZ1-05: `6222a5802e34522ed653c221130382be4ec78243` — zgodny z przygotowaniem.
- AZ1-06: `eab47f367439aabfbadbf3b7351e2b7886b2ed31` — zgodny z przygotowaniem.
- AZ1-10: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` — zgodny z przygotowaniem.
- AZ1-13: `94b44aa8876513d99ccc90cfa6c2c690ad460a47` — zgodny z przygotowaniem.
- AZ1-15: `3069de24d94968db4b7f016c192c1badbea7f516` — zgodny z przygotowaniem.
- AZ2-01: `e792f462da2ac7adbf29e8196e36826fc8cae4a3` — zgodny z przygotowaniem.
- AZ2-02: `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` — zgodny z przygotowaniem.
- AZ2-04: `ed05976fdabbfd842228586c1fa5730edad4fbf7` — zgodny z przygotowaniem.
- TOP-03: `0d9e32a21c87f5f4e3d8f76cef84a17d073f427b` — zgodny z przygotowaniem.
- TOP-05: `48b0cbe63af983517b750df1fcc5d74f3963be95` — zgodny z przygotowaniem.
- TOP-09: `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` — zgodny z przygotowaniem.
- TOP-31: `a75ae46e624483e0dc596c4b51207bfda0f510ef` — zgodny z przygotowaniem.

14/14 blobów zgodnych. W stosunku do ostatniego commitu AZ2-05 przybyło 47 równoległych commitów (218 ścieżek w porównaniu); bez kolizji z planem i źródłami AZ II, standardami, narzędziami oraz bezpośrednimi zależnościami. 44/44 rekordów 11 aktywnych właścicieli po zmianie rejestrów identyczne; pozycje książek właścicieli identyczne, brak AZ II w katalogu. Po odczycie dodatkowy commit TD4 (4 ścieżki) bez kolizji.

- `catalog/books.json`: `2b57b51af9e067e7d1f5a79ae473c4a8e70ca57e`
- `catalog/audit_registry.json`: `477f14adee99f1215ed986f1af8e563e90a053a7`
- `catalog/example_detail_audit.json`: `84a69de7dd98280cc87e02a452e2946653de9087`
- `catalog/global_detail_audit.json`: `59f83dd03d77bc6afd0bfde178b68f4ab1bcd05b`
- `catalog/global_library_inventory.json`: `4b89b305deb33720b3b1fe70eedf8fb9f2e2c476`

- 20/20 unikalnych etykiet, identyczny zestaw, 38/38 kwalifikowanych wystąpień (35 celów), każde wskazuje dokładnie jedną etykietę u właściwego właściciela. Nie ma lokalnych odsyłaczy.
- Parser lexical-0.2: 43 segmenty, pełna rekonstrukcja 41894/41894 znaków, 0 diagnostyk, self-test 21/21. Użyto funkcji scan na dokładnym źródle szkicu; nie jest to CLI aktywnego rozdziału ani formalna mapa pokrycia.
- Terminologia: 1 plik, 0 naruszeń; kontrola „mapa” 0 naruszeń, self-test PASS. Izolowany skan standardów matematycznych z pustym zbiorem akceptacji: 0 kandydatów; self-test PASS.
- Nie wykonano formalnego CI/PDF, nie uruchamiano wykonawczego resolvera; brak zmian w AZ2-01–04, katalogu, rejestrach i narzędziach.

Audyt naprawczy całego rozdziału zakończony. Nie nadano formalnych statusów ani E3/DG-01/S3/R3; oddzielne odczyty pozostają do wykonania.

**Następnie:** jeden wspólny E3/DG-01 AZ2-05 na blobie `0c817026b234395735a4f06ea8599bae62ea9964`; osobno raportować oba wyniki.
