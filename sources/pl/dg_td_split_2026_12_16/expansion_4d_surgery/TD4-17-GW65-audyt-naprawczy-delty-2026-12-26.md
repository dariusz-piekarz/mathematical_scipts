# TD4-17/GW-65 — audyt naprawczy delty scalenia (26.12.2026)

## Wejście i zakres

- Wejście: nieaktywny kandydat z etapu 61, blob `ea1703397ee3eddc10823f97d44881b6d802b340`; jego historyczne wejścia TD4-17 i GW-65 oraz mapa etapu 60 pozostają niezmienione.
- Kandydat po naprawach: `176125517cdfca7848c69f069a964a396dea598a`.
- Zakres: wyłącznie włączone lub zmienione w scaleniu kontrakty, argumenty i zależności. Nie powtarzano odbioru zachowanych dowodów TD4-17 ani historycznej części GW-31. Nie dodano nowych przykładów.
- Przed zapisem sprawdzono zmianę ITER6 względem bazy odczytu `2688b59b2d21ca47a4a6ca7d0fd1d3985eb4a5a9`: dwa równoległe commity HA/AZ2 bez zmian w źródłach DG/TD, GW lub katalogu książek. Nie nadpisano ich.

## Odczyt naprawczy

| Obszar | Naprawa |
|---|---|
| Pierścień, cykl zanikający i normalizacja | Jawny okrąg dla zespolonego parametru, znak orientacji przecięcia, rodzaje po rozcięciu i zaklejeniu okręgów. |
| Model uchwytowy z brzegiem | Jawny kontrakt odwzorowania z narożami, poziomy i pionowy brzeg, dodatnie osobliwości, uporządkowanie dróg, produktowy transport względnie do kołnierza; zachowany znak obramowania i konstrukcja odwrotna. |
| Wiele węzłów nad wspólną wartością | Uściślony przypadek pustego zbioru punktów krytycznych, dobór dysków i kolejność argumentu o surjektywności przed trywializacją. |
| Geometria symplektyczna | Normalna wiązka regularnego włókna przez różniczkę właściwego odwzorowania, warunkowa sekcja i dodatni znak, parowanie klasy formy z klasą włókna. Dodano jawne źródło twierdzenia Gompfa zamiast nieokreślonej wzmianki. |
| Pęk Lefschetza | Skończone dodatnie osobliwości z różnymi wartościami, surjektywność i spójność regularnych włókien; sklejenie lokalnego rozdmuchania i uzupełnienie włókien. Warunek wymierności klasy formy w twierdzeniu Donaldsona oraz uzasadnienie małej deformacji. |
| Ogólny pęk kubików i E(1) | Domknięte złe loci, rachunek wymiarów i niepusty otwarty zbiór par, weryfikacja kubika węzłowego, niezależność pierwszych dżetów, poprzeczność punktów bazowych, rachunek Hessego ilorazu i spójność włókien. E(1) korzysta z lematu dla każdej pary z ustalonego zbioru, bez zależności dowodowej od Parka. |
| Grafy włókien | Klasa dzielnika z krotnościami, sformułowana macierz przecięć i relacja z klasą regularnego włókna. Zachowany dowód półokreśloności. |
| I1 i In | Rozróżnienie normalizacji i ilorazu, wyprowadzenie wag, lokalna trywializacja poza węzłami, mosty i izotopia cykli po rozcięciu torusa. |
| II i IV* | Znak modelu ostrza, mały parametr, topologiczna normalizacja; odwołanie do półokreśloności oraz grupy klas odwzorowań w faktoryzacji. Oddzielono specjalne rozwłóknienie E(1) od pęku ogólnego. |
| Sfera z dopasowanych dysków | Różne wartości krytyczne, wspólne włókno, izotopia cykli, kołnierze, sklejanie i względne liczby Eulera; rachunek -2 oparty o lokalne obramowanie. |
| Rozdmuchanie węzła i Park | Rozróżniono klasy w homologii przed i po rozdmuchaniu, jawny ortogonalny składnik; sekcja e9 w szczególnym modelu, rozłączność sfer i zakres wyniku o konfiguracji. |

Łącznie 32 lokalne grupy napraw. Zachowano wszystkie historyczne etykiety, tekst niezmienionych jednostek i rysunki.

### Wejścia literaturowe

- R. E. Gompf, *Locally holomorphic maps yield symplectic structures*, arXiv:math/0511385 — jawne źródło warunku niezerowej klasy regularnego włókna.
- S. K. Donaldson, *Lefschetz pencils on symplectic manifolds*, J. Differential Geom. 53 (1999), 205–236 — pęki dla całkowitej klasy formy; skala/deformacja rozdzielone w tekście.
- R. Fintushel, R. Stern, *Double node neighborhoods and families of simply connected 4-manifolds with b^+=1*, arXiv:math/0412126, §§ 3–4 — dopasowane dyski i faktoryzacja modelu IV*.
- Kodaira i Park pozostają z jawnymi wskazaniami w kandydacie; nie przedstawiono twierdzeń klasyfikacyjnych jako wyników samego rachunku monodromii.

## Kontrola źródłowa po naprawach

- 5011 wierszy (włącznie z końcowym pustym wierszem), 77/77 różnych etykiet, identyczna uporządkowana lista jak na wejściu.
- 152/152 lokalne wystąpienia odsyłaczy mają etykiety. 39 kwalifikowanych wystąpień (35 różnych celów): wszystkie 38 poprzednich wystąpień zachowane, dodatkowe `GW-31::lem:tg-park-fiber` ma cel w aktualnym źródle GW-31 (blob `70e61310256173a2798f7001f8e128b27c5a27ce`). To kontrola źródłowa, nie produkcyjny resolver.
- 3/3 środowiska TikZ identyczne bajtowo. Zagnieżdżenie środowisk LaTeX bez niedomknięć.
- Nie wykonano nowej kompilacji, CI, formalizacji ani aktywacji; poprzedni izolowany PDF dotyczy wejściowego bloba, nie niniejszego.

Następnie: jeden wspólny E3/DG-01 delty kandydata, potem S3/R3 (DK-01) i izolowany odbiór techniczny na końcowym blobie. Aktywny GW-65 i szkic historyczny TD4-17 pozostają bez zmian.
