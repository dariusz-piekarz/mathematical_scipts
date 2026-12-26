# MMT-23 — audyt kontrolny

Stan sprawdzony: 73ccf5487c4498e95bfcaff718dda8479bfd6053.

## Wynik kontroli źródeł
- Porównano model maszyny Turinga z MMT-16, definicję minimalizacji, kodowanie i programy rejestrowe z MMT-17. Sprawdzono obie symulacje, zachowanie dziedziny funkcji i odczyt wyjścia, w tym wartość 0.
- Sprawdzono dowody własności redukcji wiele do jednego, rozpoznawalności i nierozstrzygalności H i K, zupełności K, twierdzenia Rice'a w obu przypadkach, redukcji Turinga oraz przykłady. Nie stwierdzono nowych luk merytorycznych w tym przeglądzie.
- Wszystkie odsyłacze MMT-23 mają cele w MMT, brak powtórzonych etykiet w ośmiu rozdziałach, środowiska MMT-23 są poprawnie zagnieżdżone. Plik główny zawiera rozdział dokładnie raz po MMT-17, przed MMT-18.
- Nie ma zadań do samodzielnego rozwiązania w MMT-23. Przykłady zawierają uzasadnienia.

Wynik: zero nowych usterek w zakresie audytu źródeł. Rozdział gotowy do przejścia do MMT-24 (rachunek lambda). Nie jest to potwierdzenie kompilacji PDF, przejścia CI ani formalnej weryfikacji dowodów; tych kontroli nie wykonano.
