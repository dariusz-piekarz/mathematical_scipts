# OP08 — rozbudowa przykładów, 30.11.2026

Commit źródłowy ba724aa5cf3179b2562ba8caaca9944bd3b369c7, blob a118ab8a074b927b7c8c75c52cedb2dad4166cd5. Poprzedni blob 624a8d8567c2269f609a90d51d2f4b3c458ddd9d miał dwie czyste stabilizacje przed rozbudową, nie końcowy odbiór.

- Rozpisano istotną samosprzężoność operatora diagonalnego na c00: gęstość, symetrię, obie inkluzje dziedziny sprzężenia, jądra defektu, zbieżność wykresową obcięć i przykład odróżniający samosprzężoność od istotnej samosprzężoności.
- Rozpisano transformację Cayleya mnożenia przez zmienną rzeczywistą: odwrotność A+iI, unitarność, jądro i obraz I-U oraz odtworzenie działania i dziedziny.
- W trzech całkach w przykładach pochodnej jawnie wskazano zmienną i granice tam, gdzie ich brakowało.
- Kontrola statyczna źródła: 561 wierszy, 13 unikalnych etykiet, 5 przykładów, 5 środowisk proof, stos środowisk zbilansowany. Nie uruchomiono pełnego testu odsyłaczy ani kompilacji lokalnej.
- AF33: archiwum istnieje (24f713c833497f3c5da1686d285b11b89aa84e6c); wcześniejszy raport wydzielenia potwierdza zachowanie 15 aliasów. Pełny cross-check dowodów i przykładów oraz odbiór OP08 pozostają otwarte.

Licznik czystych stabilizacji nowego bloba: 0/2. Kolejno dwa czyste przebiegi merytoryczne, kontrola archiwum, CI i PDF. Nie zaliczać wcześniejszych przebiegów innego bloba do nowego odbioru.
