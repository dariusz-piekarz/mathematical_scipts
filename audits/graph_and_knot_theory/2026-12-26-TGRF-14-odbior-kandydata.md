# TGRF-14 — diagramy Heegaarda, grafy przecięć i rekonstrukcja

Nowy nieaktywny kandydat, blob `788294bc3d423ea9c2d34be2df70171ab134d27d`.
17 etykiet, 7 dowodów, 2 przykłady, 1 oryginalny TikZ.
Odsyłacz GW-62::sec:gw62-heegaard ma rzeczywiste
źródło; materiał Floera nie jest tutaj powielany.

M1: jawna konstrukcja rozkładu Heegaarda z triangulacji.
Dla 0<eps<1/6 kule wierzchołkowe to t_i>=1-3eps,
rurowe otoczenia krawędzi wyznaczają
t_u+t_v>=1-eps i t_u,t_v<=1-3eps.
Dodatni zakres t_u przy ustalonym r wynika
z eps<1/6; ogniwo krawędzi jest okręgiem,
stąd dysk razy przedział. PL przez zgodne podziały
graniastosłupów o tej samej kombinatoryce.
Obszary różnych rur są rozłączne poza kulami
wierzchołkowymi; suma nierówności daje sprzeczność.
Dopełnienie w czworościanie jest wypukłą kulą,
sklejaną wzdłuż rozłącznych dysków na ścianach.
Dwa szkielety grafowe dają ciała uchwytowe,
wspólny brzeg wymusza równość obliczonych rodzajów.
Rekonstrukcja z pełnego układu meridianów przez
kompresje, zakrycie sfery i odwrócenie opisu uchwytowego.
Grupa fundamentalna z czytania przecięć w kolejności,
van Kampen i niezmienność przy dołączaniu trójkuli.
Abelianizacja: kolumny macierzy algebraicznych
przecięć to relacje, postać Smitha daje coker.
Diagram genus jeden, parzysta i przeciwna orientacja
krzywych; model S³ z dwóch torusów pełnych oraz
S¹×S² z podwojenia torusa.

M2: odróżniono graf dwudzielny punktów przecięcia
od grafu rzeczywiście zanurzonego na Σ.
Jawne dwie krzywe torusowe z dwoma przecięciami,
znaki (-,+) i (+,+), homologia Z albo Z/2.
W przypadku komórkowym układ rotacji i
oznaczenie krzywych odtwarzają diagram;
bez komórkowości trzeba znać powierzchnie
dopełniające i ich sklejanie. Doskonałe
skojarzenia odpowiadają wyborowi po jednym
przecięciu na każdej krzywej, permanent przez
sumy oraz znakowany rachunek Leibniza daje det.
Ruch sliding dodaje podpisany wiersz lub
kolumnę (relacja brzegu pary spodni); stabilizacja
dodaje blok ±1; kokerny zachowane.
Nie mylimy permanentu z niezmiennikiem.
Ogólne twierdzenie o wspólnej stabilizacji
Reidemeistera–Singera i diagramowe wersje
przyjęte jako wynik zewnętrzny: P. Ozsváth,
Z. Szabó, An introduction to Heegaard Floer
homology, Clay Math. Proc. 5 (2006), sekcja 2
https://web.math.princeton.edu/~petero/Introduction.pdf.

DG-01 dwa przejścia: zamknięta spójna orientowalna
PL-3-rozmaitość, triangulacja kombinatoryczna,
typy i rozłączność dysków, wyjątek g=0,
parametry barycentryczne i pełne układy meridianów,
znaki przecięć, kolejność i punkt bazowy w słowach,
macierze całkowite i odpowiadające grupy.
R3/S3/E3: pełne nazwy, nie używamy teorii Floera
przed jej wprowadzeniem; jeden czytelny schemat
przecięć z przeciwnymi i zgodnymi znakami,
brak całek. Wszystkie cele lokalne istnieją,
brak duplikatów.

Test test_tgrf14_heegaard.py: 5456 dokładnych
punktów siatki barycentrycznej dla ucięcia
czworościanu, 3 jawne diagramy rodzaju jeden,
500 losowych testów doskonałych skojarzeń,
znaków, permanentów, wyznaczników, postaci Smitha
i stabilizacji, dodatkowo pierwotne kierunki
torusowe z przedziału -10..10 — PASS.

Skład kumulatywny 144 strony,
SHA256 `3c725a030833c0d999b2e1c2f392c2339b2c67a8927ee23ed065915ee39b4108`.
Strony 138–144 sprawdzone wizualnie.
Brak ostrzeżeń i przepełnień, dziewięć
odziedziczonych łagodnych underfull.
Bez cząstkowej wysyłki PDF.
