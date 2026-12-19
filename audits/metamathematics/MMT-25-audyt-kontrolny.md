# MMT-25 — audyt kontrolny źródeł

Sprawdzony stan: 5b2f48aaeae55d32419fb259551dbed0e011f11e.

## Kontrola matematyczna
- Numeracja funkcji wieloargumentowych: sprawdzono bijekcje i ich p.r. odwrotności, w tym przypadek arności 1 oraz zgodność z numeracją jednoargumentową MMT-23.
- Postać normalna Kleene'ego: sprawdzono jednostajność relacji weryfikującej ślady, całkowitość odczytu wyniku niezależnego od kodu programu, minimalizację i charakterystykę wykresu. Niepoprawne kody programu nie mają zaakceptowanych śladów.
- Twierdzenie s-m-n: sprawdzono kompilację bez wykonywania programu, długości bloków, przekodowanie skoków, p.r. składanie list instrukcji, zachowanie danych wejściowych i przekazywanie wyniku.
- Twierdzenia o rekursji: sprawdzono kolejność argumentów w diagonalizacji, zachowanie nieokreśloności, parametryzację i jednostajny wybór indeksu punktu stałego. Zweryfikowano również przykłady samoodniesienia i konsekwencję o braku obliczalnego przekształcenia bez semantycznego punktu stałego.
- Nie wykryto nowych usterek merytorycznych w przeglądzie.

## Integralność
11 etykiet MMT-25, 33 wystąpienia odsyłaczy MMT-25 (wszystkie mają cele w MMT), brak duplikatów etykiet w dziesięciu rozdziałach MMT i błędów zagnieżdżenia środowisk MMT-25. Rozdział włączono dokładnie raz po MMT-24. Brak ćwiczeń do samodzielnego rozwiązania w MMT-25.

Wynik: zero nowych usterek w audycie źródeł. Gotowość do MMT-26. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji dowodów.
