# LIE-20 — pierwszy lokalny czysty odczyt po drugiej stabilizacji (09.12.2026)

Właściciel LIE-owner. Źródło drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex, blob 874dc9a53b47c5ff7da00e20798862e61823222a, po korektach 8f9015878b7cfed610d29c049a7998cc482b426b. Raport bazowy 78e7caee78e81092b90cd31b978a553f0b0c6d8d (blob 4c1f9bda1e848478b9f700b07ec3c76fb268acf9). Nowy odczyt obejmuje wyłącznie dwie jednostki zmienione w drugiej stabilizacji. Pozostałe 31 grup i 15 dowodów zachowują 2/2; nie powtarzano ich odczytów.

## Odczyt lokalny

| Jednostka | R3 | S3 | Dowód | Czyste odczyty |
|---|---|---|---|---|
| lie:thm:whitehead-two, w. 285–406 | PASS | PASS | PASS | 1/2 |
| lie:lem:levi-nilpotent-operators, w. 558–609 | PASS | PASS | PASS | 1/2 |

### Whitehead II
- R3: skończoność wymiarów g i M, półprostota i charakterystyka zero wystarczają; przypadki zerowe jawne. W kroku trywialnym tożsamość cykliczna kocyklu i niezmienniczość formy Killinga dają D[x,y]=[Dx,y]+[x,Dy]; wewnętrzność derywacji daje b(x)=−κ(a,x), a znak d¹b(x,y)=−b([x,y]) jest zgodny z LIE-19.
- W przypadku nieprzywiedlnym nietrywialnym: dopełnienie jądra reprezentacji jest komutującym ideałem półprostym, niezerowym; ograniczenie reprezentacji wierne. Forma na sumie jest niezdegenerowana, a baza sprzężona respektuje rozkład. Operator Casimira komutuje z reprezentacją; jego niezerowa przestrzeń własna jest podmodułem, zatem całym M. Ślad C_B=c dim M=dim l jest niezerowy w K; zastosowanie d¹b₀=cω i dzielenie przez c uzasadnione. 
- Weyl daje skończoną sumę modułów nieprzywiedlnych. Projekcje i zanurzenia są homomorfizmami modułów, więc przenoszą kocykle i kobrzegi. Krok zejścia nie wymaga, aby M pozostał nieprzywiedlny po rozszerzeniu: rozpatruje dowolny moduł nad L; niezdegenerowana forma Killinga pozostaje niezdegenerowana. Układ liniowy w bazach nad K rozwiązywalny nad L jest rozwiązywalny nad K przez eliminację Gaussa.
- S3: I_M=id_M określone przed ker(C_B−cI_M), zmienne m i x mają jawne zakresy. Pozostałe oznaczenia, działania i lokalne zmiany ciała określone; sprawdzono hipotezy cytowanych wyników LIE-03, LIE-11 i znaki CE w szkicu LIE-19. Bez nowych usterek.

### Nilpotentność operatorów dołączonych
- R3: kontekst sekcji ustala skończenie wymiarową g, ciało charakterystyki zero i radykał r. Jacobi daje ideałowość [g,r]; dla d=0 teza bezpośrednia. Po rozszerzeniu do domknięcia algebraicznego r_L pozostaje rozwiązalnym ideałem, bez potrzeby twierdzenia o równości z radykałem. Twierdzenie Liego ma wszystkie hipotezy.
- Formalny E(t) ma odwrotność E(−t) przez mnożenie szeregów, a reguła iterowanej derywacji daje zachowanie nawiasu współczynnikowo. D(r_L)⊂r_L, więc podobieństwo ad_{E(t)y}=E(t)ad_y E(−t) zachodzi w macierzach nad L[[t]]. Wielomian charakterystyczny nie zależy od t. Dla każdego ustalonego i podstawienie X=λ_i(E(t)y) daje iloczyn w dziedzinie całkowitości L[[t]], zatem jeden czynnik jest zerowy i szereg λ_i(E(t)y) jest stały. Współczynnik t daje λ_i([x,y])=0. Wspólna ścisła trójkątność daje zerowy iloczyn d operatorów, a rozszerzenie skalarów jest wierne. Dolny szereg centralny n znika najpóźniej w stopniu d+1.
- S3: I=id_{g_L}, D⁰=I i pierścień End_L(g_L)[[t]] ze zmienną centralną zdefiniowane przed E(t). L[[t]], funkcjonały diagonalne, zakresy i,j,k i rozszerzenia współczynnikowe mają jawne konteksty. Sprawdzono indeksowanie szeregu centralnego oraz hipotezy flagi z LIE-02. Bez nowych usterek.

Nie wprowadzono poprawek. Odczyt jest czysty i odrębny od raportu drugiej stabilizacji.

## Stan łączny
Pierwsza czysta stabilizacja 33/33 grup i 17/17 dowodów; druga 31/33 grup i 15/17 dowodów. R3 i S3 mają pełne pokrycie pierwszego czystego odczytu. Formalny DK-01, sceptyczny odbiór i E3/DG-01 nadal otwarte. Kontrola statyczna PASS: 23 unikalne etykiety, 51/51 różnych celów odsyłaczy źródłowo, zbilansowane środowiska. Zależności 4/4 zgodne: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c; LIE-03 62c47b460862349d6fae32fa07697839883cb791; LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994; LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b. Bez zmian TeX, rejestrów i formalnych awansów; nie uruchamiano CI/PDF/P2 ani globalnego resolvera. Pełny skan historii Git pozostaje otwarty. Integracja LIE-18–19 niezależna.

Następnie drugi odrębny czysty odczyt tylko tych dwóch jednostek, a później sceptyczny odbiór wszystkich 33 grup i 17 dowodów.
