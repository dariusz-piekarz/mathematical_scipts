# DK-01 — przekazanie napraw DA-05–08

Punkt kontrolny ITER6: 978f70dcb3a4e004b715cdbb2c610e2ae91692e1, identyczny z poprzednim punktem kontrolnym. Porównanie z drzewem fb2017881a6010ee04288c0e7e64eb06ffd395cf:

| Rozdział | Blob |
|---|---|
| DA-05 | 2260abeb4b78e216e70a178743204965bd02cc3a |
| DA-06 | dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a |
| DA-07 | 6f566dc4cdb5943e4199c7575a29ed6a5ef679ed |
| DA-08 | 177f830939264ee79f6dbcace3767b20d3b170c9 |

Źródła zgodne z raportami diagnostycznymi. Naprawy przypisane właścicielowi DA w planie lokalnym. Jest to instrukcja napraw, nie wykonana edycja ani nowy odbiór. Uwzględnić obie pełne listy usterek w raportach statement-scan i full-text-scan, nie tylko poniższe wyróżnione pozycje.

## DA-05 — kontekst różniczkowych równań liniowych

1. aa:def:pv-fundamental: ustalić n∈N dodatnie, ciało różniczkowe (K,D), rozszerzenie (L,D_L), działanie D na kolumnach i macierzach przez działanie na wpisach. Oddzielić niewiadomą kolumnę y∈L^n od macierzy fundamentalnej Y∈GL_n(L). Nie zmieniać etykiet. W aa:def:pv-extension określić K-algebrę różniczkową przez zgodność derywacji ze strukturalnym odwzorowaniem K→R; wykorzystać wcześniejszą definicję, jeżeli istnieje.
2. aa:st:pv-abel-determinant i aa:prz:pv-companion: jawne rozszerzenie różniczkowe L/K oraz zakres n, kolumny i wpisy macierzy towarzyszącej; nie powtarzać hipotez, które już obowiązują jednoznacznie w sekcji.
3. aa:uw:pv-existence-cited: niezależne zmienne formalne X_ij, 1≤i,j≤n. Derywacja rozszerza D na pierścień wielomianowy przez przypisanie DX_ij=(AX)_ij, następnie na lokalizację względem det X. Nie sugerować, że sama prostota różniczkowa dowodzi całego twierdzenia PV; zachować wskazanie cytowanego kroku o dziedzinie i stałych.
4. aa:tw:pv-correspondence: dla podgrupy H określić E^H={a∈E: dla każdego σ∈H, σ(a)=a}, domkniętość w topologii Zariskiego w reprezentacji G⊂GL_n(C); rozróżnić ciało punktów stałych działania grupy od ciała stałych derywacji.
5. aa:def:pv-liouvillian: skończona wieża podciał różniczkowych L, r∈N_0, θ_j∈K_j, 1≤j≤r. W aa:tw:pv-liouvillian-criterion wskazać rozszerzenie liouvillowskie zawierające niezerowe rozwiązanie oraz r∈K^alg z jedynym przedłużeniem D. Przywołując klasyczne twierdzenie nie rozszerzać samowolnie jego tezy poza przyjęte hipotezy o stałych.
6. Przykłady grupy cyklicznej i harmonicznej: D=d/dx na C(x), m dodatnie całkowite w przypadku cyklicznym, t w algebraicznym rozszerzeniu albo w ustalonym wspólnym ciele zarodków. W dowodzie o macierzach automorfizmów jawne działanie σ na wpisach. W dowodzie dotyczącym Airy'ego określić ciało szeregów Puiseux i formalną derywację; sprzężone gałęzie spełniają Riccatiego przez jednoznaczność rozszerzenia derywacji. Nie powielać cytowanych głębokich wyników bez potrzeby.

## DA-06 — model obliczeń i symbole

1. aa:def:hermite-rational: f∈C(x), wynik w postaci f=R'+S z R,S∈C(x), S właściwa funkcja wymierna z co najwyżej prostymi biegunami skończonymi; jawnie uwzględnić S=0. Rozróżnić dane wejściowe od wybranego reprezentanta R (można dodać stałą). Zachować model efektywny z aa:def:effective-constants; nie wprowadzać tezy o algorytmie na dowolnych niesprecyzowanych liczbach zespolonych.
2. aa:tw:rothstein-trager: z formalna zmienna nad C, wypadkowa względem x, wynik w C[z]; konwencja dla zerowego licznika i mianownika stałego. 
3. aa:tw:risch-polynomial-h-algorithm: z=x−a w dowodzie, b_j∈C, sumowanie po skończonych biegunach s; wskazać, że współczynniki części głównej mogą być zerowe.
4. aa:lem:kovacic-riccati: w kierunku wprost z niezerowy element lokalnego ciała zarodków lub rozszerzenia różniczkowego C(x); w kierunku odwrotnym r∈L i z∈M^× przy L/K, M/L rozszerzeniach różniczkowych, D przedłużona, r=z'/z. Nie utożsamiać niezerowego elementu pola z funkcją nieposiadającą żadnych zer na globalnym obszarze.
5. aa:tw:kovacic-polynomial-rational-decision: [x^j]P jako współczynnik wielomianu dla j∈N_0, ω=Σ_{j=0}^d a_j x^j, a_j∈C, n∈N_0, pusta suma dla n=0 i konwencja stopnia zera. Zachować rozróżnienie testu pierwszej gałęzi od pełnego algorytmu.

## DA-07 — lokalne rozwinięcia i parametry

1. aa:def:kov-rational-laurent: j∈Z, a∈C. Współczynnik przy (x−a)^j w lokalnym rozwinięciu zdefiniować przed pierwszym użyciem; pp_a:C(x)→C(x) oznacza część główną, pp_∞:C(x)→C[x] część wielomianową. Derywacja D=d/dx w całym rozdziale, jednoznaczne konwencje dla nieobecnych współczynników i zera.
2. aa:lem:kov-rational-local-candidates: a∈C, r∈C(x) rozwiązanie, k∈N dodatni; dla nieparzystego k≥3 lista jest pusta. W dowodzie z=x−a i zakres j w rekurencji współczynników. Efektywność względna wobec modelu z aa:def:effective-constants.
3. aa:st:kov-rational-P-equation: b∈C, P∈C[x] niezerowy; aa:lem:kov-rational-normal-form: S jest zbiorem skończonych biegunów q; R_a i R w C(x), pusta suma R=0. W kontroli nieskończoności ρ∈C, n∈N_0 i P unormowany; jawne oznaczenia części wielomianowej.
4. aa:tw:kov-rational-complete-algorithm: po wybraniu efektywnego ciała F⊂C parametryzować rozwiązania P=P_0+Σt_jQ_j przez t∈C^k; L_a:C^k→C, L_a(t)=P(a), H∈F[t_1,...,t_k]. Parametry siatki należą do F. Zachować przypadek k=0 i S=∅. Wyjaśnić, że identyczna zerowość wielomianu parametrów jest odrębnym pojęciem od jego znikania w jednym punkcie.
5. Przykład wysokiego bieguna: u jest kandydatem na część główną, m połową rzędu bieguna q; zachować wcześniejsze rachunki. Nie ponawiać ich bez zmiany danych.

## DA-08 — priorytet matematyczny: stopień rozszerzenia

1. aa:lem:kov2-trace-discriminant: obecne sformułowanie o dwóch różnych sprzężonych rozwiązaniach nie implikuje [K(r):K]=2. Poprawić hipotezę: K=C(x) z D=d/dx (lub jawne wcześniejsze ustalenie), r∈K^alg, [K(r):K]=2, r spełnia Riccatiego, drugi element jest obrazem r przez nietrywialny K-automorfizm K(r). Wtedy φ, Δ i iloczyn należą do K; niekwadratowość wynika z nierozkładalności wielomianu minimalnego.
2. aa:lem:kov2-trace-equation: nie przenosić automatycznie hipotezy ścisłego stopnia 2 na każdą sumę dwóch różnych rozwiązań. Dla r_1,r_2 we wspólnym rozszerzeniu różniczkowym i φ=r_1+r_2∈K bezpośrednio Dφ=2q−φ²+2r_1r_2, więc Δ=(r_1−r_2)²=4q−2Dφ−φ²; różniczkowanie różnicy daje DΔ=−2φΔ. To uzasadnia równanie śladu niezależnie od stopnia. W kierunku odwrotnym δ∈K^alg, δ²=Δ, D jedyne przedłużenie; dla Δ≠0 r_±∈K(δ). Oddzielić Δ=0, niezerowy kwadrat i niekwadrat. Nie wymagać niekwadratowości w samym równaniu śladu.
3. aa:lem:kov2-symmetric-square: wspólne rozszerzenie różniczkowe L/K, z_1,z_2∈L; v=z_1z_2∈L. Dla v≠0 φ∈L, równanie śladu zachodzi w L, bez twierdzenia, że φ musi należeć do K.
4. aa:tw:kov2-algorithm: V jako afiniczny zbiór wektorów współczynników unormowanych P stopnia n, utożsamiony z wielomianami. P=P_0+Σ t_jP_j, P_j∈F[x] dla efektywnego F⊂C, t_j∈C. H_P∈C(x), symboliczna zależność H(t)∈F(x)[t_1,...,t_k], a siatka {0,1,2}^k sprawdza jego identyczną zerowość. Kwadratowość niezerowych H_P jest stała w danej kombinacji przez stosunek będący niezerową stałą zespoloną. Nie wprowadzać dodatkowego wymagania jednoznaczności P.
5. Przykłady: r_± w K(√x); w rozwiązaniach lokalnych wszystkie potęgi ułamkowe ze zgodnej gałęzi logarytmu w ustalonym punkcie regularności. Związek z grupą Galois: wybrać zanurzenie K(r_+)→E^alg nad K przed utworzeniem E(r_+); przedłużona derywacja jest zgodna z zanurzeniem przez jednoznaczność.

## Rewalidacja

DA-05 wpływa na DA-06–09 i DA-15; DA-06 na DA-07–09; DA-07 na DA-08–09; DA-08 na DA-09. To lista kandydatów do kontroli konkretnych użyć, nie automatycznego otwarcia wszystkich jednostek. Dla istotnych korekt teoria 2+1, przykłady 1+1; dla korekt bez zmiany znaczenia udokumentować porównanie. Zachować historyczne dowody, etykiety, rachunki oraz rozdzielenie wyników udowodnionych i cytowanych. Nie nadawać DK-01 PASS przed potwierdzeniem pełnego pokrycia. Nie zmieniano TeX, rejestrów i planu właściciela, nie zlecano CI, nie scalano gałęzi.
