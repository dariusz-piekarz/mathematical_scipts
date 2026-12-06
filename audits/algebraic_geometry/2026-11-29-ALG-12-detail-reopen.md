# ALG-12 — ponowne otwarcie audytu szczegółowości

Zgłoszenie użytkownika: nadmiernie skrótowy przykład iloczynu tensorowego C nad R z C; standard DG-01 dotyczy całej biblioteki.
Źródło przed poprawką: blob addad7f69e6c582f0a200448ea3171c6fd46e296.
Poprawka: commit c193f0abc4295a591301b59bfeffb8713652d949, blob 82667ff71cd08e7338a290d4fb465af0a5b2d7a0.

Rozwinięto osiem istniejących przykładów: iloczyn włóknisty C/R (jawne odwzorowania, jądro, surjekcja, odwrotność, ideały pierwsze i ciała reszt); podwojony początek; diagonalna P1; skończoność i brak właściwości otwartego zanurzenia; płaskość xy=t; brak płaskości; étale x²=t; regularność bez regularności geometrycznej.

**Status OTWARTY.** Sprawdzono statycznie etykiety, odsyłacze wewnętrzne i zagnieżdżenie środowisk. Nie zakończono ponownego szczegółowego audytu wszystkich dowodów ani uwag. Nowy CI i PDF do potwierdzenia, następnie niezależna kontrola. Poprzednie PASS nie obejmuje nowego źródła.

## Kontrola po trzech częściach ponownego audytu

Blob kontrolowany: `129d1cad3ea57ab20877cf1eabee6abc802e23a1` (commit ee78f0a05bd89c9fc25cef08eac467ed1009df13). CI rozdziału 46286927522 i tomu II 46286927628 SUCCESS. Artefakt 15321080052, PDF 19 stron, render wszystkich stron; brak ostrzeżeń Overfull/Underfull i błędów referencji w logu. Kontrola odsyłaczy Stacks 01WI, 01T0, 01L0, 0BX5, 01KF, 01V8, 07R8, 07R9: zgodne z przywołanymi tezami. Wymagane doprecyzowanie zastosowania lematu AA-40: jawne przejście do obrazu pierścienia, weryfikacja hipotez, podniesienie współczynników. Poprawiono również terminologię (morfizm/odwzorowanie zamiast mapa dla odwzorowań). Zmienione źródło wymaga nowego CI i PDF. Nie oznaczono pełnego niezależnego audytu jako zakończonego.

## Kolejna kontrola — blob `5da6027407df7cb8c902c0951066ea3119d5cd0a`

CI rozdziału 46287303116, tomu II 46287303125, globalne GA 46287303121, powiązania 46287303076 i terminologia 46287303135 SUCCESS. Artefakt 15320169776: ponownie wyrenderowano i obejrzano 19 stron A4; log bez Overfull/Underfull, LaTeX Warning oraz błędów kompilacji.

Zakres kontroli merytorycznej: factor-open (ciągłość, źdźbła), general-fibre-product (odwrotność identyfikacji i potrójne przecięcia), iterated-base-change (warunki na rzutowania), fibre-points (lokalizacja, kontrakcja, topologia), affine-separated i separated-base-change (surjekcja i tensor z ilorazem), finite-proper (przejście do obrazu pierścienia, lemat wyznacznikowy, lying over), valuative-criterion (jednoznaczność), projective-proper (diagonała, wybór współrzędnej, zmiana bazy), proper-base-change (skończone generowanie i kolejne zmiany bazy), affine-flat i flat-stability (lokalizacja jąder, zbilansowanie), smooth-base-change i smooth-composition (prezentacje, odwracalny minor), jacobian-lifting (podnoszenie jednostek i rozwiązanie układu nad ideałem kwadratowo zerowym). Sprawdzono także osiem przykładów (tensor C nad R, podwojony początek, P1, skończoność i niewłaściwe otwarte zanurzenie, xy=t, brak płaskości, x²=t, nierozdzielcze rozszerzenie w charakterystyce p) i uwagę o włóknach regularnych bez płaskości.

Usterka: w dowodzie projective-proper przejście od przestrzeni rzutowej nad S do przestrzeni rzutowej nad pierścieniem wartościowania było użyte bez lokalnego uzasadnienia. Dodano jawny izomorfizm pierścieni wielomianowych po tensorowaniu, zgodność wzorów przejścia i konstrukcję współrzędnych K-punktu. Ponowne CI i PDF wymagane. Weryfikacja Stacks: 01WI, 01T0, 01L0, 01KF, 0BX5, 01V4, 01V8, 02GH, 038S, 07R8, 07R9 potwierdza treść przywołanych wyników. Ogólne kryterium wartościowaniowe i charakteryzacja gładkości pozostają wynikami zewnętrznymi. Status OTWARTY, przebieg kontrolny nie był bezusterkowy.

## Kontrola po poprawce zgodności przestrzeni rzutowej ze zmianą bazy

Blob `626dbdb1137235559d7e3f4991a91c3c39c2a0d2`, commit 7814588065ea62e99f4186c023a00ea9872800e1. CI ALG-12 46287967279, tomu II 46287967302, globalne GA 46287967375, zależności AT-DG-AG 46287967294, ALG-13 46287967275, terminologia 46287967273 SUCCESS. Aplikacja 46287967280 jeszcze pending w chwili odczytu. Artefakt 15321205819: 20 stron A4, wyrenderowano i sprawdzono układ wszystkich 20 stron, log bez Overfull, Underfull, LaTeX Warning i błędów. Ostatnia strona zawiera końcową uwagę, pozostaje w większości pusta, bez utraty treści.

Ponowna kontrola konkretnych jednostek na aktualnym blobie: ga:lem:factor-open (otwartość, lokalność, jedyność), ga:thm:general-fibre-product (dwukierunkowa konstrukcja tensorowa, odwrotności identyfikacji, potrójne przecięcia, sklejanie nad bazą), ga:st:iterated-base-change (rzutowania i konstrukcje odwrotne), ga:st:fibre-points (odwrotne mapy lokalizacji, kontrakcje i topologia), ga:ex:complex-real-fibre (baza, ewaluacja, odwrotność i ideały pierwsze) oraz ga:thm:projective-proper (przejście na otwarte afiniczne, zgodność wzorów przejścia po zmianie bazy, współrzędne punktu i konstrukcja uzupełnienia). Bez nowych usterek w tym zakresie. Nie jest to jeszcze pełny nowy przebieg niezależny dla wszystkich jednostek rozdziału; pozostałe dowody i przykłady wymagają odczytu kontrolnego. Status OTWARTY.

## Dokończenie niezależnego odczytu kontrolnego

Na niezmienionym blobie `626dbdb1137235559d7e3f4991a91c3c39c2a0d2` sprawdzono pozostałe 10 dowodów: affine-separated, separated-base-change, finite-proper, konieczność jednoznaczności w valuative-criterion, proper-base-change, affine-flat, flat-stability, smooth-base-change, smooth-composition, jacobian-lifting. Zweryfikowano również pozostałe 7 przykładów: podwojony początek, diagonalna P1, skończoność x²=t i niewłaściwe otwarte zanurzenie, xy=t, brak płaskości, étale x²=t, nierozdzielcze rozszerzenie w charakterystyce p; oraz końcową uwagę. Łącznie z poprzednią partią odczyt objął wszystkie 15 bloków dowodowych, 8 przykładów i uwagę. Sprawdzono rzeczywistą treść Stacks 01L0, 0BX5, 01KF, 01WI, 01T0, 01V8, 01V4, 02GH, 038S, 07R8, 07R9. Dwa ogólne wyniki pozostają jawnie zewnętrzne.

Nie wykryto błędnej tezy ani błędnego rachunku. Stwierdzono usterki redakcyjne (zgodność gramatyczna, terminologia, odróżnienie K-punktu od schematu) i skrót w przejściu od nieregularnego włókna x²=t do niegładkości w konkretnym punkcie; poprawiono, wskazując jednopunktowość włókna i ograniczenie do otwartego otoczenia. Rozdział pozostaje OTWARTY do weryfikacji zmienionej wersji i PDF. Nie zalicza się tego przebiegu jako całkowicie bezusterkowego.

## Odbiór końcowy

Źródło: blob `7169351caa4cf73b17920bc909b0e9f07e80fc1e`, commit 26080b5b1c3febe5a9360b3ce5df547a0eff2b9e. CI: ALG-12 46288570007, tom II 46288570010, GA 46288569993, AT-DG-AG 46288570036, terminologia 46288570028, ALG-13 46288569988, aplikacja 46288570018 — SUCCESS. Walidacje AM1 i AM2 pominięte przez warunki workflow. Artefakt 15320557934: 20 stron A4, render 100 dpi i przegląd układu wszystkich stron; brak ostrzeżeń Overfull, Underfull i LaTeX Warning w logu. Ostatnia strona częściowo pusta, bez utraty treści.

Sprawdzono na aktualnym źródle ostatnio poprawione jednostki: rozróżnienie punktu nad K i morfizmu do przestrzeni rzutowej nad K, przejście od nieregularności jednopunktowego włókna geometrycznego do niegładkości w punkcie, terminologię i zgodność gramatyczną. Nie znaleziono nowej usterki matematycznej w zmienionym zakresie. Pozostałe jednostki były objęte niezależnym odczytem kontrolnym opisanym powyżej i nie zostały zmienione. Dwa zaawansowane wyniki są jawnie zewnętrzne, nie deklaruje się ich samodzielnych dowodów w ALG-12. Status ponownej kontroli szczegółowości: ZALICZONY dla wskazanego blobu. Następny rozdział: ALG-11; pozostali członkowie globalnego rejestru nie uzyskują automatycznie statusu zaliczonego.
