# LIE-03 — odrębny sceptyczny odbiór teorii (08.12.2026)

Odczyt źródła chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex, blob c498caed461e9f0c01ed6887e63662e202aeb441, na e73839dbaecf3ff1a38b59617d1135e6d00eda79. Zgodność wszystkich sześciu zależności z raportem targeted-stabilization-03 potwierdzona na drzewie tego commitu. TeX niezmieniony. Wykorzystano wcześniejsze dowody pokrycia i nie ponawiano rachunków przykładów.

## Próby podważenia dowodów

- aa:tw:cartan-linear — 0-wymiarowy V oddzielony. Dla X z pochodnej nie zakładamy przynależności Y_f do l ani K-liniowości f. Bloki Hom są niezmiennicze dla ad_X; dwumian Newtona dla komutujących lewych i prawych mnożeń wygasza część nilpotentną także dla różnych rozmiarów bloków. Interpolacja w K[t] uwzględnia powtórzone różnice, a kongruencja dla zera wymusza brak wyrazu stałego; przypadek Delta={0} ujęty. Obraz p(ad_X) na l mieści się w pochodnej, niezależnie od tego, czy Y_f należy do l. Cykliczność śladu przenosi komutator na parę z pochodnej i l, więc nie rozszerza hipotezy śladowej. Suma kwadratów powstaje w Q, nie w dowolnym K; funkcjonały rozdzielają punkty E. Engel stosowany do rzeczywistej podalgebry operatorów, bez założenia nilpotentności pojedynczych elementów całej l. Rozwiązalność rozszerzenia nie wymaga rozszczepienia. PASS.
- aa:tw:classical-killing — kontrola kolejności prawych mnożeń, dwóch składników mieszanych i ograniczenia do ideału sl_n. Izomorfizm T korzysta z nieosobliwości formy, bez potrzeby algebraicznego domknięcia K; znak przeplatania wynika z warunku b-skosymetrii. Dla formy symetrycznej różnica tensorów, dla alternującej suma; obie inkluzje są równościami dzięki wymiarom z LIE-02. Rzuty P_± dobrze określone również dla zerowej przestrzeni własnej; ślad na odpowiednim składniku jest śladem rzutu złożonego z S_X S_Y. Bezpośrednia kontrola indeksów daje tr(tau(A tensor B))=tr(AB); cztery składniki dają 4 tr(XY) i po podzieleniu przez 2 współczynniki m±2. Dla n=1 w so_n przestrzeń V_- zerowa, dla n=2 współczynnik zero, bez wnioskowania o prostocie. Wzory prawidłowe dla charakterystyki zero. PASS.

Zmieniona teoria 2/2 po 2+1; 9 historycznych dowodów pokrytych raportami AA-58 i odczytami uzupełniającymi, przykłady 3/3 po odbiorze z raportu 02. Nie wykonano kolejnego audytu niezmienionych jednostek. 

## Manifest i odbiór techniczny

Przeliczono SHA-256 i długość UTF-8 wszystkich 17 aktywnych rozdziałów z tego commitu. Jedyna rozbieżność: LIE-03, dd9ea468be884bfc367dee8ab5461ff929fb748f526eb3634d64a81f94f277ad, 38529 bajtów. Zaktualizowano ten wpis. Generator lokalny nie był uruchamiany; wymagany CI sprawdzi zgodność. CI i wizualny odbiór PDF pozostają otwarte. Formalnych E3/DG-01 nie nadano.
