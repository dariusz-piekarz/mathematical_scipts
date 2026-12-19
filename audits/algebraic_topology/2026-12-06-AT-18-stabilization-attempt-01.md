# AT-18 — pierwsza próba stabilizacji (2026-12-06)

Faza: stabilization_attempt; clean: false; stabilizacja aktualnego źródła 0/2. Wejście c9d0ceaf126541b99f0c11108c4337c1798a60ae (041c325); wyjście 826cfbcdf401673052ab17ffd746f3a87dd2db57 (5633286). Nie nadawano E3/DG-01.

## Zmiany
- W twierdzeniu o pojedynczym uchwycie wskazano dokładne twierdzenie DG-18 (thm:uchwyt-morse-17), w tym zachowanie dolnej podpoziomicy.
- Lemat o wspólnej wartości krytycznej: jawny model H_i, jeden wspólny pas, rozłączne mapy i części przyczepiające, wybór metryki, jednoczesne zaokrąglenie naroży, dodatnie minimum szybkości spadku na dopełnieniu, produktowy kołnierz, względne wycięcie i homotopia odwzorowań przyczepiających. Obejmuje indeksy 0 i n oraz n=0.
- W porównaniu kompleksów doprecyzowano względną klasę Thoma u_q, wycięcie w parze (N_{k-1},N_{k-1} bez E_q), odwzorowanie do kohomologii pary (N_{k-1},N_{k-2}), zgodność ograniczenia do brzegu i kowymiar zero. To pozwala odczytać całkowity współczynnik generatora, a nie tylko rangę różniczki nad ciałem. Uwzględniono także pustą sumę nośników pochodnych funkcji odcinających.
- Naprawiono zakaz słowa tensorowanie w teście test_at_dg_pairwise_18_18.py i drobną niezgodność gramatyczną po wcześniejszej zmianie sekwencja -> ciąg. Oba zakazane wzorce sprawdzono przed zapisem.

## Zależności dowodowe
DG-18: 28c46447501f1bccb80d5ccf4b5eec34d47c92c5. DG-19: f585f65a9a43c38f3f3397729b31c46b821c45c7. Odczytano twierdzenie o uchwycie i jego dowód, twierdzenie o rozmaitościach stabilnych, twierdzenie o porównaniu homologii i jego kroki oraz twierdzenie o przestawianiu punktów i jego dowód. Dwa zwrotne odsyłacze DG-18 -> TOP-18 mają formę porównawczą (przed lematem Morse'a i twierdzeniem o homologii). Nie są przesłankami ich dowodów. DG-18 dowodzi porównania, odwołując się do przestawiania w DG-19. Sam dowód przestawiania korzysta z przepływu, rozłączności śladów i spadku funkcji, nie z twierdzenia porównawczego. W pozostałych sekcjach DG-19 występuje odwołanie do homologii Morse'a, ale nie jest użyte w tym dowodzie. W tym sprawdzonym zakresie nie stwierdzono koła dowodowego. Nie jest to globalna kontrola całego grafu zależności.

## Integralność i CI
1198 wierszy, 10 dowodów, 4 przykłady, 13 unikatowych etykiet, brak brakujących lokalnych odsyłaczy, prawidłowe zagnieżdżenie środowisk. 9 unikatowych celów atlasref (8 w DG-18 i 1 w DG-19) istnieje w aktualnych źródłach. Nie zmieniano innych rozdziałów, przykładów ani listingu w tej iteracji. Zachowano poprzednie testy przykładów i listingu; nie wykonywano ich ponownie.
Na 041c325: AT17–18 47637511624 PASS; bramka notacyjna 47637511563 PASS; AT18–DG18 47637511559 FAIL (job 146043991761, zakazane tensorowanie); globalny AT FAIL.
Na 5633286: AT17–18 47637842622, AT18–DG18 47637842645 oraz bramka notacyjna 47637842626 w toku podczas kontroli; globalny AT 47637842559 FAIL. Odbiór PDF pozostaje otwarty. Ponieważ wprowadzono zmiany, nie zaliczamy odczytu 1/2. Następnie odczyt stabilizacyjny na aktualnym blobie.
