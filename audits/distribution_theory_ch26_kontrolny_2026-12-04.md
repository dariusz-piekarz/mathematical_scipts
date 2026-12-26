# DT-26 — końcowy audyt kontrolny (+1), 04.12.2026

Obie czyste stabilizacje (distribution_theory_ch26_stabilizacja1_2026-12-04.md i distribution_theory_ch26_stabilizacja2_2026-12-04.md) oraz odbiór przykładów dotyczą aktualnego bloba c513879a9b61d8a9eb6d26fa4452ace9394cfcbf. Potwierdzono niezmienność wszystkich sześciu zależności.

## Kontrola przejść między wynikami
- Definicja transformaty korzysta z monotoniczności zbioru tłumień. Dodatnia różnica Re s-a gwarantuje należenie testu do S; niezależność tłumienia wynika z mnożnika rho exp(-(b-a)t) i gęstości D w S. Nie używa się niedopuszczalnego parowania z gołym wykładnikiem.
- Holomorficzność zapewnia gładkość reprezentanta na prostej pionowej, a oszacowanie na domkniętym podpasie jego wielomianowy wzrost. Ponownie sprawdzono wymianę parowania i całki przez sumy Riemanna w seminormach oraz oszacowanie ogona. Normalizacja i znak Fouriera są zgodne z DT-10. Jednoznaczność korzysta z iniektywności w S' i odwrócenia tłumienia w D'.
- Granica brzegowa wymaga dopuszczalnego skończonego kresu. Silna zbieżność jest udowodniona jednostajnie na zbiorach ograniczonych, nie wyłącznie na pojedynczych testach.
- Reguły pochodnych, przesunięcia i modulacji zachowują klasę. Ponownie obliczono czynnik exp(-sh) oraz argument s-z. W splocie właściwość dodawania nośników i ciągłość J zapewniają temperowane przedłużenie; usunięcie odcięcia jest uzasadnione aproksymacją w S(R²). Nie wymaga się równości zbiorów tłumień.
- Odwracanie używa silnej zbieżności obciętych widm i ciągłości odwrotnej transformacji Fouriera. Mnożenie testów przez exp(bt) zachowuje ograniczoność po zanurzeniu D w S. Przykład delty poprawnie odróżnia zbieżność dystrybucyjną od punktowej.
- Rozwiązanie fundamentalne konstruowane ze splotów K_z istnieje również przy wielokrotnych pierwiastkach; czynnik odwrotny do współczynnika wiodącego jest zachowany. Równanie P(s)LE(s)=1 daje dokładny kres i jednoznaczność w rozważanej klasie. Przypadek stałego P i prawa strona G są objęte oddzielnymi argumentami.
- Zachowano bezpośredni odbiór 10 przykładów. Nie powtarzano osobnego E3.

## Integralność
Programowo potwierdzono 16 wyników z bezpośrednio następującymi dowodami, 29 unikatowych etykiet, 35 lokalnych ref i 11 atlasref z poprawnymi celami w przypisanych rozdziałach, brak lokalnych odsyłaczy w przód, 29 całek ze wskazanym obszarem, poprawne zagnieżdżenie środowisk, 10 przykładów i 1 diagram. Sprawdzone warianty zakazanej terminologii: bez trafień.

Zależności: DT-06 e3b0e34782710d3ab3c32b024c2680459382dbc4; DT-07 3a7c49fb086bc2ff9da2e3e8923991fc1e294087; DT-10 c404a71c4f029968538eab07a92fd5a4ef14516e; DT-16 d165f9fbe2b766891a19e01333d1a4c114ea65b1; DT-21 5d39bbe3529280fb82e31d8d0b96ff75170074bc; DT-24 4ca5266db90c42893873bc17bd14dc7890e701c5.

**Matematyczne 2+1 PASS.** Bez zmian TeX. Formalny odbiór DG-01 i E3 wymaga jeszcze potwierdzenia aktualnego CI i kontroli wizualnej PDF. CI pełnej książki w run 47359610014 zakończyło się sukcesem, lecz nie jest to jeszcze potwierdzenie wizualne aktualnego DT-26. Nie uruchomiono CI ręcznie.
