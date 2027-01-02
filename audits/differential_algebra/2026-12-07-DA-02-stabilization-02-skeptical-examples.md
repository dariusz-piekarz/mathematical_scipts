# DA-02 — druga stabilizacja teorii i sceptyczny odbiór przykładów (07.12.2026)

Zakres: projekt rozdziału Pierścienie i wielomiany różniczkowe.
Źródło: drafts/pl/differential_algebra/02-pierscienie-i-wielomiany-rozniczkowe.tex.
Blob: 70b4f9096006590df3196ad5151792cabf5f5bb6, identyczny z pierwszym czystym odczytem.
Poprzedni raport: audits/differential_algebra/2026-12-07-DA-02-stabilization-01-examples.md.
Nie zmieniono źródła i nie powtarzano rachunków przykładów.

## Druga stabilizacja teorii (2/2)
1. Definicje pierścienia i homomorfizmu różniczkowego nie wymagają ciała ani charakterystyki zero. Równość D1=2D1 korzysta tylko z grupy addytywnej; odejmowanie nie wymaga odwracalności 2. C_R jest podpierścieniem z tą samą jedynką, również w przypadku pierścienia zerowego. Definicja komutacji ma zgodne dziedziny i przeciwdziedziny.
2. Przecięcie rodziny ideałów zawierających A jest niepuste jako rodzina (R należy do niej). W dowodzie generowania wszystkie sumy są skończone; D^0 uwzględnia A, a D zwiększa indeks generatora, więc ideał jest stabilny. D(I) zawarte w I jest warunkiem dobrego określenia D na ilorazie, także zerowym. Jądro jest ideałem na podstawie AA-09, a komutacja zapewnia jego stabilność. Nie użyto odwracalności elementów R.
3. Dla dowodu o pierwiastniku: w uogólnionym wzorze Leibniza współczynniki są liczbami całkowitymi, a indeksy nieujemne. Przy sumie n i n czynnikach jedyny składnik bez czynnika a ma wszystkie indeksy równe 1. Wniosek wykorzystuje przynależność a do pierwiastnika, nie do samego I; wolno więc redukować modulo pierwiastek. Odwracalność n! pochodzi ze struktury algebry nad Q. Lokalizacja: tożsamość dla reprezentantów korzysta z rv=us, różniczkowania tej równości oraz niezerowości sv; wzory sumy i iloczynu mają wspólny mianownik s²v². Mianowniki nie muszą być stałymi; jednoznaczność z reguły iloczynu dla s i s^(-1). Nie rozszerzono twierdzenia na pierścienie z dzielnikami zera.
4. Pierścienie skończenie wielu zmiennych są zagnieżdżone; operator D może przesunąć wielomian do kolejnego pierścienia, co jest dozwolone w ich sumie. Pochodna współczynników nie zakłada ich stałości, pochodne formalne nie różniczkują współczynników. Reguła iloczynu uwzględnia wykładnik zero przez pominięcie zerowych składników. Homomorfizm podstawienia na każdym etapie pochodzi z AA-11, zgodność ograniczeń daje jeden homomorfizm na sumie. Komutację sprawdza się na współczynnikach i generatorach, następnie na skończonych sumach i iloczynach; jednoznaczność wymusza obrazy wszystkich y_i^(j).
5. Rząd dotyczy wielomianów rzeczywiście zależnych od zmiennych; niezerowe elementy K mają rząd -nieskończoność, zero wyłączono. Dla k=1 pozostała część nie zawiera y^(r+1). W kroku indukcyjnym DS_P ma rząd co najwyżej r+1, DQ_k co najwyżej r+k, więc oba składniki resztowe nie zawierają y^(r+k+1). Współczynnik S_P jest niezerowy, ponieważ najwyższy wykładnik jest dodatni, a charakterystyka K wynosi zero. Nie ma wniosku o nieznikaniu S_P po podstawieniu.
6. Podstawienie jest określone dla każdego punktu z L^m bez założenia różniczkowego domknięcia L. Jądro właściwe, gdyż homomorfizm zachowuje jedynkę, i pierwsze dzięki brakowi dzielników zera w L. D(I_a) zawarte w I_a wynika z komutacji, a nie z różniczkowania równania względem współrzędnych punktu. Z A zawartego w I_a wynika [A] zawarte w I_a, następnie pierwiastek [A] zawarty w I_a dzięki radykalności ideału pierwszego (również bezpośrednio przez brak nilpotentnych elementów niezerowych w L). Odwrotne zawierania zbiorów rozwiązań mają właściwy kierunek.

Wynik: 6/6 sekcji, 6/6 dowodów, druga czysta stabilizacja. Teoria ma dwa czyste odczyty na tym samym blobie. Odrębny sceptyczny odbiór teorii pozostaje otwarty.

## Sceptyczny odbiór przykładów (1+1)
Wykorzystano świadectwo jednorazowego audytu rachunkowego z poprzedniego raportu. Kontrola dotyczyła hipotez, zasadności przejść, zakresu i wniosków, bez ponownego przeliczania.

1. W obu pierścieniach współczynniki nie mają torsji całkowitej, a rozkład wielomianu jest jednoznaczny. Wniosek dotyczy dokładnie pierścieni stałych Q i Z; nie uogólniono go na charakterystykę dodatnią.
2. Rozróżniono dwie derywacje na tym samym pierścieniu. Jedynka w ideale różniczkowym implikuje cały pierścień. Argument o stopniu uzasadnia, że x nie należy do (x²); przykład nie utożsamia ideału różniczkowego z radykalnym.
3. Hipoteza pierwszości p zapewnia, że F_p jest ciałem. Odsyłacz do AA-12 dotyczy dokładnie pierwiastnika potęgi ideału (x) nad dowolnym ciałem. Wniosek nie przeczy twierdzeniu o Q-algebrach, ponieważ F_p nie jest taką algebrą.
4. Wartość Dx=1 oraz wybór a w K są jawne; podstawienie jest różniczkowe i używa kolejnych pochodnych a, a nie niezależnych wartości zmiennych formalnych. Obie ścieżki obliczeń mają uzasadniony wspólny wynik, zgodny z własnością uniwersalną.
5. Formalny separant jest niezerowy w K{y}, ale jego wartość w rozwiązaniu zerowym znika. Wniosek o niedopuszczalności dzielenia na całym zbiorze rozwiązań jest właściwy; nie wyklucza dzielenia na części, gdzie separant nie znika.
6. Zmienna t jest formalna, nie zakłada się istnienia wykładniczej funkcji wymiernej. Derywacja na K[t] jest określona przed zastosowaniem własności uniwersalnej. Odwzorowania między ilorazem i K[t] są dobrze określone i wzajemnie odwrotne na wszystkich generatorach. Argument stopni obejmuje stałe wielomiany oraz zerowy licznik pochodnej. Rozwiązanie niezerowe istnieje w rozszerzeniu K(t), a nie w K, więc nie ma sprzeczności z poprzednim wnioskiem. Przedłużenie derywacji na ciało ułamków spełnia hipotezy stwierdzenia o lokalizacji dziedziny.

Wynik: 6/6 przykładów po sceptycznym odbiorze. Procedura 1+1 zakończona merytorycznie. Nie pojawiła się potrzeba powtórzenia rachunków ani poprawki TeX.

## Zależności i technika
- DA-01: 88b323410312d10d60d9fd39bf99ce2b6f4002b7
- AA-09: ee2571b14268c5b02146afc91da7cea83eb03fa7
- AA-11: 2f2acd42686a863c26294c0dcdf44ccad76a0954
- AA-12: 3b434de8c555b8ed7c86141e4f25947a94a77f74

4/4 bloby zgodne, 16/16 etykiet unikalnych, 15/15 różnych celów odsyłaczy obecnych w źródłach, środowiska zbilansowane. W czterech bezpośrednich rozdziałach zależnych nie znaleziono jawnych odsyłaczy zwrotnych do etykiet szkicu. Nie jest to globalny audyt zależności.

Nadal nie wykonano migracji, importu AA- w preambule, CI ani odbioru PDF. Nie zmieniano aktywnych rejestrów DA, ponieważ DA-02 w aktywnym katalogu wciąż oznacza twierdzenie Liouville'a. Następnie: sceptyczny odbiór teorii, pełna kontrola przed migracją i integracja; po integracji kontrola zgodności, bez powtarzania odebranego materiału.
