# RRZ 01–34 — niezależny globalny audyt notacji (S)
Zakres: 34 finalne pliki RRZ-01.tex–RRZ-34.tex, 24305 wierszy w migawce początkowej. Audyt przekrojowy: konwencje, typy, pierwsze wprowadzenia, odsyłacze i składnia całek; nie powtarza audytów matematycznych poszczególnych twierdzeń. Źródła niezmienione.

## Wynik i minimalne poprawki
Wynik: PASS po drobnej unifikacji. Nie wykryto nowej sprzeczności konwencji znaków w mechanice, wariacji, Greenie, stabilności ani błędach dyskretnych. Zalecane poniższe zmiany przed składem końcowym:

1. RRZ-01:30–34: ogólną konwencję normy doprecyzować: „na R^n i C^n norma euklidesowa, na macierzach i odwzorowaniach liniowych odpowiadająca norma operatorowa, chyba że podano inną”; iloczyn skalarny liniowy w drugim argumencie **jeżeli przestrzeń jest wyposażona w iloczyn skalarny** (nie dowolna zespolona przestrzeń Banacha z RRZ-11). W tym samym akapicie warto wprowadzić C^k(D;E) dla funkcji o wartościach w E i AC([a,b];E) dla funkcji bezwzględnie ciągłych (o ile użyto w tej klasie).
2. RRZ-06:31–32 definiuje kulę z indeksem B_r(y); RRZ-22:20–21 przechodzi na B(p,r). Obie notacje są jawnie wprowadzone, zatem nie jest to błąd; dla jednorodności najkrócej na początku RRZ-06 dodać równość B_r(y)=B(y,r) i analogicznie dla domknięcia, zamiast wymieniać kilkadziesiąt poprawnych wystąpień.
3. RRZ-07:280–285: matematycznie słuszne rozróżnienie konkretnej funkcji w `\mathcal L^1` od klas a.e. w L^p. Dodać krótkie przypomnienie „w L^p utożsamiamy natomiast funkcje równe prawie wszędzie” (wykorzystanie w RRZ-18–20).
4. RRZ-10:30–39: przy pierwszym użyciu jawnie dopisać `\mathcal L(E,F)` jako przestrzeń ograniczonych odwzorowań liniowych E→F z normą operatorową; w wymiarze skończonym wszystkie liniowe są ograniczone. Potrzebne również w RRZ-11 i przy 1054 (operator do C¹).
5. RRZ-12:423,509,511,696,724; RRZ-14:516,519,532,559,569,582,594,609,614,636: zastąpić `\Re`, `\Im` (frakturowe symbole LaTeX) przez dominującą konwencję `\operatorname{Re}`, `\operatorname{Im}` używaną w RRZ-22,28,30,33. Zmiana czysto notacyjna, bez tykania treści matematycznej.
6. RRZ-21:27–38: czytelny most z notacją RRZ-10: w autonomicznym przypadku `\Phi_t(p)=\Phi(t,0,p)` w notacji przepływu nieautonomicznego, ogólniej ewolucja od s do t to `\Phi_{t-s}(p)` w dziedzinie. Odróżnić od macierzowego `\Phi(t,s)` w RRZ-13–18; w liniowym przypadku `\Phi(t,s,p)=\Phi(t,s)p` przy świadomie przeciążonym symbolu. Nie nakazuję zmiany dobrze wprowadzonych konwencji.
7. RRZ-19:730: `y\in C^1` uzupełnić jako `y\in C^1([a,b];\C)`; AC wyjaśniono w nawiasie, więc nie jest niezdefiniowany, ale globalna konwencja z pkt 1 ujednolici zapis. W RRZ-19:47 `w\,\mathrm d\lambda_1` dobrze opisano jako miarę z gęstością; można nazwać ją `\nu` (\(\nu(E)=\int_Ew\,\mathrm d\lambda_1\)) dla odróżnienia miary od różniczki; nie jest to konieczne.
8. RRZ-29:247–251: jawny odsyłacz do definicji RRZ-21 dla dziedziny przepływu `\mathcal D` i przekrojów `D_t` (dotychczas (D_t) wyjaśnione w poprzednim rozdziale, lecz warto przypomnieć przy pierwszym użyciu tutaj).
9. RRZ-32:39,46; RRZ-33:180,235,254; RRZ-34:14,21,97,253: w zapisach przestrzeni funkcji zastąpić separator przecinek przez średnik: C^k([a,b];R^n) itp., zgodnie z konwencją pozostałych 31 rozdziałów. Nie zmieniać przecinków będących częścią dziedziny. Zmiana czysto typograficzna.
10. RRZ-33:14, RRZ-10:1054: zapis `\R^{n\times n}` nie kłóci się z wcześniej używanym M_n(R) (RRZ-12:18–20), ale można zgodnie z notacją macierzy kwadratowych zastąpić przez M_n(R); alternatywnie dopisać w RRZ-12 równoważność zapisów.

## Kontrola całek i odsyłaczy (mechaniczna + weryfikacja miejsc kontekstowych)
- 512 wystąpień operatora \int (wliczając rozwinięcia wielokrotnych całek), wszystkie mają granice lub zbiór całkowania. Flagi heurystyczne przy całkach zagnieżdżonych (RRZ-09:33,154,223,442,449,512,991,1004,1183; RRZ-10:403; RRZ-13:428,430; RRZ-15:206; RRZ-19:261,632) oraz całkach z macierzami (RRZ-14:134,444, RRZ-18:131) wynikają z podziału tokenów i nie są pominięciem różniczki. RRZ-04:473 całka po krzywej \int_\gamma\omega ma podany obszar/1-formę i jest od razu rozwinięta na [0,2π] z dt w 474.
- W całkach Lebesgue'a/Bochnera miarą jest jawnie \lambda_1, w całce powierzchniowej RRZ-26 \lambda_2, w objętości RRZ-29 \lambda_{2n}. Szczególnie sprawdzono RRZ-01,07,08,09,11,13,14,19,20. RRZ-07:729–734 i RRZ-14:629–642 jawnie przechodzą pomiędzy równymi całkami Lebesgue'a i właściwymi/niewłaściwymi Riemanna. RRZ-09:1315–1321 zachowuje d\lambda_1 dla współczynników jedynie całkowalnych; G nadal stosuje Riemanna dla ciągłego 1/ω. RRZ-11:50–76 oznacza Bochnera osobnym (B), z jawnie wypisaną miarą; pozostałe całki Riemanna są poprawne. Nie znaleziono pominiętej miary w tych miejscach.
- 461 etykiet \label, 532 wewnętrzne \ref/\eqref/\pageref: 0 powielonych etykiet, 0 nierozpoznanych celów. 115 użyć \atlasref, 86 unikalnych celów, wszystkie w formacie MODUŁ::etykieta. To nie jest niezależna weryfikacja istnienia celów poza tomem (od tego osobny resolver), jedynie składnia i czytelność.
- Konwencja liniowości iloczynu skalarnego w drugim argumencie zgodna z RRZ-18:94–105 i RRZ-19:49–55, 567–569, 631–634. Wrońskian RRZ-15/16/18/19 zgodny: W(u,v)=uv'−u'v; skok jądra dla działania −(py')' jest −1/p. W mechanice RRZ-29 i RRZ-33 identyczne J=[0 I;-I 0], znak pola J∇H oraz p′=−H_q. Defekt RRZ-30–32 zapisano „dokładne minus dyskretne”, a błąd globalny „dyskretne minus dokładne”, z poprawnym znakiem w rekurencjach. RRZ-34 różnica U−u oraz operator −δ² nie zmieniają tej konwencji.

## Przekrojowe rozliczenie rozdziałów
01: główne konwencje, Riemann/Lebesgue, identyczność, typy; pkt 1.
02: I,J i składowe dziedziny, orientacja kwadratur; bez zmiany.
03: czynnik całkujący, funkcje p,q oraz Riccati; bez zmiany.
04: x jako zmienna niezależna, forma, całka po krzywej prawidłowo rozwinięta; bez zmiany.
05: p=y′ dla równania niejawnego, parametry i całki właściwe/niewłaściwe; bez zmiany.
06: kule i indeksy Picarda, norma supremum; pkt 2.
07: miara i konkretne reprezentanty funkcji całkowalnych, opóźnienie i Osgood; pkt 3.
08: przedłużanie, końce maksymalne, pomiary całek w przypadku a.e.; bez zmiany. A_K,B_K mają lokalny skrót A,B od 978.
09: całki w obu kierunkach, konwencja D^+ względem cytowanego oznaczenia, Bihari i L¹; bez zmiany.
10: ewolucja czasowa Φ(t,s,z), operatory i normy funkcyjne; pkt 4,6.
11: przestrzeń Banacha, (B) i dλ_1, odróżnienie normy; pkt 1,4.
12: M_n(K), I_n, widmo, rzeczywiste i zespolone wektory; pkt 5,10.
13: Φ(t,s), X(t), szereg macierzowy, Riemann i Lebesgue dla A całkowalnego; pkt 6.
14: wariacja stałych, Laplace na półosi, zapis części rzeczywistej; pkt 5.
15: y^(0), n, Wrońskian, zmiana zmiennej; bez zmiany.
16: zmienna x, przesunięcie t=x−a, wykładniki i rekurencje; bez zmiany.
17: T, monodromia i logarytm macierzy, przepływ z czasem rzeczywistym; bez zmiany.
18: warunki brzegowe, sprzężenie D*, normy/iloczyn i znak Greena; bez zmiany.
19: w jako waga, λ jako parametr, λ_1 jako miara — dobrze rozróżnione; pkt 7.
20: A,B dane brzegowe, S(s) strzelanie, X/X_0 i AC/L²; bez zmiany poza pkt 1.
21: Φ(t,p), Φ_t oraz D_t, α/ω-granice w U; pkt 6.
22: znak widma, normy kul, formy P,Q; pkt 2.
23: V i pochodna wzdłuż pola, K_c, M; bez zmiany.
24: E^s/E^u, P^s/P^u, X_γ, lokalny i zmodyfikowany przepływ; bez zmiany.
25: E^s/E^c/E^u oraz zgodne rzuty górnoindeksowe, odmienny dobór wag X_α/X_β wyraźnie opisany względem RRZ-24; bez zmiany.
26: indeks, orientacja i przekrój, integralne wzory Gaussa/Greena, λ_2; bez zmiany.
27: Σ, E, ℓ, Π, DP i wariacja zgodne; bez zmiany.
28: μ, λ=a+iω, radialna pochodna i c(μ), normal form, symbol Re; bez zmiany.
29: q oznacza konfigurację, z=(q,p) pełny stan, H, J; pkt 8.
30: h,N,t_j,Y_j, defekt i przeciwna orientacja błędu; bez zmiany.
31: k_i (wartości pola, nie przyrosty), c=A1, R_h i φ_h, estymator i jego znak; bez zmiany.
32: ρ,σ i normalizacja α_k=1, znak defektu, Kronecker; pkt 9.
33: równanie testowe z, R oraz P_z, J i inwariant oscylatora; pkt 9,10.
34: L_h z ujemną różnicą drugą, U−u, kolokacja, funkcje klas C^k; pkt 9.

Końcowy audyt nie powtarza wcześniejszych kontroli M1/M2 i DG-01; po wykonaniu poprawek wystarczy sprawdzenie delty notacji oraz resolver/skład.


---

# RRZ 01–34 — rewalidacja delty notacji
Porównanie `global-before/RRZ-01.tex`–`RRZ-34.tex` z aktualnymi wersjami. Przejrzano różnice (30 zmienionych rozdziałów, 840 wierszy wspólnego diffu); nie ponawiano odczytów matematycznych niezmienionych bloków. Źródła nieedytowane.

## Wynik
PASS po jednym drobnym uzupełnieniu typograficznym: **RRZ-34, w.14** pozostało `C([a,b],\\R)`, zamienić przecinek na średnik (`C([a,b];\\R)`) jak w pozostałych zmienionych wystąpieniach. To jedyne wykryte pozostałe wystąpienie niejednolitego separatora w skanie C^k o wartościach w typowych przestrzeniach R/C/K. Nie jest błędem matematycznym.

- RRZ-01, w.30–39: ogólna konwencja normy wektorowej/operatorowej, iloczyn skalarny warunkowy i liniowy w drugim argumencie, C^k i AC dobrze rozróżnione; domknięte przedziały z pochodnymi jednostronnymi. Niewielka opcjonalna uwaga językowa: C^k(D;E) odnosi się do dziedzin, na których różniczkowanie ma sens (otwartych albo przedziałów z określoną konwencją końców); zapis obecny nie wywołuje sprzeczności.
- RRZ-06 w.31–32: aliasy kul poprawne.
- RRZ-07 w.280–285: konkretne funkcje L^1 skryptowe vs klasy L^p poprawnie odróżnione.
- RRZ-10 w.29–39: definicja przestrzeni L(E,F) i operatorowa norma poprawna, choć dla większej czytelności definicję można przenieść z nawiasu do osobnego zdania przed pierwszym użyciem.
- RRZ-12 i 14: wszystkie dawne wystąpienia Re/Im zastąpione operatorname{Re}/operatorname{Im}; tożsamość M_n(K)=K^{n×n} poprawna.
- RRZ-19 w.730: pełny typ C^1([a,b];C) i AC([a,b];C) poprawny; miara ważona z w dλ_1 pozostaje dobrze wprowadzona.
- RRZ-21 w.38: most między Φ(t,s,p), Φ_{t-s}(p) i macierzą Φ(t,s) poprawny. Opcjonalnie zastąpić opisowe nazwy rozdziałów dokładnymi ref do etykiet rozdziałów, lecz wszystkie obiekty są rozpoznawalne.
- RRZ-29 w.251: definicja przekroju D_t z odsyłaczem do definicji przepływu poprawna.
- RRZ-32,33,34: średnik w C^k jednolity we wszystkich zmienionych wystąpieniach; wyjątek w.14 RRZ-34 wyżej.
- RRZ-22 w.305 i 24 w.46: jawne usamodzielnienie spektralnego rozkładu oraz lematu odcinającego bez hipotezy hiperboliczności poprawne, zgodne z użyciem w RRZ-25.
- RRZ-26 w.529: doprecyzowanie globalnej płaskiej postaci Jordana–Schoenfliesa poprawne, syntaktycznie prawidłowy atlasref; faktyczne rozpoznanie celu zewnętrznego należy do resolvera.
- RRZ-31 w.100: stałe przedłużenie w czasie zachowuje ciągłość i lokalną jednostajną lipschitzowskość względem stanu dla argumentu o rurze; nie musi zachowywać gładkości względem czasu, lecz późniejszy dowód rzędu zakłada gładkość osobno, więc nie ma błędu. Opcjonalnie dodać 'w tym argumencie zbieżności, nie dla oszacowań pochodnych czasowych' dla jasności.

## Kontrola mechaniczna delty
- 512 wystąpień operatora całkowania niezmienione; brak modyfikacji samych granic, zmiennych i różniczek. Nowe teksty nie zmieniają konwencji Riemann/Lebesgue/Bochner.
- 461 etykiet (zero duplikatów); 533 wewnętrzne odsyłacze (zero nierozpoznanych celów): wzrost o 1 przez definicję D_t.
- Dwa standardy zapisu Re/Im: nie pozostało ani jedno użycie LaTeX `\\Re` lub `\\Im` w aktualnych rozdziałach.
- Pozostałe delty to redakcja słownictwa; nie zmieniają typów obiektów ani wniosków. RRZ-17 w.217 ma przypadkowe powtórzenie 'bloków Jordana Jordana' (czysto językowe), a RRZ-30 w.177 lepiej 'jest odwzorowaniem zupełnej przestrzeni R^n w siebie' zamiast niezręcznego szyku. Oba bez wpływu na matematykę.

Po poprawieniu separatora i ewentualnych drobnostek redakcyjnych nie widzę potrzeby ponawiania audytu notacji.


## Domknięcie końcowe
Po odbiorze delty wprowadzono wyłącznie wskazane korekty typograficzne i językowe w RRZ-17, RRZ-24, RRZ-30, RRZ-34 oraz doprecyzowanie zakresu przedłużenia pola RRZ-31. Sprawdzenie struktury i końcowy skład pozostają osobnym odbiorem technicznym.
