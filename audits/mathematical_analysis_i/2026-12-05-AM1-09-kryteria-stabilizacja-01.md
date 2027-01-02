# AM1-09 — pierwszy czysty odczyt nowego fragmentu

Projekt 0bb5544f96095a08ab48ebf8f38591e9b3d43741 (e7c7017); zależności AM1-07 f9e23f4fff1c6f56e3aab607902115f3438ddfa3, AM1-08 1af2ecf738f6386d1f96cf56479f3bae98cd3f0c, AM1-09 10251e17d1c8bb4a63730be96b3a8430caeb30c4. Po zgodzie na kontynuację dodano pięć proponowanych przykładów; poprzedni odczyt naprawczy dotyczył wersji bez nich. Odczyt po zapisie nowej wersji, bez koniecznych korekt.

- Kummer: wszystkie ilorazy i mnożenia dodatnie, suma różnic p_n a_n ogranicza ogon, w przeciwnym przypadku indukcja zachowuje dodatnie dolne oszacowanie, oba progi graniczne również przy nieskończonych granicach.
- Przykład Kummera: 2^{-n} z p=1 daje stałe K=1; z p=2^n K=0 i zbieżny szereg odwrotności; harmoniczny p=n daje K=0 i rozbieżne odwrotności. Konieczność hipotezy potwierdzona.
- Raabe: dokładnie K=R-1, harmoniczny umożliwia użycie części (ii), r=1 pozostaje otwarte. Przykład: iloraz (n+2)/n, R=2; drugi iloraz sqrt(1+1/n), racjonalizacja daje 1/(sqrt(1+1/n)+1) i granicę 1/2. Oba ilorazy dążą do 1.
- Gauss: n epsilon_n zanika przez prawa potęg i indukcję q^k>=1+k(q-1); przypadki niekrytyczne z Raabego. Przy alfa=1 b_n=na_n, iloraz b_n/b_{n+1}=1+n epsilon_n/(n+1), majorant C/n^{1+delta}, w tym C=0. Ogon <1/2 gwarantuje dodatnie czynniki; indukcja iloczynowa oraz a_n>=b_N/(2n) poprawne. Przykład 1/(n+1): reszta -1/[n(n+1)], C=delta=1, R=n/(n+1).
- Lemat: blok 2^{i-1}+1,...,2^i ma dokładnie 2^{i-1} składników; H_{2^j}<=1+j. Zagęszczanie stosowalne do dodatniego nierosnącego 1/(nH_n). Zbieżność 1/(nH_n^2) przez teleskopowanie.
- Bertrand: p_{n+1}=(n+1)H_n+1, K=B-1. Przykład 1/(nH_n^2): rozwinięcie kwadratu daje R=1+2/H_n+1/((n+1)H_n^2), B→2, harmoniczny R=1 B=0; oba R→1. Przykład progu B=1: a=1/p daje K=0, b=1/(pJ^2) teleskopowe oszacowanie sum, K=2/J+1/(p_{n+1}J^2)→0. J→infty z lematu. Obie możliwości udowodnione niezależnie od nierozstrzygającego kryterium.
- Lokalna kontrola: 5 dowodów, 5 przykładów, wszystkie odsyłacze obecne w projekcie lub AM1-07–09, brak kolizji etykiet z tymi trzema rozdziałami, poprawne zagnieżdżenie środowisk. Pełny zakres aktywnych źródeł nie został przeszukany. Żaden dowód nie korzysta z logarytmu ani późniejszych rozdziałów.

Stabilizacja 1/2. Drugi czysty odczyt i sceptyczny odbiór pozostają otwarte. Bez integracji i CI projektu. Migracja: oba testy Weierstrassa PASS na Linux i Windows; pełna suita Linux 1374 PASS/2 FAIL/12 SKIP, Windows 1325 PASS/2 FAIL/61 SKIP, oba błędy AT/DG i TO. Reader-ui PASS. AM2 CI otwarte w chwili odczytu.
