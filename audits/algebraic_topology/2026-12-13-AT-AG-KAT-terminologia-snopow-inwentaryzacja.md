# AT / AG / KAT — kontrola terminologii snopów (13.12.2026)

Dyspozycja użytkownika: po sekcji 9 AT-24, przed sekcją 10, skontrolować całe AT, AG i CAT/KAT. Reguła: stalk = źdźbło, germ = kiełek sekcji, costalk = koźdźbło; zachować włókno wiązki, odwzorowania i systemu lokalnego. Nie wykonywać globalnej mechanicznej zamiany. Stabilne etykiety, ścieżki, odsyłacze i historyczne odbiory bez zmian. Uzgodnić modyfikacje cudzych przydziałów z właścicielami.

Inwentaryzacja katalogu ITER6: catalog/books.json blob de62a642352e6ae05e27e006a6e08afd450485e0: AT 37, AG 25 (tomy 11+11+3), KAT 50, łącznie 112 pozycji katalogowych. Osobno uzupełnić szkice niewystępujące w katalogu i sprawdzić aktualność blobów przed zapisem. AT-24 ma poprawioną terminologię na gałęzi naprawczej (blob bb625bfefe072f6e70389fa1bc2329bc794a1ee3), nie oznacza to scalenia do ITER6.

Pierwsza potwierdzona partia odczytu ITER6 (wyszukiwanie kandydatów, nie pełny odbiór):
| Plik | Blob | Kandydaci | Wniosek |
|---|---|---:|---|
| AT-00 | 2295d523188174bec9bf3b1a1b37933cb2f1f229 | 0 | brak |
| AT-01 | be4bbef428226b18de40264f31f5a3c4d09b067b | 0 | brak |
| AT-02 | 251d08b192459f5ffda32a23121a8062f26c78b0 | 1 | włókno odwzorowania |
| AT-03 | 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b | 0 | brak |
| AT-04 | 2f9c415001ae94d1a5b61d542f3aa7733f178f40 | 10 | włókna nakrycia |
| AT-05 | 48b0cbe63af983517b750df1fcc5d74f3963be95 | 2 | włókna odwzorowania ilorazowego |
| AT-06 | 39c91f05c6c841b0e85e7709ea35c574ad8b629c | 2 | włókna odwzorowania |
| AT-07 | 219564f485aa8370427054f4be40b0207358a199 | 60 | kandydaci do pełnego odczytu kontekstowego; próbka dotyczy włókien rozwłóknień |

Próba pojedynczej partii całego AT przekroczyła limit wywołań API w jednym wykonaniu; nie rozliczono jej wyników. Kontynuować mniejszymi partiami, od pełnego kontekstu AT-07 i AT-08–15. Status: inwentaryzacja rozpoczęta, 8/112 pozycji odczytanych w potwierdzonej partii; 104 nieodczytane w tym przebiegu, plus szkice. Nie nadawano globalnego PASS i nie edytowano źródeł poza AT-24.

## Partia 2 — pełne przesiewanie katalogu AT

Odczyt źródeł z przypiętej gałęzi naprawczej na 0313727f2cae28daffd0bfba6ef9daa3eae83582; dla AT-00–06 zachowano poprzednią partię ITER6 (ich zgodność z gałęzią naprawczą do potwierdzenia). Skan w izolowanym JS, bez uruchomienia produkcyjnych walidatorów. Oceniono wystąpienia źdźbła, kiełka, kopiełka, kokiełka, stalk, costalk, germ i włókna; nie zmieniano identyfikatorów. Nie jest to pełny audyt matematyczny.

| Zakres | Wynik kontroli nazw snopowych |
|---|---|
| AT-07–10 | Włókna odwzorowań, nakryć, wiązek, rozwłóknień; bez zamian. |
| AT-11–15 | Włókna wiązek, systemów lokalnych (AT-11: także powiązanie z lokalnie stałym snopem), rozwłóknień i odwzorowań; bez zamian. |
| AT-16–23 | Włókna/kowłókna homotopijne, włókna wiązek i systemów lokalnych; bez zamian. |
| AT-24 | Blob bb625bfefe072f6e70389fa1bc2329bc794a1ee3; terminologia w większości poprawna. Wiersz 2027: dwa reprezentanty wyznaczają ten sam **kiełek**, nie to samo źdźbło. Wiersz 115: jawnie zaznaczony historyczny synonim, nie definicja konkurencyjna. |
| AT-25 | Blob 89e5c6ac5430f3c77c58a288a0a9201ca155f6ab; Wiersze z błędnymi nazwami obiektów stalk/costalk (499, 521, 523, 689, 700–701, 703, 773, 776, 855, 898, 1008, 1018, 1060–1061, 1093, 1097, 1099, 1108, 1123, 1197, 1236; lista kotwic, nie liczba jednostek). Nazwę podpisu w 855 przeformułować na „Krótki ciąg dokładny normalizacji na źdźbłach”. |
| AT-26 | Blob 6ccb8de7d7f04eb548a681f8b74a71efe6417dbd; 11, 190, 689, 790, 809, 812, 818–819, 1294, 1305: nazwy źdźbeł/koźdźbeł; 730 i 1291: kiełek funkcji pozostaje. Wiersz 649: sprawdzić, czy chodzi o system lokalny, nie snop. |
| AT-27 | Blob f35063e07a08c959f9c0b216383b761efa752d59; włókna rodzin, wiązek i systemów lokalnych; bez zamian. |
| AT-28 | Blob 7f75cea7c624e2a44bee44a7596dfff718d6254c; błędna nazwa obiektów w 22, 179, 181–182, 187, 211, 214, 219, 275, 282, 291, 322, 329–330, 332, 358, 385, 399, 434, 695, 699, 702, 749, 769, 784–785, 790, 802, 809, 815, 915, 924, 932, 945–946, 1049. Wiersz 81 (kiełek sekcji) i 929 (kiełek funkcji) poprawne; 410 (identyfikator Python stalk_dimensions) pozostaje. |
| AT-29–36 | Włókna odwzorowań, wiązek, systemów lokalnych, produkty włókniste i (ko)włókna homotopijne; bez zamian w zakresie snopów. |

Wynik przesiewania pozycji katalogowych: 37/37 AT odczytanych łącznie z partią 1 (AT-07 odczytany ponownie kontekstowo); 4 rozdziały z kandydatami na konieczne korekty (AT-24–26, AT-28). Dodatkowa obserwacja poza bieżącym zakresem stalk/germ/costalk: historyczna nazwa „fibracja” w AT-07, AT-12 i innych rozdziałach, podczas gdy standard preferuje rozwłóknienie; nie wykonywano automatycznych zamian. Nie sprawdzono jeszcze szkiców poza katalogiem ani wszystkich rozbieżności względem ruchomego ITER6. Nie edytowano źródeł w tej partii: plan lokalny i bieżące przydziały AT-25/26/28 wymagają potwierdzenia przed zapisem. Nie nadawano PASS ani nie zmieniano historycznych odbiorów.

Następny krok: uzgodnić przydziały i wykonać kontekstowe poprawki czterech AT wraz z porównaniem blobów, kontrolą niezmienności etykiet/formuł i lokalnym odbiorem; rozliczyć szkice. Dopiero potem AG (25 rozdziałów) i KAT (50), na końcu sekcja 10 AT-24.
