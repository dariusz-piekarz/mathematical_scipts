# TWZ-06 — Alexander, Conway, Arf i sygnatura

Nieaktywny kandydat, blob
`124dbab2d4a052877b04b46d781b6559d8bfa653`.
GW-18, blob 5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412,
linie 1280–1281, 1339–1607, 1798–2231.
6 historycznych etykiet, 5 nowych, 8 dowodów,
4 przykłady, nowy wykres sygnatur Levine'a–Tristrama.
Moduł i ideał Fittinga pozostają w TWZ04,
macierz i forma przecięcia w TWZ05;
zastąpiono ponowną definicję wielomianu dowodem
zgodności obu konstrukcji. Jawnie określono
zorientowaną trójkę skein, uzasadniono
lemat o diagramie zstępującym.

M1: rozcięcie X_K wzdłuż właściwej powierzchni
i sklejenie kolejnych kopii F+ z F-;
przejście dodatnia→ujemna strona odpowiada
ujemnemu meridianowi. Ciąg Mayera–Vietorisa
nad Lambda ma pierwsze odwzorowanie
t i_-−i_+ (skończone nośniki łańcuchów).
Y równoważne zewnętrzu regularnego otoczenia F,
dualność Alexandera i H²(F)=0 dają spójność.
t−1 iniektywne, więc H1 nakrycia jest cokernel.
H1(Y) wolna rzędu 2g, dualność jako parowanie
splecenia; w bazie dualnej i_+ macierz V^T,
i_- macierz V. Dla ujemnego meridianu
tV−V^T, dla dodatniego po t→t^{-1}
i mnożeniu przez jednostkę −t otrzymujemy
tV^T−V. Wyznaczniki identyczne przez
transpozycję, nie utożsamiamy modułów.
TWZ04 niezmienniczość I0 oraz TWZ05
det(V−V^T)=1, co daje niezależność
i niezerowość. Symetria P(t^{-1})=t^{-2g}P(t),
Q=t^{-g}P, Q(1)=1, jednoznaczność
przez brak dzielników zera; stopień
i szerokość ≤2g. Wyznacznik nieparzysty
z TWZ04. Przykłady V_T, V_8 — standardowe
konkretne macierze klasycznych powierzchni
sklejonych z pierścieni Hopfa; rachunek
nie został przedstawiony jako dowód
identyfikacji brzegów. Wartości
t²−t+1 i −t²+3t−1, sygnatury 2 i 0;
niezmienniczość przy odbiciu przez
−V^T. Stabilizacja: rozwinięcie dla
ostatniej kolumny i następnie wiersza
w obu postaciach daje dokładnie czynnik t.
Zakres twierdzenia o S-równoważności
jawnie jako klasyczny wynik topologiczny.

M2: skein z określoną konwencją znaków,
istnienie Conwaya i związek relacji
ze znormalizowanym Alexandrem dla splotów
przyjmowane jako klasyczne wyniki.
Jednoznaczność przez indukcję względem c(D):
zmiany skrzyżowań dają diagram zstępujący.
Niezależne przedziały wysokości dla
kolejnych składowych, monotoniczne dwa
łuki, wypełnienie poziomymi odcinkami
i lokalne gładkie czasze w ekstremach
dają rozłączne dyski (TWZ01).
Wygładzenie obniża c(D); unikatowość
po podstawieniu u−u^{-1}, które jest
iniektywne (najwyższy wykładnik u).
Symetria i Q(1)=1 dają parzystość
i wyraz stały 1.
q=x^T V x mod2 niezależne od podniesień,
polaryzacja V+V^T=V−V^T mod2.
Suma Gaussa rozkłada się na pary,
każda 2(-1)^{AB}; stabilizacja przez
t'=t+(u+v)^T x+zs daje ortogonalne
q_H=st', Arf=0. Mod8: blok D z parzystą
przekątną i nieparzystym b odwracalny;
B parzysta, przekątna B^T D^{-1}B
podzielna przez 8, pozostałe wyrazy przez 4.
Rekurencja bloków daje
det M=(-1)^g(1−4 Arf) mod8;
Delta_sym(-1)=(-1)^g det M,
z²=-4, więc Arf=a2 mod2.
Twierdzenie o metabolizerze węzła typu
slice przyjęte jako klasyczne; uzupełnienie
bazy lagranżowskiej do symplektycznej
i q(a_i)=0 dowodzą Arf=0. Oba przykłady
Arf=1 i g=1 dają g4=1.
Klasyczna sygnatura: kongruencja
i stabilizacja przez płaszczyznę
hiperboliczną zachowują znak.
Nierówność Murasugiego |sigma|≤2g4
jawnie przyjęta, nie wynika z g.
Hermitowskie H_omega i stabilizacja
t' = beta t+w*x+d s/2; beta niezerowa
dla omega≠1, dodany blok ma wartości ±1.
Brak utożsamiania sygnatury w pierwiastkach
z uśrednieniem. H_omega proporcjonalna
do omega V−V^T, więc możliwe skoki
wyłącznie przy pierwiastkach.
Dla trójlistnika wartości r²±r,
r=2 sin(theta/2), skoki pi/3,5pi/3,
sygnatura odpowiednio 0,1,2,1,0.

DG-01 dwa przejścia: orientacje nakrycia,
warunki dualności i ciągu dokładnego,
dziedziny modułów, podstawienia i znaki,
hipotezy formy niezdegenerowanej,
moduł 8 i odwracalność bloku, istnienie
bazy symplektycznej, Hermitowskość
i nierówność rodzaju. E3/R3/S3:
wszystkie 6 etykiet historycznych,
brak nieokreślonych lokalnych odsyłaczy,
brak całek w rozdziale. Przyjęte wyniki
wyraźnie odróżniono od dowodów własnych.
test_twz06_invariants.py: 120 testów
Arf/Gauss/symetrii, 1200 dokładnych
wyznaczników stabilizacji, 1003 widma
LT PASS. Kompilacja skumulowana 39 stron,
SHA256 6bf702d20883d7916ba27b7802fa733389936073065dbc027c9d3b3b46025c0e,
bez ostrzeżeń i overfull. Wszystkie
9 nowych stron obejrzane, po dodatkowej
korekcie przykładu wykres nie jest
oderwany na pustej stronie, lecz
pozostaje z wyprowadzeniem. Bez
wysyłania częściowego PDF.
