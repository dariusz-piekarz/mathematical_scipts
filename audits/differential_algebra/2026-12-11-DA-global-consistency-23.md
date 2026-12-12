# DA — globalny audyt spójności, partia 23 (11.12.2026)

DA-owner. Migawka odczytu 577a9e380856b29a123b6e07b03b2585fdc21da1. Kontynuacja partii 22, bez ponawiania E3/DG-01 i bez zmian TeX.

## Druga warstwa

Ponownie pobrano 18 bezpośrednich rozdziałów zewnętrznych. Zidentyfikowano 84 wystąpienia kwalifikowanych odsyłaczy rozdział::etykieta, których ścieżki docelowe rozpoznano w drzewie (0 nierozpoznanych ścieżek w tej klasie). 22 nowe ścieżki. Pobranie w jednej partii przekroczyło limit wywołań; odczyt wykonano w trzech mniejszych grupach. Skan pełnych tekstów po usunięciu komentarzy: 22/22, 1004 wystąpień odsyłaczy (licznik prostego wzorca, nie wynik resolvera), brak trafień słownika DA i brak odsyłaczy z badanych rodzin DA/da:/historycznych aa:. Nie zaliczono dokładnego rozpoznania wszystkich etykiet w 84 wystąpieniach ani pełnego grafu niekwalifikowanych celów.

| Skrypt | Rozdziały |
|---|---|
| AA | 03,16,17,22,23,24 |
| ALG | 01,09,12–17 |
| KAT | 03,09,14 |
| DG | 03 |
| TOP | 03 |
| LA | 10 |
| LIE | 01,02 |

Dalsze cele kwalifikowane obejmują m.in. AA-13/14, TG-02, KAT-04/06/13/49, LST-26, TR-01/02, ALG-03/05/11, TOP-24/26, DG-02/05/06, LA-11/19/20/22/24 oraz CAT-23/24 (historyczne oznaczenia wymagające uzgodnienia). Nie są to jeszcze wszystkie cele przechodnie.

## AA-18 ↔ ALG-04

AA-18 blob e7569717f17b0b5c40307406b5f783a444989aa4, w. 520–521: atlasref do płaskości lokalizacji jest odsyłaczem zastosowaniowym przed definicją aa:def:flat-module, nie przesłanką twierdzenia. Dowód aa:tw:projective-flat korzysta z rozdzielności tensora, jednostki i charakteryzacji modułów rzutowych z AA-16; następny aa:tw:frac-flat zaczyna od jawnej konstrukcji lokalizacji modułu.
ALG-04 blob ae439f8c70f08db07b339bf94118b71202a7ca52, w. 591: jawny odsyłacz tematyczny AA-18. Następnie lokalna definicja i konstrukcja tensora przez iloraz modułu wolnego, lokalna definicja płaskości. Twierdzenie tw:lokalizacja-plaska (w. 732 i dalsze) udowodnione przez wzajemnie odwrotne odwzorowania M⊗S^{-1}A i S^{-1}M, oraz lokalne tw:loc-exact. Zatem badane odsyłacze dwukierunkowe nie tworzą koła dowodowego. Nie otwierano audytów AA/ALG i nie zmieniano ich źródeł.

## Niekwalifikowane etykiety, pierwsza grupa

W AA-09/11/12/18/21 i TG-01/04 odczytano odsyłacze ref/eqref/autoref/cref/Cref/pageref/nameref. Porównano deklaracje etykiet w siedmiu źródłach, następnie w 11 dalszych kandydatach AA/TG. Rozpoznano wszystkie 13 różnych celów, których nie było w pierwszej grupie:
- AA-08: aa:ch:grupy-abelowe.
- AA-10: aa:ch:podzielnosc, aa:prz:two-polynomials-not-pid.
- AA-16: aa:ch:modules-introduction, aa:tw:modules-projective-summand.
- AA-17: aa:wn:abelian-fg-structure.
- AA-19: aa:ch:fields-fractions, aa:tw:prime-subfield.
- AA-20: aa:tw:fundamental-symmetric.
- TG-02: aa:tw:algebraic-closure-exists, aa:tw:embeddings-count, aa:tw:finite-field-frobenius-group.
- TG-03: aa:ch:galois-correspondence.

Pozostałe nielokalne cele tej grupy znaleziono w siedmiu źródłach; nie znaleziono potrzeby kierowania do DA. To identyfikacja właścicieli etykiet, nie wykonawczy resolver aliasów i nie dowód unikalności globalnej. Dalsza kontrola niekwalifikowanych celów KAT/ALG/MOD, potencjalnych cykli (zwłaszcza AA-22/23 ↔ ALG-04 oraz ALG-04 ↔ ALG-14), a następnie dalszej warstwy w zakresie rzeczywistych zastosowań. Aktualne CI/PDF, rejestry i pełna aplikacja otwarte. AP po DA.
