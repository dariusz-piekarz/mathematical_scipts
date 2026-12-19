# DT-25 — druga czysta stabilizacja, 04.12.2026

Kontrola krytyczna założeń i granic stosowalności 15 wyników z dowodami, na niezmienionym blobie cc6cd37bfc047d52917768d55132c699ae19d21d. Pierwsza stabilizacja: distribution_theory_ch25_stabilizacja1_2026-12-04.md.

## Kontrola
- Wzór bezwzględnie zbieżny: a należy do A(f), a całkowalność transformaty na pionowej prostej jest dodatkową hipotezą. Równość prawie wszędzie, równość w punktach ciągłości i niezależność dwóch całkowalnych prostych nie są utożsamiane z odwracaniem na dowolnej prostej.
- Całka Dirichleta jest granicą całek obciętych; tłumienie wykładnicze i oszacowanie 2/M pozwalają przejść do granicy. Kryterium Diniego stosowane do funkcji ważonej; warunek Höldera funkcji nieważonej jest wystarczający dzięki lokalnej regularności wagi.
- Lemat monotoniczny: na [epsilon,eta] funkcja K_R jest C¹, h monotoniczna i ograniczona; wzór Stieltjesa i oszacowanie 3h(eta) poprawne. W twierdzeniu Dirichleta–Jordana lokalne BV wystarcza do granic jednostronnych i rozkładu czterech funkcji monotonicznych. Nie wymaga się globalnego BV.
- Plancherel: a należy do A(f), więc g jest w L¹, a dodatkowa hipoteza daje L²; obcięta transformata jest całkowalna dzięki Cauchy'emu–Schwarzowi. Stała w tożsamości kwadratu normy błędu poprawna. Podciąg wybrany z sumowalnymi kwadratami błędów; nie wyciągnięto nieuzasadnionej zbieżności punktowej z samej zbieżności normowej.
- Przesunięcie konturu: skończona liczba biegunów gwarantuje brak biegunów na poziomych bokach dla dostatecznie dużego R. Orientacja dodatnia daje B_b-B_a; granice po ciągu nie są mylone z pełnymi. Wniosek wewnątrz pasa korzysta z obu właściwych twierdzeń DT-24.
- Domykanie: zanik O(R^(-1-eta)) gwarantuje całkowalność pionową i pozwala użyć t=0; oszacowanie Jordana O(1/R) tylko przy właściwym ścisłym znaku t. Orientacja prawego konturu ujemna. Przy różnicy stopni 1 odjęcie C/(s+p) usuwa wyraz wiodący, nie wprowadza biegunów na prawo od prostej, a C/2 wynika z bezpośrednio obliczonej granicy. Trzy różne pasy zbieżności nie naruszają jednoznaczności.
- Przykład opóźnienia zachowuje poprawkę a>-p, a kontur zależy od t-h. Dotychczasowy bezpośredni odbiór 9/9 przykładów pozostaje ważny; nie powtórzono odrębnego E3.

## Integralność
15 wyników, każdy z bezpośrednio następującym dowodem; 27 unikatowych etykiet, 29 ref, 6 atlasref przypisanych do właściwych rozdziałów, wszystkie cele obecne; zero lokalnych odsyłaczy w przód. 79 wystąpień int ze wskazanym obszarem; środowiska poprawnie zagnieżdżone. Kontrola zakazanych wariantów terminologicznych bez trafień. Trzy diagramy mają wcześniejszy odbiór źródłowy, nie wizualny PDF.

Zależności bez zmian:
- chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
- chapters/pl/distribution_theory/11-plancherel-i-zgodnosc-transformat.tex: f98dda3812c594d9ed423cae9899c85c06e1c9f1
- chapters/pl/distribution_theory/24-transformacja-laplacea.tex: 4ca5266db90c42893873bc17bd14dc7890e701c5

**Stabilizacja ogólna 2/2 PASS.** Bez zmian TeX. Formalny odbiór wymaga audytu kontrolnego +1, CI i kontroli wizualnej PDF; CI nie uruchamiano ręcznie.
