# LIE-20 — drugi odczyt stabilizacyjny, z poprawkami lokalnymi (09.12.2026)

Właściciel LIE-owner. Wejście 07134a2859e018491ccb0571179d0ccdd07ca9d6, poprawka 8f9015878b7cfed610d29c049a7998cc482b426b, aktualny blob 874dc9a53b47c5ff7da00e20798862e61823222a. Odczyt 33 grup teorii i 17 dowodów. Dwie lokalne korekty S3, bez zmian tez i zasadniczych rachunków: w Whiteheadzie II jawne I_M=id_M przed jądrem operatora i kwantyfikacja m,x; w lemacie nilpotentności operatorów dołączonych jawne I=id_gL, D^0 oraz pierścień End_L(g_L)[[t]] ze zmienną centralną przed szeregiem. Porównanie całych plików: zmieniono wyłącznie wiersze 357, 578, liczba wierszy niezmieniona. Ponieważ są to uzupełnienia semantyczne w nowej teorii, zachowujemy ostrożnie 0/2 dla dwóch dotkniętych jednostek; nie zerujemy pozostałych odczytów.

## Jednostki formalne

| Jednostka i zakres | Sprawdzenie | R3 | S3 | Czyste odczyty |
|---|---|---|---|---|
| lie:def:abelian-extension, w. 15–27 | Działanie w definicji jest ustalone; warunek zgodności dotyczy całej e i M, nie wyłącznie przekroju. | PASS | PASS | 2/2 |
| lie:prop:extension-action, w. 31–53 | Różnica podniesień leży w abelowym jądrze; Jacobi w postaci [[u,v],i(m)] dowodzi zgodności z komutatorem. | PASS | PASS | 2/2 |
| lie:def:extension-equivalence-splitting, w. 55–60 | Równoważność zachowuje jądro i iloraz punktowo; rozszczepienie dotyczy homomorfizmu, nie dowolnej mapy liniowej. | PASS | PASS | 2/2 |
| lie:prop:extension-linear-section, w. 64–79 | Wybór podniesień bazy daje p s=id, T_s bijektywne z dokładności; różnica s'-s ma jednoznaczny obraz odwrotny. | PASS | PASS | 2/2 |
| lie:prop:extension-cocycle, w. 85–134 | p([s(x),s(y)]−s([x,y]))=0; naprzemienność także w char. 2; cykliczna suma daje znaki CE +−+ i −+−; zmiana przekroju +d¹b. | PASS | PASS | 2/2 |
| lie:prop:extension-from-cocycle, w. 136–165 | Dla trzech współrzędnych M człony z m,n,l kasują się przez tożsamość działania; pozostałe są d²omega, druga współrzędna przez Jacobi. | PASS | PASS | 2/2 |
| lie:thm:abelian-extension-classification, w. 167–198 | Równoważność nie zmienia klasy; eta=omega+d¹b daje mapę e_eta→e_omega z +b; korekta s−i b daje rozszczepienie. Reprezentanci indeksowani zbiorem kocykli. | PASS | PASS | 2/2 |
| lie:def:abelian-semidirect-product, w. 200–207 | omega=0 i ustalone działanie; nawias zgodny z konwencją ideału po lewej. | PASS | PASS | 2/2 |
| lie:cor:extension-split-central, w. 209–215 | Centralność to dokładnie trywialne działanie; rozszczepione rozszerzenie centralne ma nawias sumy prostej. | PASS | PASS | 2/2 |
| lie:lem:casimir-two-cocycle, w. 223–283 | Podstawienie (v_i,x,y) do d²omega: znak przy omega([x,v_i],y) dodatni, przy omega([y,v_i],x) ujemny. Niezmienniczość tensora kasuje oba człony. | PASS | PASS | 2/2 |
| lie:thm:whitehead-two, w. 285–406 | Trywialny moduł: kappa(D[x,y],z)=kappa([Dx,y]+[x,Dy],z), b=−kappa(a,·). Ślad Casimira równy dim l>0; niezerowość skalaru w char. 0. Projekcje modułów i eliminacja Gaussa poprawne. I_M przed użyciem wymagał korekty. | PASS | defekt; naprawiono | 0/2 |
| lie:cor:whitehead-one-descent, w. 408–416 | f_L([u,v])=u·f_L(v)−v·f_L(u), Whitehead I nad L; skończony układ dla m daje rozwiązanie nad K. | PASS | PASS | 2/2 |
| lie:lem:radical-solvable-quotient, w. 422–433 | q(r) rozwiązalny, przeciwobraz radykału ilorazu rozwiązalny z lematu o rozszerzeniu; obie inkluzje. | PASS | PASS | 2/2 |
| lie:lem:abelian-ideal-in-radical, w. 435–448 | Ostatni niezerowy wyraz szeregu pochodnego r jest ideałem g, nie tylko r, z Jacobiego. | PASS | PASS | 2/2 |
| lie:def:levi-subalgebra, w. 450–458 | Równoważność dopełnienia wektorowego z bijektywnością rzutu ograniczonego do s; półprostota dziedziczona z ilorazu. | PASS | PASS | 2/2 |
| lie:thm:levi-decomposition, w. 462–510 | Indukcja zmniejsza wymiar; H² na półprostej sbar i abelowym a, uzyskany przekrój jest iniektywny; suma i przecięcie sprawdzone niezależnie. | PASS | PASS | 2/2 |
| lie:prop:levi-semidirect-product, w. 512–546 | D_vD_w−D_wD_v=D_[v,w], wzór na nawias przeniesiony przez T; nawiasy mieszane we właściwej kolejności. | PASS | PASS | 2/2 |
| lie:lem:levi-nilpotent-operators, w. 558–609 | Formalny E(t) i E(−t) odwrotne przez dwumian; podobieństwo nad L[[t]], stałość lambda_i(E(t)y) przez brak dzielników zera; iloczyn d macierzy ściśle górnotrójkątnych zerowy. Doprecyzowano I,D^0 i pierścień szeregów. | PASS | defekt; naprawiono | 0/2 |
| lie:lem:nilpotent-derivation-exp, w. 611–634 | Skończony exp(D) exp(−D)=I, grupowanie według j+l daje regułę derywacji; człony od N znikają. | PASS | PASS | 2/2 |
| lie:lem:levi-exp-product, w. 636–703 | N=1 osobno; skończony log przez formalny iloraz h/(1+X); W=P'P⁻¹ w l[t]; równanie dla F i rekurencja u, p(ad_Z) odwracalny; indukcja używa tylko Z_i dla i<j. Naprawione wcześniej konteksty exp przed tezą i w N[u,t] zachowane. | PASS | PASS | 2/2 |
| lie:thm:levi-malcev-conjugacy, w. 705–765 | Indukcyjne sprzężenie podnosi się przez q(n), obrazy Levi przez q są Levi. Różnica t2−t1 to 1-kocykl; Whitehead I i Weyl dają m w [s1',a], exp(ad_−m)t1=t2. Algebra niepustych iloczynów ad(n) nilpotentna; pojedynczy exp przez lemat. | PASS | PASS | 2/2 |

## Tekst ciągły

| Grupa | Sprawdzenie | R3 | S3 | Czyste odczyty |
|---|---|---|---|---|
| 1.1, w. 5–14 | Założenia dwóch sekcji ustalają K,g,M i działanie; abelowa struktura M osobna. | PASS | PASS | 2/2 |
| 1.2, w. 28–30 | i(M) ideał i iloraz; i⁻¹ na obrazie jednoznaczny. | PASS | PASS | 2/2 |
| 1.3, w. 61–63 | Równoważność zachowuje rozszczepienie w obie strony. | PASS | PASS | 2/2 |
| 2.1, w. 81–84 | Różniczki, stopnie i identyfikacje CE zgodne z LIE-19. | PASS | PASS | 2/2 |
| 2.2, w. 216–218 | Przypadki zerowe oraz granica klasyfikacji abelowej. | PASS | PASS | 2/2 |
| 3.1, w. 219–222 | Zmiana zakresu na char. 0, półprostotę i skończone wymiary, wyjątek w lemacie Casimira. | PASS | PASS | 2/2 |
| 4.1, w. 418–421 | Dowolna skończenie wymiarowa g, r=rad(g), iloraz półprosty. | PASS | PASS | 2/2 |
| 4.2, w. 459–461 | Rzut na iloraz i jądro ograniczenia s∩r; równoważność. | PASS | PASS | 2/2 |
| 4.3, w. 547–553 | Iloczyn półprosty; s ideałem iff komutuje z r. | PASS | PASS | 2/2 |
| 5.1, w. 554–557 | Ad_z określony przed użyciem; formalny eksponent dopiero po uzasadnieniu. | PASS | PASS | 2/2 |
| 5.2, w. 766–768 | Sprzężoność nie oznacza dosłownej jednoznaczności. | PASS | PASS | 2/2 |
| 6.1, w. 768–807 | H² i H¹ dotyczą różnych przeszkód; zmiana założeń przed schematami jawna; brak nieuprawnionego zanikania. | PASS | PASS | 2/2 |

## Wynik

Pierwsza i druga czysta stabilizacja zachowane dla 31/33 grup oraz 15/17 dowodów. R3 33/33 bez defektu, S3 31/33 czyste w bieżącym odczycie, dwa defekty poprawione. Zmienione dwie jednostki wymagają dwóch odrębnych czystych odczytów po ostatniej poprawce; pozostałego zakresu nie powtarzać. Formalny DK-01, sceptyczny odbiór i E3/DG-01 otwarte. 23 etykiety, 51/51 różnych celów odsyłaczy źródłowo, zbilansowane środowiska; 4/4 zależności zgodne (LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-03 62c47b460862349d6fae32fa07697839883cb791, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b). Brak P2, globalnego resolvera, CI/PDF, aktywacji i zmian rejestrów; pełny skan historii Git pozostaje otwarty. Integracja LIE-18–19 niezależna.

Następnie pierwszy czysty odczyt dwóch zmienionych jednostek, drugi odrębny odczyt tego samego zakresu, później sceptyczny odbiór całości.
