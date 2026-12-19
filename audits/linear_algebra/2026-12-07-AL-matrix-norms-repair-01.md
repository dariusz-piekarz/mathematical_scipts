# AL-18 — audyt naprawczy norm macierzowych i uwarunkowania

Data: 2026-12-07. Szkic przed integracją. Blob przed: f760db64a217fb13fadc4dd733bb3512a37d810b; po: 1355df983ed9c16fa31d28268eab4f12a37c5305.

## Odczyt wszystkich czterech sekcji i dowodów

1. Normy indukowane: jawne rozmiary i kwantyfikatory, skończoność supremum, przypadki m=0/n=0/k=0, wektor fazowy nad C i znaku nad R, dodatnia określoność norm i zgodność z mnożeniem. Dodano odsyłacz do definicji wartości osobliwych i doprecyzowano sumy. Wzory prawidłowe.
2. Schatten: doprecyzowano dziedzinę maksymalizacji i ślad; uzasadniono skalarną nierówność Höldera przez znak pochodnej i normalizację sum, bez zakładania normowości Schattena; podano uporządkowanie przekątnej maksymalizatora, obliczenie równości, przypadki p=1/infinity i A/B=0 oraz jednorodność dla zespolonych skalarów. Nierówność trójkąta wynika z charakterystyki, nie z założonej normowości. Sprawdzono niezmienniczość przez SVD. Skończony argument skalarny zachowano samodzielny, aby nie uzależniać AL od późniejszych przestrzeni Banacha.
3. Uwarunkowanie: definicja osobliwości, jawny zbiór minimalizacji, odwracalność i skala, SVD odwrotności. Usunięto powtórzenie dowodu najlepszego przybliżenia małego rzędu: AL-15 jest właścicielem twierdzenia Eckarta–Younga; zastosowano z k=n-1, r=n, także n=1. Wyjaśniono względną odległość.
4. Zaburzenia układu: jawne rozmiary wektorów, niezerowe mianowniki, dowód odwracalności I+F przez twierdzenie o rzędzie i kryterium odwracalności, kolejność czynników odwrotności, końcowe przekształcenie oszacowania. Obie nierówności poprawne.

## Kontrole

Zachowano wszystkie 12 etykiet, 15 wystąpień odsyłaczy (10 różnych celów) rozwiązanych w szkicu i pięciu odczytanych źródłach. Środowiska poprawnie zagnieżdżone. Bloby zależności:
- chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex: 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
- chapters/pl/linear_algebra/07-przestrzen-dualna-i-odwzorowania-dualne.tex: a46d4d5447752bef389a711697654c8de3bd95e0
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: 0ebdd22af0b85d4b0f3449e257394c70258283eb
- chapters/pl/linear_algebra/17-wartosci-wlasne-i-nierownosci-macierzowe.tex: 9a4e07619eda64faff518ce4a0813e0aefd56146

Nie dodano przykładów, nowych twierdzeń ani rysunków. Nie wykonano kompilacji, pełnych skanerów CI ani stabilizacji. Audyt naprawczy zakończony, czyste odczyty 0/2 i sceptyczny odbiór 0/1. Dotychczasowe aktywne AL i formalne statusy bez zmian.
