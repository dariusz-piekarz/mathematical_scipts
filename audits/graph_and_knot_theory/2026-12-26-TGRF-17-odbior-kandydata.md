# TGRF-17 — grafy rozkładów i kody rozmaitości w wymiarach n>=5

Nowy nieaktywny kandydat, blob `0f4aa24ca38615da4e7c413d72bce45e7d0cdc05`.
12 nowych etykiet, 4 dowody, 2 przykłady, 1 oryginalny TikZ.
Odsyłacze do DG18/19 sprawdzone w rzeczywistych
aktywnych źródłach (model CW Morse'a, dualne uchwyty,
kompleks i homologia Morse'a).
Wszystkie cele lokalne istnieją, brak kolizji.

M1: blok dualny niepustej ściany sigma jest stożkiem
nad kompleksem łańcuchów właściwych nadścian,
które identyfikuje się z podziałem ogniwa.
W triangulacji kombinatorycznej ogniwo jest PL-sferą,
więc blok jest PL-kulą; domknięcia w podziale są
zanurzone i mają brzeg z bloków niższego wymiaru.
Każdy łańcuch ma jedno najmniejsze ogniwo,
stąd otwarte bloki tworzą rozkład CW.
Dwuszkielet dualny wyznacza pi1, bo przyklejanie
komórek wymiaru >=3 nie zmienia tej grupy.
Ruch bistellarny: dwie części brzegu (n+1)-sympleksu,
A*partial B i partial A*B, są PL-kulami
ze wspólną sferą. Homeomorfizm brzegu przedłuża się
na kule, wymiana przy warunku gwiazdy jest lokalna.
Liczby n-sympleksów to s i r, wewnętrzne grafy K_s i K_r;
podwójne pominięcie wierzchołków A i B daje dokładnie
rs wspólnych ścian zewnętrznych. Bez pełnego oznaczenia
ściań sam ruch grafowy nie jest ruchem Pachnera.

M2: odróżniono wymiar kodowanego kompleksu i dualnego
grafu, przeanalizowano pusty link sympleksu maksymalnego,
przypadki r=1/s=1 i standardową konwencję łączenia.
Sprawdzono uzasadnienie standardowości PL-sfery
przez łączenia brzegów sympleksów w dopełniających
się przestrzeniach. Wykazano brak automatycznej
retrakcji całej rozmaitości na 2-szkielet.
W modelu uchwytowym n>=5 krzywa gamma_p jest
zanurzeniem, bo drugi czynnik jest zanurzeniem S¹;
orientacja normalnej wiązki nad S¹ daje trywializację.
Jedna pętla przyczepienia oznacza relację x^p
i pi1=Z/pZ. Przy podwojeniu rozkład dualny ma
indeksy n,n-1,n-2>=3, co daje izomorfizm pi1 brzegu
z wnętrzem, a van Kampen daje pi1 podwojenia.
Nie utożsamiamy danych incydencji z pełnym
uchwytem i nie wnioskujemy, że homologia rozpoznaje
rozmaitość. Niezależnie ujęto ograniczenia kategorii:
Pachner (DOI 10.1016/S0195-6698(13)80080-7)
ogólną równoważność PL przyjęto jako wynik zewnętrzny;
Manolescu arXiv:1303.2354 — nietriangulowalne
rozmaitości wysokowymiarowe, a podwójne zawieszenie
Edwardsa–Cannona daje topologiczną S⁵ z niekombinatoryczną
triangulacją, gdy ogniwo określonej krawędzi jest
niesferyczną trójwymiarową sferą homologiczną.
Definicje tych kategorii nie są utożsamione.

DG-01 dwa przejścia: n>=2 dla dualnych struktur,
n>=5 dla podwojenia z uchwytami dualnymi,
niepuste ściany, k=n osobno, warunki dozwolonego
ruchu Pachnera, konwencja brzeg punktu, zamknięta
rozmaitość PL, orientowalność przykładu.
E3/R3/S3: pełne nazwy, dokładne odniesienia do
DG i podstawowych rozdziałów TGRF, schemat K3→K4
nie sugeruje, że graf jest pełnym kodem.
Brak całek.

Test test_tgrf17_higher_bistellar.py — PASS:
88 dokładnych kombinatorycznych modeli ruchów
w wymiarach 2–12 i 11 modeli dualnych sfer;
liczności i incydencje wewnętrzne i zewnętrzne
potwierdzone niezależnie.

Skład kumulatywny 181 stron, SHA256
`73ff5bf74b04a5ad112edb079f99899c472a5ed68fe77c6c727b671b28af5e62`.
Strony 177–181 sprawdzone wizualnie, 15 odziedziczonych
łagodnych underfull, brak ostrzeżeń i przepełnień.
Bez cząstkowej wysyłki PDF.
