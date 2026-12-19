# AA-22–25 — pierwszy odczyt stabilizacyjny, 2026-12-05

Odczyt wszystkich czterech aktualnych źródeł po audycie naprawczym. Migawka odczytu 25686f7932fdca9faeab139ad029e8b1c824cd68, ponowna kontrola blobów i odsyłaczy na 436e62fb0ae2806c18a88a7f29e4bfe6aafe0b56; porównanie do b02e314cede3e95ab0457415d15d89f4c8f5ce90 wykazało jedynie zmiany poza badanymi źródłami i zależnościami. Zgodność z blobami raportu naprawczego. Uwzględniono AGENTS.md, DG-01, niezależną kontrolę przykładów i reguły terminologiczne. Bez zmian merytorycznych w TeX, bez nowych przykładów. Pierwszy odczyt merytoryczny, nie formalny odbiór E3/DG-01.

| AA | Blob | Dowody | Przykłady | Uwagi | Etykiety | Odsyłacze | Stabilizacja |
|---|---|---:|---:|---:|---:|---:|---|
| 22 | bdc116b28c4518d16167e295ef5fd15c055cdb9d | 3 | 7 | 0 | 9 | 5 | 1/2 |
| 23 | 89246f6082d4d103f9d43dcc6c9c5c628983b21e | 10 | 7 | 1 | 20 | 14 | 1/2 |
| 24 | a215d508df87b646b56eb52690c70e25b34d3e31 | 11 | 9 | 1 | 23 | 24 | 1/2 |
| 25 | 31086ba7943f63da334cfdf746db8b6ef6f23caf | 6 | 3 | 1 | 13 | 13 | 1/2 |

## Pokrycie i uzasadnienie
- AA-22: ważenie wielowskaźników w bazie M (cyfry < M), jedyny składnik najwyższego stopnia i niezerowy skalar również w char 2; odwracalność podstawienia. Indukcja n=0, n=1 i przypadek niezależny, relacja niestała z iniekcji K→A, skończoność modułowa przez redukcję potęg i iloczyny generatorów. Argument wyznacznikowy z 1 w module; przejście do algebraicznego rozszerzenia ciał ułamków i jednoznaczność liczby parametrów. Przykłady: wagi i zła zmiana zmiennych; F2 (V^8+V^5+UV+U^2+V, brak relacji w U); parabola półsześcienna (dzielenie moniczne i baza); hiperbola (obustronne homomorfizmy, niecałkowitość odwrotności, s=u+u^{-1}); K(t) (h=1+tD nie dzieli D^N); nilpotenty i przecinające się osie (iniekcja przez iloraz i redukcja x²=sx). ALG-04 jest tematycznym wariantem nad ciałem nieskończonym, nie przesłanką dowodu.
- AA-23: długość łańcucha, wysokość, wyłączenie pierścienia zerowego; maksymalność w wymiarze 0; iloraz i redukcja przez nilradykał (obie odwrotności, ścisłość), lokalizacja (warunek zerowania, pierwszość, przeciwobrazy i zachowanie ścisłości), wymiar lokalizacji i wysokość. PID: skracanie niezerowego p, wykluczenie ideału pośredniego; płaszczyzna: Gauss przy dodatnim stopniu, przypadek stałej w K(U)[V], usunięcie mianowników i ograniczenie stopni obu zmiennych; wybór czynnika g0 w ideale niepodzielnego przez f, skończenie wymiarowa dziedzina jest ciałem, łańcuch długości 2. Iloczyn pierścieni: idempotenty i rozłączne rodziny ideałów pierwszych. Przykłady: Z i ciało, osie xy=0 z pełnym argumentem minimalności, maksymalne ideały różnych wysokości, Z/6, liczby dualne, pierścień nieskończenie wielu zmiennych, Q i Z_(p). Uwaga o wymiarze i transcendencji: dolne ograniczenie i odłożenie ogólnego dowodu do AA-24. Rysunek osi i podpis sprawdzony w źródle; nie w PDF.
- AA-24: redukcja potęg, równoważność kryterium skończonego modułu, macierz dołączona i jedynka, skończone podalgebry współczynników i przechodniość; generatory w wieży również dla m=0. Maksymalność: przejście do ilorazów dziedzin, odwrotność z monicznego równania; lying over: iniekcja lokalizacji nawet z dzielnikami zera, moniczność po podzieleniu przez s^n, niezerowość lokalizacji; going up przez iloraz, nieporównywalność przez równanie minimalne i skrócenie niezerowego elementu; włókno: oba wzory izomorfizmu tensor/lokalizacja, zbilansowanie, reprezentanty, parami współmaksymalne ideały i oszacowanie przez wymiar. Równość wymiarów przez podnoszenie i kontrakcję; indukcja dla K[X_1,...,X_n] z monicznym f, iniekcją pierścienia mniejszej liczby zmiennych i łańcuchem długości r-1; normalizacja i stopień transcendencji bez cyklu dowodowego. Wszystkie przykłady: sqrt(2), 3+2sqrt(2) i 1/2; domknięcie F2 i dowolnie duże podciała; Z[i] nad 5 (oba jądra, rozróżnienie), 3 (nierozkładalność), 2 (nilpotent, kwadrat ideału); Z[1/2]; ostrze, normalizacja ostrza (parzyste i nieparzyste wykładniki, ciało ułamków, całkowite domknięcie, wartościowanie, niegłówność ideału i kontrakcja); kontrprzykład algebraiczność ≠ całkowitość. Ograniczenie liczby włókien wymaga skończoności modułowej, nie samej całkowitości. Nazwane Chińskie twierdzenie o resztach zweryfikowane w AA-09; explicite link można dodać w technicznej kontroli odsyłaczy.
- AA-25: dobrze określone działanie rzutowe wraz z biegunem, wierność i PSL2; diagonalizowalność elementu skończonego rzędu oraz uśredniony wspólny punkt stały stabilizatora; podwójne zliczenie par, przypadki r=2,3 i ograniczenia liczbowe. Jedyność podgrupy indeksu 2 przez transpozycje; przypadki cykliczny, dwuścienny (łącznie z n=2), A4, S4 (cztery Sylow 3, jądro dzielące 6, wykluczenie centralnej inwolucji), A5 (15 inwolucji, centralizatory rzędu 4, pięć Sylow 2, jądro dzielące 12, dziesięć Sylow 3). SU2→SO3: norma, spójność S³, jądro ±I, obrót osi z, baza własna o wyznaczniku 1 i sprzężenie osi. Przykłady: C_n/D_n, 12 i 24 macierze czworościanu/sześcianu, dwudziestościan (iloczyny skalarne pięciu sąsiadów, det B=2φ², równość Gramów, obrót rzędu 5, wierność stabilizatora, rząd 60 i sześć osi rzędu 5). Realizowalność sygnatur przez rozkłady cykli; minimalne orbity 4,6,12 i zgodność definicji prymitywności z DA-08. Nazwane wyniki Lagrange'a, Cauchy'ego, Sylowa i orbita–stabilizator mają kanoniczne źródła AA-02–04. Rozdział nie dowodzi lokalnych warunków algorytmu Kovacica. Nie stwierdzono koniecznej korekty matematycznej.

## Kontrola statyczna i zależności
30 dowodów, 26 jawnych przykładów, 3 uwagi i argumenty poza środowiskiem proof. 65 etykiet w czterech źródłach, brak duplikatów, poprawne zagnieżdżenie środowisk. 56/56 wystąpień ref/eqref/pageref/atlasref z jednoznacznym celem w sprawdzonym zbiorze 11 plików (cztery rozdziały + AA-09,11,12,21, ALG-03,04, DA-08); nie jest to globalna walidacja etykiet. AA-25 ma import DA przez xr-hyper w książce. Wyraźne cele ALG-03/04 są tematyczne. Zależności podstawowe oraz nazwane wyniki przypięte do odczytanych blobów:

- AA01: `chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex` — `e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e`
- AA02: `chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex` — `2423971275a161e72b43a34fa15c80d47a1af6e7`
- AA03: `chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex` — `46d02659ef36db23bcc2cc68f95999673a5ad36a`
- AA04: `chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex` — `570163973a744a4221fd8122b90efccaaaa0ec6c`
- AA06: `chapters/pl/abstract_algebra/06-iloczyny-proste-polproste-i-rozszerzenia-grup.tex` — `0abb4bd203091b06cc089a1bcabc85576d687b4f`
- AA09: `chapters/pl/abstract_algebra/09-pierscienie-idealy-i-homomorfizmy.tex` — `ee2571b14268c5b02146afc91da7cea83eb03fa7`
- AA10: `chapters/pl/abstract_algebra/10-podzielnosc-dziedziny-euklidesowe-i-idealy-glowne.tex` — `5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc`
- AA11: `chapters/pl/abstract_algebra/11-pierscienie-wielomianow-i-kryteria-nierozkladalnosci.tex` — `2f2acd42686a863c26294c0dcdf44ccad76a0954`
- AA12: `chapters/pl/abstract_algebra/12-pierwiastniki-idealow-i-lokalizacja-pierscieni.tex` — `3b434de8c555b8ed7c86141e4f25947a94a77f74`
- AA16: `chapters/pl/abstract_algebra/16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex` — `c5875d5f80df3dfc69a7842c8afc1b8c22c1a794`
- AA18: `chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex` — `f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f`
- AA19: `chapters/pl/abstract_algebra/19-ciala-ulamkow-i-konstrukcje-liczb.tex` — `6c3168fdb5170625112b35f855137f31011dc7ee`
- AA21: `chapters/pl/abstract_algebra/21-algebraiczna-niezaleznosc-i-bazy-transcendencji.tex` — `6ca214b4608359ce02ebbe42c5fb2e8368852f8c`
- AA22: `chapters/pl/abstract_algebra/22-lemat-normalizacyjny-noether.tex` — `bdc116b28c4518d16167e295ef5fd15c055cdb9d`
- AA23: `chapters/pl/abstract_algebra/23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex` — `89246f6082d4d103f9d43dcc6c9c5c628983b21e`
- ALG03: `chapters/pl/algebraic_geometry/03-punkty-osobliwe-i-geometria-lokalna-krzywych-algebraicznych.tex` — `0c592cd50458d9d4b24101e242012de536a46bf3`
- ALG04: `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` — `f41dfeca18ed712e032b1c87d5374f7d71e3a789`
- DA08: `chapters/pl/differential_algebra/08-trzeci-przypadek-kovacica-i-skonczone-grupy-galois.tex` — `68b9b66d9722f2d4904373dd6493146f4c2458ce`
- LA06: `chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex` — `ca2041609035de1bbe8ce390ccc23c0369d726fb`
- LA13: `chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex` — `667e439d8792bb6b55a2c0ceabb278fa7fe83533`
- LA14: `chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex` — `55315dd98593584d2a002ac253c0caf29512d136`
- TG01: `chapters/pl/galois_theory/01-rozszerzenia-cial-i-ciala-rozkladu-wielomianow.tex` — `7f5a40d32455edb3dd1958b3f1561892d33b8218`

Zakres powiązań w rejestrze:
- AA-22: AA09, AA10, AA11, AA16, AA19, AA21, LA06, TG01, ALG04.
- AA-23: AA09, AA10, AA11, AA12, AA19, ALG04.
- AA-24: AA09, AA10, AA11, AA12, AA16, AA18, AA19, AA22, AA23, LA06, TG01, ALG03.
- AA-25: AA01, AA02, AA03, AA04, AA06, LA06, LA13, LA14, DA08.

## Otwarte technicznie
Manifest AA jest nieaktualny dla czterech rozdziałów: zapisane rozmiary 16721/26737/32409/18786 B wobec rozmiarów tekstu UTF-8 17400/27696/34477/19443 B pobranego z aktualnych źródeł. Przed odbiorem technicznym uruchomić kanoniczny generator i --check, sprawdzić historyczne testy odsyłaczy AA-39 po migracji; nie regenerowano ręcznie bez uruchomienia generatora. Nie uruchomiono pełnego CI ani kompilacji, nie oglądano PDF. Brak formalnego E3/DG-01. Następny etap: drugi odrębny odczyt stabilizacyjny na zgodnych blobach, potem sceptyczny +1 i odbiór techniczny.
