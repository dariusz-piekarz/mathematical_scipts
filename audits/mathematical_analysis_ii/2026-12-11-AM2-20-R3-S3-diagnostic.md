# AM2-20 — diagnostyka R3/S3 (11.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Trzecia i ostatnia część partii 5/10. Pełny odczyt 1–994 (wiersz 995 pusty) na e9097483286b85b63367e55b081ff9da1b5991e3; blob fc5e8de55ae8e72efedf147d38cd1b0910c34988, zgodność przed zapisem na 6d1cc119052b446b81b24678f3078fc29fa52182. Jednostki zakresowe obejmują sformułowania, dowody, tekst ciągły i podpisy; P=PASS dla osi, D=defekt, jedno zgłoszenie na wiersz z D. Listingów, rysunków i WebGL nie wykonywano. Nie jest to formalne DK-01 PASS ani ponowne DG-01/E3. Historyczny raport AM2-17-20-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md dokumentuje 13/13 dowodów i 6/6 przykładów odebranych merytorycznie; oba rejestry zgodne z tym blobem przy kontroli partii 17–20; E0, DG-01 in_progress bez zmian. Wykorzystano aktualną regułę DK-01 w AGENTS oraz standardy odczytane w ramach kampanii, bez deklarowania ponownego pełnego odczytu wszystkich dokumentów normatywnych i zależności.

Nie rozpoznano defektu R3 w tym odczycie. W szczególności sprawdzono E={0}, niezerowość składnika jednorodnego przez polaryzację, brak konieczności ciągłości D²f w kryterium wypukłości, stałe μ/2 i μ/8, zupełność oraz domkniętość C w dowodzie istnienia minimizatora. Zgłoszenia S3 obejmują m.in. jawne typy i kwantyfikatory oraz zakresy lokalne; nie otwierać ponownie historycznych odbiorów.

| Wiersze | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| 1–19 | P | P | Jednoznaczny kontekst E rzeczywista Banacha, U otwarty, f:U→R, p∈U, pochodne Frécheta. |
| 20–31 | P | D | r∈(0,∞), B_E(p,r), kwantyfikacja h∈E, \|\|h\|\|<r; globalne minimum/maksimum dla wszystkich x∈U, Df(p)∈L(E,R) i zero tego operatora. |
| 32–42 | P | D | p minimum/maksimum lokalne f, Df(p)∈L(E,R), D²f(p)∈L_s²(E;R), dla maksimum jawnie kwantyfikować h∈E. |
| 43–57 | P | D | γ:(−r/\|\|h\|\|,r/\|\|h\|\|)→R, t∈R, h∈E\{0}, granica przy t→0; o(\|t\|) w R i zero funkcjonału. |
| 58–73 | P | D | t∈R, h∈E, p+th∈U dla dostatecznie małego \|t\|, reszta o(t²) skalarna; −f:U→R. |
| 74–87 | P | D | B∈L_s²(E;R), q:E→R, h∈E, c∈(0,∞), przy nieokreśloności istnieją u,v∈E z q(u)>0>q(v); przypadek E={0} warunki ostre puste. |
| 88–105 | P | D | c,κ,r∈(0,∞), h∈E; w wariancie maksimum nierówność dla wszystkich h∈E, a konkluzja f(p+h)≤f(p)−c\|\|h\|\|²/4 na kuli; odwrotnie istnieje r>0 z B_E(p,r)⊂U i oszacowanie dla wszystkich \|\|h\|\|<r. |
| 106–138 | P | D | R:U−p→R, h,v∈E, t∈R\{0} małe, c,κ,r>0; w przypadku E={0} h=0, zero pochodnych w odpowiednich przestrzeniach. |
| 139–147 | P | D | q:E→R, q(h)=D²f(p)[h,h], x,y∈U∩V dla dowolnego otoczenia V punktu p w E. |
| 148–163 | P | D | u,v∈E\{0}, t∈R\{0}, p+tu,p+tv∈U dla małych \|t\|, oba ilorazy do R. |
| 164–187 | P | D | E rzeczywista niezerowa skończenie wymiarowa unormowana, n=dim E∈N_+, B∈L_s²(E;R), q:E→R, S⊂E, c=min_{h∈S}q(h)>0; współrzędne w R^n. |
| 188–214 | P | D | H=ℓ²(N_+,R), x=(x_n),h=(h_n)∈H, n∈N_+, f:H→R, e_n∈H standardowy wektor, x^{(n)}∈H, \|\|·\|\|₂ norma H; D²f(0)∈L_s²(H;R). |
| 215–232 | P | D | n∈N_+, E=R^n, H_f(p)∈M_n(R) symetryczna, h∈R^n jako kolumna, p∈U stacjonarny; rozróżnić formę i jej macierz. |
| 233–246 | P | D | U⊂R² otwarty, p∈U, a,b,c∈R, Δ=det H_f(p)∈R; wskazać definicję punktu siodłowego. |
| 247–267 | P | D | s,t∈R, (s,t)∈R², q:R²→R zadana macierzą H_f(p), Δ∈R; dzielenie przez a,b tylko w odpowiednich przypadkach. |
| 268–303 | P | D | Rodzina f_{a,b}:R²→R, a,b∈R, (x,y)∈R², H_{f_{a,b}}(0)=diag(a,b); rozróżnić degenerację hesjanu od klasyfikacji ekstremum. Dyskretna siatka parametrów w listingu; nie wykonywano kodu. |
| 304–325 | P | D | f_+,f_−,f_0:R²→R, x,y,t∈R, gradienty do R² i macierze Hessego do M_2(R), punkt (0,0) i zakres ścisłości minimum. |
| 326–358 | P | D | Podpis: obie funkcje R²→R z poprzedniego przykładu, obszar wykresów [−1.2,1.2]²; położenie punktu stacjonarnego. Bez wykonania rysunku. |
| 359–381 | P | D | m∈N_+, m≥2, p∈U, D^jf(p)∈L_s^j(E;R), j=1,…,m; P:E→R jednorodny stopnia m z niezerowością z polaryzacji, c>0, h∈E, kwantyfikacja w obu znakach. |
| 382–393 | P | D | R:U−p→R, r>0, h∈E, p+h∈U; oszacowanie dla wszystkich 0<\|\|h\|\|<r, oddzielnie h=0. |
| 394–405 | P | D | u,v∈E\{0}, t∈(0,∞) dostatecznie małe, p+tu,p+tv∈U; ilorazy i granice skalarne. |
| 405–425 | P | D | B∈L_s^m(E;R), P:E→R, u∈E, m nieparzyste całkowite; sfera S_E i c=min_S P w przypadku dodatnim, h∈E, dla ujemnego −P. |
| 426–466 | P | D | f:R²→R, (x,y),(a,b)∈R², kierunek (a,b)≠0, przekrój γ_{a,b}:R→R, t∈R, H_f:R²→M_2(R), krzywa x↦(x,3x²/2):R→R²; promień zależny od kierunku. |
| 467–535 | P | D | f:R²→R z poprzedniego przykładu, krzywe x↦(x,cx²,f(x,cx²)) do R³, c∈R, x w przedziale wykresu; obszary i różne skale pionowe z podpisu. Listing bez wykonania. |
| 536–550 | P | P | Definicja wypukłości ma jawne C⊂E niepuste wypukłe, f:C→R, x,y∈C, t∈[0,1] i warunki ścisłości. |
| 551–558 | P | D | Odcinek [x,y]⊂C, x,y∈C, ograniczenie f\|_[x,y] lub przekrój [0,1]→R; podać równoważność dla wszystkich odcinków. |
| 559–568 | P | D | Minimum lokalne względem C: istnieje r>0 i dla wszystkich x∈C∩B_E(p,r) nierówność f(x)≥f(p); zbiór minimizatorów {p∈C:∀y∈C f(p)≤f(y)}, może być pusty. |
| 569–584 | P | D | p,q,y∈C, t∈[0,1] (w pierwszym argumencie t∈(0,1)), z_t∈C, m∈R wspólna wartość minimum, zbieżność w E. |
| 585–598 | P | D | E i U z kontekstu, Df:U→L(E,R), w (c) różnica funkcjonałów ewaluowana na y−x∈E; dla ostrej wersji kwantyfikacja x,y∈U, x≠y. |
| 599–636 | P | D | x,y∈U, v=y−x∈E, z_t=x+tv∈U dla t∈I⊂R, φ:I→R, φ':I→R, s,t∈I, s<t; rozróżnić przypadek x=y i warunki ścisłości. |
| 637–654 | P | D | p∈U, Df(p)∈L(E,R), zero funkcjonału, minimizator globalny na U; warunki poprzedniego twierdzenia zachowane. |
| 655–667 | P | D | Df:U→L(E,R) różniczkowalna w każdym punkcie, D²f(x)∈L_s²(E;R), x∈U,h∈E; ostry warunek dla wszystkich h∈E\{0}. |
| 668–688 | P | D | I={t∈R:x+th∈U} otwarty przedział, φ:I→R, φ',φ'':I→R, h∈E, x,y∈U; przypadek h=0, odcinek [0,1] w I. |
| 689–703 | P | D | f:R²→R, q:R→R, s∈R, (x,y)∈R², H_f:R²→M_2(R); nierówności dla dwóch punktów i t∈(0,1). |
| 704–718 | P | P | Definicja silnej wypukłości w ustalonym kontekście rzeczywistym, C niepusty wypukły, μ>0, f:C→R, wszystkie x,y∈C,t∈[0,1]. |
| 719–732 | P | D | E rzeczywista Hilberta, g:C→R, μ>0, x,y∈C,t∈[0,1], norma pochodzi od iloczynu skalarnego; nie stosować tożsamości w dowolnej przestrzeni Banacha. |
| 733–751 | P | D | U⊂E niepusty otwarty wypukły, μ∈(0,∞), f:U→R różniczkowalna w sensie Frécheta, Df:U→L(E,R); w dodatkowym kryterium D²f(x)∈L_s²(E;R). |
| 752–759 | P | D | x,y∈U, v=y−x∈E, t∈(0,1), granica t↓0; jawny kwantyfikator par w obu implikacjach. |
| 760–784 | P | D | I⊂R otwarty przedział, φ,ψ:I→R, s,t∈I z s<t, v∈E\{0}, μ>0, t∈[0,1] w nierówności wypukłości; przypadek x=y. |
| 785–813 | P | D | x∈U,h∈E\{0}, t>0 małe, D(Df)(x)∈L(E,L(E,R)), ewaluacja na h∈E; przy implikacji odwrotnej φ,ψ:I→R, s∈I, t∈[0,1], x,y∈U. |
| 814–824 | P | P | Pełna dziedzina E rzeczywista Banacha, f:E→R różniczkowalna i μ-silnie wypukła; jednoznaczne minimum, stacjonarność i oszacowanie dla każdego y∈E. |
| 825–836 | P | D | x=0_E, y∈E, r=\|\|y\|\|≥0, a=\|\|Df(0)\|\|≥0, m=inf_E f∈R; norma funkcjonału Df(0). |
| 836–862 | P | D | (x_n)∈E^{N_+}, n,k,N∈N_+, ε>0, p∈E, granica w E, m∈R; zastosowanie ciągłości f w p, oszacowanie dla wszystkich y∈E. |
| 863–875 | P | D | Kontrprzykład f:(0,1)→R, E=R, μ=2, x∈(0,1), n∈N_+, n≥2; infimum na (0,1) nieosiągnięte. |
| 876–895 | P | D | C⊂E domknięty w normie, U⊂E otwarty wypukły, μ>0, p∈C, Df(p)∈L(E,R); minimalność na C, jawny typ nierówności wariacyjnej. |
| 896–923 | P | D | x_0,y∈C (oszacowanie także na U), m=inf_C f∈R, (x_n)∈C^{N_+}, n,k∈N_+, p,q∈C, granica w E; jawna górna granica m≤f(x_0), by wykluczyć +∞. |
| 924–939 | P | D | p,y∈C, t∈(0,1], iloraz skalarny i granica jednostronna, Df(p)∈L(E,R); w kierunku odwrotnym dla wszystkich y∈C. |
| 940–953 | P | D | f:R→R, C=[0,∞)⊂R, p=0, y∈C, Df(0):R→R i jego reprezentacja f'(0)=2. |
| 954–964 | P | D | H rzeczywista Hilberta, A∈L(H,H) samosprzężony, b∈H, μ>0, f:H→R, x∈H. |
| 964–994 | P | D | x,h,k∈H, Df(x)∈L(H,R), D(Df)(x)∈L(H,L(H,R)), D²f(x)∈L_s²(H;R), p∈H, h→0, h≠0 w ilorazie, operatorowe normy A i Df; na końcu h=Ap−b∈H. |

## Liczniki

AM2-20: 50 jednostek, 46 zgłoszeń (46 tylko S3, 0 R3+S3). Partia 17–20 łącznie: 207 jednostek, 197 zgłoszeń (194 tylko S3, 3 R3+S3). Kampania łącznie: 593 jednostek, 542 zgłoszeń (534 tylko S3, 8 R3+S3); diagnostyka 20/40, naprawy 0/542, lokalna rewalidacja 0/542. Partia 5/10 zakończona diagnostycznie. Następnie AM2-21–24. Bez zmian TeX, nowych przykładów, nowych statusów audytowych, CI/PDF/WebGL.
