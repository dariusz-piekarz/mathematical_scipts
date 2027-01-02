# TWZ-13 — uzupełnienia węzłów i chirurgia Dehna

Nieaktywny kandydat, blob
`1cf04b6b9707fd0f9c9eed6537bc25b11d0c93d1`.
GW-20, blob 9bb76572d3910d96b5d0c8c8adb07488091e3cc0,
linie 1–327 i 831–1428;
integrowano także GW-18 linie 890–975.
Zachowano 11 etykiet GW-20 i 2 GW-18
(def:kt-peripheral, thm:kt-peripheral-homology),
1 nowa, 10 dowodów, 6 przykładów,
2 stare TikZ. 2 przeznaczone HTML
gw_20_tubular_trefoil.html (sec:kt-peryferia,
blob be7f17b2f28dc05bac0a3288c95f580c6d781dc7)
i gw_20_dehn_slope.html (sec:kt-dehn,
blob 7fef16a65d85452c70c928d6cf7685eb68e17bb8).
Aktywny routing pozostaje bez zmian.
GW-20 ma jeszcze 13 etykiet dla TWZ14 (328–830,
1802–1840), HTML gw_20_figure_eight.html.
3 etykiety TD3 (sec:kt-linking-pairing,
sec:kt-wallace, st:kt-kirby-matrix) zachowano
w dwóch fragmentach (jedynie normalizacja końcowych pustych linii):
migration_parts/GW-20-TD3-forma-splecenia.tex
linie 1429–1649 blob 95bcc46582e8565681470086d9a2f5be66003101
oraz GW-20-TD3-dehn-wallace-kirby.tex
linie 1650–1801 blob 8dfd196cef3301ee9efc8ace21c7070b451f9b5f.
Nie aktywowano tych przeniesień ani nie usunięto
historycznej treści. Łącznie 11+13+3=27
etykiet GW-20 rozliczone.
Dodano wymierną chirurgię splotów i dokładne
struktury grupy H1 dla nakryć trójlistnika.
Ujednolicono oba historyczne opisy peryferiów:
dwie etykiety twierdzenia oznaczają ten
sam wynik, zachowano dowód MV i geometryczny
opis długości jako brzegu powierzchni Seiferta.

M1: produkt N(K), baza mu,lambda0,
MV dla S³ i zerowanie H2,H1 sfery
daje izomorfizm H1(T)→H1(X)⊕H1(N).
Jądro projekcji do N generuje meridian,
liczba splecenia identyfikacją H1(X)
z Z; lambda0+k mu i dokładnie jeden
k zeruje lk, klasa pierwotna i baza.
Geometria z F: kołnierz i proper F∩X,
brzeg homologicznie K w N i zero w X.
Para peryferyjna po wspólnej ścieżce
bazowej określona modulo jednoczesne
sprzężenie i zawsze komutuje.
Nieściśliwość iff iniektywność
pi1 przez przyjmowane twierdzenie
o pętli, rozcięcie, normalne postacie
amalgamacji/HNN (GW17, TGRF18).
Kompresja brzegu X: pierwotna klasa,
p=0 przez H1, q=±1; pierścień
w N przez automorfizm ramowania
(e^{it},z)→(e^{it},e^{ikt}z),
sklejenie z dyskiem i wygładzenie
daje dysk w S³, sprzeczność TWZ01.
Dla unknot solid torus, kompresja.
Definicja istotnego torusa i związek
z wzorcem TWZ11; atoroidalność torusowych
zewnętrzy jawnie klasyczny fakt.
Gordon–Luecke jako przyjęty wynik,
meridionalne nachylenie jedynego
S³ wypełnienia nietrywialnego węzła,
przedłużenie przez torus pełny.
Wygładzenie par przez twierdzenie
Moise'a i spójność Diff^+(S³) jako
klasyczny wynik potrzebny dla ambient
isotopy. Nie rozstrzyga orientacji węzła.
Dehn p/q: pierwotny wektor, Bézout
uzupełnia do bazy o właściwym znaku.
Niezależność sklejenia: h zachowuje
niezorientowane m, macierz [[eps,k],[0,delta]],
eps*delta=1; jawna formuła
(z^k C_eps(u),z^delta) odwracalna
i zachowująca orientację, klasyfikacja
dyfeomorfizmu torusa przez GL2Z i
kołnierz dają przedłużenie.
Van Kampen dla bazy a=mu^p lambda^q,
b komplementarny, zabija a i eliminuje
generator dołączonego torusa; nie
wymaga iniektywności peryferiów.
MV z iniekcją H0 daje Z/(p),
p=0→Z; unknot L(p,q), |p|=1 S³
i p=0 S¹×S².

M2: wieloskładowa chirurgia: H1 X_L
z bazy meridianów, długość lambda_i
ma współrzędne poprzeczne lk, diagonalna 0.
Całkowite nachylenia dają symetryczną
macierz splecenia i Smith det.
Hopf 0,0: kołnierz T²×I, meridiany
dwóch doklejanych torusów to różne
czynniki, S³ (nie wniosek z H1).
Dla wymiernych nachyleń analogiczna
eliminacja generatora rdzenia dla
każdej bazy całkowitej (p_i,q_i),(r_i,s_i)
daje kolumny p_i e_i+q_i sum lk e_j;
niesymetryczne ogólnie, q_i=0
meridionalne zabija mu_i. Hopf 2/1,3/2
A=[[2,2],[1,3]], det 4, Smith(1,4).
Branched cover: klasyfikacja nakryć
epimorfizmem na Z/d, ramowanie
preferowane, model z^d. Dla d=2
alternatywna klasyczna konstrukcja
W_F przez uchwyty i forma V+V^T
jawnie jako przyjęta; H1(W)=0,
H2 wolna, PL duality i UCT
w parze dają coker V+V^T,
det niezerowy bo nieparzysty.
Dla dowolnego d krótki ciąg
kompleksów C→(t^d−1)C→C(X_d)
(iniekcja na wolnych modułach).
H0 działa trywialnie, LES i
podniesienie mu^d z brzegiem
(t^d−1)x rozszczepia przez
homomorfizm łączący na Z.
Rozgałęzione wypełnienie zabija
właśnie ten generator: H1=A_K/(t^d−1).
Wybór t lub t^{-1} nie zmienia
ideału, prezentacja przez
V⊗P−V^T⊗I, P przesunięcie.
Wektory Fouriera diagonalizują na
d różnych wartościach własnych,
iloczyn wyznaczników i ranga
sumą nullity; j=0 unimodularny.
Przy d=2 algebraicznie (t−1)A=A,
stąd (t²−1)A=(t+1)A oraz coker
V+V^T, bez W_F. Przy trójlistniku
moduł Λ/(t²−t+1): t³=−1, t⁶=1,
dla d=3 grupa (Z/2)^2, dla d=6
Z², dla d=2 Z/3. Ósemka Z/5.

DG-01 dwa przejścia: kategorie
gładkie, orientacje torusów,
warunki baz pierwotnych, typy
homomorfizmów, dokładność MV,
sfera homologicza vs S³, moduły
i nakrycia, przedłużenie
parametryzacji. E3/R3/S3:
13 historycznych etykiet, brak
nieokreślonych lokalnych odsyłaczy,
jedyny kwalifikowany GW-17::thm:tg-vk-amalgam-hnn,
brak całek, całkowita chirurgia,
identyczność i odwzorowania.
test_twz13_dehn_covers.py: 100
prezentacji chirurgii wymiernej
z eliminacją/SNF, 22 resultants
nakryć i trzy struktury grup
trójlistnika PASS.
Kompilacja skumulowana 101 stron,
SHA256 5fab653c1755711b5b4730e41ea496274376e4442cfec70d01ef9ca63a727148,
brak ostrzeżeń i overfull.
Obejrzano 11 nowych stron,
zachowane dwa rysunki statyczne,
2 HTML istnieją na ITER6, zakotwiczenie
przy aktywacji. Bez częściowego PDF.
