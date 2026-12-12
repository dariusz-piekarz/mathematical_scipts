# MMT-28 — audyt kontrolny źródeł

Sprawdzony stan: dfc1a62d69edbb3250f285abb0aaad79ca8dfe62.
Blob rozdziału: e474b11894275db2ab04b6c44a8fce505ac6db55.

## Kontrola matematyczna
- Sprawdzono schematy LK i LJ: konteksty multizbiorowe, rozdzielanie kontekstów w regułach dwuprzesłankowych, pojedynczy następnik LJ, aksjomaty początkowe, osłabianie, kontrakcję i cięcie.
- Sprawdzono wyprowadzalność wariantów ze wspólnymi kontekstami, także gdy formuła główna występuje już w kontekście bocznym.
- Sprawdzono przykłady, poprawność klasyczną wszystkich reguł, przekłady LJ i ND oraz symulację klasycznego RAA w LK. Pełność LK z pustym i niepustym następnikiem korzysta z pełności ND i dopuszcza cięcie.
- Rozwinięcie identyczności: sprawdzono przypadki spójników, kwantyfikatorów i stałej sprzeczności oraz warunki zmiennych własnych.
- Lemat o podstawieniu: sprawdzono indukcję po wysokości, tożsamość złożenia podstawień po wyborze świeżej zmiennej związanej, permutację nazw zmiennych własnych w poddrzewie oraz zachowanie wysokości i braku cięcia.
- Lemat usuwania sprzeczności: w LK sprawdzono śledzenie wskazanych wystąpień, w tym osłabianie i kontrakcję; w LJ sprawdzono oba poddrzewa alternatywy, wyłącznie drugą przesłankę implikacji lewej oraz świeżość przy kwantyfikatorze egzystencjalnym.
- Nie wykryto nowych usterek w przeglądzie źródeł. Twierdzenie o eliminacji cięcia pozostaje do udowodnienia w MMT-29 dla ustalonych rachunków bez wbudowanych reguł równości.

## Integralność
21 etykiet rozdziału, 11 wystąpień odsyłaczy (wszystkie mają cele w MMT lub sprawdzonych rozdziałach MOD-26–28), brak duplikatów etykiet w sprawdzonych źródłach, brak błędów zagnieżdżenia środowisk MMT-28. Rozdział włączono dokładnie raz po MMT-22. Brak ćwiczeń pozostawionych czytelnikowi do samodzielnego rozwiązania.

Wynik: zero nowych usterek w audycie źródeł. Gotowość do MMT-29. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji dowodów; działanie odsyłaczy w skompilowanych dokumentach pozostaje niezweryfikowane.
