# DGR-08 — grafy Reeba i funkcje Morse'a

Nieaktywny kandydat, blob
`dd2601a9681ff436ac08accf31a4ce91de5d304a`.
Podstawa: cały GW14 (blob
`c2a56cefb27ed85776f5eefe6e787608a4bb9b4c`).
Zachowano wszystkie 18 dawnych etykiet,
dowody, przykłady i ilustracje, wprowadzono
kwalifikację zewnętrznych referencji, etykietę
ogólnego stwierdzenia o regularnych pasach
oraz nową sekcję dla dowolnego wymiaru.
23 etykiety (18 historycznych, 5 nowych),
12 dowodów, 7 przykładów, 3 TikZ.

M1 ponowna kontrola dowodów powierzchniowych:
spójne składowe poziomic jako włókna relacji,
indeks Morse'a przez prawo bezwładności hesjanu i zmianę
współrzędnych, regularne pasy przez przepływ
gradientu ze znormalizowaną wysokością,
przedłużenie pola na zwartą rozmaitość.
Jednokrytyczny pas orientowalny i jego
topologia poziomicy, wierzchołki stopnia 1/3;
liczenie genus z grafu, surjekcja pi1 i H1
z domkniętego ilorazu o spójnych włóknach,
kontrast ze szkieletem simplicjalnym,
przykłady nieorientowalne i funkcje
nieproste ze wspólnymi wartościami krytycznymi.
Metryka Reeba jako metryka długości wzrastającej
wysokości na odcinkach i odległość przez zakres
wysokości drogi to odmienne konstrukcje:
przypomniano dowody, zachowano ograniczenia.

M2 ogólniejsza skończoność grafu:
punkty krytyczne izolowane i zbiór domknięty
w rozmaitości zwartej, więc skończony.
Poziom regularny zwarta (n−1)-rozmaitość;
na krytycznym lokalnie stożek ||u||²=||v||²
z odcinkami radialnymi, w ekstremum punkt.
Lokalna spójność drogowa i zwartość dają
skończoność składowych, także n=1.
Regularne otwarte pasy to produkty przez
zgodne przepływy na zwartych podprzedziałach.
Dla każdej składowej otwartego pasa zagnieżdżone
domknięcia spójnych części są niepuste zwarte
spójne, granica leży w dokładnie jednej składowej
poziomicy końcowej. Jawna budowa grafu z odcinków
i składowych krytycznych oraz ciągłość przez
skończenie wiele możliwości dla ciągów przy
wysokości końcowej. Iloraz zwarty, graf Hausdorffa,
ciągła bijekcja jest homeomorfizmem.
Surjekcję pi1 przeniesiono przez istniejący
dowód, który wymaga tylko domkniętej surjekcji
ze spójnymi włóknami, lokalnej spójności drogowej
źródła i otwartych kontraktowalnych zbiorów
w skończonym grafie; zweryfikowano hipotezy
w wymiarze n. Abelianizacja, rangi H1
i trywialna pi1 grafu dają drzewo.

CP2: funkcja jednorodna stopnia zero, różniczki
w standardowych mapach zespolonych sprawdzone
jako pochodne rzeczywiste. Jeżeli w_j≠0
w punkcie krytycznym, to F=a_j; różne a_j
dają co najwyżej jedno takie j, ale średnia
z a_i i a_j nie może równać się a_j.
Wszystkie punkty krytyczne są więc
trzema prostymi współrzędnych. Rozwinięcie
w mapie daje dwa razy (a_j-a_i) w hesjanie,
indeksy 0,2,4 i różne wartości.
Każdy poziom jest ciągłym obrazem
niepustej wypukłej części sympleksu
parametrów t_i i torusa faz, więc spójny.
Graf przedział jak dla wysokości S4.
Model DG18 rzeczywiście daje CW z komórkami
w stopniach 0,2,4, co implikuje H2(CP2)=Z
przy zerowym H2(S4), brak homeomorfizmu
mimo tego samego niezaznaczonego grafu.

DG-01 dwa przejścia: zamkniętość, zwartość,
spójność rozmaitości, n>=1, niezdegenerowane
i różne wartości punktów krytycznych,
przedziały o końcach krytycznych i regularne
ich wnętrza, zakres r i właściwe domknięcia
w M, lokalne warunki grafu i punkty bazowe,
rzeczywisty hesjan w zespolonej mapie,
jawne wartości/indeksy CP2 oraz homologia.
E3/R3/S3: pełne nazwy, iniektywność,
mapa w sensie współrzędnych, poprawna
terminologia indukowanego odwzorowania,
bez całek. Wszystkie lokalne i kwalifikowane
cele zweryfikowane.
Test test_dgr08_reeb_higher.py: 724 wymierne
modele gradientu/poziomic CP2, 260 grafów
podziału wysokości PASS; historyczny GW14:
40 modeli genus, 6106 par metrycznych,
1560 nierówności zakresu, 2200 próbek
niesimpleksowego torusa i 3 parowania
włókien krytycznych PASS.
Skład kumulatywny 73 strony, SHA256
`e370f5d7a9e04f2c31d6b85cfb52549fc1fce5facdf460058bf0315e9862ed38`.
Oględziny 59–73, 3 odziedziczone underfull,
brak overfull i ostrzeżeń referencji.
Bez częściowego PDF.

Delta po odebraniu DGR11: zmiana jednego kwalifikowanego celu
GW-56::ch:gw-morse-smale-persistence na dokładny cel sekcji
GW-56::sec:gw-ms-stability; cel i zakres odniesienia zweryfikowane
w bazowym GW56 i DGR11. Tekst widoczny PDF nie zmienia się,
nie powtarzano audytów matematycznych niezmienionej treści.
Blob przed zmianą: 445b4aad2f94f8ac86af5f1b4e125d3a789b1b89; nowy blob podano wyżej.
