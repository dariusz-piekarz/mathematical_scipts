# ALG-12 — techniczna naprawa odsyłaczy po migracji AA, 04.12.2026

Commit 65626a7a22dceb24b5fbe4265e62cfc0e958b6df.
Źródło ALG-12: chapters/pl/algebraic_geometry/12-morfizmy-schematow.tex.
Stary blob 7169351caa4cf73b17920bc909b0e9f07e80fc1e; nowy af684ec0835a528e895e07805d4a25257a7bdb53.

CI 47353300748, job 145111115648, kończył się AssertionError ('AA-40', []). Zmieniono wyłącznie dwa kwalifikatory atlasref i dwa odpowiadające im opisy z AA-40 na AA-24. Pełne porównanie źródeł potwierdza dokładnie tę zamianę, bez innych zmian. Zachowano wszystkie 34 etykiety, tezy, dowody, przykłady i znaczenie odsyłaczy.

Poprzedni kanoniczny cel: AA-40 w commicie 26080b5b1c3febe5a9360b3ce5df547a0eff2b9e, blob 3f8721a6e5569be0323f413416ef4ab8b776886e. Obecny cel: chapters/pl/abstract_algebra/24-calokowitosc-i-twierdzenia-o-idealach-pierwszych.tex, blob dc114678fdbe15dc8fde01cfa2bc73778c6e9eae.
- aa:lem:integrality-determinant: pełna teza i dowód identyczne.
- aa:tw:integral-lying-over: pełna teza identyczna, w dowodzie jedyna różnica „włączenia” → „zanurzenia” w zdaniu o A zawartym w B. Równoważność treści i celu potwierdzona.

Sprawdzono wszystkie 15 różnych celów atlasref w czterech rzeczywistych rozdziałach ALG-05, ALG-11, AA-18, AA-24; wszystkie istnieją. Poprawka techniczna, nie zeruje wcześniejszego odbioru matematycznego ALG-12. Wymaga aktualnego CI i PDF ze względu na zmienione numery odsyłaczy. Nie nadano E3 ALG-12 (odrębny rejestr pozostaje E0).

ALG-13: zmieniona zależność ALG-12 jest matematycznie równoważna; żadne przywoływane w ALG-13 definicje, twierdzenia, dowody ani etykiety nie uległy zmianie. Nie ma podstaw do powtarzania 2+1 ani odrębnego audytu przykładów. Dotychczasowy PDF ALG-13 pozostaje dowodem historycznym; w końcowym odbiorze technicznym zależności należy sprawdzić aktualną kompilację i ewentualny wpływ na wynik. Nie utożsamiamy naprawy źródła z PASS CI.
