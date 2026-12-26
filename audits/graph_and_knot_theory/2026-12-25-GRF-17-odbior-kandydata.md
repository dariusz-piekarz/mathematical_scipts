# GRF-17 — teoria Ramseya i metoda probabilistyczna

Kandydat `9d99345e38ad85cf63c04fb10c22041bf9cff682`. Fragment GW-41 `7a23b715b34ad805b70075883f829e1afcaf749c` oraz dwie sekcje GW-42: metoda pierwszego/drugiego momentu (linie 255–321) i dolne oszacowanie Ramseya (938–1066). Reszta GW-42 zachowana dokładnie w `migration_parts/GW-42-GRF-18-grafy-losowe.tex`, blob `a59eb2611378cc66c37fb2fd081538424b8630f0`, historyczny GW-42 `79e8c2dfffc76917d3e38a5e5ffe8adf0d4b729b`. Stare aktywne GW-41/42 bez zmian. W GRF-17 zachowano 9 dowodów, 1 przykład, 1 TikZ, definicję, 4 twierdzenia, stwierdzenie, 2 lematy, 2 wnioski; odsyłacz w przejściu zmieniono na własny rozdział Ramseya. W GRF-18 korzystać z momentów, nie powtarzać dowodów.

## Nowy materiał — lemat lokalny Lovásza

Nowa definicja grafu zależności, pełne twierdzenie w symetrycznej formie (wraz z warunkiem e p(d+1)≤1), dowód i przykład hipergrafu. Pierwszy odczyt M/DG-01: graf zależności wymaga niezależności zdarzenia od całej σ-algebry generowanej przez zdarzenia niesąsiadujące, nie tylko niezależności parami. Jednoczesna indukcja dowodzi dodatniości warunkujących przecięć dopełnień i oszacowania P(A_i|B_S)≤x. Dodatniość dla |S|=k wynika z reguły iloczynu i hipotezy dla k−1. Przy podziale S na sąsiadów i niesąsiadów niezależność względem drugiej części uzasadnia oszacowanie licznika. Rozwinięcie mianownika poprzez łańcuch warunkowań wykorzystuje zbiory o co najwyżej k−1 elementach.

Drugi odczyt M/DG-01: przypadek braku sąsiadów w S jest oddzielony, co eliminuje stosowanie hipotezy indukcyjnej do zbioru o niezmniejszonej liczbie elementów. Wszystkie mianowniki dodatnie. Liczba sąsiadów r≤d daje p/(1−x)^r≤p/(1−x)^d≤x, ponieważ 0<x<1. Końcowy iloczyn daje nie tylko dodatniość, ale też (1−x)^N. Warunek z e dla d≥1 dochodzi przez nierówność log(1+t)≤t, dla d=0 wybór x=1/2 jest dopuszczalny. R3: jawne p∈[0,1], N≥1, d całkowite nieujemne, ścisły zakres x i niezależność wspólna. S3: σ-algebra, P, B_S, rodziny sąsiadów i indeksów jawnie określone, wszystkie prawdopodobieństwa warunkowe sensowne. E3: dwukolorowanie k-jednorodnego hipergrafu, niezależne kolory, prawdopodobieństwo jednobarwności 2^(1−k), co najwyżej k(Δ−1) zależnych zdarzeń; k=6 i Δ=2 daje 7e/32<1. Pusta rodzina hiperkrawędzi osobno. Brak nowych całek.

## Odbiór techniczny kandydata

Test `grf/test_grf17_local_lemma.py`: wszystkie pierwotne środowiska zachowane, odsyłacze lokalne rozwiązane, 349 jednoznacznych etykiet GRF-01–17; 575 rodzin hipergrafów (1–3 czteroelementowe hiperkrawędzie na sześciu wierzchołkach), 5895 dokładnych testów warunkowych nierówności i dodatniości PASS. Kontrole terminologiczne 0 naruszeń.

Izolowany PDF 145 stron, SHA-256 `5502e653505bb659bd1310aca388291dd8cbc9ba19e602a988721101cb96c4f3`; spis i strony 140–145 przejrzane, dodatkowa kontrola dowodu na stronie 144; log czysty. Odbiór kandydata merytoryczny i izolowany techniczny PASS, pełny produkcyjny CI/PDF po integracji.
