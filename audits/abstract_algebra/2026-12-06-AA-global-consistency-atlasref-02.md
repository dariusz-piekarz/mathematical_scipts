# AA — globalny audyt spójności: odsyłacze i właściciele (etap częściowy)

Data: 2026-12-06. Migawka 63c3b58cfb725e85bfd8e47376ac2efaa3a8582b, po fb854dc. Odczyt wszystkich 26 aktywnych plików AA z katalogu books.json; SHA każdego pliku zgodny z drzewem. Nie powtarzano E3/DG-01. Przed zapisem porównano migawkę z c8f2acbc826f1217fa6c1d8fed2776df3c274da5; porównanie nie wykazało zmian w AA, wskazanych plikach DG-05/LA ani aliasach.

## Inwentaryzacja atlasref
W źródłach rozdziałów znaleziono 28 wystąpień wywołań atlasref (nie licząc definicji makra providecommand; książka nie zawiera wywołań). Poprzednio zapowiadano 29; nie przypisuje się brakującego wystąpienia bez dowodu.
- AA-02: LST-05::thm:lxv-quotient-factorization.
- AA-07: KAT-14::def:adjunction, KAT-06::def:koprodukt, DG-05::prop:free-product-normal-5, AT-04::thm:van-kampen.
- AA-12: ALG-01::tw:radical-correspondence, KAT-09::cat:ex:localization-rep.
- AA-13: ALG-01::tw:hilbert-basis.
- AA-14: ALG-03::tw:zariski-tangent-formula.
- AA-16: DG-05::thm:modul-izomorfizm, KAT-09::cat:ex:free-module-rep, TOP-03::thm:les-homologia, KAT-06::cat:ex:module-indexed, LST-26::thm:choice-zorn (2 razy), LST-26::def:choice, TR-01::aa:tw:maschke, TR-02::aa:lem:schur-first, ALG-17::ga:sec:local-hilbert-samuel, KAT-49::cat:prop:tf-grothendieck-basis.
- AA-17: LA-19::thm:lin19-frobenius.
- AA-18: ALG-04::tw:lokalizacja-plaska, KAT-14::def:adjunction, LA-10::thm:lin10-baza.
- AA-22: ALG-04::tw:noether-norm.
- AA-23: ALG-04::tw:dim-trdeg.
- AA-24: ALG-03::tw:normalize-cusp.
- AA-26: LA-31::prz:lin31-spin3.

Wszystkie 28 wystąpień mają istniejące etykiety w odczytanych aktywnych źródłach docelowych (kontrola statyczna, nie uruchomiono resolvera aplikacji). LA-31::prz:lin31-spin3 ma jawny alias migracyjny do LA-24::prz:lin31-spin3. Odwrotny odsyłacz w LA-24 do AA-52::aa:st:binary-quaternions ma jawny alias do AA-26, a etykieta w AA-26 istnieje. LA-10 i LA-19 mają etykiety w rozdziałach 10 i 19 algebry liniowej. Nie zweryfikowano wykonania indeksowania wszystkich historycznych identyfikatorów.

## Zależności i kandydaci do redukcji duplikatów
AA-16 rzeczywiście używa LST-26 w trzech miejscach dowodowych (dwa zastosowania lematu Zorna, jedno użycie aksjomatu wyboru). Odsyłacze do DG-05, KAT-06/09/49, TOP-03, TR-01/02 i ALG-17 mają charakter porównawczy lub tematyczny. W AA-07 odsyłacze do DG-05, KAT-06/14 i AT-04 nie zastępują dowodu postaci normalnej; w AA-18 trzy odsyłacze są porównawcze lub tematyczne. Dwukierunkowość sama nie stanowi cyklu logicznego.

Dwa konkretne powtórzenia dowodowe w DG-05:
1. aa:tw:modules-first-isomorphism (AA-16) i thm:modul-izomorfizm (DG-05) — oba zawierają dowód tego samego pierwszego twierdzenia o izomorfizmie modułów. AA-16 dodatkowo jawnie konstruuje moduł ilorazowy. Proponowany właściciel: AA-16; w DG-05 zachować lokalną etykietę i kontekst zastosowań, rozważyć skrócenie do odsyłacza.
2. aa:tw:free-product-reduction / aa:tw:free-product-normal-form (AA-07) i prop:free-product-normal-5 (DG-05) — powtórzenie dowodu redukcji stosowej i postaci normalnej dla dwóch czynników; AA-07 obejmuje dowolną rodzinę. Proponowany właściciel: AA-07. Nie zmieniano DG-05, ponieważ potrzebne są uzgodnienie właściciela, kontrola zastosowań i rewalidacja tego zakresu.

Pozostałe kandydatury: AA-18/LA-10 (baza tensora), AA-13/ALG-01 (twierdzenie Hilberta o bazie), AA-22/ALG-04 (normalizacja Noether — różne zakresy hipotez), AA-23/ALG-04 (wymiar i stopień przestępności), AA-24/ALG-03 (normalizacja ostrza — algebra i geometria). Nie rozstrzygnięto jeszcze zasadności powtórzeń tych dowodów. Sprawdzić także archiwa i pełny graf logiczny, w szczególności zwykłe odsyłacze wewnętrzne, zależności bez jawnych etykiet oraz granice AA-25/DA-08, TG/TR/LIE. Nie utożsamiać grafu odsyłaczy z grafem dowodów.

Nie zmieniono TeX, testów ani formalnych rejestrów. Nie uruchomiono kompilacji, CI, aplikacyjnego resolvera ani ponownego PDF. Globalny odbiór spójności otwarty.