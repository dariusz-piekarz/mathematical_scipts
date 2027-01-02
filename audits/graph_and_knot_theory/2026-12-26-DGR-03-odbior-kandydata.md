# DGR-03 — triangulacje Delaunaya i komórki Voronoia

Nieaktywny kandydat, blob
`52a1aab0b136b7d647073ad5b04014d910454b1b`.
Podstawa GW54 blob
`e0659b154532056d50b4f0d6991ace9f20b8f287`,
całe sekcje o płaskim Delaunayu i Voronoiu.
Zachowano 7 oryginalnych etykiet, wszystkie dowody,
rysunki i przykłady, zmieniono wprowadzenie,
kwalifikację zewnętrznej referencji i zdanie łączące
z rozdziałem o laplasjanie. Dodano trzy sekcje
wielowymiarowe i ważone. 15 etykiet (7 starych,
8 nowych), 8 dowodów, 3 przykłady, 2 TikZ.

M1 ponowna kontrola dowodów płaskich: kryterium
kotangensowe przez wzór różnicy kwadratów odległości,
znak sin(alpha+beta), warunek wypukłości interpolacji
wysokości na odcinkach, aproksymacja odcinków
unikających wierzchołków, podparcie funkcji wypukłej.
Zamiana przekątnej tylko dla wypukłego czworokąta
wynika z naruszenia kryterium; ścisły spadek wysokości
w przecięciu przekątnych i brak wzrostu gdzie indziej
zapobiegają powtórzeniu triangulacji.
Położenie ogólne zapewnia jednoznaczność i brak
czterech współokręgowych punktów.
Voronoi półpłaszczyzny, ścisłość w miejscach,
trójkąt↔wierzchołek i krawędź↔ściana.
Długość dualnego odcinka przez różnicę
rzędnych środków okręgów, nie przez założenie
że odcinek dualny przecina krawędź pierwotną.

M2 nowe twierdzenie wielowymiarowe: minimum
na zwartym sympleksie współczynników i jego
domkniętym podzbiorze. Dolny wykres jest
wypukły; przy dim Q=n rzut afiniczny jest
bijekcją; przy dim Q=n+1 opis półprzestrzeniami
daje aktywne dolne ograniczenie wysokości,
także dla punktów brzegowych. Każda dolna
ściana mieści się w dolnej maksymalnej ścianie
przez skończone pokrycie jej ścianami;
względnego wnętrza nie pokrywa suma właściwych
ścian. Rzut jest iniektywny na całym dolnym
grafie, więc przecięcia rzutów to rzuty przecięć.
Ścisłe podparcie styczne do paraboloidy dla
każdego innego miejsca gwarantuje obecność
wszystkich wierzchołków. Dolna hiperpłaszczyzna
z=2<c,x>+beta odpowiada pustej kuli R²=beta+||c||²,
w tym R=0 dla pojedynczego miejsca. Położenie
ogólne wyklucza n+2 na sferze, a maksymalna
komórka ma co najmniej n+1 punktów, więc jest
sympleksem. Każda triangulacja z pustymi kulami
składa się z tych samych maksymalnych komórek.
Kwadrat i ośmiościan rozdzielają komórki od
wyboru triangulacji zdegenerowanego rozkładu.

Dualność: niepuste przecięcie Voronoia daje zbiór
najbliższych miejsc i jego dolną ścianę; każda
podrodzina punktów jest ścianą sympleksu przy
położeniu ogólnym. Dla ściany S maksymalnego T
wybieramy afiniczną funkcję 0 na S, -1 poza S
w T; perturbacja środka o epsilon razy jej
część liniową zachowuje równości w S i
odsuwa inne miejsca. Skończoność gwarantuje
utrzymanie dotychczas ostrych nierówności
dla P poza T. Niezależność k równań z afinicznej
niezależności S i względne otoczenie punktu
ze ścisłymi nierównościami daje wymiar n-k,
a aktywne hiperpłaszczyzny czynią tę komórkę
wspólną ścianą. k=0 i S=T obsłużone osobno.
Ważone podniesienie: sprawdzono znak w_h i
przesunięcie b=m-||c||², komórki mogą być puste,
punkty minimalizujące mogą zawierać punkty
niebędące wierzchołkami. Model -1,0,1 z wagą
środkową -2 daje ścisłą pustą komórkę.

DG-01 dwa przejścia: n>=1, afiniczne rozpinanie,
skończone różne punkty, rozróżnienie Q o wymiarze
n i n+1, dolna ściana i projekcja, promień
zerowy, niewspółsferyczność, afiniczna
niezależność, zakres k, funkcja perturbacji,
skończoność oraz znaki w definicji potęgi.
Nie rozszerzamy dowodu planarnej zamiany
przekątnych na dowolny wymiar lub powierzchnię.
E3/R3/S3: pełne nazwy, hiperpłaszczyzna
w dowolnym wymiarze, pusta otwarta kula,
osobne pojęcia ścian barycentrycznych i Voronoia,
jawne degeneracje. Brak całek, brak kolizji
etykiet i nierozwiązanych lokalnych odsyłaczy;
zewnętrzny GW13 potwierdzony w inwentaryzacji.

Test test_dgr03_lifting.py: 96 dokładnych
modeli punktów, 678 dolnych sympleksów,
12402 perturbacje dla ścian dualnych,
kwadrat/ośmiościan i pusta ważona komórka PASS.
Skład kumulatywny 21 stron, SHA256
`13f6f20126c020da4bbb1cea9e643154a0d454b4761986e54f69f89478ce42ec`.
Oględziny 13–21, brak underfull/overfull
i ostrzeżeń referencji; mapy fontów środowiskowe.
Bez częściowego PDF.
