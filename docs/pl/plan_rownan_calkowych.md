# RC — Równania całkowe

Plan 32 rozdziałów zatwierdzony 1 I 2027, 23:38:49 CET.
Kolejność: po pełnym odbiorze TA, przed AN i NRC.
Jeden samodzielny tom teoretyczny. Nie przenosimy dowodów
kanonicznych z innych tomów; RC ma własną teorię jąder,
rozwiązywalności, stabilności i zastosowań. Numeryczne równania
różniczkowe i całkowe (NRC) pozostają osobnym przyszłym skryptem;
nie powielamy AN ani TA.

## Audyt zakresu i granice

Przegląd aktywnego katalogu ITER6 cdcc700 (60 skryptów):
- OP-04: zwarte i skończonego rzędu operatory, aproksymacja
  operatora Volterry; OP-05: abstrakcyjna alternatywa Fredholma,
  indeks, przykład operatora rzędu jeden; OP-06: całkowe
  operatory Hilberta--Schmidta, klasa śladowa; OP-09/11:
  widmo i teoria Riesza--Schaudera, przykład operatora Volterry.
  OP-25: jądra reprodukujące i dodatnio określone.
- AF-13: przestrzenie Hilberta, reprezentacja Riesza;
  AF-21: dodatnie operatory, twierdzenie Kreina--Rutmana,
  przykład dodatniego operatora całkowego.
- RRZ-06/09/11/13/14: równania całkowe równoważne zagadnieniom
  początkowym, iteracje i zależność od danych, całka Bochnera;
  RRZ-18: funkcja Greena, rezonans i alternatywa Fredholma
  dla zagadnień brzegowych.
- RU-06: równanie Abela pierwszego rodzaju (warunek rozwiązywalności),
  słabo osobliwe równania Volterry drugiego rodzaju i ich rezolwenta,
  transformata Laplace'a i funkcje Mittag--Lefflera. Nie powtarzać
  dowodów podstawowego przypadku potęgowego.
- DT-19: twierdzenie o jądrze Schwartza; DT-24/25/26: transformata
  Laplace'a, odwracanie i dystrybucje. DT-24: przykład równania
  całkowego Volterry. HA-12: transformacja Hilberta, projekcje
  częstotliwościowe i wartości brzegowe, HA-16/17/18: mnożniki
  i potencjały. AZ1-05/06/08/22/23/42: całki Cauchy'ego,
  teoria potencjału, funkcja Greena, problem Dirichleta,
  przestrzenie Hardy'ego (identyfikatory wg rzeczywistych właścicieli
  w katalogu, nie numerów drukowanych).
- RRC/PDE-12/13/14: teoria spektralna, zagadnienia eliptyczne,
  funkcja Greena i teoria potencjału; RRC/PDE-20/22: ewolucje
  paraboliczne i równanie Schrödingera. RRC/PDE-32: regularyzacja
  Tichonowa, warunki źródłowe, zasada Morozowa, iteracje.
  PMO-21: najmniejsze kwadraty, SVD i regularyzacja.
- ASY-20: konstrukcje całkowe w metodzie WKB; ASY-23/24:
  splot borelowski i równania całkowe w modelach sumowalności.
- ANI3-29/30: niearchimedesowski wyznacznik i alternatywa
  Fredholma; to odrębna teoria, nie zastępuje klasycznych
  wyznaczników i minorów jąder.
- Nie znaleziono osobnego aktywnego skryptu ani rozbudowanych
  rozdziałów o klasycznych minorach Fredholma, twierdzeniu Mercera,
  równaniach Hammersteina i Urysohna, równaniach osobliwych
  typu Cauchy'ego z warunkami skoku, metodzie Wienera--Hopfa
  i pełnej teorii brzegowych równań całkowych. Wstępny grep
  uzupełnić odczytem i resolverem przed każdym rozdziałem;
  nie jest to dowód nieistnienia wszystkich niejawnych zastosowań.

## I. Podstawy operatorów całkowych (01–04)

1. Klasyfikacja równań: Fredholma i Volterry, pierwszego, drugiego
   i trzeciego rodzaju (w tym zerujący się współczynnik
   przy nieznanej funkcji); liniowe i nieliniowe, jednorodne i
   niejednorodne; jądra regularne, słabo osobliwe i osobliwe.
   Rzeczywiste i zespolone przestrzenie C, L^p i przestrzenie ważone.
2. Ograniczoność operatorów całkowych: kryterium Schura,
   oszacowania mieszane, jądro sprzężone, zależność od miary.
   Kontrprzykłady do za słabych założeń; OP-06 jako właściciel
   ogólnej teorii Hilberta--Schmidta.
3. Regularność, zwartość i aproksymacja jąder: jądra ciągłe,
   mierzalne i słabo osobliwe, oszacowania w C i L^p; redukcja
   do skończonego rzędu wraz z kontrolą błędu operatorowego.
4. Jądra zdegenerowane i układy równań całkowych: jawne
   rozwiązanie przez układy skończenie wymiarowe; sprzężone
   równania, zgodność i niejednoznaczność przy rezonansie.

## II. Równania Volterry (05–10)

5. Liniowe równania Volterry drugiego rodzaju: iterowane jądra,
   szereg rezolwenty, oszacowania silniowe, stabilność,
   zerowy promień spektralny na skończonym przedziale.
   Rozszerzenie na jądra miarowe i równania Volterry--Stieltjesa
   pod jawnymi założeniami o atomach i przyczynowości.
6. Równania splotowe na półosi: rezolwenta splotowa, transformata
   Laplace'a, algebra splotowa ważona, kryteria stabilności
   i równania odnowy (odsyłacze DT-24 i RP).
7. Równania Volterry pierwszego rodzaju: różniczkowanie dla
   niezerowego jądra na przekątnej, wyższy rząd zaniku,
   zgodność danych, niestabilność; równanie Abela jako
   punkt wyjścia z RU-06, rozszerzenie na jądra zmienne.
8. Słabo osobliwe jądra Volterry: oszacowania z użyciem
   funkcji beta, nierówności typu Grönwalla, regularność,
   jądra niepotęgowe i niejednorodne.
9. Równania całkowo-różniczkowe i abstrakcyjne równania
   z pamięcią: rodziny rezolwenty, generatory, warunki
   istnienia rozwiązań łagodnych i stabilność; RRZ/RRC/RU.
10. Nieliniowe równania Volterry: lokalna i globalna
    rozwiązywalność, porównanie, przedłużanie, eksplozja,
    zależność od danych i kontrprzykłady.

## III. Równania Fredholma i teoria spektralna (11–16)

11. Równania Fredholma drugiego rodzaju i równania sprzężone:
    zastosowanie alternatywy Fredholma do konkretnych klas jąder,
    warunki ortogonalności, przestrzeń rozwiązań i rezonans.
12. Parametr zespolony i jądro rezolwenty: twierdzenie o
    analitycznej alternatywie Fredholma, rozkłady Laurenta,
    bieguny, skończony rząd części osobliwej; jawne jądra.
13. Klasyczne wyznaczniki i minory Fredholma: szeregi
    wyznacznikowe, zbieżność lokalnie jednostajna, iloraz
    minora i wyznacznika, zera i krotności, przykłady.
14. Wyznaczniki operatorowe: det(I-zK) w klasie śladowej,
    det_2 dla operatorów Hilberta--Schmidta, związek z
    klasycznym wyznacznikiem przy jawnych hipotezach; nie
    utożsamiać dowolnego ciągłego jądra z klasą śladową.
15. Jądra symetryczne, hermitowskie i dodatnio określone:
    rozwinięcia spektralne, twierdzenie Mercera (z dokładnymi
    hipotezami miary i ciągłości), ślad, zbieżność i
    zastosowania do rozwiązywania równań.
16. Równania Fredholma pierwszego rodzaju: układy osobliwe,
    kryterium Picarda, obraz niezamknięty, rozwiązanie
    minimalnej normy, identyfikowalność.

## IV. Równania osobliwe i metody zespolone (17–21)

17. Całki osobliwe typu Cauchy'ego na krzywych: wartość główna,
    wzory Sochockiego--Plemelja, projekcje Cauchy'ego, warunki
    regularności krzywej i gęstości.
18. Skończona transformacja Hilberta: przedział i łuki,
    jądro operatora, warunki zgodności, przestrzenie ważone,
    wzory odwracania; HA-12 jako odsyłacz do całej prostej.
19. Skalarne równania osobliwe i problem Riemanna--Hilberta:
    faktoryzacja funkcji skoku, indeks, warunki rozwiązywalności,
    przypadki na krzywych otwartych i zamkniętych.
20. Równania Wienera--Hopfa na półosi:
    faktoryzacja symbolu, indeks, rozwiązania jednorodne,
    zastosowania do równań splotowych i problemów mieszanych.
21. Jądra logarytmiczne, algebraiczne i silnie osobliwe:
    równania Carlemana, transformata Mellina, części skończone
    Hadamarda, rozróżnienie wartości głównej i części skończonej.

## V. Nieliniowość i problemy odwrotne (22–26)

22. Równania Hammersteina i Urysohna: operatory nieliniowe,
    zakres ciągłości i zwartości, warunki Carathéodory'ego.
23. Metody punktu stałego dla równań całkowych: twierdzenia
    Banacha, Schaudera i Leraya--Schaudera; oszacowania a priori,
    stopień topologiczny, dokładne odsyłacze do AF/AT.
24. Rozwiązania dodatnie, porządek, monotoniczność i bifurkacje:
    metody dolnych/górnych rozwiązań, stożki, twierdzenie
    Kreina--Rutmana i lokalne rozgałęzienia przy wartości własnej.
25. Stabilizacja pierwszego rodzaju: kryterium Picarda z RC-16,
    TSVD, regularyzacja Tichonowa i iteracyjna, warunki
    źródłowe i dobór parametru. Kanoniczne twierdzenia
    RRC/PDE-32 i PMO-21 przyjmowane przez odsyłacz; nowy
    zakres to jądra, identyfikowalność i przykłady dokładne.
26. Nieliniowe odwrotne równania całkowe: lokalna stabilność,
    pochodna operatora całkowego, warunki stożkowe,
    identyfikacja jądra z danych, niejednoznaczność i
    warunkowe oszacowania (bez implementacji).

## VI. Brzegowe równania całkowe i zastosowania (27–32)

27. Potencjał warstwy pojedynczej i podwójnej dla operatora
    Laplace'a: konstrukcje z rozwiązania fundamentalnego,
    regularność poza powierzchnią, wzory skoku na gładkim brzegu.
28. Operatory brzegowe na przestrzeniach Sobolewa: ślady,
    słabo osobliwe i hiperosobliwe jądra, identyczności
    Calderóna, eliptyczność/koercja z dokładną geometrią brzegu.
    Rozróżnienie brzegu gładkiego i Lipschitzowskiego.
29. Zagadnienia Dirichleta i Neumanna w obszarach wewnętrznych
    i zewnętrznych: redukcja do pierwszego lub drugiego rodzaju,
    jądra i warunki zgodności, szczególny przypadek wymiaru 2.
30. Równanie Helmholtza i rozpraszanie: warunek Sommerfelda,
    częstotliwości rezonansowe, potencjały złożone, związki
    z równaniami całkowymi sprężystości w kontrolowanym zakresie.
31. Równania brzegowe zależne od czasu i równania z pamięcią:
    równanie ciepła, czasowe jądra Volterry, słabe
    osobliwości i zależność od danych początkowych.
32. Odwrotne problemy spektralne i rozpraszania w jednym
    wymiarze: równania Gelfanda--Levitana i Marchenki,
    rekonstrukcja dla wybranych klas potencjałów,
    warunki zgodności danych; głębokie twierdzenia
    klasyfikacyjne z precyzyjnym źródłem.

## Zależności i konieczne uzupełnienia

Nie ma potrzeby nowego rozdziału w AF, OP, RRZ, RRC, RU, HA ani DT
przed rozpoczęciem RC. Przed każdym rozdziałem sprawdzić właściciela
etykiet, hipotezy i brakujące konsekwencje. Jeżeli potrzebny jest
ogólny wynik, dopisać go u kanonicznego właściciela (np. ogólny
determinant operatorowy OP-06 lub ogólny stopień Leraya--Schaudera
AF/AT, gdy ich rzeczywiście brak), a w RC udowodnić zastosowanie
do konkretnego jądra i pełną wersję twierdzenia o równaniach.
Uzupełnić dwukierunkowe odsyłacze do AF-21, OP-04/05/06/11/25,
RRZ-18, RU-06, HA-12, DT-19/24, PDE-13/14/20/32, PMO-21
i ANI3-29 po ustabilizowaniu RC; nie aktywować odsyłaczy
do nieistniejącego RC. Rozdziały NRC w przyszłości:
metody Nyströma, Galerkina i kolokacji, kwadratury produktowe,
kwadratury splotowe, BEM oraz obliczeniowe metody
regularyzacyjne. Bez przenoszenia podstawy teoretycznej.

## Źródła odniesienia do planu

- Rainer Kress, *Linear Integral Equations*,
  https://link.springer.com/book/10.1007/978-3-642-97146-4
- MIT 18.307, *Integral Equations*, program:
  https://ocw.mit.edu/courses/18-307-integral-equations-spring-2006/
- G. Gripenberg, S. O. Londen, O. Staffans, *Volterra Integral
  and Functional Equations*, Cambridge University Press:
  https://www.cambridge.org/core/books/volterra-integral-and-functional-equations/2A26C67AFCE028453C046D0DBFDE418C
- W. McLean, *Strongly Elliptic Systems and Boundary Integral
  Equations*, Cambridge University Press, spis treści:
  https://assets.cambridge.org/97805216/63328/toc/9780521663328_toc.pdf

W każdym rozdziale weryfikacja pierwotnych źródeł, precyzyjne
hipotezy i pełne dowody. Głębokie twierdzenia używane zewnętrznie
jawnie oznaczać z dokładnym numerem/sekcją, dowodząc konsekwencji.
DG-01, E3, S3, R3, regresje dokładne adekwatne do twierdzeń,
kontrola resolvera i blobów, bez ćwiczeń. Całki z dziedziną,
zmienną, różniczką lub miarą; nazwiska wyłącznie w pełnych
nazwach pojęć. Po odbiorze całego tomu dedykowane CI, pełny
PDF, kontrola układu i cztery rejestry.
