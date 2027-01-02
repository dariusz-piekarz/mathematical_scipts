# TWZ-08 — grafy Taita, Tutte i Goeritz

Nieaktywny kandydat, blob
`3a2fd6394ad73d37261f3b5efec2cd83153c8cb9`.
Pełne GW-19, dokładny blob
de68d791c351334331aa0d446309c4e9b084219b.
Zachowano wszystkie 23 historyczne etykiety,
dodano 2; 14 dowodów, 6 przykładów,
2 historyczne TikZ. 12 kwalifikowanych
odsyłaczy do rzeczywistych właścicieli
GW-08/09/11/12/20. Docelowo GRF-19,
TGRF-04/07, GRF-12, TWZ-13. Rozbudowa:
rekonstrukcja diagramu z zanurzonego grafu
medialnego ze znakami, macierz i struktura
grupy homologii nakrycia ósemki.

M1: graf diagramu czteroregularny,
twierdzenie o parzystych stopniach i
kolorowaniu ścian (TGRF07) stosowalne,
spójność grafu sąsiedztwa daje
jednoznaczność z dokładnością do zamiany.
Wierzchołki w ścianach i promieniste
łuki w dyskach charakterystycznych
dają planarność także przy pętlach,
każde skrzyżowanie odpowiada dokładnie
jednej krawędzi obu grafów. Są spójne,
a biały jest dualny do czarnego przez
dyski dopełnienia jego regularnego
otoczenia. Odwrotna konstrukcja medialna:
cztery incydencje na środek krawędzi,
oba wystąpienia pętli, przypadek wierzchołka
stopnia 1, połączenie naprzeciwległych
półkrawędzi daje zamknięte krzywe,
znaki wybierają hierarchię wysokości,
a TWZ02 daje podniesienie do przestrzeni.
Orientacje składowych dodatkowe,
abstrakcyjny graf nie określa rotacji.
A łączy ten sam kolor wzdłuż kolejnych
skrzyżowań alternujących; obustronne
sprawdzenie wejścia i wyjścia,
odwrócenie kierunku zachowuje regułę.
Otoczenie podgrafu spinającego:
chi=v−|F|, genus 0, b(F)=2k−v+|F|,
bijekcja okręgów brzegu ze stanami.
A^{2|F|−e} i delta^{b−1};
podstawienie x−1=A^{-2}delta,
y−1=A²delta daje A^{2v−e−2}T.
Dualność Tutte'a z TGRF07 i Eulera.
Ogólny b_A+b_B≤n+2 przez sumę dwóch
lasów spinających (spójność i >=v−1).
Zmiana pojedynczego wygładzenia ±1
okrąg; skrajne wykładniki i rozpiętość
≤4n. Skrzyżowanie zbędne iff dwa
przeciwległe sektory tej samej ściany
(pętla jednego z grafów, most drugiego).
Przy alternującym zredukowanym diagramie
pierwsza zmiana w każdym stanie
skrajnym odejmuje okrąg; inni nie
osiągają wykładnika skrajnego,
współczynniki ±1, rozpiętość 4n.
Normalizacja Jonesa daje minimalność.
Klasyczne twierdzenie o flypach
jawnie jako przyjmowane.

M2: macierz Goeritza B diag(eta) B^T,
orientacja pomocnicza znika w kwadracie
kolumny, pętle kolumny zerowe,
równoległe osobno. Cauchy–Binet
bez warunku dodatnich wag, minory
niezerowe dokładnie dla drzew przez
zależność wierszy w niespójnej
składowej i usuwanie liścia drzewa.
Jest to uzasadnione rozszerzenie
twierdzenia z GRF19 dla grafów prostych
z dodatnimi wagami, nie zbędne kopie.
Bijection T z dopełnieniem T* w
grafach dualnych przez TGRF07;
wagi odwrotne wymagają niezerowości,
równość podpisanych sum liczby drzew
tylko gdy wszystkie iloczyny mają
ten sam znak. Dla dowolnych znaków
F koduje czarne łączenia, współczynnik
A^{-sum eta+2sum_F eta}, b jak wcześniej.
Wielozmiennowy Tutte przez Z_G
bez dzielenia przez delta, co ważne
dla delta=0. W A=exp(i pi/4)
delta=0, b=1 dokładnie drzewa
(k=1 i nullity=0); i^eta=i eta,
faza i^{v-1} razy suma ważona.
Goeritz: Jones przy t=-1, przy
t^{1/2}=-i relacja skein daje
J_+−J_-=2i J_0; Conway w 2i spełnia
tę samą rekurencję i wartości na unlink,
jednoznaczność z TWZ06. Dla węzła
parzystość Conwaya i związek z
Delta, moduł normalizacji 1,
równość wartości bezwzględnych.
Silniejsza prezentacja homologii
klasyczna przyjęta z literatury
i opisana konwencja zgodna ze
sprawdzoną historyczną wersją.
Przykład C3 det=3; po zmianie
jednego znaku det=−1 i redukcja
warkocza do unknot. Ósemka:
podwojona krawędź a,b; minor
[[3,-2],[-2,3]], det=5, gcd=1,
Smith(1,5), H1=Z/5 na mocy
przyjętego twierdzenia.

DG-01 dwa przejścia: spójność
diagramu i grafów, planarne dyski
i kołnierze, przypadki pętli i
krawędzi równoległych, rodzaj,
liczba okręgów, zakres sum stanów,
znaki i pierścienie, warunki
niezerowości przy dzieleniu i użyciu
wag odwrotnych, typy i rozmiary
macierzy, specjalizacja pierwiastka.
R3/S3/E3: zachowane wszystkie etykiety,
brak nieokreślonych lokalnych odsyłaczy,
kwalifikowane zidentyfikowane w
historycznej i docelowej bibliotece,
brak całek, język i konwencje.
test_twz08_tait.py: 180 losowych
planarnych multigrafów (<=4 wierzchołki),
wszystkie minory, sumy drzew/korzenie
jedności, niezależne rozwinięcie Tutte'a,
rozpiętości, dwa jawne Goeritz PASS.
Kompilacja skumulowana 58 stron,
SHA256 d6f8efdf8518c6223cbefdd5a155b146984aad488f3bc321eeff8661eba299d2,
brak ostrzeżeń i overfull po korekcie
sformułowania twierdzenia. Obejrzano
wszystkie nowe strony i ponownie
zmienione dwie po korekcie (48,49).
Dwa historyczne rysunki zachowane.
Nie wysyłano częściowego PDF.
