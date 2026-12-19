# AA-26 — druga stabilizacja E/DG-01 (2026-12-06)

Odrębny pełny odczyt źródła na 1d72a56f7cec9de81661bbc094457ffa5a0818fc. Blob dd704a1e9f89ad89955ea00130e0502b2b832c25 zgodny z pierwszym czystym odczytem. Wszystkie 12 zależności porównano z bieżącym katalogiem plików na tym samym SHA: 12/12 zgodnych. Nie wykryto koniecznej poprawki. Stabilizacja 2/2; sceptyczny +1 pozostaje osobnym przebiegiem.

## Kontrola 12 dowodów
1. Unitarność: A hermitowska dodatnia nawet dla grupy trywialnej; prawostronne mnożenie hg permutuje H. Dodatniość det P pozwala wybrać dodatni pierwiastek skalara; det S=1, sprzężenie niezmienione.
2. Pełne podniesienia: równanie M²=I oraz det M=1 wykluczają mieszane wartości własne, M=I nie jest inwolucją. Jądro rho to ±I; dla nieparzystego H przecięcie z nim jest trywialne. W przypadku parzystym włączenie w obie strony wynika z obecności jądra.
3. Dic_n: relacja jaj^(-1)=a^(-1) umożliwia redukcję wszystkich słów; j^(-1)=a^(-n)j, gdyż j²=a^n i a^n=a^(-n). Postacie normalne różne w obrazie macierzowym. Iloraz redukuje wykładnik a modulo n; n=2 poprawne.
4. Przeciwobrazy: n=1, generator rzutowy o dwóch punktach stałych, pełny zbiór pierwiastków lambda^(2n)=1; w przypadku D_n orbita dwupunktowa AA-25, również D2. Normalizacja przez skalowanie zmienia c na d²c; nad C istnieje d i reprezentant SL2. Obraz generatorów oraz -I zapewniają pełność.
5. Rzędy podniesień: osobno identyczność, m parzyste i nieparzyste, a także dowolny k względnie pierwszy z m. Ponieważ u^(2m)=I i m dzieli rząd u, nie ma trzeciej możliwości. Dla parzystego m oba mają rząd 2m, dla nieparzystego dokładnie jedno ma rząd m.
6. Charakter obrotów: iniektywność zapewnia zachowanie rzędu; ślady dla m<=4 jednoznaczne, dla 5 dwie wartości. Centralizator c w S5 jest cykliczny rzędu 5 i zawarty w A5. Permutacja x->2x+b nieparzysta, więc c i c² reprezentują różne klasy. Sprzężenie przez nieparzystą permutację nie zachowuje klasy c, zamienia zatem obie; to uzgadnia charaktery na całej grupie.
7. Operator splatający: równość charakterów implikuje równoważność nad C przez rozkład Maschkego i niezależność charakterów. Wielomian rzeczywisty det(X+tY) jest niezerowy, skoro w i daje det Z. D=L^T L dodatnia i odwracalna, komutuje z r1, podobnie D^(-1/2). Q0 ortogonalna, splata reprezentacje; korekta znaku w wymiarze 3 zachowuje sprzężenie.
8. Klasyfikacja: pełne przeciwobrazy i unitarność; sprzężenie obrazów przez Q daje sprzężenie grup przez jego podniesienie U. Nieizomorficzność rodzin: cykliczność, rząd, a dla nakładających się rzędów 24,48,120 elementy rzędu 12,24,60 w Dic_n nie występują w odpowiednich grupach binarnych.
9. Kwaterniony: M(i)M(j)=M(k), M(j)M(i)=-M(k); homomorfizm i bijekcja na SU2 wynikają z postaci macierzy. Wzór -i M(x) i zmiana współrzędnych P; det(-P)=1, więc sprzężenie można podnieść przez pi. Kolumny macierzy obrotu zgodne ze wzorem na sprzężenie kwaternionowe.
10. Prymitywność: istnienie wspólnej prostej dla grupy cyklicznej i odwrotny kierunek przez unitarność; skończona podgrupa C* zawarta w grupie pierwiastków z jedności. Dic_n ma nieuporządkowaną parę osi, lecz nie jest cykliczna. Pozostałe typy nie mają orbit długości <=2 (AA-25).
11. Forma orbity: funkcjonały o wspólnym jądrze proporcjonalne; produkt niezerowy w C[x,y], więc charakter jednoznaczny. Kolejność działania przez h^(-1) daje homomorfizm, znak -I zgodny ze stopniem.
12. Minimalny stopień: dodatni stopień gwarantuje co najmniej jedną prostą zer; również przypadek F(x,y)=cy^d. Rozkład F(z,1) i homogenizacja dają dokładnie d czynników z krotnościami. Zbiór różnych prostych niezmienniczy, zawiera orbitę, zatem dwie nierówności dają równość.

## Przykłady i argumenty poza proof
- Q8: AJ=-JA, kwadraty -I, iloraz V4 i odróżnienie od C2^3 przez inwolucje. Nierozszczepialność rozszerzeń: przekrój jest iniektywny, obraz inwolucji nie może należeć do jądra; jedyna inwolucja SL2 należy do jądra.
- Tabele: wykonano odrębną enumerację wszystkich permutacji S4 i A4 oraz A5 (parzystość przez inwersje, rząd przez NWW długości cykli). Otrzymano dokładnie wszystkie trzy rozkłady z tekstu i odpowiadające im rozkłady podniesień 2T/2O/2I. Dodatkowo sprawdzono 154 równości (a^k j)^2=a^n dla 2<=n<=12 w postaciach normalnych: PASS. Skończone obliczenia są kontrolą przykładów, nie dowodem twierdzeń ogólnych.
- Generatory: h permutuje osie w cyklu, i,j generują czteroelementową grupę zmian znaków. r daje transpozycję osi z dokładnością do znaku, h daje 3-cykl, stąd pełne S3 i jądro czteroelementowe. Dla u norma wynosi (phi²+(phi-1)²+1)/4=1. R zachowuje v i cyklicznie permutuje w_i, a liniowość daje zachowanie ich przeciwnych. Wektory rozpinają R³, więc rząd R=5, z orbity v i stabilizatora wynika pełny obraz rzędu 60. Każdy model zawiera -1. Sprawdzono ponownie znaki w macierzy R oraz przejście P między modelami.
- xy: A zachowuje iloczyn współrzędnych, J^(-1) wysyła (x,y) na (-y,x), więc charakter ma wartość -1 na J, a kwadrat jest niezmiennikiem. Końcowy tekst poprawnie ogranicza wniosek do stopni 4,6,12 i klasyfikacji skończonej prymitywnej grupy Galois, nie dowodzi pełnych warunków algorytmu Kovacica.

## Zależności i technika
Ponowiono kontrolę 18 etykiet, 22 wystąpień zwykłych odsyłaczy oraz dodatkowego atlasref do AL-24 na zgodnym źródle. 12 zależności zgodnych z pierwszym odczytem:
- chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex: e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e
- chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex: 2423971275a161e72b43a34fa15c80d47a1af6e7
- chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex: 46d02659ef36db23bcc2cc68f95999673a5ad36a
- chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex: 570163973a744a4221fd8122b90efccaaaa0ec6c
- chapters/pl/abstract_algebra/07-grupy-wolne-prezentacje-i-twierdzenie-nielsena-schreiera.tex: 1a8729503b80fa89eaeeac1ef18de4e6dc8fc0f3
- chapters/pl/abstract_algebra/25-skonczone-podgrupy-pgl2.tex: 31086ba7943f63da334cfdf746db8b6ef6f23caf
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 667e439d8792bb6b55a2c0ceabb278fa7fe83533
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: 55315dd98593584d2a002ac253c0caf29512d136
- chapters/pl/representation_theory/01-reprezentacje-grup-i-twierdzenie-maschkego.tex: d6dbcf78b50258aa8470a86bf55a42bb3834e55e
- chapters/pl/representation_theory/02-lemat-schura-charaktery-i-ortogonalnosc.tex: 5b9d126cab593842c802073f5c3b501912bbc695
- chapters/pl/linear_algebra/24-grupy-pin-spin-i-spinory.tex: 74651f84d04e3d2df49fa82301aa1faffe265eef
- chapters/pl/differential_algebra/08-trzeci-przypadek-kovacica-i-skonczone-grupy-galois.tex: 68b9b66d9722f2d4904373dd6493146f4c2458ce

Nie uruchamiano ponownie CI: istnieje PASS 47584523858 (3724 testy, kompilacja, artefakt 15959729379) po ostatniej zmianie źródła; przed formalnym odbiorem trzeba sprawdzić zgodność wejść. Nie wykonywano nowej kontroli wizualnej PDF ani runtime historycznego aliasu. Nie zmieniano TeX i nie dodawano przykładów. E3/DG-01 jeszcze otwarte.
