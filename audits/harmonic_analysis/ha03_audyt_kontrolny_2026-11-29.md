# HA-03 — drugi odczyt matematyczny

Blob `23ce0e64c71a8ab60118f4ad6357292a883aa5b2`, commit treści 2dabfd4732741e38299c4827c41cd4899b293993. Drugi odczyt przez tego samego asystenta (nie recenzent zewnętrzny).

## Dowody
1. Aproksymacja jedności: Jensen i Tonelli, normalizacja, przesunięcia, rozbicie całki, obcięcie i gęstość funkcji testowych; dla p skończonego całka prawej strony skończona p.w., dla p=∞ kres istotny. Zbieżność jednostajna dla ciągłych f rozumiana dla ciągłego reprezentanta splotu.
2. Fejér: liczność par j−l=k, współczynnik stały, dodatniość, oszacowanie ogona.
3. Fejér/Cesàro: poprawna liczność N+1−|k|, podstawienie i okresowość; gęstość bez odwołania do Parsevala.
4. Fejér w Lp: skończona suma, Lp zawarte w L1 na przestrzeni probabilistycznej.
5. Parseval: rzut ortogonalny, aproksymacja wielomianem, monotoniczne sumy kwadratów.
6. Poisson: suma geometryczna, majoranta 2r^k, normalizacja, mianownik od dołu poza otoczeniem zera.
7. Abel: całkowalna majoranta i zamiana sumy z całką, poprawna faza e^{ikx}.
8. Aproksymacja na torusie: ten sam Jensen, obcięcie kostki i gładka funkcja odcinająca.
9. Jądra iloczynowe: Fubini, suma zbiorów, ogon przez d razy ogon jednowymiarowy, majoranta iloczynu szeregów geometrycznych.
10. Riesz–Fischer: zupełność, rzuty na kostki indeksów, izometria, ciąg Cauchy'ego, odzyskanie współczynników i niezależność enumeracji.
11. Jednoznaczność L1: zerowe średnie i zbieżność normowa, ciągłość wymusza równość punktową.
12. Bezwzględna sumowalność: kryterium Weierstrassa, całkowanie wyrazami i jednoznaczność.
13. Półgrupa: jawny Fubini, jednoznaczność, iloczyn promieni, łączność i silna ciągłość obustronna.
14. Generator: konieczność przez współczynniki, zbieżność zmajoryzowana, maksymalna dziedzina mnożnika, domkniętość, samosprzężoność, niedodatniość i przecięcie dziedzin.
15. Regularyzacja: majoranty wszystkich pochodnych, maksimum v^m exp(-v), oszacowanie różnicowe i Parseval.

## Przykłady
5/5 ponownie przeliczono: znaki współczynników wielomianu i średnie 0,1,2,N; potęgi promienia i błąd Abela; sumy ζ(2), ζ(4); ogon szeregu kwadratów i rozbieżność w zerze; dziedzina generatora i norma 1/sqrt(exp(2t)−1). Nie stwierdzono błędu wymagającego poprawki. 23 etykiety, brak duplikatów, poprawne zagnieżdżenie środowisk.

CI integracji 46312184608 i terminologia 46312184566 PASS. Pełny workflow AF/DT/HA oraz aplikacji dla commitu treści anulowane. Kompilację HA03 należy potwierdzić dedykowanym workflow na bieżącym skrypcie; nie przyznano końcowej stabilizacji ani kontroli wizualnej.

Materiał wielowymiarowy i normowy pozostaje na razie w HA03. W trakcie budowy HA05/HA06 wymagana relokacja z zachowaniem etykiet, porządku zwykłych odsyłaczy i aliasów.
