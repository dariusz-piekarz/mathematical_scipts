# TGRF-04 — grafy planarne i wzór Eulera

Kandydat nieaktywny, źródło `dd2edb87f4e81386300b8a356870bc3ffdd56c79`.
GW-09 historyczny `3a44d1ed453b0a8ab2b0e457283557c03a238a80`.
Wydzielono sekcję kolorowania ścian do TGRF-07
`876992ccbc4bbe5a85ff81a9d617085d16df0a3c`;
2 historyczne dowody i trzy etykiety, jeden TikZ.
Pozostałe 6 dowodów, 6 przykładów, 4 TikZ,
12 etykiet zachowane w TGRF04. Dodano definicję
zanurzenia komórkowego, twierdzenie i przykład.
Razem 7 dowodów, 7 przykładów, 4 TikZ, 16 etykiet.
Całe 15 historycznych etykiet GW-09 rozliczone.
Odsyłacz do dyskretnej krzywizny to rzeczywisty
właściciel GW-51 (przyszły DGR-07), nie GW-54.

Historyczne M/DG-01/R3/S3/E3:
`2026-12-24-GW-09-rozbudowa-i-audyty.md`.
M1 delty: definicja komórkowości przez otwarte
dyski, nie domknięcia ścian. Z równości b=2c−n+m
i f=1+c−n+m otrzymujemy b−f=c−1. Ściany mają
typ wnętrz dopełniających podpowierzchni M przez
dołączenie półotwartych kołnierzy; c=1 daje po
jednym brzegu, więc dyski. c>1 wymusza
podpowierzchnię z co najmniej dwoma brzegami.
Pętla bliska pierwszemu brzegowi jest
nietrywialna w sferze bez dwóch punktów,
przez Jordana–Schoenfliesa i twierdzenie
o grupie fundamentalnej okręgu AT04.
M2: most i wielokrotny obchód ściany nie
wykluczają komórkowości; izolowany wierzchołek,
graf pusty (f=1 i niekomórkowa ściana),
dwa izolowane wierzchołki dają cylinder.
Rozróżnienie powierzchni sferycznej i innych
rodzajów; spójność nie wystarcza w dowolnej
powierzchni. Jawny argument homeomorfizmu
dysku przenoszącego p w środek bez zmiany brzegu.
DG-01 dwa przejścia: dziedzina zanurzenia,
topologia otwartych ścian, liczenie okręgów
i składowych, założenia lokalnego prostowania,
kontrola skrajnych przypadków i odsyłaczy.
E3/R3/S3: przykłady i stare schematy zachowane,
nowy przykład cylindra; pełne nazwy, brak całek,
pięć różnych lokalnych celów oraz AT04, GW51
sprawdzone. Nie powtarzamy teorii krzywizny.

Test `test_tgrf04_cellular.py`: 4096 wszystkich
podzbiorów krawędzi siatki 3×3 z niezależnym
dualnym flood-fill, 1000 losowych podgrafów
siatki (łącznie puste/izolowane/niespójne),
zgodność n-m+f=1+c, b-f=c-1 i kryterium c=1
— PASS. Ponowione stare modele GW09: 770
rotacji sferycznych, 2023 ściany, 8568 naroży;
planarność 1099/772/771, multiściany
194/3268/1872/7059/1872, girth 774/627/1882/38/3,
zagnieżdżone 25180/123508 — PASS.
Zachowane gw_09_planar_faces_archive.html
przy thm:tg-euler-plane.

Podgląd 34 strony, SHA256
`6c9b01c79ea35b02f01fbc33dcf831289e0945bd714dd18086194e6a1d2caaa3`.
Nowe strony i cztery rysunki sprawdzone
wizualnie, skład bez przepełnień/ostrzeżeń,
trzy odziedziczone łagodne underfull.
Bez cząstkowego PDF.
