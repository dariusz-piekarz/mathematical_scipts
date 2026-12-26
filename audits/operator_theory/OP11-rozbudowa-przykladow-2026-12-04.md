# OP11 — rozbudowa przykładów i cross-check AF30, 04.12.2026

Commit źródłowy 9677cc09c16fe6554bc2ec640a061d9d5042246f, blob ff793d0b3d53ea8c56258a70e54d5f4fd59e875b.

Porównano archiwum AF30 (57e7d0ece405114266a6c9a435932060ba2b1283): twierdzenie Riesza–Schaudera i dowód przez lemat Riesza, Fredholmowość indeksu zero, skończoność i stabilizacja uogólnionych przestrzeni własnych zachowane; ogólna zwartość widma w OP09. Przykład diagonalny zachowuje krotności i dowód zwartości, a Volterry zachowuje wzór na potęgi przez Fubiniego, oszacowanie norm, obustronną odwrotność i widmo. Wszystkie trzy aliasy do OP11 zachowane. Uwaga eliptyczna AF30 ma cel w OP05, definicja widma w OP09.

Dostosowano przykład diagonalny do OP10, ograniczając powtarzanie obliczeń widm i zachowując etykietę oraz samodzielny rachunek krotności, zwartości i bezpośrednią argumentację o obrazie. Dodano przykład E3 operatora skończonego rzędu K=2P+Q na l², Q²=0, PQ=QP=Q: jawna obustronna rezolwenta, widmo {0,2}, jądra i obrazy potęg, krotność geometryczna 1 i algebraiczna 2, stabilizacja w kroku 2, rzut P i biegun drugiego rzędu; widmo istotne {0}. Przykład dotyczy istniejącego twierdzenia, nie rozszerza zakresu o nową teorię.

Kontrola statyczna: 431 wierszy, 9 unikalnych etykiet, 22 wystąpienia ref, brakujące cele w OP04/05/09/10/11: 0; środowiska zbilansowane. Nie uruchomiono lokalnej kompilacji, nie odebrano PDF ani CI tej rewizji. Licznik czystych stabilizacji 0/2. Zależność od CA pozostaje w planie 30f67f9.
