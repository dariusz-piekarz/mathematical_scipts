# LIE-22 — audyt naprawczy (09.12.2026)

Właściciel: LIE-owner. Wejściowy blob 9797d9743a7a68273c388be00e11073618b7bbe9. Pełny odczyt 5 sekcji, 22 etykietowanych jednostek (17 środowisk proof) i tekstu ciągłego. 19 lokalnych zmian kompletności i języka, bez zmiany zasadniczej matematyki. Nie jest to czysta stabilizacja. Oceny poniżej odnoszą się do tekstu po poprawkach; niezależna rewalidacja w następnej fazie.

| Etykieta | R3 | S3 | Uzasadnienie / kontrola |
|---|---|---|---|
| lie:def:complexification | PASS | PASS | Działania wyznaczone na tensorach prostych, ciało bazowe i liniowość; doprecyzowano konwencję ograniczenia skalarów. |
| lie:prop:complexification | PASS | PASS | Baza rzeczywista i zespolona, jednoznaczność mnożenia niezależnie od bazy, dwuliniowość i Jacobi; doprecyzowano typ zanurzenia. |
| lie:prop:complexification-universal | PASS | PASS | Rozkład jednoznaczny, liniowość i zachowanie nawiasu, ograniczenie, jednoznaczność. |
| lie:cor:complexification-morphism | PASS | PASS | Składanie, identyczność, odwrotność; doprecyzowano znaczenie i w obrazie. |
| lie:def:real-form | PASS | PASS | Rzeczywista podalgebra i bezpośredniość; i u nie musi być podalgebrą. |
| lie:prop:real-form-complexification | PASS | PASS | Injektywność iff przecięcie zero; surjektywność iff suma pełna, wymiar. |
| lie:def:real-form-conjugation | PASS | PASS | Antyliniowość, nawias, inwolucja, przypadek zerowy. |
| lie:thm:real-form-conjugation | PASS | PASS | Znaki części urojonej, punkty stałe, rozkład, obie konstrukcje odwrotne. |
| lie:cor:canonical-conjugation | PASS | PASS | Zanurzenie i rozkład z G1. |
| lie:thm:real-form-isomorphism | PASS | PASS | Kompozycja Phi i f_C ma właściwe dziedziny; 1→2→3→1. |
| lie:prop:complexification-killing | PASS | PASS | Ślady nad właściwym ciałem, transport przez Phi, zgodność ze sprzężeniem. |
| lie:thm:complexification-semisimple | PASS | PASS | Jądro formy rozszerza się, kryterium Cartana nad R i C; odróżnienie radykałów. |
| lie:thm:real-form-ideals | PASS | PASS | Ideały zespolone stabilne, rozkład punktów stałych, obie inkluzje i wymiar. |
| lie:lem:semisimple-simple-ideals-unique | PASS | PASS | Zerowe centrum składnika, przecięcie ideałów, permutacja antyliniowa i orbity. |
| lie:thm:real-simple-complexification | PASS | PASS | Nieabelowość, półprostota, jedna orbita, rzut na składnik i jego odwrotność. |
| lie:thm:complex-simple-realification | PASS | PASS | Algebra sprzężona dla dowolnej algebry; D i jego odwrotność, wymiana składników, nieabelowość; doprecyzowano zakres notacji. |
| lie:def:split-real-form | PASS | PASS | Jawna maksymalna podalgebra toralna po zespoleniu, rzeczywiste wartości korzeni. |
| lie:prop:split-real-root-decomposition | PASS | PASS | Stabilność prostych korzeniowych, wymiar jeden, równoważności, samonormalizowanie; doprecyzowano endomorfizm i normalizator. |
| lie:thm:split-real-form-existence | PASS | PASS | Wszystkie relacje w algebrze sprzężonej, kwadrat, wartości całkowite korzeni; doprecyzowano typy generatorów. |
| lie:def:compact-real-form | PASS | PASS | Ujemna określoność rzeczywistej formy, przypadek zerowy, nie topologia. |
| lie:prop:compact-real-form-hermitian | PASS | PASS | Hermitowskość i tożsamość z operatorem dołączonym bez dodatniości, równoważność; jawny warunek dodatniości. |
| lie:thm:compact-real-form-existence | PASS | PASS | Znaki wszystkich relacji, kwadrat, ortogonalność, suma kwadratów, kappa(e,f), indukcja na W≅L(m) i FE, ujemne korzenie; doprecyzowano typy i rachunek FE. |

| Tekst ciągły / kontekst | R3 | S3 | Zakres |
|---|---|---|---|
| Wstęp | PASS | PASS | Ciała, skończony wymiar, homomorfizmy i ograniczenie skalarów. |
| G1 po definicjach | PASS | PASS | Notacja j, x+iy; zgodność działań i jednoznaczność. |
| G2 | PASS | PASS | Rozróżnienie dwóch struktur i automorfizmów. |
| G3 wprowadzenie i zakończenie | PASS | PASS | Prostota nieabelowa, radykał rozwiązalny, oba przypadki prostoty. |
| G4 wprowadzenie | PASS | PASS | Zakres h, korzenie i przestrzenie korzeniowe; kwalifikacja jednoznaczności. |
| G5 wprowadzenie i zakończenie | PASS | PASS | Kappa, zwartość algebraiczna i granica LIE-23. |

Brak przykładu w środowisku lub odrębnego rachunku przykładowego w tekście; E3 zakres pusty, formalnie nie nadano. Sprawdzenie matematyczne szczególnie: rozkład rzeczywisty i sprzężenie, ideały proste i nieproporcjonalność korzeni, relacje Serre'a nad C, znaki formy hermitowskiej oraz FE>0 niezależne od określoności. Nie powtarzano odbiorów zależności. 37/37 różnych celów ref znalezionych jednoznacznie w odczytanych źródłach, 23 etykiet zachowanych, środowiska zrównoważone. Pełny resolver i import AL-10 pozostają do odbioru technicznego.

## Zależności
- `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex`: 62c47b460862349d6fae32fa07697839883cb791
- `chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex`: 60631c157127233a44827c472ed5f17fa94b1344
- `chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex`: b5b68e3ded6467214fa4012decc77bc2fb960f02
- `chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex`: 503dadfefe755b62e34237a834c4329ce44ce1f1
- `chapters/pl/lie_algebras/07-prezentacja-serrea.tex`: 43dbbf00fe7400f236690ebd5f09f913117a61dd
- `chapters/pl/lie_algebras/08-sprzezonosc-i-klasyfikacja-algebr-liego.tex`: 374bf68e02057b1321b87316cf4a984f684ec71d
- `chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex`: 4914539f93225e5a5af56eb6e6d122787408a420

Bez pełnego skanu archiwów, CI/PDF/P2, DK-01 formalnego i E3/DG-01. Aktywny katalog, manifest i rejestry produkcyjne bez zmian. Następnie pierwsza odrębna czysta stabilizacja wszystkich jednostek i tekstu ciągłego.
