# ALG-15–21 — uzgodnienie odbiorów (07.12.2026)

Odczytano DG-01, rejestr E i centralny rejestr techniczny; porównano rzeczywiste bloby kanoniczne i pełne różnice źródłowe dla ALG-15 i ALG-18. Nie powtarzano zaliczonych audytów.

| Rozdział | Blob aktualny | Zakres i decyzja |
|---|---|---|
| ALG-15 | 5a42d552294d3f1057a226698d576a5c1132b152 | Poprzedni 118b84c73f455ce68034584a95714c09c8915851: jedyna zmiana, linie 273–274, przeniesienie Hom do display math; matematycznie identyczne. 26 dowodów, 16 przykładów. CI/PDF na aktualnym blobie PASS (47414360671, 15882919116). |
| ALG-16 | be2c6dc74a77c5958f813b2b8f46c142f45676f7 | Zgodny blob. 34 dowody, 14 przykładów; CI/PDF PASS (47446037932, 15900435873). |
| ALG-17 | 99497485480622f6a5ba2af3eb9146d916bb6eb6 | Zgodny blob. 70 dowodów, 16 przykładów; CI/PDF PASS (47509316013, 15928121328). |
| ALG-18 | 974c9e0b9f9134f498789319f0b907cd36e4335d | Poprzedni e49feb3d9db6f111ce15db6dc76d3ebc7a49fcd1: jedyna zmiana, linia 891, doprecyzowanie mnożenia współczynnika przez czynnik należący do ideału I. Argument równoważny i poprawny. 34 dowody, 13 przykładów; CI PASS (47540938207), PDF aktualnego rozdziału niepotwierdzony. |
| ALG-19 | 1fd41293caa8024a513e6275efa6aa979bbc5403 | Zgodny blob. 53 dowody, 17 przykładów; CI/PDF PASS (47540938196, 15940464995). Raport sceptyczny ogranicza zakres niezależnego odbioru; nie utożsamiać ukierunkowanych odczytów z pełnymi odczytami. |
| ALG-20 | 858838fd5b94ac132e5f94320e3febdce69ae0d0 | Zgodny blob; E3 i DG-01 formalnie odebrane. |
| ALG-21 | a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5 | Zgodny blob; E3 i DG-01 formalnie odebrane. |

Raport techniczny ALG-19 z 05.12 dokumentuje PASS celowanego testu grafu ALG w dwóch przebiegach (47540774862, 47541149590); globalna aplikacja FAIL. Nie rozciągano tego wyniku automatycznie na wszystkie zależności. Migrowane dowody audytowe pozostają na pierwotnych blobach; aktualną równoważność dwóch zmian odnotowano bez fikcyjnego nowego czystego odczytu. Formalne certyfikaty ALG-15–19 pozostają otwarte do uzgodnienia zależności i wymaganego pokrycia, a ALG-18 dodatkowo wymaga PDF. TeX niezmieniony.
