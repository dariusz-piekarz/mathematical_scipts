# HA-05 — kontrolny odczyt matematyczny kandydata

Blob b6fb8274e1640fdd346d03ef8ac20e5d390ff748. Drugi odczyt przez tego samego asystenta, nie niezależnego zewnętrznego recenzenta.

- Fejér: skończona suma pozwala zamienić ją z całką dla L¹; twierdzenie o dodatniej aproksymacji jedności daje zbieżność normową i gęstość wielomianów.
- Abel: HA03, etykiety thm:dt-periodic-poisson, cor:dt-poisson-abel i thm:dt-periodic-approximate-identity, zapewniają zbieżność i kontraktywność. W HA05 jest krótkie zastosowanie wcześniejszego wyniku, nie powtórzenie dowodu konstrukcji jądra.
- Kontrprzykład L∞: wybór punktów po obu stronach skoku poza zbiorem miary zero, ciągłość g, nierówność trójkąta 2≤2M. Ciągłość sum Abela wynika z bezwzględnej i jednostajnej zbieżności dla r<1 w HA03.
- Zwykłe sumy: operator M_j P_{≥0} M_{-j} na wielomianach zachowuje indeksy k≥j; różnica dla j=-N oraz N+1 zachowuje [-N,N]. Izometryczność modulacji, ograniczoność każdego S_N na Lp, gęstość wielomianów, norma ≤2‖P‖ oraz argument epsilon poprawne. HA15 cor:dt-hilbert-riesz-projections-lp ma właściwe hipotezy. Odwołanie kwalifikowane jest odwołaniem do późniejszego rozdziału; master PDF używa obecnie tekstowego fallbacku atlasref, nie należy go nazywać aktywnym linkiem PDF.
- Przykład L²: współczynniki prostokątnej dla nieparzystych indeksów mają moduł 2/(π|k|), obie strony widma dają 8/π². Parseval daje wszystkie trzy tożsamości. Dla N≥1 ogon ≤1/N; dla Fejéra N/(N+1)²≤1/N. Dla Abela 1−r^n≤min(n(1−r),1), M=floor(1/(1−r))≥1 i M≥1/(2(1−r)); stąd 24(1−r)/π². Wszystkie znaki, stałe i zakresy poprawne.
- Carleson–Hunt: przyjęty z bibliografią bez pełnego dowodu zgodnie z planem; p=∞ wynika z L∞⊂L² dla miary probabilistycznej, p=1 nie jest objęte wynikiem. Nie utożsamiamy zbieżności normowej z prawie wszędzie.
- HA02 już zawiera wniosek o nieograniczoności sum częściowych funkcji ciągłej w ustalonym punkcie (cor:dt-dirichlet-unbounded); nie powielać dowodu.

Brak nowego błędu wymagającego zmiany kandydata w kontrolowanym zakresie. CI 46317045310: etap materializacji, audyt katalogu/odsyłaczy i regresja resolvera zakończone sukcesem, kompilacja AF/DT/HA jeszcze w toku przy sprawdzeniu. Nie potwierdzono PDF ani końcowej stabilizacji. Rozdział pozostaje kandydatem.
