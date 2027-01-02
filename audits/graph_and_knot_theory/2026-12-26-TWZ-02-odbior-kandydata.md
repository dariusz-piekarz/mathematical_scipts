# TWZ-02 — diagramy, ruchy Reidemeistera i kody

Odbiór rozdziału nieaktywnego kandydata, źródło
`af03e1d2189f570a4c2c0d278b248336f541aefa`.
Z GW-18 (blob 5331b0ff7cbe10228c3ea1ab0bec0bab3fe57412)
zachowano zakres 139–596 i 2731–3022; 10 historycznych
etykiet, 3 nowe, 7 dowodów, 3 przykłady, 3 TikZ.
Dodano twierdzenie o podniesieniach, uzasadnienie
porównania izotopii w R³ i S³, kontrolę skrętu
i schemat trzeciego ruchu.

M1: wybór rozłącznych nośników wokół przeciwobrazów
skrzyżowań daje gładkie wysokości. Różniczka rzutu
zapewnia immersję, a iniektywność wynika z wyboru
wysokości na wszystkich parach punktów o tym samym
rzucie; zwartość źródła daje zanurzenie. Interpolacja
wysokości zachowuje wszystkie ostre nierówności,
rozszerzanie izotopii stosowalne.
Transwersalność względem brzegu do punktu w S³:
źródło 2-wymiarowe, kodymensja 3, zatem przeciwobraz
pusty; zwarta rodzina zanurzeń i otwartość w C¹
zapewniają zachowanie zanurzeń przy zaburzeniu.
Rozszerzanie izotopii w R³ o zwartym nośniku daje
równoważność modeli. W dowodzie Reidemeistera jawnie
oznaczono użycie klasycznego twierdzenia o położeniu
ogólnym wraz z klasyfikacją osobliwości (nie dowodzi
się go od początku w tym rozdziale).
Lokalnie RII: wyznaczniki (-2sqrt(a),2sqrt(a));
zamiana orientacji jednej gałęzi lub wysokości
zmienia oba znaki. W RIII każda para pozostaje
poprzeczna i zachowuje porządek wysokości, także
w chwili potrójnego przecięcia rzutów. RI daje ±1.

M2: parzystość Gaussa wynika z wygładzenia dwóch
sąsiednich półkrawędzi w punkcie c i parzystej
liczby przejść przez krzywe Jordana; samoprzecięcia
pierwszej krzywej usuwane w dyskach bez drugiej.
Pozycje różnią się o nieparzystą liczbę, co
uzasadnia parowanie Dowkera. Znak przejścia
w kodzie nie jest znakiem skrzyżowania.
Układ rotacji: znak det(pod,nad) zgodny z
cyklem dodatnim, sigma alpha liczy ściany.
Spójność z obchodu jednego okręgu, genus
z Eulera; f=n+2 dokładnie w przypadku sfery.
Podniesienie do przestrzeni zachowuje żądany kod.
Monogon: pozostała krzywa jest spójna i omija
pętlę po wyrzuceniu skrzyżowania, zatem pusty
dysk istnieje na sferze, również jeśli w rzucie
jest nieograniczonym obszarem. Dla n<=2 parzystość
i sąsiedztwo wykluczają nietrywialne słowo.
Dla n=3 jedyny wzór 123123, osiem rotacji i dokładnie
dwie sferyczne, sprawdzone niezależnym liczeniem
cykli. Przeciwnie zorientowane rotacje są odbiciami;
realizacja wstęgowa i klasyczne twierdzenie
o izotopii dyfeomorfizmu S² zachowującego orientację
dają zgodność diagramów, z oddzielną informacją
o wysokości. Domknięcie dwupasmowego warkocza
i redukcje RI/RII dają kandydatów; nietrywialność
i rozróżnienie lustrzane korzystają z dwóch
dokładnych wartości Jonesa (odsyłacz do GW-18,
docelowo TWZ-07). Nie ma twierdzenia o ogólnej
jednoznaczności kodu niesygnowanego.

DG-01 dwa przejścia: dziedziny, orientacje,
typy immersja/zanurzenie, transwersalność,
użycie twierdzenia Jordana i klasyfikacji
powierzchni w dokładnych hipotezach; zależności
jawnie wskazane. R3/S3/E3: zachowane wszystkie
historyczne etykiety, brak nierozwiązanych lokalnych
odsyłaczy; kwalifikowane odsyłacze istnieją w GW-11
i GW-18 (migracja TWZ-07/TWZ-10, TGRF-06),
bez powtórzenia dowodów grup warkoczy i Jonesa.
Brak całek. Korekty języka i konwencji znaków.

Regresje test_twz02_diagrams.py: 8 wierszy tabeli,
1814 słów ze znakami, 2100 interpolacji wysokości,
lokalna geometria RII/RIII PASS (nie zastępują dowodów).
Kompilacja skumulowana 14 stron, SHA256
1c0c7cd5f9ef0f9e629eb5f3604e13961d8fdc4e662ee2e53931196aac3c1749,
bez ostrzeżeń i overfull. Wszystkie 7 nowych stron
obejrzanych, schemat RIII ma trzy rzeczywiste
przecięcia i prawidłowe przerwy dolnych pasm.
Nie wysyłano częściowego PDF.
