# TGRF-10 — ogniwa, kryteria rozmaitości i dipole

Kandydat nieaktywny, blob `b99a6064e8c7d3697c8fe483f46b27d5f50f1817`.
Zachowana dokładna sekcja GW16 o mapie wymiarowej
i literatura z fragmentu `bec4679189312e35a14ef8bd7307beafde8fd10a`
(etykieta sec:tg-roadmap-topology).
17 etykiet, w tym 16 nowych; 7 pełnych dowodów,
1 przykład osobliwego kodu, 1 oryginalny schemat dipola.
Wyraźnie oddzielono dwa klasyczne wyniki zewnętrzne
od samodzielnych dowodów. Zweryfikowane źródła:
Casali–Cristofori–Dartois–Grasselli, J. Geom. Phys. 129
(2018), s. 147, DOI 10.1016/j.geomphys.2018.01.001;
Ferri–Gagliardi, Pacific J. Math. 100 (1982), §4,
DOI 10.2140/pjm.1982.100.85, twierdzenie główne.

M1 delty: dla komórki (S,R) przejścia przy dodatnich
współrzędnych S możliwe wyłącznie w kolorach dopełnienia.
Normalizacja współrzędnych daje iloczyn wnętrza komórki
i otwartego stożka nad kodem reszty. Ciągłość odwrotności
w wierzchołku stożka przez ograniczenie do zwartych
otoczeń i bijekcję do Hausdorffa; dla wierzchołka
stosujemy strukturę PL stożka. Lokalna homologia
uzasadniona przez poziom rho+r=eta, łączenie sfery
i ogniwa oraz zawieszenie. Kryterium PL: otwarte gwiazdy
pierwotnych wierzchołków pokrywają kod; ogniwo po
podziale barycentrycznym to łańcuchy większych komórek,
odpowiadające jednoznacznie komórkom reszty. Zatem
warunek sferyczności konieczny i wystarczający.
W przypadku częściowych kodów brak krawędzi odpowiada
wolnej ścianie; link pełnego łańcucha komórki w podziale
jest podziałem reszty, więc kryterium kule/sfery
oraz opis brzegu z wolnych ścian są poprawne.
Kod torusowego ogniwa ma lokalną homologię Z^2
w stopniu 2, co wyklucza nawet topologiczną
3-rozmaitość z brzegiem.

M2: odróżniono strukturę PL od samej topologii i
homologii, wymiar zero reszty osobno. Warunek dipola
przez różne reszty dopełniających kolorów gwarantuje
różnych zewnętrznych sąsiadów i brak pętli.
Spójność po usunięciu pojedynczego wierzchołka reszty
wynika z parzystości liczby wierzchołków w składowych
dla każdego koloru doskonałego skojarzenia. Wymusza to
spójność po eliminacji dipola; dwudzielność zachowana.
Dla n-dipola bezpośredni dowód PL przez dwa modele
łączenia brzegu ściany z odpowiednio dwu- i czterokrawędziową
ścieżką, PL-homeomorfizm ustalający zewnętrzny brzeg.
Uwzględniono ewentualne pozostałe utożsamienia brzegowe
i n=1. Ogólne zachowanie typu PL przy h-dipolu i
twierdzenie o równoważności krystalizacji przyjęte jako
zewnętrzne, nie przypisano im nieprzeprowadzonego dowodu.
Redukcja do krystalizacji przy pomocy 1-dipoli i
ściśle malejącej liczby wierzchołków udowodniona pod
założeniem twierdzenia o zachowaniu typu PL.
Zachowano rozróżnienie skończonego świadectwa
równoważności od ogólnego algorytmu homeomorfizmu.

DG-01 dwa przejścia: n>=1, k<n, zbiory S i I,
normowanie wyłącznie dodatnich mianowników,
niepuste reszty, brak dodatkowych identyfikacji,
zamknięta PL-rozmaitość jako hipoteza twierdzeń
o ogólnych dipolach, częściowe kodowanie brzegu,
PL vs topologiczne i lokalna homologia. R3/S3/E3:
pełne nazwy, spójne etykiety, brak całek, przykład
torusowego ogniwa, schemat n-dipola, dwa jawnie
oznaczone wyniki bibliograficzne. Brak duplikatów
i nierozwiązanych lokalnych celów.

Test test_tgrf10_links_dipoles.py: jawne modele
S^3 i torusowego ogniwa, 600 losowych sprawdzeń
incydencji reszt i wstawienie/eliminacja n-dipola,
porównania homologii nad F2/F3, 1235 poprawnych
dowolnych dipoli (kontrola kombinatoryczna, nie
roszczenie dowodu PL), 8 jawnych i 400 losowych
częściowych kodów — PASS.

Skład kumulatywny 104 strony, SHA256
`67b184247544e89c52f406c7b8db118e8b876d4f3ba6e754cd28756f24175236`.
Strony 98–104 sprawdzone wizualnie. Usunięto ostrzeżenie
o polskim znaku w trybie matematycznym i przepełnienie
nagłówka twierdzenia. Skład bez ostrzeżeń i przepełnień,
siedem odziedziczonych łagodnych underfull.
Bez cząstkowej wysyłki PDF.
