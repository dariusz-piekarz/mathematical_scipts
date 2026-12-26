# RTPC-28 — trzeci przebieg stabilizacji, sekcja 4, partia 3 (15.12.2026)

Kontynuacja partii 2. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: cor:dominated-parameter-derivatives15b; jeden wniosek i jeden dowód.

- Hipotezy — PASS: jeden zbiór zerowy dla klasy C^m i wszystkich pochodnych punktowych, osobne lokalne majoranty na zwartych przedziałach dla każdego rzędu, wspólny dla ustalonego K i skończonej liczby rzędów zbiór wyjątkowy. Całkowalność Bochnera wszystkich przekrojów, parametr rzeczywisty.
- Różniczkowanie — PASS: d_0=f, dla 0≤j<m pochodna d_j równa d_{j+1}. Newton–Leibniz dla całki Riemanna w przestrzeni Banacha z prawidłową orientacją dla obu znaków przyrostu. Oszacowanie przyrostu przez |tau|g_{K,j+1}, reszty ilorazu przez 2g_{K,j+1}, punktowa zbieżność reszty do zera. Mierzalność norm z silnej mierzalności przekrojów. Wszystkie hipotezy twierdzenia o różniczkowaniu normowym dla Bochnera spełnione.
- Ciągłość i wyższe rzędy — PASS: dla dowolnego ciągu parametrów dążących do u od pewnego indeksu obowiązuje wspólna majoranta 2g_{K,j}, ciągłość punktowa i zbieżność zmajoryzowana dają ciągłość całek pochodnych wszystkich rzędów. Indukcja F_{A,j}'=F_{A,j+1} i ciągłość F_{A,0} z różniczkowalności dają klasę C^m. Nie potrzeba dodatkowej majoranty dla samej funkcji f.

Potwierdzono dwa jawne cele odsyłaczy: lokalny thm:norm-parametric-differentiation15b oraz RTPC-21 thm:ftc-lcs15a (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3), z właściwymi hipotezami krzywej C¹ na odcinku i zupełności ciągowej przestrzeni wartości. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan po partii 3: 27/36 jednostek, 21/27 dowodów, 5/5 przykładów. Czyste stabilizacje globalne 1/2, DG-01 in_progress, E0. Partia 4 objęta tym samym krokiem wykonawczym.
