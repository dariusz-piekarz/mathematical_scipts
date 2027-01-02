# DGR-11 — homologia trwała i filtracje kompleksów

Nieaktywny kandydat, blob
`6f386df62b1d334da50778032a7a429da8b30524`.
Podstawa GW56 blob
`c3fb2816f4de7bdf85a8d87669736bf1bbc3ffcb`,
całe pozostałe sekcje o filtracjach, kodach
kreskowych, stabilności i filtrowanej redukcji.
13 dawnych etykiet w DGR11 i 10 w DGR10
rozlicza wszystkie 23 historyczne etykiety GW56.
22 etykiety (13 starych, 9 nowych), 12 dowodów,
3 przykłady, 2 TikZ (jeden nowy kod kreskowy).
Dowód filtrowanej redukcji jest odsyłaczem
do ogólniejszego DGR09, z uzasadnieniem
nad Z przez jednostkowe pivoty; duplikat
kontrprzykładu zastąpiono ścisłym odsyłaczem.
Dodano ogólną redukcję kolumn brzegu,
jawny rozkład przedziałowy oraz kompleksy
Čecha i Vietorisa–Ripsa.

M1 ponowna kontrola historyczna: dobrze
określona filtracja (wierzchołki nie później
niż incydentne krawędzie); rzędy map homologii
a nie różnice liczb Bettiego. Dla filtracji
grafu włączenia indukują iniekcję H1,
w stopniu zero łączenie składowych i zasada
starszego reprezentanta; pętle i krawędzie
równoległe uwzględnione, przedziały zerowej
długości pominięte. Dowód rozkładu w stopniu
0/1 i przykład kodu kreskowego. Stabilność
podpoziomowa z parametru epsilon i faktycznych
inkluzji, naturalność i złożenia przeplotu,
nierówności rang dla s+epsilon<=t-epsilon.
Twierdzenie izometryczne d_B=d_I przyjmuje
się z literatury w zadanym zakresie
skończonych sum przedziałów; nie deklarujemy
własnego dowodu tego głębokiego wyniku.
Stabilność składowych przeciwobrazów
przedziałów grafów Reeba z ilorazem
o spójnych włóknach nie utożsamia metryki
zakresu wysokości z d_B. Powiązanie ze
zgodną filtrowaną eliminacją z DGR09
z dokładnym sprawdzeniem hipotez.

M2 ogólna redukcja: porządek niemalejących
momentów pojawiania się oraz twarze
wcześniej przy remisach zapewnia D ściśle
górnotrójkątną w łącznym uporządkowaniu.
Redukcja kolumn usuwa największy niezerowy
wiersz przez kombinację wcześniejszej
kolumny o tym samym wierszu, zachowuje
stopnie i kończy się. R=D U; U górnotrójkątna
z jedynkami. Niezerowe kolumny R są
liniowo niezależne przez różne największe
wiersze. D R_j=0, rozwinięcie w bazie U
z największym indeksem i=low(R_j)
implikuje R_i=0. Jawna baza cykli z_i,
gdzie dla sparowanego i bierzemy R_j,
dla niesparowanego U_i. Każdy z_i ma
największy indeks i, zatem na każdym
prefiksie K_[r] zmiana bazy zerowych
kolumn jest odwracalna trójkątna.
Brzegi rozpinają R_j o j<=r, czyli
dokładnie z_i odpowiadające już obecnym
kolumnom zabijającym. Homologie prefiksów
i mapy inkluzji dają bezpośrednio
przedziały [w_i,w_j) lub [w_i,infty);
remis w_i=w_j daje zerowy moduł.
Rzędy otrzymujemy sumując przedziały
zawierające oba parametry. Przykład
trzech wierzchołków i trzech krawędzi:
H0=[0,1),[0,2),[0,infty), H1=[3,4).

Čecha i Rips: definicje z kulami zamkniętymi,
r=promień i r=próg odpowiednio; dla ujemnych
parametrów pusta realizacja. Dla ogólnej
przestrzeni metrycznej minimum promienia
Čecha może nie być osiągane; w euklidesowej
osiąga się dzięki ciągłości i koercywności.
Nie wymuszamy postaci [a,b) w sytuacji
nieosiąganego progu. VR_r zawiera się w Cech_r
przez wybór jednego miejsca, Cech_r w VR_2r
przez wspólny punkt i nierówność trójkąta.
Przykład trójkąta równobocznego: pierwsze
krawędzie Cech dla r=a, potrójne przecięcie
dla r=2a/sqrt3 dzięki tożsamości sumy
kwadratów odległości od środka, natomiast
Rips dodaje wszystkie krawędzie i 2-sympleks
wspólnie przy progu 2a. Stabilność po bijekcji
miejsc z przesunięciem epsilon: dla Cech
wspólny punkt pozostaje dopuszczalny w
powiększonych kulach, dla VR różnice
odległości <=2epsilon. W obu kierunkach
inkluzje na tych samych etykietach i
funktorialność dają odpowiednie przeploty.

DG-01 dwa przejścia: skończoność, ciało,
nieujemny stopień homologii, nieuzupełniony
kompleks, monotoniczne wartości na ścianach,
porządek i remisy, wymiary kolumn i równość
D²=0, niezerowy dzielnik przy redukcji,
zero i nieskończoność końca przedziału,
zakres s<=t, warunki stabilności, rzeczywiste
normy i dziedziny kul w ambient Y,
bijekcja miejsc i r<0. R3/S3/E3:
identyczność, odwzorowania, pełne nazwy,
K_[j] to prefiksy nie szkielety, zachowane
historyczne cele i lokalne odsyłacze.
Brak całek w rozdziale.
Nowy test test_dgr11_persistence_general.py:
220 kompleksów, 12859 dokładnych
porównań rang nad F2 z niezależnym
rachunkiem cykli i brzegów, 4200 kontroli
przesuniętych punktów Cech/Rips PASS.
Historyczny test GW56 (wykonany również
przy DGR10) 160 grafów, 8640 rang, 5760
nierówności przeplotu, 320 dopasowań
bottleneck; 130 filtrowanych kompleksów,
5110 porównań rang, 1388 równopoziomowych
par PASS. Delta DGR08: tylko referencja
do właściwej sekcji stabilności w GW56,
stary i nowy blob oraz zakres zmiany
odnotowano w raporcie DGR08.

Skład kumulatywny 104 strony, SHA256
`3d71e8e0e44770f026e66ffa6c4e3839bf063ed30848ac84b89ac8bb26259248`.
Oględziny 94–104, 4 łagodne underfull,
brak overfull i ostrzeżeń referencji.
Bez częściowego PDF.

Globalna delta R3: korekta terminologii bez zmian matematycznych.
Blob przed korektą: c8cc019ae03d86976e878ee3001c8cae7afd1d9c; obecny blob podano wyżej.
