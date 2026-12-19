# Uzupełnienia tensorowe i Clifforda — inwentaryzacja 01 (07.12.2026)

Migawka 1af9f65f9033c890174ab34bcffee00b582bfdea. Zakres: celowany odczyt 15 źródeł, w tym dwóch archiwalnych; nie pełne przeszukanie Biblioteki. Nie wykonywano ponownego audytu matematycznego już odebranych rozdziałów.

## Aktywne AL
- AL-10 (91f14ea934623c83a80989c2553ced96b55fa759): konstrukcja iloczynu tensorowego, baza, rząd tensora, odwzorowania indukowane, iloczyn Kroneckera (def:lin10-kronecker, thm:lin10-macierz-kronecker, thm:lin10-rzad-kronecker), transpozycja i mnożenie, zamiana i łączność czynników, wielokrotny iloczyn, Hom, przestrzeń dualna, sumy proste i ilorazy, kontrakcja i ślad. Brak odrębnej wektoryzacji macierzy, śladu częściowego i rozkładu Schmidta pod sprawdzanymi nazwami.
- AL-11 (ce18ca718b03e5169c2f6720b5026a0aec1012af): model wielomianowy z dowodem dla każdego ciała (cor:lin11-wielomiany, thm:lin11-sym-baza); symetryzatory i operatory alternujące oraz identyfikacja z ilorazami (prop:lin11-permutacje, prop:lin11-projekcje-ilorazy). Nie powielać tych dowodów. Rozważyć jawny rozkład drugiej potęgi tensorowej oraz charakterystykę obrazów rzutowań; dla wyższych potęg nie twierdzić, że części symetryczna i alternująca wyczerpują całość.
- AL-15 (55a2b5051fed1a4153523e5d5654a546fde466e1): SVD, rząd, normy i najlepsze przybliżenie, pseudoodwrotność, rozkład biegunowy. Właściciel SVD (thm:lin15-svd). Rozkład Schmidta najlepiej jako zastosowanie po SVD, nie w AL-10 z zależnością do przodu.
- AL-23 (6d90013dd6c66d347e5ae2ac78b4c1a194aa979e): konstrukcja dla rzeczywistej przestrzeni euklidesowej w konwencji v²=-||v||², własność uniwersalna (thm:lin30-cliff-relacje), baza (thm:lin30-cliff-baza), stopniowanie Z/2Z i iloczyn wektorów. Brak klasyfikacji rzeczywistej i okresowości 8.
- AL-24 (04c9d6f300ef87b458047456aecf0b555806b35d): pełna klasyfikacja zespolona z dowodem kroku +2, klasyfikacja modułów prostych (thm:lin31-cliff-kompleks), parzysta podalgebra w wymiarze nieparzystym z dowodem w uwadze oraz półspinory (prop:lin31-spin-chiral). Istnieją macierze Pauliego. Nie tworzyć drugiego dowodu klasyfikacji zespolonej ani spinorów. Przy rozbudowie AL-23 rozważyć spójne przeniesienie algebraicznego wyniku z zachowaniem etykiet lub pozostawienie go w AL-24; decyzja po rozliczeniu zależności.

## Inne źródła
- DF-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d i archiwum 8051172b90a23a2d93f99ff47d9cad93b85db360: iloczyn Kroneckera, tensory mieszane, kontrakcje i symetryzacja; nie powielać teorii.
- DF-04 0610a87079855dc2ee98070e5cc27778c5e28ded i archiwum b00e666c449ea9ef4953af3551c579f51200c16d: źródło istniejącego dowodu klasyfikacji zespolonej i spinorów.
- AA-18 be03b5ffdaef6e8833da46e147799df82b0c322c: ogólna konstrukcja tensorów modułów; odrębny zakres.
- TS-01 a04f33bba129cdbb6625b90cc8778fb8567773f4, OP-06 58e3daebc5e72156b4c5dcaed0331ffeb5b1795d, logika kwantowa 4d55db12367da095765e4c8b1d574fc8363bfcfd, RP3-16 9fa616f8d1398fedf9e34dc7c5875ddda7660b27, AL-25 75e30daef1771c10c8351b3171235e58fcfb3be0: celowane wyszukiwanie nazw Kronecker, Schmidt, ślad częściowy, wektoryzacja, vec, okresowość Clifforda, Bott i klasyfikacja rzeczywista. Trafienia Hilberta–Schmidta nie są rozkładem Schmidta. Brak dalszych właścicieli pod sprawdzanymi nazwami. Nie wyklucza to bezimiennych sformułowań.

## Plan zawężony do luk
1. AL-10: wektoryzacja kolumnowa i tożsamość vec(AXB)=(B^T⊗A)vec(X); ślad częściowy w skończonym wymiarze, niezależność od bazy, własności kontrakcji; podstawowe brakujące własności iloczynu Kroneckera (ślad, odwrotność i ewentualnie wyznacznik po weryfikacji właścicieli).
2. AL-11: wyłącznie jawne dopełnienie rozkładu symetrii, jeśli nie ma go już w AL-08 lub DF-03. Model wielomianowy już istnieje.
3. AL-15: rozkład Schmidta jako zastosowanie SVD, współczynniki, rząd i jednoznaczność listy, ewentualnie wartości osobliwe iloczynu Kroneckera po kontroli właścicieli. Bez ponawiania dowodu SVD.
4. AL-23: rozszerzenie konstrukcji na niezdegenerowane rzeczywiste formy dowolnej sygnatury (jawna konwencja Cl_{p,q}: p generatorów o kwadracie +1, q o kwadracie -1), baza przez uogólnienie istniejącego dowodu, izomorfizmy rekurencyjne, klasyfikacja i okresowość rzeczywista modulo 8, parzysta podalgebra dla ogólnej sygnatury. Moduły rzeczywiste tylko po ustaleniu właścicieli z AA; nie powtarzać zespolonych modułów AL-24.
5. Odbiór lokalny zmienionych jednostek (teoria 2+1, przykłady 1+1, rachunki jednorazowo), techniczny i formalny. Nowe przykłady przed dodaniem przedstawić do zatwierdzenia.

Nie zmieniono aktywnych źródeł, manifestów ani statusów. Dalsza kontrola AL-07/08/12/14, AL-26/27, AA (algebry macierzowe, kwaterniony, moduły proste) i archiwów przed pisaniem. Geometria symplektyczna pozostaje odroczona do GSK. Pozostałe rozszerzenia macierzowe pozostają w planie do decyzji użytkownika.
