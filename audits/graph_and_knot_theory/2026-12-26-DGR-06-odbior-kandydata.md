# DGR-06 — dyskretny rachunek form różniczkowych

Nieaktywny kandydat, blob
`e0b2ff7bf2d5e3d8a212c94a918ff3160f58201a`.
Podstawa GW55 (blob
`ac70295f3b11445a2e56ab18a4747f829b0a5ce2`):
pierwsza sekcja o kołańcuchach i całkowaniu form,
ostatnia sekcja o rekonstrukcji Whitneya w stopniach
0,1. Zachowano wszystkie 7 pozostałych etykiet
GW55 wraz z ch:gw-discrete-exterior-calculus.
Pozostałe 14 etykiet jest w DGR05; razem obejmują
całą historyczną treść GW55. Ogólny dowód
rekonstrukcji zastępuje powtórzenie dowodu 0/1,
a metryczną część 0/1 wyprowadzono z całego kompleksu.
14 etykiet (7 historycznych, 7 nowych), 7 dowodów,
1 przykład. Nie powtarzamy teorii dualnych
komórek i Hodge'a z poprzedniego rozdziału.

M1: ponownie sprawdzono całkowanie gładkich form
po gładko triangulowanych sympleksach: afiniczna
parametryzacja zachowująca uporządkowanie,
znaki brzegu standardowego sympleksu, Stokes,
naturalność różniczki pod cofnięciem, p=0
z podstawowego twierdzenia rachunku całkowego,
p=n z zerowego stopnia następnego.
Dla form Whitneya dowiedziono zgodności ograniczeń
stycznych: brakujący indeks daje zerową współrzędną
barycentryczną albo zerową różniczkę styczną,
permutacja orientacji zmienia znak obu czynników.
Na własnym p-sympleksie dokładny znak każdej
pominiętej różniczki daje dodatnie składniki
p! sum_i lambda_i = p!; całka na standardowym
sympleksie to 1, na obcej ścianie zero.
W stopniu zero wartości w wierzchołkach.
Stąd I_p W_p=identyczność i iniekcja.
d w_I=(p+1)! iloczyn różniczek; suma po wierzchołkach
j w_[j,I] daje dokładnie d w_I z tożsamości sum
lambda_i=1, sum d lambda_i=0. Grupowanie
ze znakiem (-1)^r przy uporządkowanym
(p+1)-sympleksie daje W_{p+1}d_p=d W_p.
Powtórzone indeksy zerowe przez alternację.

M2: iloczyny skalarne z rekonstrukcji w każdym
stopniu. Skończone całki wielomianowych współczynników
w izometrycznych realizacjach, symetria i
nieujemność; zerowa całka normy kwadratowej
ciągłej formy wymusza zero na domkniętym
n-sympleksie. Czystość zapewnia, że każdy
p-sympleks jest ścianą jakiegoś n-sympleksu;
iniekcja dla całek daje dodatnią określoność.
W stopniu zero macierz B_0 to M_c z DGR04,
na formach dokładnych B_1(d_0 f,d_0 g)=f^T Lg
przez tożsamość różniczki i wzór energii.
Nie utożsamiamy tej formy z diagonalnym
Hodgem na całym C^1.
Oszacowanie lokalne: stałe p-formy leżą w obrazie
W_p przez sumę form bazowych z poprzedniego
stopnia i bazę różniczek barycentrycznych.
W_p I_p ustala stałe. Norma dλ_i=1/a_i,
norma bazowej formy <=p!(p+1)(rho h)^{-p},
objętość ściany <=h^p/p! przez Gram i Hadamarda.
Całka po każdej ścianie jest ograniczona jej
objętością razy supremum normy formy, również p=0
przez ocenę punktową. Suma po liczbie ścian
daje C_{n,p}rho^{-p}. Odejmując stałą formę
o współczynnikach w x_0 i stosując oszacowanie
pochodnej wzdłuż odcinka w wypukłym sympleksie
otrzymujemy żądany błąd O(h) dla rodziny
o jednolicie kontrolowanym parametrze rho.
Nie deklarujemy automatycznej zbieżności
laplasjanów, która wymaga osobnych argumentów.

DG-01 dwa przejścia: gładka triangulacja,
dziedziny i kodomeny I_p, W_p, d_p, formy na
narożach i zgodne ograniczenia styczne;
orientacja wszystkich ścian, p=0 i p=n osobno,
czystość tylko tam, gdzie konieczna dla masy;
n>=1, h>0, a_i>0, norma indukowana metryką,
stałe i pochodne form o współczynnikach
w afinicznej przestrzeni sympleksu.
E3/R3/S3: pełne nazwy, iniekcje, identyczność,
przejście od dualnej do masy Whitneya wyraźne.
Wszystkie 10 całek mają dziedzinę, zmienne
(x,y,t) i miarę λ_p, λ_{p+1}, λ_n, λ_2
lub klasyczne dt. Brak duplikatów etykiet
i nierozwiązanych lokalnych odsyłaczy;
2 zewnętrzne GW13 zweryfikowane.
Test test_dgr06_whitney_all.py: 1267 dokładnych
kontroli ograniczeń i całek bazowych,
450 identyczności różniczki w wymiarach 1–5
nad wymiernymi — PASS. Historyczny GW55:
352 kontrole dualności/sprzężenia i 1500
metrycznych/Whitneya — PASS.

Skład kumulatywny 46 stron, SHA256
`8905bb73dfe2bbe404cfdffbbf25fc4264fbd54d71a11c035108908df5b5c114`.
Oględziny 40–46, 3 łagodne underfull,
brak overfull i ostrzeżeń referencji.
Bez częściowego PDF.
