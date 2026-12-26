# Sceptyczny odbiór kontraktu CI i migracja wyzwalaczy AT

Data: 08.12.2026. Baza gałęzi przygotowawczej: 7a0df8077d885394dda5205299dd7ee59d8c5eac. Gałąź robocza: 0e091b94a5118fb20ade6ee70d7a0eba790ababd. W porównaniu z początkową bazą c7da97988b7fac839322dce8ccdf3c991fbc1cb4: 16 nowych commitów, 9 plików zmienionych, bez zmian workflow.

## Sceptyczny odczyt ALG
- CI kontraktu 48022901735: zadania walidatora i routingu zakończone sukcesem. Walidator wymaga dokładnego HEAD, jednego rodzica równego SHA przed pushem i zmiany wyłącznie własnego znacznika. Wielokomitowy push znacznika, merge, stary SHA i usunięcie znacznika są odrzucane.
- Pole scope pozostaje deklaracją; zgodność z pokryciem merytorycznym i technicznym musi być zweryfikowana na podstawie przebiegu, nie samego żądania.
- Bramka dotychczas dotyczy push; workflow_dispatch zachowuje dotychczasową ścieżkę. Nie ma jeszcze próby znacznika na rzeczywistym zdarzeniu push z płytkim checkoutem. Kontrakt statyczny nie jest emulatorem GitHub Actions.
- Brak automatycznej klasyfikacji zmian preambuł osadzonych w plikach books/pl i zmian strukturalnych catalog/books.json. To potencjalna luka przy wcześniejszym CI zmian wspólnych; wymaga uszczelnienia przed scaleniem. AGENTS.md §6 nadal obowiązuje.
- Nie nadawać odbioru wykonawczego na podstawie testów jednostkowych.

## AT
Odczytano wszystkie 15 workflow par rozdziałów oraz globalny workflow i preflight. Aktualny katalog plików AT zawiera 00–30. Historyczne nazwy TOP zachowane. Zmieniono 16 workflow, 19 checkoutów; pozostawiono automatyczny preflight renumeracji. Usunięto szerokie wyzwalacze rutynowej edycji AT; dodano indywidualne znaczniki CI i bramki walidatora. Zachowano wszystkie bezpośrednio wskazane zewnętrzne zależności rozdziałowe, pliki shared, testy i narzędzia. Globalny workflow obejmuje zmiany wspólnych makr, resolvera, aliasów i planu renumeracji. Kompilacje nadal korzystają z kontekstu poprzednich rozdziałów (do 30), nie są izolowanym kompilatorem pojedynczego rozdziału. Rozszerzono testy routingu o AT oraz kontrolę wyzwalaczy zależności DG i testów AT.

Żadnej zmiany źródeł matematycznych, statusów audytu, kryteriów kompilacji, nazw artefaktów lub etykiet. Pozostaje odbiór kontraktu dla 43 workflow, próba zdarzeniowa znacznika, klasyfikacja preambuł/katalogu i scalenie po sprawdzeniu zmian równoległych.
