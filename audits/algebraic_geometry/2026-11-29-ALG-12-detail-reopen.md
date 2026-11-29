# ALG-12 — ponowne otwarcie audytu szczegółowości

Zgłoszenie użytkownika: nadmiernie skrótowy przykład iloczynu tensorowego C nad R z C; standard DG-01 dotyczy całej biblioteki.
Źródło przed poprawką: blob addad7f69e6c582f0a200448ea3171c6fd46e296.
Poprawka: commit c193f0abc4295a591301b59bfeffb8713652d949, blob 82667ff71cd08e7338a290d4fb465af0a5b2d7a0.

Rozwinięto osiem istniejących przykładów: iloczyn włóknisty C/R (jawne odwzorowania, jądro, surjekcja, odwrotność, ideały pierwsze i ciała reszt); podwojony początek; diagonalna P1; skończoność i brak właściwości otwartego zanurzenia; płaskość xy=t; brak płaskości; étale x²=t; regularność bez regularności geometrycznej.

**Status OTWARTY.** Sprawdzono statycznie etykiety, odsyłacze wewnętrzne i zagnieżdżenie środowisk. Nie zakończono ponownego szczegółowego audytu wszystkich dowodów ani uwag. Nowy CI i PDF do potwierdzenia, następnie niezależna kontrola. Poprzednie PASS nie obejmuje nowego źródła.

## Kontrola po trzech częściach ponownego audytu

Blob kontrolowany: `129d1cad3ea57ab20877cf1eabee6abc802e23a1` (commit ee78f0a05bd89c9fc25cef08eac467ed1009df13). CI rozdziału 46286927522 i tomu II 46286927628 SUCCESS. Artefakt 15321080052, PDF 19 stron, render wszystkich stron; brak ostrzeżeń Overfull/Underfull i błędów referencji w logu. Kontrola odsyłaczy Stacks 01WI, 01T0, 01L0, 0BX5, 01KF, 01V8, 07R8, 07R9: zgodne z przywołanymi tezami. Wymagane doprecyzowanie zastosowania lematu AA-40: jawne przejście do obrazu pierścienia, weryfikacja hipotez, podniesienie współczynników. Poprawiono również terminologię (morfizm/odwzorowanie zamiast mapa dla odwzorowań). Zmienione źródło wymaga nowego CI i PDF. Nie oznaczono pełnego niezależnego audytu jako zakończonego.
