# AT-28 — pierwszy odczyt stabilizacyjny §§5–10 (07.12.2026)

Odczytano §§5–10 na blobie c7b523a75b98b1997d7a673f11a094e6faff3a02 oraz oba wspólne dowody rozdmuchania punktu. Ponowiono odczyt §§5–6 po koniecznych uzupełnieniach, pierwsza stabilizacja §§7–10. Jedna korekta w §10: a8b1edd7b37ce99ec12e0120be4e445d51f0c7d7, blob 20c37949132d9aeb22d881da167c5838d2a9c8f2. Nie zaliczamy §10 do czystego odczytu.

- §5 PASS: UCT daje surjekcję na Hom, Ext jest torsyjna i całe jądro jest dokładnie torsją; PD i zgodność parowania kapowego zapewniają unimodularność na wolnej części. Rozkład Lefschetza, ortogonalność i dodatniość realnej części typów (2,0)+(0,2) oraz ujemność prymitywnej części (1,1) uzasadniają oba indeksy.
- §6 PASS: g(z)=A(z)z przez całkowanie po promieniu, A(0)=Dg(0), odwracalność lokalna oraz odwrotność podniesień przez gęstość dopełnienia E. Wspólne dowody: przejścia x,y i normalna tautologiczna; otoczenia dyskowe, MV, restrykcja e i znak −η, stopień trzeci z względnej klasy orientacji, stopień czwarty z degree 1. Bez nowych korekt.
- §7 PASS: schemat ściągnięcia dzielnika do punktu poprawnie odróżniony od modelu metrycznego; przykład parametryzacji CP1 poprawnie rozróżnia fazę średnicy od samego kierunku zespolonego, także na biegunach.
- §8 PASS: lokalne wyznaczniki różniczki x i y mają dokładnie pierwsze rzędy na E; wiązka z sekcją o dzielniku E jest O(E); samoprzecięcie wynika z ortogonalności i stopnia 1.
- §9 PASS: lokalny model i normalna tautologiczna; ilorazy par są homeomorficzne dzięki zwartości i własności Hausdorffa; dobre pary zapewniają izomorfizm względny także w stopniu 0. PD i wzór projekcji dają lewą odwrotność π* nad Z, również z torsją. Leray–Hirsch nad Z daje rozkład, samoprzecięcie j*j_*=-ξ daje przekrój ze znakiem minus; dokładność diagramu par identyfikuje jądro z obrazem π*. Typ Gysina wynika z parowania i typów dopełniających. Przypadek r=2 oraz rozspójnione centrum nie wymagają dodatkowych założeń. Nie stwierdzono koniecznej korekty.
- §10: doprecyzowano, że dodatkowe klasy kohomologii pochodzą z centrum przez p*, potęgi ξ i Gysina; sam rachunek grup nie identyfikuje wszystkich składników kompleksu pochodnego. Należy ponownie odczytać zmieniony fragment.

## Przykłady
Czysty odczyt kolejnych 3 przykładów (§7 i §9), na podstawie wcześniejszej weryfikacji rachunkowej. Nie liczono ponownie od podstaw.
7. Kierunki rozdmuchania: niezmienniczość formuły względem skalara, norma, parametryzacja i bieguny; listing odpowiada wzorom (uruchomienie odrębne).
8. Rozdmuchanie trójwymiarowej odmiany w krzywej: kodymensja 2, przesunięcie o 2, b1=2g, właściwy zakres zastosowania.
9. Rozdmuchanie P3 w płaskiej kubice: gładkość gradientowa, nierozkładalność przez Bézouta, adjunkcja, rodzaj 1, wszystkie stopnie i typy Hodge'a rozliczone; diagram odpowiada przesunięciu Gysina. Bez korekt.

## Zależności
Sprawdzono rzeczywiste bloby wspólnych modułów: normalna 325196761a3ad18a89f0c023f50d3af1b382a335, kohomologia 1c9a253d7031c8f84afbd08f44a1e5763ef9bac9, słabe Lefschetz 1089e360ef97a08724f5538fa42d0edd69d7a179; ALG-05 31c01e9178116a826a6de1d2e0eb320848a69197, ALG-09 22af6db45e40f72c067de7dd5e5d0f335253c3a6, ALG-10 07ee012474e7bd7b0e30ef85736abfd7f6b13e67, AT-11 b82f862ecade15cad0c14e29c69d23ad79d64d50, AT-24 50091c60c3a259936128d6bc1036b5f267a73b31, AT-25 9d968947839e5c04d0c4df82ba1a814540024e48, AT-27 15298d86fdf559ffdc4be7a585cbbbab858287d7. Sprawdzono istnienie celów odsyłaczy badanych sekcji; nie wykonano pełnego globalnego resolvera. Końcowe CI i PDF otwarte.

Postęp: naprawczy 12/12; pierwsza stabilizacja 9/12 (sekcje 1–9); czysty odczyt przykładów 9/11. Druga stabilizacja i sceptyczny odbiór 0. Następnie ponowny odczyt §10 i pierwszy §§11–12, następnie druga stabilizacja §§1–3 lub 1–4. Formalne certyfikaty otwarte.
