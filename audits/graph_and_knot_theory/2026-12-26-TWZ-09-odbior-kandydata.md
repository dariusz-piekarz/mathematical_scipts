# TWZ-09 — wielomiany HOMFLY-PT i Kauffmana

Nieaktywny kandydat, blob
`910928bcdcf396c9a6139a061fe2e0f3c667e4a4`.
Całe GW-60, dokładny blob
10b7dbfb81f051be59e92447549a64148583f33f.
29 historycznych etykiet, 2 nowe,
18 dowodów, 3 przykłady, 2 historyczne
TikZ. Zamiast powielać geometryczny
dowód lematu o diagramie zstępującym
użyto dokładnych rezultatów TWZ01/02/06.
Dodano mnożenie dla sum spójnych obu
wielomianów i ujemne potęgi generatora.

M1: HOMFLY-PT: istnienie jawnie jako
klasyczny wynik, lokalna reguła skrętu
i odwracalność z dają d_P=(a−a^{-1})/z.
Ogólna jednoznaczność nad pierścieniem
przemiennym: dowolne beta, alpha jednostka;
różnica przy zmianie skrzyżowania
mnożona przez jednostkę, indukcja
względem liczby skrzyżowań i diagram
zstępujący do unlink. Dodatkowo beta
jednostka pozwala wyznaczyć wszystkie
wartości na U_m z U. Suma rozdzielna
przez jednoznaczność, przy sumie
spójnej utrzymujemy zaznaczoną
składową i regularny punkt poza
lokalnym dyskiem, także po wygładzeniu.
W obu funkcjach wartości na U_m
to d_P^{m-1} P_K, więc ten sam
dowód jednoznaczności daje mnożenie.
Jednoczesne odwrócenie wszystkich
orientacji zachowuje znaki i wygładzenie;
odbicie zamienia +/− oraz a→a^{-1},z→−z.
Parzystość liczby składowych po
wygładzeniu zmienia się o 1, stąd
parzystość wykładników obu zmiennych;
brak 2-torsji całkowitych współczynników.
Dolna granica wykładnika z≥1−m
indukcyjnie z 2−m'≥1−m przy
m'=m±1; po przemnożeniu z^{m-1}
nieujemne potęgi parzyste.
a=1 daje Conwaya, a=u^{-2} i
z=u−u^{-1} najpierw w Q(u) (z
jednostka), relacja Jonesa i
jednoznaczność, wynik w Laurentach.
Nie podstawia się niejednostki
do pierścienia Laurenta bez ciała
pośredniego.

M2: Dubrovnik, regularna izotopia
nie obejmuje RI, istnienie jawnie
klasyczne. Lokalna konwencja b/1/e
zgodna z TWZ07. Dolne domknięcie b
ma przeciwną orientację pasm,
ujemny skręt, b^{-1} dodatni; e
daje dodatkowy okrąg. Stąd
(a^{-1}−a)D=z(D−D(X⊔U)) i
d_D=1+(a−a^{-1})/z.
a^{-w} anuluje mnożniki RI,
RII/RIII zachowują oba czynniki.
Jednoznaczność regularna: różnica
po zmianie skrzyżowania bez zmiany,
po sprowadzeniu do unlink
znika przez znormalizowanie.
Odbicie daje (a^{-1},−z);
zmiana orientacji wybranych składowych
zmienia w o −4ell, zatem czynnik
a^{4ell}. Specjalizacja (-A³,A−A^{-1})
spełnia wszystkie lokalne warunki,
w Q(A), po normalizacji Jones.
Suma rozdzielna z jednoznaczności.
Suma spójna z zaznaczeniem:
obie funkcje regularne mają te same
reguły, znikanie różnicy na U_m,
po zstępującym Z użycie
normalizacji a^{-w(Z)-w(Y)} i
addytywności w, dla m=1 bezpośrednio,
dla m>1 poprzez sumę rozdzielną.
Pierwotna konwencja Kauffmana
sumowa różni się od Dubrovnik,
d_K=(a+a^{-1})/z−1.
Zmiana zmiennych z dodatkowym
znakiem (−1)^{m−1} jawnie zależy
od przyjętego klasycznego twierdzenia
Lickorisha; sprawdzony U_2.
Orientacja samo-skrzyżowań
niezależna od orientacji okręgu,
różnica w−s=2 suma lk.
Dwupasmowa rekurencja HOMFLY
przez ostatnie skrzyżowanie:
p_n=a^{-2}p_{n-2}+a^{-1}z p_{n-1}.
Dubrovnik: domknięcie b^{n-1}e
usuwa n−1 ujemnych skrętów,
T_n=T_{n-2}+z(T_{n-1}−a^{-(n-1)}),
a^{-n} T_n. Przykłady n=2,3
i ich specjalizacje zgodne z
TWZ07, ujemne n przez odbicie,
orientacja Hopfa zmienia czynnik a⁴.

DG-01 dwa przejścia: pierścienie,
jednostki i warunki podstawień,
liczba składowych, zaznaczone
łuki, orientacje i znaki, typ
izotopii, zakres klasycznych
twierdzeń. E3/R3/S3: wszystkie 29
starych etykiet, brak nieokreślonych
lokalnych odsyłaczy i całek, zachowane
historyczne odwołania bibliograficzne
i obie ilustracje.
test_twz09_polynomials.py:
15 rekurencji dwupasmowych,
60 specjalizacji Jonesa/odbicia,
parzystość i dolna granica wykładnika,
10 kontroli zmiany konwencji na
unlink PASS. Kompilacja skumulowana
67 stron, SHA256
1664621c98991cacbbf168760842dd054d35ac21c365eba830d7e3ce3dec3931,
bez ostrzeżeń i overfull. Wszystkie
9 nowych stron obejrzane, obie
historyczne ilustracje z prawidłowymi
skrzyżowaniami. Bez częściowego PDF.
