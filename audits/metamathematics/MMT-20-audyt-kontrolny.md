# MMT-20 — audyt kontrolny źródeł

Sprawdzony stan rozdziału: 22eb7c44a8889e3d55d5331dd3d966cd7bc1235e.
Blob: 9a10b1ec949bfccacfb6441e6c9f73c392376fd6.

## Kontrola matematyczna
- Wersja semantyczna: lemat diagonalny w Q, poprawność Q w modelu standardowym i dwie sprzeczne równoważności. Wersja syntaktyczna: sprzeczność wyprowadzona wewnątrz T bez założenia poprawności semantycznej lub efektywnej aksjomatyzowalności T.
- Przykład skończonego predykatu prawdy: rozstrzyganie równości numerałów w Q, uwzględnienie powtórzeń kodów.
- D1: sprawdzono zastosowanie lematu o predykacie pełnego dowodu i warunek Sigma_1-poprawności dla odwrotnej implikacji. D2 i D3 pozostają przedmiotem MMT-21.
- Prawda cząstkowa: sprawdzono indukcję po drzewie formuły ograniczonej, zakończenie procedury i rozróżnienie rekurencyjności jednostajnej od pierwotnej rekurencyjności; zgodność gramatyki z MMT-17 i MMT-26.
- Sprawdzono surjektywne odczytywanie krotek, wykluczenie niepoprawnych kodów także pod prefiksem ogólnym, przynależność do klas hierarchii i redukcje przez podstawienie numerału. Dla B^tr definiowalność wynika z charakterystyki poziomu pierwszego łącznie z twierdzeniem o ograniczonej macierzy.
- Doprecyzowano algorytm rozpoznający dopełnienie P_1^tr: natychmiast akceptuje kody spoza klasy składniowej, dla pozostałych wyszukuje kontrprzykład. Dodano wnioski o braku rekurencyjnej przeliczalności P_1^tr i dopełnienia S_1^tr. Ponowny przegląd argumentu bez dalszych usterek.
- Brak jednostajnej arytmetycznej definicji prawdy na wszystkich poziomach: sprawdzono efektywne przejście do postaci preneksowej i zastosowanie twierdzenia Tarskiego.

## Integralność
11 zachowanych etykiet, 30 wystąpień odsyłaczy; wszystkie mają jednoznaczne cele w 16 rozdziałach MMT lub w dwóch rozdziałach MOD o twierdzeniach Löwenheima–Skolema. Brak błędów zagnieżdżenia środowisk. Rozdział włączony dokładnie raz. Nie dodano ćwiczeń.

Wynik: audyt kontrolny źródeł zakończony po korekcie. PDF i CI nieuruchomione w tym audycie; nie jest to formalna weryfikacja dowodów. Następny etap: MMT-21.
