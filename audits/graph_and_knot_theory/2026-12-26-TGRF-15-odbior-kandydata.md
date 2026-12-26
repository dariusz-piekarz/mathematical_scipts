# TGRF-15 — grafowe kody czterorozmaitości i diagramy trisekcji

Nowy nieaktywny kandydat, blob `3408ba2f823cae7366cd2f5f4959bd7b52549319`.
17 etykiet, 8 dowodów, 4 przykłady, 1 oryginalny TikZ.
Wszystkie cele lokalne istnieją, brak kolizji.
Sprawdzono rzeczywiste źródło TD4-19
Trisekcje, diagramy i zamknięta teoria Kirby'ego
w izolowanym pakiecie ekspansji 4D.
Nie powielano dowodów rekonstrukcji trisekcji,
istnienia, stabilizacji ani pełnej teorii Kirby'ego.
Nie zakładamy, że TD4-19 jest już aktywnym rozdziałem
produkcyjnym; w tekście podano jego tytuł i sekcje.

M1: kryterium PL dla czterorozmaitości wymaga
standardowych PL-sfer S³ jako 4-kolorowych reszt.
Dodanie koloru do kodu soczewkowego daje
singularny wierzchołek z lokalną homologią
Z/p w stopniu 2, więc nie jest rozmaitością.
W krystalizacji f-wektor (5,C3,C2,5p,2p).
Trójkolorowe reszty to S²; sumowanie ich chi
liczy każdą parę kolorów w trzech trójkach,
daje 2C3=3C2-10p i pozostałe tożsamości.
Prosty kod ma jednoszkielet K5 i dla każdej
trójki co najmniej jedną dwukomórkę, więc
zawiera pełny dwuszkielet czterosympleksu
z trywialną pi1. Dalsze komórki nie tworzą
nowych generatorów. Jawny ośmiowierzchołkowy
kod: wszystkie c(I)=2 dla par, c(J)=1 dla
trójek, każda 4-reszta jest 3-rozmaitością,
15 podanych dipoli sprowadza je do kodu S³.
Zatem mamy rzeczywistą 4-rozmaitość PL z
b2=1; nie twierdzimy, że sama homologia
wyznacza jej orientowany typ gładki.

M2: regularne zanurzenie grafu przez
identyczne cykliczne porządki i wszystkie
znaki pasów ujemne. Sektory między dwiema
kolejnymi etykietami przechodzą w analogiczne
sektory i wyznaczają dwukolorowe cykle;
orientowalność dokładnie dwudzielność.
12 porządków przy pięciu kolorach, każda
para występuje 6 razy; wzór na omega
oraz podstawienie C2 sprawdzone.
Źródło konwencji regularnego rodzaju i
stopnia Gurau: Casali–Cristofori–Dartois–
Grasselli, J. Geom. Phys. 129 (2018), sekcja 2,
DOI 10.1016/j.geomphys.2018.01.001.
Warunki Smitha dla par diagramu trisekcji
są konieczne; kontrprzykładem do ich
wystarczalności jest diagram homologicznej
sfery Poincarégo. Rozróżniono trójdzielny
graf przecięć od osadzonego grafu z
rotacją. Dla każdej bryły H_delta
surjekcja F/N_delta z definicji kompresji,
sektorowa pi1 jest ilorazem F przez
normalne domknięcie dwóch rodzin,
inkluzja brzegu 4-wymiarowego
1-uchwytowego ciała indukuje izomorfizm
na pi1 przez odpowiadające sobie
generatory wolne. Wypychanie dla X1 i
X2 oraz dołączenie X3 wzdłuż jego
całego brzegu daje iloraz trzema
rodzinami. Abelianizacja prowadzi do
macierzy 2g×3g i rzędu b1.
Włączono z TD4-19 wzór chi, sprawdzono
Poincarégo nad Q i wzór b2.

DG-01 dwa przejścia: 2p wierzchołków,
rozróżnienie wymiaru grafu i kodu,
zbiory kolorów i uzupełnienia,
hipotezy PL i sfery, prostota
krystalizacji, jawne indeksowanie
dipoli, orientacja sektorów, grupy
normalne i homologia całkowita,
g=0, parametry trisekcji.
R3/S3/E3: pełne nazwy, spójne
oznaczenia z TD4-19, wszystkie
odsyłacze lokalne rozwiązują się,
brak całek, nowy schemat trzech
krzywych i znakowanego grafu
przecięć na torusie.

Test test_tgrf15_4manifold_codes.py — PASS:
jawny 8-wierzchołkowy kod (f-wektor
i liczby wszystkich reszt), 15
certyfikowanych eliminacji dipoli
trójwymiarowych reszt, 3 niezależne
modularne wektory Bettiego, 2420
regularnych zanurzeń (niezależny
algorytm flagowy signed rotations
i formuła), 2 modele homologii
diagramów trisekcji.
Nie twierdzimy, że testy liczbowe
zastępują dowody PL.

Skład kumulatywny 152 strony,
SHA256 `cc6dd9d6d60d8dc2cb0092eef3ac77f6ecff8887ac03210385132f3acc78b6b6`.
Strony 145–152 sprawdzone wizualnie.
Brak ostrzeżeń i przepełnień,
12 łagodnych underfull, w tym 9
odziedziczonych.
Bez cząstkowej wysyłki PDF.
