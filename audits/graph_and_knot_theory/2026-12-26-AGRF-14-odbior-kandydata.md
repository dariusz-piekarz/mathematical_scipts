# AGRF-14 — odbiór kandydata: złożoność, aproksymacja i parametryzacja

Źródło `22553712b28b7c9fcb3785ed6949aa9abd8abd76`;
historyczne GW-49 `86acdf9b781bbfba373d83b7256510e3ccd30b93`.
Zachowano wszystkie 14 dowodów, 4 przykłady, 3 TikZ,
29 historycznych etykiet. Dodano sekcję FPT/XP,
dwa nowe dowody, przykład, definicję kernelizacji.
Razem 16 dowodów, 5 przykładów, 3 TikZ, 36 etykiet.
Normalizacja odsyłacza do twierdzenia Eulera i
końcowych spacji LaTeX bez zmiany matematyki.
Dwa krótkie przestylizowania tez (3-kolorowanie,
pokrycie wierzchołkowe) dla złamania wierszy;
zakres tych twierdzeń bez zmian.

Podstawa historyczna M/DG-01/E/R/S:
`2026-12-24-GW-49-rozbudowa-i-audyty.md`.
M1 delty: definicja FPT/XP, długość instancji
a parametr. W pokryciu wierzchołkowym każdy
koniec wybranej krawędzi wyznacza osobną gałąź;
równoważność obustronna, przypadki puste i k=0,
indukcja względem budżetu i 2^(k+1)-1 węzłów.
Redukcja jądra: wymuszony wierzchołek stopnia
>j, usuwanie izolowanych, redukcja budżetu,
kryterium |E|>j² przez sumę stopni pokrycia,
pozostałe ≤j² krawędzi i ≤2j² wierzchołków.
Kodowanie listy krawędzi po renumeracji
O(1+k² log(k+2)) bitów.
M2: k=0, k>=n, puste grafy, ujemny budżet
w trakcie redukcji, stałe instancje TAK/NIE,
czas wielomianowy redukcji niezależny od
liczbowej wartości parametru. Brak utożsamienia
XP z FPT i NP-trudności z bezwarunkowym
brakiem algorytmu wielomianowego. Różnica
między parametrem dekompozycji a jej znalezieniem.
DG-01 dwa przejścia: język i kodowanie, typ
parametru, stałe wykładniki, wejście binarne,
model RAM i bitowy, końce krawędzi, zakresy
budżetów, jądro. E3/R3/S3: przykład gwiazdy
z wymuszonym środkiem, bez zmiany historycznych
redukcji, przykłady i ilustracje zachowane,
odsyłacze lokalne i kwalifikowany GW-03.
Brak całek.

Test `test_agrf14_parameterized.py`: 6505
wyczerpujących par graf/budżet dla n<=5,
500 kolejnych grafów losowych z n<=10 i
wszystkimi budżetami, niezależna enumeracja
pokryć, odpowiedzi obu metod i odtworzenie
świadków — PASS. Stare modele GW49 ponownie:
550 przypadków SAT/NAE/kliki/kolorowania,
268 grafów Hamiltona, 800 pokryć/niezależności
i ważonej aproksymacji, 850 przypadków Steinera,
350 TSP — PASS.

Finalny podgląd 133 strony; SHA256
`d23d0c2d8a02b0d5352a2367fd2925d9d21e76e9502242bb6196bb734f9c93c0`.
Nowe strony, rysunki, spis sprawdzone wizualnie.
Bez przepełnień i ostrzeżeń; dziewięć łagodnych
odziedziczonych underfull nie zmienia czytelności.
