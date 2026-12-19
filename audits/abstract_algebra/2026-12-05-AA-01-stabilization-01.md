# AA-01 — stabilizacja 1 (E i DG-01), 05.12.2026

Źródło: chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex, blob e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e. Zależność tematyczna: chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex, blob 9d6d012c509a7a3317407a92ddfc9506624284f1. Porównano z raportem naprawczym z 05.12; źródła bez zmian. Przeczytano pełne źródło rozdziału, a nie tylko zmienione bloki.

## E — kontrola 8 przykładów oraz 2 uwag
- Monoidy: składanie jest wewnętrzne, identyczność neutralna; dla stałej c złożenie c∘g nie jest identycznością na zbiorze co najmniej dwuelementowym. Przypadek jednoelementowy poprawny.
- Grupy liczbowe: dodatniość odwrotności, domknięcie, neutralność; 2x=1 w Z niemożliwe przez parzystość.
- S3: od prawej do lewej, obrazy st=(2,3,1), ts=(3,1,2), liczność 3·2·1; sześć różnych bijekcji.
- A4: każdy trzyelementowy nośnik daje dwie orientacje, podwójne transpozycje są trzy, znak +1, 1+8+3=12.
- GL/SL: AB i BA różnią się na przekątnej także w charakterystyce 2; rozszerzenie blokowe zachowuje nieprzemienność; det(AB^-1)=1 i wcześniejsze kryterium podgrupy. GL1 przemienna, SL1 trywialna.
- D4: j↦c−j daje srs(v_j)=v_(j−1); osiem postaci normalnych i mnożenie z wykładnikami modulo 4 i 2. Odejmowanie kwadratów odległości daje ortogonalność p−q do dwóch niezależnych wektorów, stąd p=q; osiem możliwości obrazów sąsiednich wierzchołków.
- Suma podgrup: n=2(−n)+3n; HK w S3 nie zawiera ts ani odwrotności st; oba czynniki ts należą do HK.
- Z/12Z: tabela podgrup zgodna z dzielnikami, 8,4,0 daje rząd 3, jednostki modulo 12 to 1,5,7,11.
- Uwagi: łączność nie daje przemienności; kontrprzykład A4 bez podgrupy rzędu 6 ma rzeczywisty dowód w AA-02 (normalność indeksu 2, klasy trójcykli mają rząd dzielący 2 i 3, sprzeczność 9>6).

## DG-01 — pełna kontrola 12 dowodów
1. Neutralny i odwrotności: dwustronność, skracanie po właściwej stronie, istnienie i jednoznaczność obu rozwiązań.
2. Potęgi: wszystkie znaki m,n, przypadek zero, indukcja dla wykładników nieujemnych, odwracanie iloczynu i komutowanie potęg przy gh=hg.
3. Kryterium podgrupy: (1)⇒(2)⇒(3)⇒(1); przypadek skończony wykorzystuje dodatnią potęgę równą e, także j−i=1.
4. Znak: sąsiednia zamiana zmienia parzystość, sortowanie kończy się przez malejącą liczbę inwersji; n=1 dopuszczalne, bijekcja znaków wymaga n≥2. Kryterium podgrupy jest wcześniej.
5. Przecięcia: zawierają e i są domknięte na xy^-1, pusta rodzina daje G.
6. Generowanie: pusty iloczyn i pusty zbiór generatorów, odwrotność słowa, obie inkluzje z minimalności.
7. Rząd: dzielenie z resztą także dla wykładników ujemnych, minimalność dodatniego d, różność reszt, przypadek nieskończony.
8. Klasyfikacja cyklicznych: dobrze określona suma klas dla d≥1, zachowanie działania, iniekcja i surjekcja, grupa trywialna d=1.
9. Podgrupy Z: H={0}, minimalny dodatni element w przypadku nietrywialnym, reszta należy do H, jednoznaczność d.
10. Podgrupy cyklicznych: przeciwobraz przez surjekcję, k=0 w przypadku trywialnym nieskończonej grupy, k>0 dla n skończonego, liczność n/k i jednoznaczność.
11. Bézout: zbiór kombinacji całkowitych ma element dodatni, reszty należą do zbioru, każdy wspólny dzielnik dzieli d.
12. Rząd potęgi: n'=n/NWD(n,k)>0, Bézout daje n'|m, przypadki k=0 i k<0 poprawne, równość podgrup z równości skończonych rzędów.

Kontrola statyczna wykonana na źródle: 24 różne etykiety, prawidłowo zagnieżdżone środowiska begin/end, sześć różnych celów ref (pięć lokalnych, jeden tematyczny w AA-02, sprawdzony). Nie stwierdzono koniecznej korekty matematycznej, semantycznej lub redakcyjnej. Pierwszy czysty odczyt obu standardów po poprawce. Nie jest to drugi odczyt ani potwierdzenie sceptyczne. Nie uruchomiono CI ani kompilacji, nie sprawdzono PDF. Formalne E3 i DG-01 pozostają otwarte. Nie dodano treści ani przykładów.
