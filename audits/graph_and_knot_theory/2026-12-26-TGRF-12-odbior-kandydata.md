# TGRF-12 — grafy dualne triangulacji trójrozmaitości i szkielety

Nowy nieaktywny kandydat, blob `e87ecb34d240d9f038c8b70152b526a6faede77d`.
12 nowych etykiet, 6 dowodów, 2 przykłady, 1 oryginalny TikZ.
Wszystkie odsyłacze lokalne rozwiązują się, brak duplikatów.
Korzystamy z TGRF08–10, nie powtarzamy teorii triangulacji
i ogólnego kodowania n-wymiarowego.

M1: dla grafu 4-kolorowanego każda reszta trzech
kolorów daje zamkniętą spójną powierzchnię.
Chi=sum liczby reszt dwóch kolorów minus |V(R)|/2,
zatem chi=2 rozpoznaje sferę PL w wymiarze dwa.
Pozostałe ogniwa (cykl 2-kolorowy i para punktów)
dają właściwe modele lokalne poza wierzchołkami.
Blok dualny jest stożkiem nad kompleksem
łańcuchów właściwych nadkomórek, który
utożsamia się z podziałem reszty odpowiednich
kolorów. Dwuszkielet dualny: czworościany jako
wierzchołki, trójkąty jako krawędzie, reszty
dwukolorowe jako brzegi dwukomórek.
Wycięcie stożkowych otoczeń pierwotnych
wierzchołków daje zwarte PL-3-rozmaitości
z brzegiem powierzchni reszt. Jednolita
radialna deformacja na podstawy bloków
ustala dwuszkielet i jest zgodna na przecięciach.
Prezentacja pi1 przez drzewo i obchody
dwukolorowych cykli wynika z twierdzenia
van Kampena; pokrycie sferycznych komponent
brzegu kulami nie zmienia pi1.

M2: odróżniono idealne triangulacje jako
model topologiczny od metryki hiperbolicznej.
Wnętrze zwartego modelu jest homeomorficzne
z kodem bez wierzchołków przez liniową zmianę
parametru stożkowego, zachowującą podstawy.
Chi(M)=sum c(I) minus 2p liczymy przez
komórki dualnego szkieletu; sumując chi
trójkolorowych reszt, każda dwukolorowa
reszta zostaje policzona dokładnie dwa razy,
więc chi(brzegu)=2chi(M).
Jawne kody L(p,q): wolne cykliczne działanie
na S^1*S^1 przez przesunięcia 2 i 2q, p>=2,
gcd(p,q)=1. Komórki mają p-elementowe orbity,
kolory zachowane; f-wektor (4,4p+4,8p,4p)
i 4p wierzchołków grafu. Inwolucje są dobrze
określone na orbitach i bez punktów stałych
dzięki zmianie parzystości jednej współrzędnej.
Warunek spójności współdziałających
czworościanów poprzez ściany zawierające
ustaloną komórkę zapewnia iniektywność
odwzorowania z kodu do ilorazu, nie tylko
zgodność abstrakcyjnego sąsiedztwa.
Ogniwa wierzchołków łączenia przed ilorazem
są zawieszeniami okręgu, czyli PL-sferami.
Działanie wolne daje nakrycie uniwersalne,
pi1=Z/pZ, a H1 przez abelianizację.
Cztery wierzchołki kodu dają krystalizację.

DG-01 dwa przejścia: spójność i zamkniętość
powierzchni reszt, wymiar komórek i ogniw,
warunek brakującego koloru, czystość,
domknięte podstawy bloków, zgodność deformacji,
odwzorowania na orbitach i hipotezy względnej
pierwszości, brak zera w obu zespolonych
współrzędnych S^3. E3/R3/S3: pełne nazwy,
odrębne role grafu i dwuszkieletu, brak całek,
przykłady S3, RP3 i L(3,1), schemat
przyklejenia dwukomórki i retrakcji kołnierza.

Test test_tgrf12_3manifold_codes.py: S3 i
31 kodów rozmaitości soczewkowych
dla 2<=p<=10, gcd(p,q)=1, dokładna postać
normalna Smitha nad Z (SymPy) daje
pojedynczy składnik torsyjny p.
250 losowych kodów i sprawdzenie
charakterystyki Eulera brzegu
z niezależnego zliczania reszt — PASS.

Skład kumulatywny 118 stron, SHA256
`be64a0f3d5e091573ddb9ca461011e05b9a2b4efc9c6c6a10c1f701279cd6980`.
Strony 113–118 sprawdzone wizualnie.
Brak ostrzeżeń i przepełnień, dziewięć
łagodnych underfull (osiem odziedziczonych).
Bez cząstkowej wysyłki PDF.
