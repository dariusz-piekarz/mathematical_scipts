# TWZ-03 — liczba splecenia

Nieaktywny kandydat, źródło
`cce8a09f8bbb21ab979b760879089fa0ce502acf`.
Podstawa GW-18, blob 5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412,
linie 597–753, zachowana etykieta sec:kt-linking,
8 nowych, 6 jawnych bloków dowodowych, 3 przykłady
(z dodatkowymi dowodami w przykładach), 1 nowy TikZ.
Dodano geometryczny Hopf, macierz splecenia,
przykład nierozdzielny o zerowych parowych liczbach
splecenia i stopień oraz całkę Gaussa.

M1: niezależność powierzchni z H2(S³)=0
i reguły brzegu przecięć w ogólnym położeniu.
Symetria: orientacja przecięcia (n2,n1,v);
znaki końców sprawdzone w modelu lokalnym
F1 płaszczyzna xy, F2 yz, normalne z,x,
v=-y. Dla granicy F1 y<=0 koniec ujemny
i znak K1∩F2 ujemny, dla granicy F2 y<=0
koniec ujemny i znak F1∩K2 dodatni.
Każdy przedział ma zerową sumę znaków końców.
Izotopia otoczenia przenosi przecięcia i orientacje.
Cylinder do poziomu h0 poniżej obu węzłów:
orientacja (u,s) daje prawidłowy górny brzeg;
dolne domknięcie w płaszczyźnie istnieje przez
kontraktowalność. Kolumny (u,s,K2') mają znak
det(v1,v2) w ujemnych współrzędnych przestrzennych,
więc znak przecięcia to det(v2,v1), zgodny z TWZ02.
Symetria daje połowę sumy po skrzyżowaniach mieszanych.
Dualność Alexandera stosowalna dla zwartego
lokalnie kontraktowalnego splotu; retrakcja
promieniowa w rozłącznych rurkach skleja się
z identycznością. Funkcjonalne współrzędne
na H1 przez przecięcia, meridiany dają bazę
standardową r-wymiarowej grupy wolnej abelowej;
surjekcja równego rzędu jest izomorfizmem.

M2: Hopf na S³ — półsfera ogranicza K1,
jedyny punkt (0,1), orientacja
(Re w, Re z, Im z, Im w) dodatnia, zatem lk=1.
Rzutowy przykład z K2 przechylonym o pi/4
również ma jedno dodatnie przecięcie z dyskiem
K1. Na diagramie przecięcia x=sqrt(3)-1,
y=±sqrt(1-x²); na górnym K2 nad K1,
na dolnym K1 nad K2, oba znaki dodatnie.
Zmiany orientacji mnożą znaki odpowiednich par
i dają DAD, odbicie zmienia znak wszystkich par,
permutacja daje PAP^T.
Nierozdzielny przykład: grupa dopełnienia
dwuskładowego unlink jest F2 przez van Kampena
i model D×S¹ dopełnienia unknot.
Wybór gładkiego zanurzonego reprezentanta
komutatora możliwy przez położenie ogólne
w wymiarze trzy; abelianizacja znika.
Rozdzielająca sfera (gładkie twierdzenie
Schoenfliesa) izolowałaby jedną składową:
jeśli K3, pętla kontraktowalna w kuli;
jeśli K1 lub K2, grupa pozostałej kuli
bez drugiego okręgu to Z z van Kampena,
zerowa liczba splecenia oznacza klasę
trywialną, sprzeczność ze zredukowanym
komutatorem w F2. Bez wniosku, że dowolny
taki reprezentant to konkretny splot Borromeusza.
Gauss: biegun północny regularny, przeciwobrazy
dokładnie K1 nad K2, różniczka (v1,-v2)/norma
daje znak eps; homotopijna niezmienniczość
stopnia pozwala zastosować położenie ogólne.
Formuła różniczki normalizacji i wyznacznika
daje minus w przyjętych współrzędnych;
integralny wzór na stopień dla zwartych
zorientowanych dwuwymiarowych rozmaitości.
Mianownik jest jednostajnie dodatni.

DG-01 dwa przejścia: brzeg i zwartość F,
przecięcia i orientacje, typy homomorfizmów,
warunki dualności, van Kampena i stopnia,
przypisanie zmiennych i orientacji domen.
E3/R3/S3: wszystkie 4 znaki całek
sprawdzone — całka iterowana z granicami
i dt ds, dwie całki form stopnia dwa na
jawnych domenach z opisem formy i orientacji.
Zachowana stara etykieta, odsyłacz do GW-18
sec:kt-seifert istnieje, przyszły TWZ-05.
Brak nieokreślonych lokalnych odsyłaczy.

test_twz03_linking.py: 72 kwadratury Gaussa
dla splotu Hopfa i rozdzielnych okręgów,
w obu orientacjach i przy odbiciu, trzy
rozmiary siatki, tolerancja 1e-8 PASS.
Kompilacja skumulowana 19 stron,
SHA256 0aee5cd0ea4c1495967d23ec6412eb466edaba4344d27872471e6a4e36e96292,
brak ostrzeżeń i overfull. Obejrzano 5 nowych
stron: schemat, przerwy dolnych gałęzi,
wzory, oznaczenia, stronicowanie.
Bez wysyłania częściowego PDF.
