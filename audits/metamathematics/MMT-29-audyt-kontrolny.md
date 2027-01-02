# MMT-29 — audyt kontrolny źródeł

Sprawdzony stan: 3b4d4301aab063c4fd2e400dd3adf679730cf918.
Blob rozdziału: a604df2347e3fe8369d6c04663d46fdf9085b51b.

## Kontrola matematyczna
- Lemat uogólnionego cięcia: sprawdzono przypadki początkowe, w szczególności stałą sprzeczności z zastosowaniem lematu MMT-28.
- Reguły strukturalne: sprawdzono osłabianie ostatniego wskazanego wystąpienia, kontrakcję wskazanego wystąpienia oraz zachowanie niewskazanych wystąpień tej samej formuły. Indukcja obejmuje wszystkie dodatnie krotności.
- Przesunięcia nad regułami logicznymi: sprawdzono rozdział kontekstów i zachowanie formuł pomocniczych; dla LJ osobno sprawdzono obie gałęzie alternatywy i drugą przesłankę lewej reguły implikacji. Zmienna własna może zostać przemianowana bez zmiany wysokości.
- Cięcia główne: sprawdzono najpierw usuwanie wskazanych wystąpień bocznych przy tym samym rzędzie i mniejszej wysokości, następnie redukcje na składnikach niższego rzędu dla wszystkich spójników i kwantyfikatorów. Odtworzenie dokładnych kontekstów jest uzasadnione zawieraniem nośników; nie usuwa się ostatniego wystąpienia formuły przez kontrakcję.
- Zakończenie: sprawdzono niezależność zewnętrznej indukcji po pierwotnym drzewie i wewnętrznej indukcji leksykograficznej po rzędzie i sumie wysokości. Nie zakłada się zakończenia dowolnej strategii redukcji.
- Własność podformuły: sprawdzono uwzględnienie instancji kwantyfikatorowych oraz rozwinięcia skrótów.
- Rozstrzygalność fragmentu zdaniowego: sprawdzono skończoność stanów, projekcję multizbiorów na nośniki, oba kierunki symulacji i zakończenie iteracji domknięcia. Nie zakłada się ograniczenia wysokości dowodów multizbiorowych.
- Niesprzeczność czystych rachunków, własność alternatywy i świadka LJ: sprawdzono analizę ostatniej reguły oraz warunki uzyskania domkniętego świadka.
- Sprawdzono cztery przykłady redukcji i przykład wprowadzający.
- Nie wykryto nowych usterek w przeglądzie źródeł. Zakres eliminacji cięcia pozostaje ograniczony do LK i LJ bez wbudowanych reguł równości.

## Integralność
12 etykiet rozdziału, 19 wystąpień odsyłaczy (wszystkie mają cele w MMT), brak duplikatów etykiet w 14 rozdziałach, brak błędów zagnieżdżenia środowisk MMT-29. Rozdział włączono dokładnie raz po MMT-28. Brak ćwiczeń pozostawionych czytelnikowi do samodzielnego rozwiązania.

Wynik: zero nowych usterek w audycie źródeł. Gotowość do MMT-30. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji dowodów.
