# TGRF-03 — grafy metryczne, geodezyjne i R-drzewa

Źródło kandydata `29f70558239d167d3499ff928154d8fdea1c7d0d`;
GW-07 fragment jednostkowej metryki długości
`59e196f4cf7fc86172de8d993b795716cfe941a6`;
GW-50 historyczny `c86cd8374d614998f0798108a59a4aa706d3a9ec`.
Zintegrowano oba bloki: szczególny przypadek
jednostkowych krawędzi i nakryć, następnie dowolne
dodatnie długości lokalnie skończonych grafów,
R-drzewa oraz działania izometryczne. Wszystkie
10 dotychczasowe dowody, 6 przykładów, 3 TikZ,
4+19 starych etykiet zachowane. Dodano przykład
z analitycznym dowodem o zupełnym, niewłaściwym
R-drzewie. Razem 11 dowodów, 7 przykładów, 3 TikZ,
25 etykiet, 9 różnych celów lokalnych.
Usunięto jedynie zbędne wymuszenie nowej strony
i zamieniono dawną zapowiedź na przejście w ramach
tego samego rozdziału.

Historyczne pełne audyty M/DG-01/E/R/S:
`2026-12-24-GW-07-rozbudowa-i-audyty.md`
i `2026-12-24-GW-50-rozbudowa-i-audyty.md`.
M1 delty: nieskończona gwiazda z odcinków jednostkowych
i metryka sumy odległości do środka. Nierówność
trójkąta we wszystkich konfiguracjach, geodezyjne
złożone z jednego lub dwóch przedziałów;
rozdzielenie ramion po usunięciu środka i
jedyność łuku. Ciąg Cauchy'ego z odległościami
od środka zbieżnymi do 0 zbiega do środka;
gdy granica dodatnia, musi ostatecznie pozostać
w jednym ramieniu. Kula promienia 1 zawiera
nieskończony zbiór punktów parami odległych 2,
więc nie jest zwarta.
M2: różnica między lokalnie skończonym grafem
metrycznym a nieskończonym bukietem odcinków;
otoczenie o ramionach 1/j w słabej topologii CW
nie zawiera kuli metrycznej. Przykład nie obala
twierdzenia o właściwości, bo założenie o
lokalnej skończoności nie jest spełnione.
Kontrola punktu o, różnych i wspólnych ramion,
istnienia geodezyjnej i jednoznaczności
topologicznego łuku, przypadku ciągu końców.

DG-01 dwa przejścia: dziedziny metryki i
odcinków, rozłączne ramiona, punkt wyróżniony,
lokalnie skończona realizacja, zupełność i
właściwość, polska notacja R-drzew. E3/R3/S3:
przykłady/obrazy i dowody historyczne porównane
dosłownie, nowy przykład nie dubluje drabiny
niegeodezyjnej ani niezupełnego promienia.
Odsyłacze lokalne bez braków. Brak całek.

Test `test_tgrf03_infinite_star.py`: 10000
dokładnych prób metryki gwiazdy, warunku
czteropunktowego, długości odcinków i 9900
porównań rozdzielenia końców ramion PASS.
Stare modele GW50: 350 ważonych grafów/
201832 odległości, 39600 warunków czteropunktowych,
39600 trójnogów, 3758 rzutów, 111516 nierówności
Lipschitza, 5400 identyczności, 180 centrów,
18 prefiksów drabiny/promienia, 1000 przesunięć
— PASS. Modele GW07 przeprowadzono ponownie
przy TGRF02, także metrykę długości i nakrycia.

Podgląd 26 stron, SHA256
`84bf1f2b278471596aa5e2913036d3792c59d5692a23186609f7365b3f360a36`.
Przejrzano nowy rozdział i rysunki; skład bez
ostrzeżeń i przepełnień, trzy łagodne underfull.
Kandydat nieaktywny, bez cząstkowego PDF.
