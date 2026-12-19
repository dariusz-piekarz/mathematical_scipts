# Logika niestandardowa — plan

NCL jest osobnym skryptem logik nieklasycznych, nie synonimem analizy niestandardowej. Klasyczna składnia, semantyka i pełność pozostają kanonicznie w MOD; podstawowe pojęcia zbiorowe i rachunek zdań w LST.

## Zatwierdzony zakres końcowy (2026-11-28)

Priorytet: znaczenie matematyczne, teoria dowodu, algebra i zastosowania w informatyce teoretycznej, a nie encyklopedyczny katalog logik.

| Rozdział | Zakres | Status |
|---|---|---|
| NCL-01 | Logika rozmyta i zbiory rozmyte | istnieje |
| NCL-02 | Logiki wielowartościowe | istnieje |
| NCL-03 | Logika intuicjonistyczna | istnieje |
| NCL-04 | Algebry Heytinga | istnieje |
| NCL-05 | Logika modalna | istnieje |
| NCL-06 | Semantyka Kripkego i pełność logik modalnych | odebrany |
| NCL-07 | Logiki parakonsystentne i relewantne | odebrany |
| NCL-08 | Logiki substrukturalne i algebry residuowane | zamknięty po audycie kontrolnym |
| NCL-09 | Logika liniowa i semantyka kategorialna | rozpoczęty |
| NCL-10 | Logiki temporalne (LTL, CTL, CTL*) | plan |
| NCL-11 | Logika dynamiczna (PDL) | plan |
| NCL-12 | Logika kwantowa | zatwierdzony 2026-11-29 |

NCL-07: 15–25 stron orientacyjnie; eksplozja, LP i FDE na podstawie NCL-02, implikacja, odzyskiwanie wnioskowań klasycznych, podstawy relewancji. NCL-08 i NCL-09: po 30–40 stron; rachunki sekwentów, reguły strukturalne, residuacja, eliminacja cięcia w określonym zakresie, powiązania z kategoriami monoidalnymi i teorią typów. NCL-10: 25–35 stron; NCL-11: 20–30 stron. Docelowo około 335–395 stron, orientacyjnie.

Logiki wyższego rzędu i infinitarne: sprawdzić pokrycie przez MOD, LTM, MM i teorię typów, nie dublować. Nie planujemy odrębnych rozdziałów o logikach deontycznych, epistemicznych, niemonotonicznych ani probabilistycznych; ewentualne krótkie wzmianki tylko w uzasadnionych miejscach. Rozdziały 01–05 zachowują dotychczasowe statusy audytów, których ten wpis nie rozstrzyga.

Każdy nowy rozdział: definicje, intuicje, semantyka, dowody, przykłady, kontrprzykłady, odsyłacze, audyty do stabilizacji i osobny odbiór kontrolny.

## NCL-06 — audyt stabilizacyjny, 2026-11-28

Źródło: commit [d809a36](https://github.com/dariusz-piekarz/mathematical_scipts/commit/d809a36bc57ca3bdae2da5f43212bb1dc00f70ce), blob `96f18e679642ace3773c47406886734e856fab3f`. Aktualny katalog i plik główny obejmują 6 rozdziałów, w odróżnieniu od historycznego globalnego snapshotu z 3 rozdziałami.

- Kontrola statyczna NCL-06: 3786 wierszy, 102 etykiety, 128 odsyłaczy z istniejącymi celami, bez odsyłaczy do późniejszych wyników wewnątrz rozdziału. W sześciu rozdziałach 523 unikatowe etykiety. Bilans środowisk, klamer i ograniczników matematycznych poprawny; 5 diagramów sprawdzonych na poziomie kodu.
- CI: [Logic and model theory validation](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946666) — in_progress podczas odczytu; wcześniejsze kroki kontroli importów, inwentarza, odsyłaczy i regresji zakończone sukcesem. [Kontrola terminologii](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946627) — sukces.
- Weryfikacja wizualna PDF nie została wykonana. Status stabilizacji i audytu kontrolnego pozostaje otwarty do potwierdzenia kompilacji, kontroli logów i osobnego odbioru.

## NCL-06 — odbiór kontrolny, 2026-11-28

- Źródło pozostaje niezmienione: blob `96f18e679642ace3773c47406886734e856fab3f`. Audyt kontrolny: 128/128 odsyłaczy, 523 unikatowe etykiety NCL, dodatkowe 7488 przypadków redukcji euklidesowej — bez wykrytych usterek.
- [CI 46191946666](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946666) zakończone sukcesem, w tym kompilacja NCL z odsyłaczami zewnętrznymi oraz kontrola PDF i logów. [Artefakt PDF i logów](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946666/artifacts/15282167754): NCL ma 188 stron PDF; rozdział 6 obejmuje strony PDF 154–188 (drukowane 149–183). Końcowy log nie zawiera ostrzeżeń ani błędów. Oględziny wszystkich 35 stron w układzie przeglądowym oraz pięciu diagramów w powiększeniu nie ujawniły usterek graficznych.
- NCL-06: zamknięty na wskazanym źródle po audycie stabilizacyjnym i kontrolnym. Kolejny planowany blok: NCL-07 — logiki parakonsystentne i relewantne. Nie zmieniano treści rozdziału przy odbiorze.

## NCL-07 — stabilizacja, 2026-11-29

- Źródło: commit [a0ea812](https://github.com/dariusz-piekarz/mathematical_scipts/commit/a0ea812b56be7e80afb976d1a1128d3a5449b520), blob `ec66b0454a4a98263e0397fa72a0d431d765d3cf`. Zakres zatwierdzony zakończony: LP, FDE, parakonsystencja, implikacje, rachunek tablicowy, podstawy semantyki relewantnej i residuacja. Uproszczone modele trójargumentowe nie są utożsamiane z pełną semantyką R.
- Audyty matematyczne I–III: commity aa85037, 1e3b8a6, eedc631; 11, 10 i 4 poprawki. Audyt językowy: 25469af; 21 poprawek. Audyt struktury i diagramów: a0ea812; 3 poprawki. Kontrola statyczna stabilizacyjna: 1374 wiersze, 33 etykiety, 26 odsyłaczy z istniejącymi celami, bez wewnętrznych odsyłaczy do późniejszych wyników; 556 unikatowych etykiet w siedmiu rozdziałach. Bilans środowisk i klamer poprawny. Testy skończonych przykładów nie zastępują dowodów.
- [CI 46197713449](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46197713449) — sukces na commicie da877b7, po synchronizacji katalogu MM oraz zachowujących testy historycznej migracji poprawkach walidatorów 6b53b44 i da877b7. [Artefakt 15284486881](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46197713449/artifacts/15284486881): zweryfikowany SHA-256 archiwum `8ba5a0c1064cbc5951f718da28ef2f2d292eb6094cea7a17b2be8c54060c94ac`. NCL: 201 stron, NCL-07 na stronach PDF 189–201 (drukowanych 184–196); SHA-256 PDF `b6c0fff6f0b8c612bbfe6dee62e5f85fff60c46a7ee2a96a625a3667b0cae82a`. Końcowy log nie zawiera ostrzeżeń, błędów ani komunikatów Overfull/Underfull. Oględziny 13 stron w układzie przeglądowym oraz dwóch diagramów w powiększeniu nie ujawniły usterek graficznych.
- Stabilizacja zakończona na wskazanym źródle; osobny audyt kontrolny pozostaje otwarty. Kolejny blok po odbiorze: NCL-08.

## NCL-07 — audyt kontrolny, 2026-11-29

- Źródło identyczne z wersją odebraną w CI 46197713449: blob `ec66b0454a4a98263e0397fa72a0d431d765d3cf`, 1374 wiersze. Zgodność katalogu z plikiem głównym, 556/556 unikatowych etykiet skryptu, 33 etykiety rozdziału, 26/26 rozwiązanych odsyłaczy rozdziału, brak wewnętrznych odsyłaczy do późniejszych wyników i poprawne zagnieżdżenie środowisk.
- Dodatkowa niezależna kontrola skończonych przykładów: 5908 konsekwencji tablicowych porównanych z wartościowaniami LP/FDE, 5908 przypadków odzyskiwania konsekwencji klasycznej i 25 par wartości dla implikacji z testem wyróżnienia; łącznie 11841 przypadków bez rozbieżności. Kontrola obejmuje zbiory przesłanek puste, jedno- i dwuelementowe z ustalonej rodziny 14 formuł. Testy są kontrolą regresji, nie zastępują ogólnych dowodów.
- Odbiór wizualny i logi z poprzedniego audytu zachowują ważność dla identycznego źródła. Nie zmieniano rozdziału ani nie uruchamiano dodatkowego CI. Audyt kontrolny: bez wykrytych usterek, rozdział zamknięty. Kolejny etap: NCL-08 — logiki substrukturalne i algebry residuowane.

## NCL-08 — rozpoczęcie, 2026-11-29

- Zakres: konteksty ciągowe, uporządkowane monoidy i kraty rezyduowane (także nieprzemienne i niecałkowite), rachunek Lambeka z elementem neutralnym i pustym kontekstem, poprawność i pełność względem monoidów residuowanych, eliminacja cięcia dla określonego rachunku, warianty strukturalne i związki z Heytingiem, MV i BL. Nie powtarzać szczegółowej teorii MTL/BL/MV z NCL-01 ani ogólnej teorii kategorii.
- Pierwsza iteracja (8c22db3): konteksty, reguły strukturalne, oba residua, podstawowe prawa, semantyka sekwentów i charakterystyka reguł, model języków formalnych. Kompilacja i audyty jeszcze otwarte.

## NCL-08 — odbiór strukturalny i graficzny, 2026-11-29

- Zakończono rozbudowę merytoryczną (124596d), pięć audytów matematycznych (725e734, 8ae6abd, 0edd313, 60559ba, 2976c2c) i audyt językowy (c257ddd). Łącznie 98 zmian audytowych, w tym trzy naprawy domknięcia bloków matematycznych. Zakres eliminacji cięcia i rozstrzygalności: podstawowy rachunek z elementem neutralnym, bez dodatkowych reguł strukturalnych; pełność obejmuje wszystkie osiem wariantów strukturalnych.
- Źródło: blob `221f7b416af9d5d261ce51e5fbd7db0a4875dadc`, 2505 wierszy, 44 etykiety, 58/58 odsyłaczy rozdziału z istniejącymi celami, 600/600 unikatowych etykiet skryptu; zgodność kolejności ośmiu rozdziałów z katalogiem. Testy skończonych modeli były kontrolą uzupełniającą dowody.
- [CI 46236383747](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46236383747): sukces na commicie 97cfcc7bd0a8e5dde068d94e1cf81ce45989ec61, z identycznym blobem NCL-08. [Artefakt 15300357187](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46236383747/artifacts/15300357187), zweryfikowany SHA-256 archiwum `6e11da36e375bd982b7688fe66710a6b6baa1afec0a849c6ae89895bf987ec07`. PDF NCL: 227 stron, NCL-08 na stronach PDF 203–227 (drukowanych 197–221), SHA-256 `34266f9b39fb8fcde22bfce9e201428d0060132f350a599a32a74a0f9ea2a57b`. Końcowy log NCL bez błędów, ostrzeżeń oraz komunikatów Overfull/Underfull. Oględziny 25 stron w układzie przeglądowym oraz diagramu i schematów reguł na stronach PDF 210, 211 i 221 w powiększeniu nie ujawniły usterek graficznych. Audyt strukturalny i graficzny zakończony bez zmian źródła; odrębna stabilizacja matematyczna i audyt kontrolny pozostają otwarte.

## NCL-08 — audyt stabilizacyjny, 2026-11-29

- Ponowna kontrola zależności wyników, zakresu twierdzeń i integralności: blob `221f7b416af9d5d261ce51e5fbd7db0a4875dadc` identyczny ze źródłem odebranym w CI 46236383747; 2505 wierszy, 44 etykiety, 58/58 odsyłaczy rozdziału, 600 unikatowych etykiet skryptu, brak wewnętrznych odsyłaczy do późniejszych wyników, zgodność ośmiu rozdziałów z katalogiem, poprawny bilans klamer, środowisk i 101 bloków matematycznych.
- Niezależna kontrola algorytmiczna: 516 formuł nad zmiennymi p,q i stałą e o rozmiarze co najwyżej 5, 41862 sekwenty o łącznym rozmiarze co najwyżej 7 z formułami z tej rodziny. Przeszukiwanie wsteczne porównano z niezależnym generowaniem dowodów w przód od aksjomatów, według rosnącego rozmiaru sekwentów: 2230 odpowiedzi twierdzących, 39632 przeczących, zero rozbieżności. Sprawdzono równość miar dla 100461 instancji reguł wstecz oraz dopuszczalność 20370 cięć o przesłankach i wnioskach w badanym zakresie. Skończone testy nie stanowią dowodu ogólnych twierdzeń.
- Nie wykryto usterek wymagających zmian źródła. Odbiór graficzny i logi dla identycznego źródła pozostają ważne; nie uruchamiano dodatkowego CI. Stabilizacja zakończona, osobny audyt kontrolny pozostaje otwarty.

## NCL-08 — audyt kontrolny, 2026-11-29

- Źródło niezmienione względem stabilizacji i odbioru PDF: blob `221f7b416af9d5d261ce51e5fbd7db0a4875dadc`, 2505 wierszy, 44 etykiety, 58/58 odsyłaczy rozdziału, 600 unikatowych etykiet skryptu, brak odsyłaczy wewnętrznych do późniejszych wyników, zgodność katalogu z plikiem głównym. CI 46236383747 potwierdzone jako zakończone sukcesem.
- Niezależna kontrola pięciu skończonych krat rezyduowanych (kraty podzbiorów monoidu lewozerowego z dołączonym elementem neutralnym, monoidu maksimum i grupy cyklicznej rzędu 3, pięcioelementowa krata Łukasiewicza oraz sześci­oelementowa krata nierozdzielna): 248594 sprawdzenia bez rozbieżności. Sprawdzono łączność, neutralność, residuację, zagnieżdżanie residuów, zachowanie kresów, charakterystyki wymiany, osłabiania i kontrakcji oraz równoważność całkowitości z kontrakcją i iloczynu równego kresowi dolnemu. Testy są kontrolą uzupełniającą dowody ogólne.
- Nie wykryto usterek wymagających zmian źródła. Nie uruchamiano dodatkowego CI. Wcześniejszy odbiór graficzny 25 stron rozdziału i logi zachowują ważność dla identycznego źródła. Audyt kontrolny zakończony, NCL-08 zamknięty. Kolejny etap: NCL-09 — logika liniowa i semantyka kategorialna.

### NCL-08 — uzupełniająca kontrola semantyczna

- Niezależnie od powyższego odbioru porównano 41862 sekwenty z rodziny stabilizacyjnej (516 formuł nad p,q,e, rozmiar formuły do 5, rozmiar sekwentu do 7) z semantyką pięciu skończonych modeli: krat podzbiorów monoidu lewozerowego z dołączoną jedynką i grupy Z/3Z, czteroelementowej algebry Łukasiewicza, sześcioelementowej kraty nierozdzielnej oraz kraty podzbiorów monoidu maksimum. Residua wyznaczono jako największe rozwiązania i sprawdzono łączność, neutralność, monotoniczność oraz residuację. Wykonano 8204952 sprawdzenia spełnienia przy 196 wartościowaniach dwóch zmiennych. Wszystkie 2230 sekwentów dowodliwych były spełnione w każdym wartościowaniu; kontrmodele znaleziono dla 39226 z 39632 sekwentów niedowodliwych. Pozostałe 406 nie zostało obalonych przez tę rodzinę modeli, co nie oznacza ich ważności ogólnej. Testy nie zastępują dowodów. Status rozdziału i jego źródło pozostają bez zmian.

## NCL-09 — rozpoczęcie, 2026-11-29

- Zakres: klasyczna logika liniowa zdań, negacja liniowa, MLL i MALL z jednostkami, eksponenty i ograniczone reguły strukturalne, eliminacja cięcia w wyraźnie określonym fragmencie, intuicjonistyczny rachunek jednownioskowy i interpretacja w kategoriach symetrycznych monoidalnie domkniętych, podstawy kategorii *-autonomicznych oraz przykłady semantyczne. Ogólna teoria monoidalna i dualności pozostaje w CAT-19–21, logika wewnętrzna toposów w CAT-48, kategorie tensorowe w CAT-49. Nie powtarzać tych rozdziałów.
- Pierwsza iteracja (3e7f1bb): język, negacja liniowa, inwolucja, implikacja liniowa, multizbiorowe konteksty, MLL z jednostkami, rozwinięcie identyczności dla dowolnej formuły MLL i przykłady dowodów. Kompilacja i audyty pozostają otwarte.

## NCL-12 — rozszerzenie zatwierdzone 2026-11-29

Zakres (25–35 stron orientacyjnie): logika Birkhoffa–von Neumanna, kraty ortokomplementarne i ortomodularne, krata domkniętych podprzestrzeni Hilberta, kontrprzykłady rozdzielności, rzuty ortogonalne i zgodność zdań, podkraty boolowskie, implikacja i iloczyn Sasakiego, stany i reguła Borna. Twierdzenia Gleasona i Kochena–Speckera z precyzyjnymi hipotezami, dowodami lub odsyłaczami do kanonicznych źródeł. Nie dublować ogólnej teorii operatorów ani mechaniki kwantowej. Zachować kolejność NCL-09–12 i pełny cykl audytów. Rozdział jeszcze nie istnieje.
