# AL-21 — pierwszy audyt naprawczy; AL-22 — odczyt naprawczy zmienionych jednostek

06.12.2026. Migawka przed zapisem: 399a6934b4d5843567e91f67120b8af2b2fc20fd. Przydział: AL-21–25 (bez rozszerzania zakresu), AL-17–20 odbiór formalny nadal otwarty.

## AL-21
Historyczny blob 6527ae1a6daca48717e6a5f5e83958271abb16f5, dwa czyste odczyty udokumentowane w re_audit_from_ch12/21_iteration_01_2026-11-22.md i 21_iteration_02_2026-11-22.md (odczytano raport końcowy). Porównanie uporządkowanych wierszy z a6281d918c615a2d6978a1128c13ca4954b212d3: dodano makro atlasref i odsyłacz do AA-16, zmieniono słowo „włożenia” na „zanurzenia”; innych zmian treści nie wykazano. Odsyłacz AA-16::aa:def:modules-sub-hom istnieje i definiuje homomorfizm oraz Hom_R(M,N). Aktualny AA-16: c0ccd6903a604d28fa98c2e536dae5643c2561ef. AL-14 bee81195df7b4f31eac0b4a1c75628bf0e68d3d7, AL-16 f69eea630279c7d78d4b85dea9e5fe9293f66d22, AL-19 3b988ec0881dbe7c9b0583b7362adbf05bd92eb7, AL-20 a893350161a66a54ba6d664a8738dd3409f07581. Sprawdzono istnienie etykiet używanych w tych zależnościach; przed zamknięciem 2+1 pozostaje pełne uzgodnienie pokrycia i zależności.

Odczytano bieżącą argumentację rozdziału (9 dowodów, 7 oznaczonych przykładów). Konieczne uzupełnienia (9 lokalnych zamian):
1. Dla dowolnej kolejności diagonalnych wartości bloki komutanta otrzymuje się po przestawieniu bazy. Uzasadniono ich wymiar liczbą swobodnych współczynników.
2. Przypomniano klasy resztowe przed pierwszym użyciem w dowodzie Hom, z odsyłaczem do AL-20.
3. Dla obrazu generatora spełniającego fy=0 sprawdzono addytywność i liniowość modułową, liniowość odwzorowania ewaluacyjnego i jego odwrotność.
4. Rozpisano liniowość izomorfizmu Psi mnożącego przez g_0.
5. Jądro p↦p(T) uzasadniono własnością podzielności wielomianu minimalnego (thm:lin16-minpoly-divides), nie samą definicją.
6. Sprecyzowano kanoniczne zanurzenie składnika sumy prostej.
7. Rozpisano współczynniki TE_ij i E_ijT; porównania pozycji dają znikanie współczynników poza przekątną i równość przekątnej. Przypadek n=1 pozostaje osobny.
8. Wyjaśniono jednoznaczność parametryzacji klas podzielnych przez p_i modulo p_i^a przez skracanie w K[t], również dla a=1.
9. W przykładzie F2 wykazano nierozkładalność t²+t+1 przez wartości w obu elementach ciała.

Pozostałe wyniki: algebra komutanta i sprzężenie; Hom dla d=1 (iloraz zerowy); operator cykliczny n≥1; wymiar z czynników niezmienniczych, zliczenie uporządkowanych par i r=0; oszacowania n i n²; brak Hom pomiędzy różnymi czynnikami pierwotnymi, sumy skończone i filtracje; przypadek diagonalizowalny; CRT pierścieni i liczba jednostek. Przykłady: skalarna/diagonalna, J3, J2+J1 (wymiar 5, wyznacznik a²e, (q−1)²q³), diag(1,1,2) (wymiar 5), obrót rzeczywisty (wymiar 2), J3+J3 kontra J3+J2+J1 (12 i 14), blok nad F2 (16 elementów, 12 odwracalnych). Nie dodano przykładów.

Nowy blob 3a3b3bbe1087228d1bc098a14f8d6689047b4fb2. Naprawiony zakres 0/2; historyczne dowody pozostałych jednostek zachowane, nie zaliczono nowej stabilizacji.

## AL-22
Dawny AL-29, końcowy raport re_audit_from_ch12/29_iteration_03_2026-11-22.md, historyczny blob 55fc55e2ff1b95838e0b2ca1c4ec0a6018af64dd (historyczne 2+1). Porównanie uporządkowanych wierszy z 0c2f1c759e531aa73a5a04b152960afbd0c691be: makro atlasref, nowy listing i opis obrotu ramki, odsyłacz ALG-02::def:projective-space, doprecyzowana różniczka odwzorowania Gaussa paraboli; poza tym zachowano treść. Weryfikacja etykiety ALG-02: blob 53508493c65c74c959ca3f40cacbbc91b28c7d09. AL-10 91f14ea934623c83a80989c2553ced96b55fa759 i AL-11 ce18ca718b03e5169c2f6720b5026a0aec1012af: sprawdzono etykiety Hom, algebry zewnętrznej, minorów i wyznacznika. Pełna rewalidacja tych zależności i pozostałych historycznych jednostek pozostaje otwarta.

Odczytano zmienione fragmenty, przykład płaszczyzn w R³ i przykład Gaussa paraboli. Trzy lokalne zamiany:
- opisano znaczenie kątów a,b,g w istniejącym listingu, ortonormalność p,q,n, iloczyn wektorowy p×q=n (z bezpośredniego podstawienia), macierz obrotu i jej wyznacznik 1. Suwak zmienia tylko g; stałe a=35°, b=45°; płaszczyzna i normalne pozostają niezmienione celowo.
- wyjaśniono różniczkę dG_p(e_1) przez pochodną a(t)=2t w mapie wykresowej i przejście od dopełnienia do ilorazu, wynik D(e_1)=2[e_2].
- korekta językowa „mapę do” → „odwzorowanie do” w uwadze o wiązce.

Nowy blob 76778f2fed7793c8b0d161611842b7e6f43a799b. Zmieniony zakres 0/2. Nie zmieniono listingu ani rysunków, nie wykonano jeszcze listingu. W następnym kroku należy dokończyć odbiór pozostałych jednostek AL-22, w tym konstrukcji uniwersalności wiązki, a następnie wykonać stabilizację. Nie nadawano 2+1 na podstawie historycznego raportu.

## Technika i blokada
Sprawdzono zachowanie wszystkich 25+19 etykiet w kolejności, liczby 9+6 dowodów i 7+6 przykładów, niezmienność środowisk merytorycznych i listingów oraz zagnieżdżenie środowisk LaTeX (stos). Dodano jeden poprawnie domknięty pmatrix. Nie wykonywano CI ani kompilacji dla nowych źródeł; manifest AL wymaga odświeżenia po stabilizacji. Globalny przebieg 47710268350 nadal wykazuje dwa REVIEW wyłącznie AT-22 (399,538); formalne AL-17–20 bez zmian, E3/DG-01 nadal 16/25. Nie ingerowano w AT ani ALG. Nowy przebieg standardów nie został jeszcze odebrany.
