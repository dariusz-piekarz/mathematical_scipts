# ASY — Analiza asymptotyczna

**Plan 24 rozdziałów zatwierdzony 1 I 2027 o 00:57:04 CET.**
**Aktualizacja kolejności 1 I 2027, 20:35 CET:** bezpośrednio po pełnym
odbiorze i PDF rozszerzonego ANI3. ANI4-57, TA i AN odłożone.
**Aktualizacja 1 I 23:47 CET:** przed TA ponowny audyt ASY, TCN oraz ANI1–4, następnie TA, RC, AN (z migracją) i NRC.
Wyraźnie rozwijamy związki z ciałami Hardiego; zachowujemy
istniejące kanoniczne dowody.

## Właściciele i granice zakresu

Przegląd ITER6 7b7abb0: AM1-27 rachunek symboli Landaua i skale,
AM1-31 wzór Eulera–Maclaurina z resztami, AM1-35 podstawowa metoda Laplace'a,
rozwinięcie Stirlinga, funkcje Gamma i Beta oraz funkcje specjalne; AM2-32 całki zależne od parametru.
AZ1-47/48/50: funkcje Gamma i Beta, theta i transformata Mellina,
lemat tauberowski Newmana i PNT, funkcje Bessela, funkcje Airy’ego i funkcje hipergeometryczne.
DT-24/25: transformaty Laplace'a, Mellina i Hankela oraz ich odwracanie.
PDE-30/31: homogenizacja, faza niestacjonarna, symbole i eikonal.
RP1-19/21: oszacowanie Berry’ego–Esseena, lokalne twierdzenie graniczne, twierdzenia Craméra i Sanova.
DA-20–27: uporządkowane ciała wartościowane, ciała Hardiego, twierdzenia Rosenlichta,
asymptotyczne całkowanie, H-ciała, Newtonowskość i formalne transszeregi.
ANI1-45/46: naturalna topologia, uzupełnienia, rachunek asymptotyczny
w ciałach Hardiego i realizacje analityczne; ANI3-50: operatory
różniczkowe w uzupełnieniu R(x)((u)), u=e^(-x). GOM-23: ciała
kiełków definiowalnych i operacje na nich.
ASY nie dubluje ani teorii DA,
ani aproksymacji TA, ani numerycznej strony AN. Nie są konieczne
nowe rozdziały w istniejących tomach; użyć precyzyjnych atlasref.

## I. Fundamenty (01–04)

1. Rozwinięcia Poincarégo z jawnie oszacowaną resztą, skale
   potęgowo-logarytmiczne, jednostajność i wieloparametrowość.
   Podrozdział: porządek dominacji na kiełkach należących do ciała Hardiego, wartościowanie
   naturalne, skale o współkońcowych i niewspółkońcowych wartościach;
   przykład e^(-x) niewidoczny w skali x^(-n), z odsyłaczem ANI1-46.
2. Działania na rozwinięciach, składanie i odwracanie,
   różniczkowanie z dodatkowymi oszacowaniami ze wzoru Cauchy'ego lub sektorowymi,
   całkowanie i kontrprzykłady nieuprawnionych operacji.
   Porównanie pochodnych i asymptotyczne całkowanie w ciele Hardiego
   (DA-22/23, ANI1-46), wskazanie warunków niezerowych wartości
   i rozróżnienie asymptotycznego rachunku od przedłużenia derywacji.
3. Realizacja rozwinięć: lemat Borela dla gładkich dżetów,
   twierdzenie Ritta w odpowiednich sektorach, funkcje płaskie
   i niejednoznaczność reprezentacji. Zestawić realizacje gładkich
   dżetów z realizacją w odpowiednich analitycznych ciałach Hardiego
   (ANI1-45/46, precyzyjnie rozdzielić warunki i nie utożsamiać klas).
4. Regularna i powolna zmienność Karamaty, reprezentacja,
   UCT, nierówności Pottera, całkowanie, związek z DA-22.
   Jeśli regularnie zmienny kiełek należy do ciała Hardiego
   zawierającego R(x), to x f'/f ma granicę równą indeksowi;
   pełny dowód z porównaniem ilorazów na [x,λx] i jawne
   kontrprzykłady poza ciałami Hardiego.

## II. Klasyczne metody asymptotyczne (05–12)

5. Sumy i ciągi: wzór Eulera–Maclaurina jako narzędzie (odsyłacz AM1-31),
   pełne rozwinięcie Stirlinga/logarytmu funkcji Gamma, szereg harmoniczny,
   dokładne reszty z wielomianami Bernoulliego.
6. Rekurencje i funkcje tworzące: dominująca osobliwość,
   metoda Darboux, transfer współczynników w obszarze typu Δ z hipotezami.
7. Lemat Watsona i całki na końcach: ogólne potęgi/logarytmy,
   kontrola ogonów i reszty.
8. Metoda Laplace'a: wiele maksimów i wymiarów, brzegi
   i ekstrema zdegenerowane; podstawowy przypadek AM1-35.
9. Całki oscylacyjne, faza niestacjonarna, oszacowania van der Corputa,
   wielokrotne całkowanie przez części.
10. Faza stacjonarna, niezdegenerowany Hessian, sygnatura,
    oszacowania pełnej reszty, przykłady zdegenerowane w 1D.
11. Zespolona metoda punktu siodłowego/największego spadku,
    deformacja konturu, punkt końcowy, osobliwości i gałęzie.
12. Asymptotyka jednostajna: koalescencja siodeł (metoda Chester–Friedmana–Ursella,
    funkcje Airy’ego), siodło z końcem (dopełniająca funkcja błędu i funkcje parabolicznego walca) przy właściwych warunkach.

## III. Transformaty i funkcje specjalne (13–16)

13. Transformata Mellina: odwracanie, przesunięcie konturu, bieguny/logarytmy,
    reszta z oszacowania pionowego; całki Mellina–Barnesa i sumy harmoniczne.
14. Twierdzenia abelowskie i tauberowskie, warunki monotoniczności
    i regularnej zmienności, twierdzenie Hardy’ego–Littlewooda–Karamaty,
    transformata Laplace’a–Stieltjesa i twierdzenie o monotonicznej gęstości;
    twierdzenie Wienera–Ikehary tylko
    przy dokładnych hipotezach i właściwych podstawach.
15. Asymptotyka funkcji Gamma i Beta oraz funkcji niezupełnych, funkcja błędu i całka wykładnicza,
    jednostajne sektory i strefy przejściowe.
16. Funkcje Bessela i Hankela dla dużego argumentu i rzędu, rozwinięcia Debye’a,
    funkcje Airy’ego w punkcie przejścia, funkcje hipergeometryczne jako przykład,
    bez powtórzeń ich konstrukcji z AZ1 i AM1.

## IV. Metody perturbacyjne (17–21)

17. Perturbacje regularne, równowaga dominująca, warunki istnienia
    i relacja residuum–błąd.
18. Perturbacje osobliwe równań różniczkowych zwyczajnych, warstwy brzegowe i wewnętrzne,
    skalowanie, reguła dopasowania Van Dyke'a, rozwiązania złożone.
19. Metoda wielu skal, metoda Poincarégo–Lindstedta, uśrednianie z przedziałami
    ważności, usuwanie sekularności.
20. Metoda WKB i transformacja Liouville’a–Greena dla ε²y''=Qy, rekurencja amplitud
    i kontrola reszty przez równanie całkowe Volterry, bez punktów zwrotnych.
21. Prosty punkt zwrotny, funkcje Airy’ego, wzory połączeń i jednostajna reszta;
    odsyłacze do eikonalu/transportu PDE i homogenizacji.

## V. Szeregi rozbieżne i zaawansowana asymptotyka (22–24)

22. Szeregi rozbieżne, rozwinięcia Gevrey’ego, optymalne obcięcie z faktyczną
    granicą reszty, efekty ponad wszystkimi rzędami.
    Porównanie z niearchimedesowskim porządkiem wzrostu:
    szeregi formalne a rozwinięcia Poincarégo, płaskie
    kiełki, współkońcowość; wskazane ANI1-46 i DA-26.
23. Sumowanie Borela–Laplace'a, sektory i wzrost transformaty,
    sumowanie boczne, kierunki Stokesa i anty-Stokesa z jawną konwencją,
    całka Eulera; nie mylić z lematem Borela.
24. Podstawy resurgencji na konkretnym przykładzie analitycznej
    kontynuacji transformaty Borela i skoku Stokesa, związki
    z formalnymi transszeregami i ciałami Hardiego: konkretne
    skale logarytmiczno-wykładnicze, operacje formalne i realizacje
    w odpowiednich H-ciałach (DA-24–27, ANI1-45/46). Nie utożsamiać
    sumowania analitycznego metodą Borela z formalną sumowalnością szeregów w ciele Hahna
    ani z pełną topologią wartościowania; jawne kontrprzykłady.
    Opcjonalna metoda punktu siodłowego
    w rachunku prawdopodobieństwa tylko jeśli nie ma go kanonicznie w RP.
    Nie obiecywać resurgencji każdego szeregu Gevrey’ego.
    Pełna teoria resurgencji Écalle’a i multisumowalności pozostaje osobnym
    potencjalnym zaawansowanym tomem.

## Źródła i odbiór

- NIST DLMF §2.1, 2.3, 2.4, 2.8, 2.11: https://dlmf.nist.gov/2
- Olver, *Asymptotics and Special Functions* (1974/reprint 1997),
  https://math.nist.gov/opsf/books/olver.html
- Chester–Friedman–Ursell (1957), https://doi.org/10.1017/S0305004100032655
- Flajolet–Gourdon–Dumas (1995), https://doi.org/10.1016/0304-3975(95)00002-E
- Flajolet–Odlyzko (1990), https://doi.org/10.1137/0403019
- Bingham–Goldie–Teugels, *Regular Variation* (1987),
  https://doi.org/10.1017/CBO9780511721434
- Balser, *From Divergent Power Series to Analytic Functions* (1994),
  https://doi.org/10.1007/BFb0073564

DG-01/S3/R3/E3 przy każdym rozdziale. Dla każdej asymptotyki:
zbiór określenia, kierunek, zakres parametru, stałe reszty, jednostajność,
hipotezy i dowód; głębokie wyniki zewnętrzne jawnie dokumentować.
Każda całka z dziedziną, zmienną, miarą/dyferencjałem. Testy
i regresje nie zastępują dowodów; brak ćwiczeń; pełny odbiór
i PDF po ukończeniu tomu.
