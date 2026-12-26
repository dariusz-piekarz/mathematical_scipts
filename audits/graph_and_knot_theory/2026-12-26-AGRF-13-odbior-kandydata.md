# AGRF-13 — odbiór kandydata: metody zachłanne i DP

Źródło `7cfca38eb4deba0120eac3da549e7926354f10e0`.
Fragmenty GW-47 `a7bed5dfd711c00de0762050b8f321201c45d1a2`
i GW-53 `3effe422326583fb70bd654c47cdbc473a144ca9`.
Zachowano wszystkie 6 dowodów, 3 przykłady, 1 TikZ
i stare etykiety po normalizacji kwalifikowanych
odsyłaczy. Dodano podsekcję grupowania stanów,
dowód usprawnienia rekurencji i krótką syntezę
metod. Razem 7 dowodów, 14 etykiet. 5 różnych
lokalnych celów oraz wszystkie odsyłacze
kwalifikowane do GW-47, GW-46, GW-53, PRMO-40
zweryfikowane w źródłach.

Podstawa historyczna: `2026-12-24-GW-47-rozbudowa-i-audyty.md`
i `2026-12-24-GW-53-rozbudowa-i-audyty.md`.
M1 delty: dla krawędzi drzewa dekompozycji
przecięcie worków I_st. Grupujemy stany R'
dziecka przez przecięcie z I_st, zapisujemy
maksimum F_s(R')-|R'∩I_st|. Rekurencja dla
rodzica wykonuje pojedynczy odczyt na dziecko.
Dla kolorowań sumujemy po ograniczeniach funkcji
d do separatora i mnożymy odpowiednie liczniki
dzieci. Poprawność z historycznych rekurencji,
które dokładnie korzystają tylko ze zgodności
na separatorze. Koszt jednego przejścia po
stanach każdego z dwóch worków na krawędź
zamiast iloczynu liczebności stanów.

M2: puste worki i puste przecięcia, k=0,
n=0, q=1, niedopuszczalne stany -∞,
sumowanie zer i iloczyny puste, wielokrotne
dzieci oraz powtarzające się worki. Tablice
indeksowane przez ustalone uporządkowanie
separatora, dla ustalonego q koszt arytmetyczny,
oddzielna długość bitowa liczników q^n.
Nie zakładamy, że dekompozycję optymalną można
znaleźć bez dodatkowej pracy.
DG-01 dwa przejścia: definicje matroidu,
ranga r_M(A), warunek spójności T_v,
jawna (nierozłączna) suma zbiorów U_t,
dziedzina stanów i ograniczeń A, q, k,
dokładne cele odsyłaczy. E3/R3/S3: wszystkie
przykłady/rysunek i dowody zachowane, dodatkowa
synteza zachłanności i DP odsyła do plecaka
w PRMO bez ponawiania jego dowodu. Brak całek.

Test `test_agrf13_grouped_dp.py`: 1500 porównań
grupowanej DP z bezpośrednią enumeracją
niezależności i kolorowań (500 dekompozycji,
q=1,2,3) PASS. Ponowione stare modele GW47:
194 rodziny dziedziczne, 92 matroidy, 102
kontrprzykłady zachłanności, 1650 incydencji.
GW53: 1100 grafów, 5325 kontrakcji,
180 porównań niezależności, 360 kolorowań,
195 separatorów i testy szerokości ścieżkowej PASS.

Podgląd 122 strony, SHA256
`6172b238180519aea24d4db3c6e8aeb09981c813af8a771d2b6eb063e446397a`.
Nowe strony i diagram sprawdzone wizualnie.
Bez błędów odsyłaczy i przepełnień; dziewięć
łagodnych odziedziczonych underfull.
