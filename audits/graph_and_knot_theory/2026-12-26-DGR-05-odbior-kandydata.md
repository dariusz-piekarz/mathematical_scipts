# DGR-05 — dyskretna teoria Hodge'a i metryczne komórki dualne

Nieaktywny kandydat, blob
`d1b6877218f5d71113f33f15a8b101d2307c66f3`.
Podstawy: fragment GW16 GW-16-DGR-04-hodge.tex
(3 stare etykiety, w tym dawny nagłówek
ch:tg-most-geometria) oraz GW55 blob
`ac70295f3b11445a2e56ab18a4747f829b0a5ce2`
sekcje o dualnych komórkach, ich metryce
oraz operatorze Hodge'a, 14 dawnych etykiet.
DGR05 jest właścicielem Hodge'a zgodnie
z zatwierdzonym planem (robocza nazwa fragmentu
DGR04 była odwrotna względem kolejności planu).
21 etykiet (17 starych, 4 nowe), 11 dowodów,
3 przykłady, 1 odziedziczony TikZ. Część GW55
o całkowaniu form i rekonstrukcji Whitneya
przypada na DGR06. Zachowano wszystkie istotne
dowody i wzory; dowód topologicznego modelu
dualnych komórek skrócono do zastosowania
ogólniejszego twierdzenia TGRF17 na powierzchniach
kombinatorycznych (sprawdzenie ogniw i zastosowanie
na każdej składowej). Nowa sekcja o operatorze
Greena, parowaniu widm i śladzie cieplnym.

M1 ponowna kontrola Hodge'a: kobrzeg jest
transpozycją brzegu w bazach dualnych, sprzężenie
przy macierzach Grama to G_p^{-1} D_p^T G_{p+1}.
d²=0 i δ²=0. Rozkład na obrazy różniczki,
sprzężenia i ich wspólne ortogonalne dopełnienie,
to ostatnie jest jądrem laplasjanu. Każda klasa
kohomologii ma dokładnie jeden harmoniczny
reprezentant minimalizujący normę. Wymiar harmoniczny
zależny od kohomologii, nie wyboru metryki.
Przykład cyklu i wypełnienia trójkąta: to
d_1, a nie sam szkielet, odpowiada za zmianę.
Nowy operator Greena działa jako zero
na harmonikach i odwrotność laplasjanu
na ortogonalnym dopełnieniu; ΔG=GΔ=I−Π.
Komutacje dΔ i δΔ wynikają z zerowych
złożeń różniczek. Na dodatnich przestrzeniach własnych
komutacje Greena przez podział przez λ,
na harmonicznych d i δ znikają.
Rozkład przez G oraz skończona formuła śladu:
w stopniu p coex eigenvalue λ daje d_p/√λ
na ex w p+1, odwrotność δ_{p+1}/√λ,
izometria przez adjointness. Każdy dodatni
wkład śladu występuje parami o przeciwnych
znakach; przy λ=0 pozostaje liczba Bettiego.
t=0 daje naprzemienną liczbę sympleksów,
czyli charakterystykę Eulera. Przykład
wypełnionego trójkąta: widma (0,3,3),(3,3,3),(3)
i ślad identycznie 1.

M2: kontrola orientacji komórek dualnych
w 2D (od prawej do lewej względem pierwotnej
krawędzi). Dla wierzchołka początkowego
znak brzegu dualnego przeciwny do znaku
incydencji pierwotnej; dla krawędzi oba
znaki zgodne. Stąd (-1)^{p+1}, przejście
na ilorazy kohomologii i homologii.
Metryczny rozkład środków okręgów opisanych
w trójkątach ostrokątnych: małe trójkąty
niezdegenerowane; PL-homeomorfizm
z podziału barycentrycznego zachowujący znaki.
Długość dualna to suma dwóch dodatnich
połówek kotangensowych; dodatnie pola
i rozłączność wnętrz komórek dualnych.
G_0 pola dualne, G_1 wagi kotangensowe,
G_2 odwrotności pól; nie utożsamiamy
G_0 z barycentryczną macierzą masy.
Wzór δ_p=(-1)^p *_{p-1}^{-1}d_{2-p}^vee *_p
sprawdzony z rzeczywistych znaków incydencji
i współczynników metrycznych; odwrotność
gwiazdy jest odwzorowaniem odwrotnym,
nie ponownym dualizowaniem orientacji.
Ostrokątność jest warunkiem wystarczającym
w tym modelu, brak automatycznego wniosku
o dodatniości dla dowolnych trójkątów.

DG-01 dwa przejścia: stopnie i zerowe składniki,
dziedziny/kodomeny C^p,d_p,δ_p i operatorów
Greena, zakres 0<=p<d dla komutacji przez d_p,
lambda>0 przy normalizacji; skończenie
wymiarowe przestrzenie i jawne iloczyny.
Orientowalność/zamkniętość w konstrukcji dualnej,
spójność tylko per składowa; ostrokątność
dla metrycznego rozkładu, dodatnie miary
nawet dla punktu (umowa =1). Podano exact
zewnętrzne odsyłacze aktywnego GW oraz
TGRF17 odebranego kandydata.
E3/R3/S3: pełne nazwy, sprzężenie vs
transpozycja, odwracalność gwiazdy vs
podwójne dualizowanie, zachowana terminologia
identyczności. Brak całek w DGR05.
Brak duplikatów etykiet i nierozwiązanych
lokalnych odsyłaczy.

Testy PASS: test_dgr05_hodge_green.py —
164 kompleksy z dodatnio określonymi masami,
2248 wymiarów kołańcuchowych, rozkłady,
Green, parowanie i ślady. Regresje historyczne:
GW16 340 modeli sklejania, 754 linków,
180 metrycznych kompleksów, 91 przypadków
wag niedodatnich, 101 zawiasów; GW55
352 dokładne kontrole dualności i sprzężenia,
1500 metrycznych/Whitneya (ostatnie dotyczą
także następnego fragmentu).
Skład 39 stron, SHA256
`79f2ca17b802d89d5c403afa42e4a083d2cea87e81e75b7457b1e992a8541c52`.
Oględziny 31–39, 1 łagodny underfull,
brak overfull i ostrzeżeń referencji.
Bez częściowego PDF.
