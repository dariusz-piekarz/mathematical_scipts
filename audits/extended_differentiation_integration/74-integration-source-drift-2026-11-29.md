# RTPC — kontrola rozbieżności źródeł przed integracją

Baza iter6: `0c1a0ee25b907cb0ab1ff19a0a0b4f1a828c7e4a`; kod kandydata: `8414bd7b06d2f97139aa4a0748a6526e29534aff`. Zweryfikowano SHA wszystkich 19 ścieżek z `staged` i `planned_sources` manifestu względem przypiętego commitu iter6. 17/19 jest identycznych, pozostałe dwie rozbieżności są wcześniej uzgodnionymi zmianami notacyjnymi.

| Źródło | Wynik |
|---|---|
| AM1 36–41 | 6/6 identycznych |
| AM1 42 | `a6346e25541a568a0c63720efc5b1bc7de62a7f7` → `f90fe2357c598a4bcb4577d7622a3884a3cc2df2` |
| AM1 43 | `127c0b1b50a1ebfd2c3c7435a41c2e303ca6b5eb` → `59fe2a436ffd56d9ff0ae7022dbd3addcaaeb75e` |
| AF 14, 15, 15A, 15B | 4/4 identycznych |
| AM2 10, 25 | 2/2 identycznych |
| TM 25, 26, 29, 30, 32 | 5/5 identycznych |

Porównanie pełnych źródeł AM1-42 i AM1-43 z historyczną wersją manifestu: w każdym przypadku zmieniono dokładnie jeden wiersz. AM1-42: zamiana `C'(x)\,\mathrm dx` na `C'(x)\,\mathrm d\lambda_1(x)` w przykładzie funkcji Cantora; kandydat zawiera dokładnie tę zmianę (wiersz 1631). AM1-43: zapis granicy całek Lebesgue'a po [a,b] względem lambda_1 oraz osobne wskazanie zgodności z KH; kandydat zawiera oba elementy (wiersze 232–235), z jawną zmienną całkowania. Oba nowe SHA są dokładnie wpisami `APPROVED_BLOBS` w `rtpc_am1_cutover.py`. Nie ma potrzeby rozszerzania listy ani osłabiania walidatora.

Wynik: zgodność źródeł 19/19 po uwzględnieniu zatwierdzonych korekt. Nie jest to dowód zgodności wszystkich odsyłaczy i masterów ani wynik kompilacji. Przy kolejnym przesunięciu iter6 ponowić kontrolę SHA i inwentarz. Run 46298815501 oczekujący w chwili kontroli; nie wykonano migracji na iter6. Raport jest dokumentacyjny, poza ścieżkami wyzwalającymi workflow RTPC.
