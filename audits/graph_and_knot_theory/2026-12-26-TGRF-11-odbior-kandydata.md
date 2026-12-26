# TGRF-11 — grafy przestrzenne w wymiarze trzy

Nowy nieaktywny kandydat, blob `2081ea039ab462f15d38bb16f8c38a4d7e6040ff`.
16 nowych etykiet, 6 dowodów, 2 przykłady, 2 TikZ.
Dwie kwalifikowane kwerendy GW-18::sec:kt-linking
sprawdzone w historycznym rozdziale. Wszystkie cele
lokalne istnieją, brak duplikatów. Nie powtarzamy
pełnej teorii węzłów i splotów.

M1: zanurzenie grafu prostego przez odcinki na
krzywej momentów; determinant Vandermonde'a
rozróżnia cztery końce, niezależność afiniczna
trzech wyklucza zbieżność odcinków sąsiednich.
Multigraf upraszczamy przez wstawienie dwóch
wierzchołków do każdej krawędzi. Regularne
otoczenie drzewa jest kulą, pozostałe krawędzie
dają g=m-n+1 uchwytów indeksu jeden. Brzeg jest
orientowalny spójny i ma chi=2-2g; homologia
otoczenia z retrakcji na graf. Mayer–Vietoris
dla kołnierza brzegu w S^3 daje izomorfizm
H1(Sigma_g)=H1(N)⊕H1(X); H1(X) wolna rzędu g.
Diagram podnosimy przez osobną wysokość każdego
wystąpienia skrzyżowania, interpolacja dwóch
realizacji zachowuje wszystkie ścisłe nierówności
wysokości. Nie utożsamiamy izotopii zanurzeń
z nieudowodnionym przedłużeniem na otoczenie.
Izotopia otoczenia zachowuje węzły z cykli
i liczby splecenia par rozłącznych cykli.
Jawne dwa zanurzenia grafu z mostem różni
jedno przecięcie z dyskiem vs brak przecięć.

M2: dokładny dowód twierdzenia Conwaya–Gordona
dla K6. Parzystość liczby splecenia równa
stopniowi modulo 2 mapy Gaussa, zatem nie
zmienia się w ciągłej deformacji przy
rozłącznych składowych. Przy zmianie
skrzyżowania nieincydentnych krawędzi
ab,cd zmieniają się modulo 2 dokładnie
dwie pary trójkątów, a dla incydentnych zero.
Ogólna pozycja ruchu po jednym pomocniczym
wierzchołku, unikanie prostych i poprzeczne
przecinanie płaszczyzn wyznaczonych przez
trzech nieruchomych wierzchołków zapewniają
skończenie wiele poprzecznych zdarzeń.
Wspólny zestaw generycznych pozycji dla
obu zanurzeń dostępny przez skończone warunki.
Kryterium przecięcia trójkąta i odcinka
na krzywej momentów wynika z jedynej
zależności afinicznej pięciu punktów,
o naprzemiennych współczynnikach;
wyczerpująca tabela dziesięciu par
daje pięć przecięć, czyli 1 modulo 2.
Pełne twierdzenie K7 o cyklu Hamiltona
i twierdzenie Kauffmana o ruchach diagramów
grafów z niesztywnymi wierzchołkami
wskazano wyraźnie jako wyniki zewnętrzne:
Kauffman, Invariants of Graphs in Three-Space,
Trans. AMS 311 (1989), 697–710, tw. 2.1;
Conway–Gordon, Knots and links in spatial graphs,
J. Graph Theory 7 (1983), 445–453,
DOI 10.1002/jgt.3190070410.
Nie przenosimy bez zmian ruchu V
na modele ze sztywnym wierzchołkiem.

DG-01 dwa przejścia: skończone grafy i kategorie
PL/topologiczna, realizacja geometryczna,
rozdzielność cykli w liczbie splecenia,
hipotezy spójności przy ciele uchwytowym,
wspólny kołnierz w ciągu Mayera–Vietorisa,
interpretacja rzutów i niezależność od
oznaczeń. Niezależność afiniczna i
poprzeczność przecięć w modelu momentowym,
dwa pozostałe wierzchołki w dowodzie K6,
orientacje i parzystość. E3/R3/S3:
pełne nazwy, indukcja względem liczby,
jawne przywołanie wyników zewnętrznych,
poprawne schematy dwóch ruchów i dwóch
zanurzeń, brak całek.

Test test_tgrf11_spatial.py — PASS:
8000 dokładnych przecięć naprzemiennych
trójek i par punktów krzywej momentów,
1000 losowych prostoliniowych zanurzeń K6,
105 możliwych par krawędzi zmieniających
skrzyżowanie, 2 modele grafu z mostem.
Rachunki przecięć przez dokładne ułamki
i wyznaczniki, nie numeryczne przybliżenia.

Skład kumulatywny 112 stron, SHA256
`c2fd0480d3626ff02f54df6e01fab8a2e74aa3e76aa46bc5b7cef3486521cc0d`.
Strony 106–112 sprawdzone wizualnie, w tym 109–110
w powiększeniu. Bez ostrzeżeń i przepełnień,
osiem łagodnych underfull (siedem odziedziczonych).
Bez cząstkowej wysyłki PDF.
