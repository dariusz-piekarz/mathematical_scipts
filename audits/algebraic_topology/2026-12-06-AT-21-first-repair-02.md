# AT-21 — pierwszy audyt naprawczy, część 2 (2026-12-06)

Kontynuacja 2026-12-06-AT-21-first-repair-01.md. Źródło wejściowe 2354cbb9e1d88c106e60fd2dc954d0a9748a3e23, wyjściowe efa14d7925659e69f6f8b904578847ee514c7590, commit 70a605415d3322c63a5db3c842289df616a6a8f6. Pobrano aktualne standardy i rejestry przy rozpoczęciu tej partii; po przerwaniu zweryfikowano blob. Pierwsza część do przykładu pierścienia zachowana bajtowo. Nie powtarzano jej audytu.

## Uzupełnienia w pozostałym zakresie
- prz:PH-annulus-nozeros: gładkość i dobre określenie bazy biegunowej z kartezjańskich wzorów przy r>=a>0, ortonormalność, jawny retrakt deformacyjny i chi=0.
- Interaktywna rodzina: określono lambda, jawnie policzono dodatnie iloczyny skalarne na obu brzegach i składowe kartezjańskie. Poprawiono niezgodność tekstu z listingiem: współczynniki skali pola i normalnych są różne, wektory pola nie są normalizowane. Statycznie porównano kod: quiver przekazuje właściwe składowe, normalne mają znaki -1,+1, warunek lam=0 odpowiada okręgowi zer. Kod identyczny bajtowo, wykonanie widgetu i render nieodebrane.
- prz:PH-mobius-outward-21: jawne iteracje g, wolność i właściwa nieciągłość działania, mapy ilorazu, zwartość, sprzeczność z niezmienniczością podniesionej orientacji, dobre określenie homotopii, retrakt deformacyjny, zachowanie metryki przez Dg, normalne i brak zer.
- thm:PH-stopien-brzegowy-21: definicja stopnia przez obraz klasy fundamentalnej (łącznie ze składowymi), jawne założenie o domknięciu jako rozmaitości z brzegiem, odsyłacz do klasy względnej AT-11, wyjaśnienie homomorfizmu brzegowego przez zorientowaną triangulację i znoszenie ścian. Poprawiono zapis funktorialności przez i_* oraz (u|_brzeg)_*. Uzasadniono orientację sfer kul i lokalny indeks, również N=0.
- prz:PH-stopien-dysk-trzy-pola-21: usunięto błędne twierdzenie o trzech różnych wartościach w każdym wymiarze. Dla parzystego n stopnie 1 i (-1)^n pokrywają się. Rachunek homomorfizmu przez punkt dla pola stałego, determinanty i znak składowej normalnej.
- prz:PH-stopien-pierscien-21: znormalizowane odwzorowanie jest obrotem, jawna homotopia do identyczności, determinant par normalna-styczna na obu brzegach. Stopień całkowity 1-1=0.
- prop:PH-homotopia-brzegowa-21: identyczne założenia geometryczne o domknięciu, sprawdzenie hipotez dla obu końców, homotopijna niezmienniczość obrazu klasy fundamentalnej, brak wymogu izolowanych zer dla wartości pośrednich.
- prz:PH-przekroczenie-brzegu-21: determinant s^n, rozróżnienie sumy indeksów wewnętrznych przy s=1/2 od nieokreślonej wtedy normalizacji na brzegu.
- Uwaga końcowa: odróżniono odwzorowanie do jednej sfery w obszarze euklidesowym od przekroju wiązki sfer na ogólnej rozmaitości. Nie stosować wzoru bez dodatkowych założeń.

## Zależności i pokrycie
AT-11 739627de81c28127018f6d79883524c405fc19b5, AT-18 dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328, AT-19 3dff6b75494b2586fa14b30387a00c6f3881d2ff, DG-13 b4b63a78e859a905f7fb728a2bc930c16c8afc87, DG-15 40ffa495e4fb898f11b031f73d6390667291f5d7, DG-16 05d1387d7a72b8376d9bed945b36e469bd276824: wszystkie zgodne z pierwszą częścią. Odczytano deklaracje względnej klasy fundamentalnej i indeksu. Kontrola strukturalna PASS: 15/15 etykiet zachowanych, 34 wystąpienia odsyłaczy i wszystkie cele znalezione w wymienionych źródłach lub AT-21, poprawne zagnieżdżenie środowisk. Razem pierwszy odczyt naprawczy pokrywa 5 sekcji, 6 dowodów, 8 jawnych przykładów oraz 1 nieoznaczoną rodzinę interaktywną. Nie dodano przykładów i nie zmieniono innych rozdziałów.

## Stan
Pierwszy audyt naprawczy zakończony, nie jest czystą stabilizacją. Następnie pierwsza stabilizacja całego aktualnego AT-21, potem druga i odrębny sceptyczny odbiór. CI/PDF i wykonanie listingu otwarte, brak lokalnego checkoutu. E2, DG-01 in_progress; bez formalnego E3 lub DG-01.
