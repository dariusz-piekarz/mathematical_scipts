# AM1 — stabilizacja 2+1 projektów szeregów i aproksymacji (05.12.2026)

Zakres roboczy, nie całe rozdziały. Odczyty wykonane na źródłach dostępnych przez GitHub; przerwany zapis raportu wznowiono po ponownym potwierdzeniu blobów.

- Szeregi: 2c4c23711480a30ca6ec8c8eaf83bdcd06bb7743 — 6 dowodów, 7 bloków przykładów, 1 rysunek.
- Aproksymacja: e072bef375296b2a8b2b7f8e2ed9ec65f3662bb5 — 4 dowody, 2 przykłady, 2 definicje. Wersja 4f3c808ba49cbae2af3e637e5e06c2886aa143cb wymagała rozpisania momentów, wyjaśnienia ograniczoności supremum i oddzielenia późniejszego pojęcia pochodnej; odczytu zawierającego te poprawki nie zaliczamy do stabilizacji.
- Migawki odczytów po poprawkach: a7ebf47fd6affd4134abaa60a82c6738b2de988a i d7846a345fd674fe25e22fbca37e1b49ef4eefe7.

## Odczyt 1 — stabilizacja
Szeregi: nierówność Lagrange'a dla różnic, punkt bazowy, wspólny indeks Cauchy'ego; przejście m do nieskończoności przy ustalonych x,y i dopiero potem granica ilorazu. Sumy częściowe i lokalizacja na przedziale otwartym. Oba porównania szeregów potęgowych (w tym R nieskończony), kryterium Darboux, ograniczoność granicy, całkowanie sum częściowych z jednolitym oszacowaniem zmiennego końca. Przykłady: x^2+x/n; stałe n oraz przybliżenie modułu; sinusowy; pochodna szeregu geometrycznego; trójkątny impuls; logarytm 2; rozwinięcie logarytmu. Wszystkie zakresy całek jawne.

Aproksymacja: supremum i infimum, moduł ciągłości (w tym delta=0), podział odcinka, definicja wag i końce przedziału, oba momenty po zmianie indeksów, ważona suma kwadratów odchyleń, oszacowanie i wybór delta. Równoważność form twierdzenia Weierstrassa przez infimum, zmiana afiniczna i przypadek punktu. Przykład kwadratowy (dokładny błąd 1/(4n)) oraz lipschitzowski (stała 1 dla modułu przesuniętego, błąd 1/(2 sqrt(n))). Po poprawce nie stwierdzono dalszej koniecznej zmiany.

## Odczyt 2 — stabilizacja
Ponowny pełny odczyt obu projektów po wznowieniu, na identycznych blobach. Niezależnie sprawdzono:
- granice jednostronne pochodnych w końcach, dostatecznie duże indeksy przy potencjalnie nieograniczonych pochodnych; brak wymogu ciągłości g;
- sumy częściowe: punkt p może znajdować się poza badanym zwartym podprzedziałem, ale odcinek z p nadal leży w J; dla pojedynczego punktu można powiększyć odcinek;
- majoranta pochodnych n(r/rho)^(n-1), odwrotne porównanie przez t/n razy (s/t)^n i dodatni promień dla iteracji; całkowanie z orientacją, środek szeregu, ograniczony czynnik (n+1)(s/t)^n/t;
- Darboux: całkowalność f_n daje ograniczoność; oscylacja na każdym podprzedziale wzrasta o co najwyżej 2 eta; wybór podziału, liniowość i oszacowanie po już wykazanej całkowalności f;
- przykłady: pochodna x^2+x/n i supremum 1/n; n bez granicy wartości; pierwiastek ograniczony między |x| i |x|+1/n, granica pochodnych nieciągła; majoranta 1/n^2 dla szeregu sinusowego; szereg geometryczny i rozbieżność pochodnych na obu końcach; impuls n=2 oraz ogólny n, pola obu części 1/2, zbieżność punktowa i supremum n, współrzędne wykresów n=2,4,6; całkowanie geometrycznego na [0,1/2]; logarytm na (-1,1), rozbieżność przy 1 i Leibniz przy -1.
- aproksymacja: ograniczoność z AM1-15, jednostajna ciągłość AM1-16; niepustość par w module, rozbicie odcinka i nienaruszenie przedziału; nieujemność wag, końce, n=1 w drugim momencie, stopień wielomianu; ważona suma kwadratów, ograniczenie x(1-x) przez 1/4; przeniesienie błędu przez bijekcję, definicja infimum i przypadek a=b; obliczenia kwadratowe, różnica od najlepszej aproksymacji i oszacowanie Lipschitza. Zapowiedź braku pochodnej nie jest zależnością dowodową.
- Potwierdzono rzeczywiste hipotezy AM1-18 (Cauchy, Weierstrass, Cauchy–Hadamard, Abel), AM1-21/22 (reguły różniczkowania i Lagrange), AM1-30 (Darboux, liniowość, monotoniczność, ograniczenia do podprzedziałów, orientacja, Newton–Leibniz) oraz AM1-15/16.

Brak koniecznych poprawek. Lokalna kontrola źródła: środowiska poprawnie zagnieżdżone, zwykłe ref mają deklaracje w sprawdzonych zależnościach.

## Potwierdzenie sceptyczne / odbiór merytoryczny E3 i DG-01 projektu
Rozpatrzono ryzyka zmiany kolejności granic i założeń: dowód różniczkowania nie odwołuje się do całek, nie wymaga ciągłych ani ograniczonych pochodnych; f_n(x) i f_n(y) przechodzą do granicy dopiero dla ustalonych argumentów. R=0 nie należy do zakresu twierdzeń o różniczkowaniu i całkowaniu; nie wnioskuje się o zbieżności brzegowej z samego promienia. Przykład logarytmu na -1 wskazuje osobne twierdzenie Abela, nie przypisuje bez dowodu wartości granicznej. Przykład impulsu nie jest sprzeczny z twierdzeniem Riemanna, gdyż supremum wynosi n. Twierdzenie o całkowaniu szeregu obejmuje całkowalne nieciągłe składniki, nie ogranicza się do ciągłych.

Aproksymacja nie używa różniczkowania, całek, rachunku prawdopodobieństwa ani wyniku Stone'a–Weierstrassa; ważona nierówność wynika z sumy kwadratów. Tożsamości momentów dodatkowo sprawdzono dokładną arytmetyką całkowitą dla 528 par (n,x=p/q), n=1..12, q=1..8, p=0..q, w tym x=0,1. To test kontrolny, nie zastępuje dowodu. Oszacowanie błędu działa również dla funkcji stałych i dla n=1. Przykład kwadratowy rozróżnia aproksymację Bernsteina od najlepszej. Nie ma luki wynikającej z użycia pojęcia pochodnej w AM1-18 (jawna zapowiedź późniejszego rozdziału).

Porównanie mechaniczne z AM1-33: twierdzenie graniczne identyczne; dowód różni się wyłącznie jawnymi zmienną i różniczką w dwóch całkach; kontrprzykład i TikZ identyczne. Sześć etykiet Bernsteina/Weierstrassa istnieje w źródłowym AM2-12, bez zmian nazw; dwie nowe etykiety dotyczą modułu skalarnego.

Wniosek merytoryczny: oba projekty 2/2 + potwierdzenie, E3/DG-01 na poziomie projektów. Nie jest to formalne nadanie E3/DG-01 aktywnym rozdziałom.

## Zależności i blokery integracji
AM1-09 10251e17d1c8bb4a63730be96b3a8430caeb30c4; AM1-10 cb3d4e8d8342734407ff41be85baca9f403d83ae; AM1-15 976f21e09e69ae92832803d885163b666896f0dc; AM1-16 d85c6c0846d30ac4a4598b42c73fd6001907d643; AM1-18 61b585fe2af4a3753679e4d8f7e4445cf19a7034; AM1-19 bf25b4a0efe576a185b3adfb80a29f90df5c6cc6; AM1-21 c8cb3ef8fe46c8d3b5d2282948ad45df8742d9dc; AM1-22 2a5919bcd4239d01d5cfbbe4420aa5283688aba5; AM1-30 f19a65822a1afaf68b2cb40dfa955afd4cb06c30; AM1-33 e38a9145ec2f903dbd3f8ac3de9a71d8980b2a2e; AM2-12 e2c393eca3541c8ffcfe522b6210ec6bcfa23289.

Przed integracją wymagane: mapa odsyłaczy kwalifikowanych, aktualny stan manifestów, import etykiet AM1 do AM2 lub istniejące mechanizmy lokalnych deklaracji, zachowanie ogólnych wyników w AM2, sprawdzenie pełnego zakresu aktywnych i archiwalnych źródeł. CI, kompilacja, wizualny PDF i formalne statusy otwarte. Bez zmian aktywnych rozdziałów.