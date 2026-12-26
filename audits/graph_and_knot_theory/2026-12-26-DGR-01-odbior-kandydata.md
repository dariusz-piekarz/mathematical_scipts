# DGR-01 — kompleksy metryczne i triangulacje

Nieaktywny kandydat, blob
`fad8ef62b09de055005e2a4f8427bb1dd4078fed`.
13 etykiet (4 historyczne GW13, 9 nowe), 6 dowodów,
2 przykłady, 1 oryginalny TikZ. Część metryczna
GW13 pochodzi z dokładnego wcześniej rozliczonego
fragmentu GW-13-DGR-01-metryczne-triangulacje.tex.
Zachowano wszystkie 4 etykiety, definicję metryki
powierzchni, lokalny model stożka i przykłady.
Dowód dotyczący metryki powierzchni skrócono do
zastosowania ogólnego twierdzenia, aby nie powielać
tego samego dowodu; zewnętrzne odsyłacze kwalifikowane
zgodnie z aktywnym jeszcze GW. TGRF jest właścicielem
ogólnej topologicznej teorii triangulacji, nie kopiujemy jej.

M1: macierz Grama wyprowadzona z kwadratów odległości.
Dodatnia określoność równoważna niezdegenerowaniu
przez A^t A=Q, jednoznaczność z ortogonalności B A^{-1},
wzór objętości przez wyznacznik i standardowy sympleks.
Dla n=2 wyprowadzono równoważność ścisłym nierównościom
trójkąta; dla n>=3 podano kontrprzykład trzech punktów
równobocznych i czwartego o odległości 11/20 od każdego:
2r>1, lecz r<1/sqrt(3). Dla n>3 dodatkowe krawędzie
długości jeden zachowują ścisłe nierówności, lecz
niemożliwa ściana 3-wymiarowa pozostaje niemożliwa.
Na wspólnych ścianach jednoznaczna izometria
zachowująca oznaczenia; zgodność z restrykcjami.

M2: spójność szkieletu z faktu, że każda składowa
szkieletu zawiera wierzchołki dowolnego należącego do
niej sympleksu, a rozłączne podkompleksy są domknięte.
Infimum skończone, symetria, nierówność trójkąta.
Skończenie wiele dodatnich stałych odcinkowych
i standardowa realizacja barycentryczna dają
d_ell>=c||x-y||. Odwrotna ciągłość przez podciąg
w jednym domkniętym sympleksie, zwartość i zupełność.
Geodezyjność: parametryzowane proporcjonalnie do
długości prawie minimalne łamane (odcinki zerowe
pominięte), jednolite stałe Lipschitza; wybór diagonalny
na przeliczalnym gęstym zbiorze i skończona sieć
dają ciąg Cauchy'ego jednostajnie, zatem granicę.
Równość w oszacowaniu odległości trzech fragmentów
daje dokładnie odcinek geodezyjny. Bez założenia,
że minimalizująca droga ma skończenie wiele
odcinków sympleksowych. Porównanie form kwadratowych
daje porównanie długości odcinkowych, następnie
infimów po tej samej rodzinie łamanych; brak
wniosku o jednostajnych stałych dla dowolnej rodziny.
Przykład kwadratu: sqrt(2) w kompleksie vs 2 w szkielecie.
Ponowna kontrola lokalnego stożka: promień mniejszy
od odległości przeciwległych boków, cykliczne
sklejenie sektorów, wyjście z otoczenia kosztuje
co najmniej 2(R-r), więc nie skraca drogi.

DG-01 dwa przejścia: n>=1 z osobnym sympleksem 0,
skończoność/spójność, zgodne dane na ścianach,
dodatnia określoność, niepustość rodziny łamanych,
warunki geodezyjności, s=t i x=y, zakres parametrów,
identyfikacja form z współrzędnymi barycentrycznymi,
zamknięta powierzchnia dla stożka. Definicje i
odsyłacze zweryfikowane, brak nierozwiązanych lokalnych.
E3/R3/S3: pełne nazwy, niezdegenerowane sympleksy,
identyczność a nie tożsamość, metryka grafowa
i metryka kompleksu rozróżnione. Brak całek.
Test test_dgr01_gram_metrics.py — 2000 dokładnych
macierzy Grama, objętości i porównań form, kontrprzykład
czworościanu oraz kontrola kwadratu PASS.

Skład kumulatywny 7 stron, SHA256
`427322013bc850b27da5bc1f4a3be7a2419a14ed664591f8e8ca42a5ba751108`.
Oględziny 1–7, brak underfull/overfull i ostrzeżeń
referencji; mapy fontów środowiskowe jak w TGRF.
Bez częściowego PDF.
