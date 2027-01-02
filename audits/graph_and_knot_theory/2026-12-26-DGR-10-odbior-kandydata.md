# DGR-10 — kompleksy Morse'a–Smale'a i grafy połączeń

Nieaktywny kandydat, blob
`1052d199a8d55cd7f28f6899cb2248aee88aebcb`.
Podstawa GW56 blob
`c3fb2816f4de7bdf85a8d87669736bf1bbc3ffcb`,
dwie pierwsze sekcje z pełnymi dowodami,
przykładami i figurą torusa. 14 etykiet
(10 historycznych, 4 nowe), 6 dowodów,
2 przykłady, 1 odziedziczony TikZ.
Historyczne rozdziały o filtracjach
przechodzą do DGR11. Dodano twierdzenie o
czterech gałęziach siodła i całkowitoliczbowe
współczynniki połączeń dyskretnych.

M1 ponowna kontrola: zwarty gradientowy
przepływ zupełny, zstępujące domknięcia
ogonów są zwarte i spójne, niepuste
przecięcie jest niezmiennicze względem
przepływu. Wysokość jest na nim stała,
więc gradient znika i ze skończoności
punktów krytycznych przecięcie to jeden
punkt. Zbieżność obu ogonów i rozłączność
rozmaitości stabilnych/niestabilnych.
Klasyczna teoria zwartości/sklejania
i homologia Morse'a nie są utożsamiane
z samą zerowymiarowością przestrzeni
trajektorii; wskazano rzeczywiste inne
skrypty. Model torusa produktowy:
transwersalność, dwie gałęzie każdej
strony siodła, cztery obszary, chi=0.
Dyskretne drogi zstępujące i wstępujące
zakończone z acykliczności i skończoności,
wymagane dwa różne trójkąty przy krawędzi.
Dowód mod2 przez Schura w macierzy
brzegu oraz transponowanej macierzy
incydencji dualnej; porządek zależności
i parzystość dróg, nie sama obecność
abstrakcyjnej krawędzi.

M2: dokładna hipoteza DG18 thm:stable-morse-17
daje globalne rozmaitości wymiaru jeden
dyfeomorficzne z R. Po usunięciu siodła
każda ma dwie spójne składowe, w których
pole nie znika i orbity są otwarte
w odpowiedniej topologii rozmaitości.
Spójność daje jedną orbitę na gałąź.
Granice krytyczne i transwersalność
wymuszają spadek indeksu, więc maksimum
lub minimum. Abstrakcyjny graf ma 4c1
krawędzi nawet przy powtórzonych końcach;
nie postuluje regularnych komórek
domknięcia pozostałych obszarów (sfera
bez siodeł, dopełnienie dwóch ekstremów
jest otwartym cylindrem).
Wersja ze znakami nad Z: dodatnia orientacja
wierzchołków sprawia, że eliminacja pary
(v,e) przenosi v na drugi koniec bez znaku;
porządek topologiczny daje ∂1 a=r(v)−r(u).
Po eliminacji 0,1 transponowana macierz
∂2 ma dokładnie dwa wpisy ±1 na każdej
zachowanej kolumnie krawędzi. W eliminacji
pary trójkąta z krawędzią współczynnik rzutowania
jest -[tau':e]/[tau:e] i kumuluje się wzdłuż
drogi wstępującej. Sprawdzono komutację
aktualizacji Schura z transpozycją,
niezerowość jednostkowych pivotów w
odpowiednim porządku, liniowe zsumowanie
wkładów z dwóch incydentnych trójkątów.
Przejście modulo dwa usuwa znaki i daje
dokładnie dawny wzór. Dla orientowalnej
powierzchni spójne orientacje trójkątów
mają przeciwne znaki przy wspólnej krawędzi,
więc każdy krok wstępujący ma iloczyn +1,
a jeśli końce się zgadzają, wkłady znoszą
się nad Z. Nie rozciągamy tego na
powierzchnie nieorientowalne.

DG-01 dwa przejścia: zwartość, spójność,
gładkość i brak brzegu; niezdegenerowany
punkt, kompletność przepływu, warunek
Morse'a–Smale'a oraz hipotezy twierdzenia
stabilnych rozmaitości. Wersja dyskretna:
zamknięta triangulowana powierzchnia,
dokładnie dwa końce i dwa incydentne
trójkąty, acykliczność, jawne orientacje
i jednostki w Z, odróżniona orientowalność.
E3/R3/S3: pełne nazwy, suma rozłączna
bigsqcup, znaki i typy odwzorowań,
ścisła różnica między grafem połączeń
a osadzeniem, brak całek i duplikatów
etykiet, wszystkie lokalne i dwa
zewnętrzne odsyłacze sprawdzone.

Test test_dgr10_signed_connections.py:
360 całkowitoliczbowych modeli parowań
sfery, torusa i RP2, 1970 dokładnych
współczynników, w tym 99 o module dwa
na modelach nieorientowalnych PASS.
Pełna regresja historycznego GW56:
75 modeli połączeń/984 sprawdzenia
parzystości oraz testy filtracji
(rozliczane również w DGR11) PASS.
Skład kumulatywny 93 strony, SHA256
`82501eb44edfc51d7aabeca28fc8f3deca1730085b029f08734ff252002c5395`.
Oględziny 88–94 poprzedniej wersji i
92–93 po zwięzłej redakcji, dzięki której
zniknęła niemal pusta końcowa strona.
3 odziedziczone underfull, brak
overfull i ostrzeżeń referencji.
Bez częściowego PDF.
