# TA — Teoria aproksymacji

**Plan 26 rozdziałów zatwierdzony 1 I 2027, 00:49:12 CET.**
Realizacja po pełnym ANI3, ANI4 i rozszerzeniach ANI
dotyczących Hahna, Levi-Civity, Puiseux i Hardiego.
Potem analiza numeryczna AN. Numeryczne równania różniczkowe
i całkowe pozostają odrębnym przyszłym skryptem.
Nie tworzymy materiału kryptografii w tej kolejce.

## Mapa istniejących źródeł i granice zakresu

Przegląd ITER6 95bb7da, następnie sprawdzenie AWY/GWY przy 95b38fc.
- AM1-18: Weierstrass/Bernstein i dowody jakościowe; AM1-35:
  wielomiany ortogonalne, AM1-37 kwadratury.
- AM2-12: najlepsza aproksymacja, alternans Czebyszewa, Stone–Weierstrass
  (R/C), Lagrange/Newton, reszty, barycentryczna, stałe Lebesgue'a
  i zjawisko Rungego. Bez powtórzeń tych dowodów.
- AF-13–14: Hilbert/Banach, moduł gładkości normy, najlepsze rzuty;
  AF-19 własność aproksymacji operatorami skończonego rzędu.
- OP-04/06: operatory zwarte i klasy operatorowe, OP-25 RKHS.
  AL-15: SVD i Eckart–Younga w wymiarze skończonym.
- AWY: proksymalność (23–25), dualność i wypukłość; GWY-04:
  rzuty i hiperplaszczyzny podpierające, GWY-14 aproksymacja politopami.
  Nie tworzyć ponownie całej teorii zbiorów wypukłych i rzutów.
- AZ1-35: Runge, Mergelyan, Walsh; AZ1-24 funkcja Greena zgodnie
  z zakresem. AZ3-26 plan Oka–Weila — nie duplikować.
- HA-01–05 średnie Fouriera, HA-23–24 LP/Besow i nierówności
  dla pasma ograniczonego, HA-10 interpolacja; HA-07/08 FFT.
- ANI1-06: Stone–Weierstrass w ultrametrycznych polach;
  ANI1: Mahler/Amice. TA nie przejmuje ich kanonicznych dowodów.
- RP4-35 posiada wygładzanie kubiczne (statystyczny kontekst),
  nie zastępuje pełnej matematycznej teorii funkcji sklejanych.
- Najbardziej znaczące luki: Korovkin, Jackson i twierdzenia odwrotne,
  moduły gładkości funkcji, splajny, aproksymacja wymierna,
  n-szerokości i aproksymacja nieliniowa.
- Nie wykonywać migracji z innych skryptów przed TA, nie powtarzać
  kompletnych dowodów. Zweryfikować hipotezy i odsyłacze w AF-13/14/19,
  AL-15, HA-10/24 i AZ1-24 w momencie pisania; brakujące wersje
  ilościowe dowodzić kanonicznie w TA. Po odbiorze dopisać odsyłacze
  do TA tam, gdzie pomagają, bez przenoszenia istniejących rozdziałów.

## I. Najlepsza aproksymacja (01–02)

1. Dualne kryteria najlepszej aproksymacji w L¹, Lᵖ i L∞;
   zbiory proksyminalne i silna jednoznaczność. Materiał nowy poza
   AM2-12, GWY-04 i AF: funkcjonały anihilatorów, miary znaku,
   warunki istnienia i niejednoznaczności, kryteria ilościowe.
2. Układy Czebyszewa i Haara, uogólnione twierdzenie o alternansie,
   ciągłość najlepszego przybliżenia. Nie kopiować klasycznego
   alternansu z AM2-12 ani zakładać wersji zespolonej bez hipotez.

## II. Dodatnie operatory aproksymacyjne (03–05)

3. Twierdzenie Bohmana–Korovkina: przedział, wariant trygonometryczny,
   wielowymiarowy i ilościowe warunki momentów.
4. Twierdzenie Voronovskiej, tempo zbieżności wielomianów Bernsteina
   i nasycenie; jakościowy Weierstrass z AM1-18 pozostaje jego właścicielem.
5. Operatory Szásza–Mirakyana, Baskakowa, Durrmeyera i Kantorowicza,
   ścisłe dziedziny i warunki zbieżności.

## III. Ilościowa teoria aproksymacji (06–13)

6. Różnice skończone, moduły gładkości funkcji (nie normy AF-14),
   nierówności Marchauda i Whitney’a.
7. Nierówności Markowa, Bernsteina i Nikolskiego; zależności od
   stopnia i norm, ostre przypadki.
8. Jądra Jacksona i de la Vallée-Poussina; dowód bezpośrednich
   twierdzeń o aproksymacji trygonometrycznej.
9. Twierdzenia odwrotne dla aproksymacji trygonometrycznej,
   warunki C i Lᵖ oraz ostrość tempa.
10. Twierdzenia bezpośrednie i odwrotne dla wielomianów algebraicznych,
    poprawne wykładniki i zachowanie na końcach przedziału.
11. Ważone moduły Ditziana–Totika, K-funkcjonał i ich równoważność.
12. Klasy aproksymacyjne i związki z Sobolewem, Besowem, Hölderem
    oraz interpolacją rzeczywistą; odsyłacze HA/AF.
13. Twierdzenia Müntza–Szásza, nierówność Remeza, aproksymacja
    zachowująca monotoniczność i wypukłość; jawne ograniczenia.
    Algorytm Remeza pozostaje w AN.

## IV. Interpolacja i funkcje analityczne (14–15)

14. Hermite i Hermite–Fejér, powtarzane węzły; wielowymiarowe układy
    interpolacyjne, stabilność, unisolwencja, problem Mairhubera–Curtisa.
    Bez ponawiania Lagrange'a/Newtona, stałych Lebesgue'a i barycentrycznej.
15. Elipsy Bernsteina, wykładnicze tempo aproksymacji funkcji
    analitycznych i twierdzenie odwrotne; przykłady braku gładkości.

## V. Funkcje sklejane (16–19)

16. Przestrzenie sklejane, węzły i krotności, wymiar, B-splajny,
    rekurencja Coxa–de Boora, baza, lokalność i stabilność.
17. Interpolacja funkcjami sklejanymi, naturalne splajny kubiczne
    i zasada minimum energii; związek z RP4-35 bez powtarzania statystyki.
18. Lokalne quasi-interpolanty, szacunki błędów i nierówności odwrotne
    na regularnych siatkach.
19. Wielowymiarowe funkcje sklejane i aproksymacja kawałkami
    wielomianowymi na triangulacjach; bez metod rozwiązywania PDE.

## VI. Aproksymacja wymierna i zespolona (20–23)

20. Najlepsza aproksymacja wymierna, defekt i odpowiednie
    twierdzenia o alternansie oraz istnieniu.
21. Aproksymacja Padégo, układy formalne, jednoznaczność,
    zbieżność tylko przy właściwych dodatkowych hipotezach.
22. Twierdzenie Newmana dla |x| i tempo aproksymacji wymiernej
    w przeciwstawieniu do wielomianowej.
23. Ilościowa aproksymacja zespolona: nierówność Bernsteina–Walsha,
    funkcja Greena, geometryczne tempo, ograniczenia interpolacyjne.
    Nie powtarzać jakościowych Rungego, Mergelyana, Walsha, Oka–Weila.

## VII. Aproksymacja klas funkcji i operatorów (24–26)

24. Szerokości n-wymiarowe Kołmogorowa i Gelfanda, szerokości
    liniowe, własności i przykłady skończenie wymiarowe.
25. Liczby aproksymacyjne i s-liczby operatorów, elipsoidy Hilberta,
    szerokości klas Sobolewa i entropia metryczna. Związek z AL-15/OP-04/06
    bez powtórzeń SVD; nie utożsamiać szerokości z entropią.
26. Aproksymacja nieliniowa i n-wyrazowa, słabe ℓᵖ, algorytmy
    zachłanne i modele wieloskalowe/waveletowe z dokładnymi warunkami.
    Związek z OP-25 i istniejącą analizą harmoniczną.

## Źródła i tryb

- Jackson, *On Approximation by Trigonometric Sums and Polynomials* (1912),
  https://www.jstor.org/stable/1988583
- Korovkin, Dokl. 114 (1957),1158–1161, https://www.mathnet.ru/eng/dan22082
- Ditzian–Totik, *Moduli of Smoothness* (1987),
  https://doi.org/10.1007/978-1-4612-4778-4
- de Boor, *A Practical Guide to Splines*, 2001,
  https://link.springer.com/book/9780387953663
- Schoenberg, QAM 4 (1946),45–99 i112–141.
- Newman (1964), https://doi.org/10.1307/mmj/1028999029
- Kolmogorov, Ann. Math. 37 (1936),107–110,
  https://www.jstor.org/stable/1968691
- Pinkus, *n-Widths in Approximation Theory* (1985),
  https://doi.org/10.1007/978-3-642-69894-1
- DeVore, *Nonlinear approximation* (1998),
  https://doi.org/10.1017/S0962492900002816
- Karlin–Studden 1966; Trefethen 2020,
  https://doi.org/10.1137/1.9781611975949

W momencie pisania sprawdzić dokładny numer, wersję i hipotezy
każdego używanego twierdzenia. Pełne dowody, DG-01/S3/R3/E3,
regresje, odsyłacze, autorskie krytyczne odczyty, skład i kontrola
wizualna. Po jednym rozdziale, bez oczekiwania na zgodę,
jeden meldunek zakończenie + start. Po ostatnim rozdziale pełny
odbiór, rejestry, CI, Reader i pełny PDF. Bez ćwiczeń.

## Realizacja — 2 I 2027

Wszystkie rozdziały 01–26 i wprowadzenie powstały oraz
przeszły lokalny odbiór. Potwierdzone 189 dowodów, 47
przykładów, 280 jednostek formalnych, 403/403 odsyłacze,
923 539 dokładnych asercji w 26 regresjach. Macierz
aktualnych blobów: audits/approximation_theory/2027-01-02-TA-globalna-macierz.json.
Granica z AN została potwierdzona ponownie przez użytkownika
o 09:08 CET: w TA pozostaje teoria interpolacji i funkcji
sklejanych, a w AN algorytmy, implementacje, koszt,
stabilność numeryczna i migracja metod obliczeniowych.
Tryb kolejki po TA: RC, następnie AN z migracją, następnie
odrębny skrypt metod numerycznych dla równań zwyczajnych,
cząstkowych i całkowych. Aktualny etap: centralny odbiór
produkcyjny, aktywacja katalogu, PDF i rejestry.
