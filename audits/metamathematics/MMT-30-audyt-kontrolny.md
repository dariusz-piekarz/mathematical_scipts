# MMT-30 — audyt kontrolny źródeł

Sprawdzony stan: edcf28fdfb2d3ede109985b68755e309779a7866.
Blob rozdziału: 5f76eb4ff67a299798a0ee637cfec4e4a6f64fce.

## Kontrola matematyczna
- Sprawdzono oznaczenia drzew ND, rozdzielenie nazw dowodowych i indywiduowych, zakresy wiązań oraz warunki zmiennych własnych. Podstawienie dowodowe i indywiduowe zachowują konkluzję i dostępne założenia przy przemianowaniu nazw.
- Sprawdzono wszystkie redukcje bezpośrednie i trzy schematy permutacyjne, w tym świeżość przy przenoszeniu eliminacji egzystencjalnej do gałęzi. Zachowanie typowania nie wymaga zachowania zbioru faktycznie użytych założeń.
- Gramatyka dowodów neutralnych i normalnych: sprawdzono oba kierunki charakterystyki nieredukowalności; w szczególności eliminatory alternatywy, egzystencjalności i sprzeczności wymagają neutralnej głównej przesłanki.
- Podstawienie dziedziczne: sprawdzono kolejność indukcji po rzędzie (najpierw E_r, potem H_r) i indukcji wewnętrznych po rozmiarze. E_r używa H tylko dla mniejszego rzędu; permutacje wywołują E_r dla właściwych poddrzew. H_r używa już udowodnionej operacji E dla rzędu nieprzekraczającego rzędu typu podstawienia; ograniczenie to dotyczy neutralnego ciągu eliminacji z głową podstawianej zmiennej. Sprawdzono zachowanie neutralnej głowy innej niż podstawiana. Każdy etap odpowiada skończonemu ciągowi konkretnych redukcji.
- Słaba normalizacja: sprawdzono indukcję po drzewie i użycie powyższego lematu. Zakres: intuicjonistyczna ND pierwszego rzędu bez wbudowanej równości i RAA.
- Silna normalizacja: sprawdzono skończone rozgałęzienie redukcji modulo alfa, miarę maksymalnej długości, trzy własności zbiorów redukowalnych dla typów bazowych, implikacji i koniunkcji, rozwinięcie beta, tworzenie par oraz lemat fundamentalny. W szczególności projekcje par mają redukty na korzeniu oraz redukty składników, wszystkie objęte indukcją po sumie maksymalnych długości. W przypadku abstrakcji świeży binder zapewnia zgodność podstawienia jednoczesnego ze złożonym. Zakres: fragment implikacyjno-koniunkcyjny bez eliminacji sprzeczności.
- Własność podformuły: sprawdzono wzajemną indukcję dla dowodów normalnych i neutralnych oraz instancje kwantyfikatorowe. Nie obejmuje dowolnych pomocniczych nieużywanych etykiet lokalnych kontekstów.
- Postacie kanoniczne i konsekwencje: sprawdzono argument z wolną głową, własność alternatywy i świadka oraz odróżnienie normalizacji ND od eliminacji cięcia.
- Nie wykryto nowych usterek w przeglądzie źródeł. Silna normalizacja całej ND oraz normalizacja klasyczna pozostają poza zakresem udowodnionych tutaj wyników.

## Integralność
15 etykiet rozdziału, 22 wystąpienia odsyłaczy (wszystkie mają cele w MMT lub MOD-26), brak duplikatów etykiet w sprawdzonych źródłach, brak błędów zagnieżdżenia środowisk MMT-30. Rozdział włączono dokładnie raz po MMT-29. Brak ćwiczeń pozostawionych czytelnikowi do samodzielnego rozwiązania.

Wynik: zero nowych usterek w audycie źródeł. Gotowość do MMT-31. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji dowodów; działanie odsyłaczy między skompilowanymi dokumentami pozostaje niezweryfikowane.
