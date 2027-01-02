# TGRF-02 — grupa fundamentalna, nakrycia, grafy Schreiera

Kandydat nieaktywny, źródło `6784552296fa4c5295ddf2ae61abb7f0baa9dd77`.
Fragment GW-07 `c6c2e4748dd947771965d55ff63332184981b0f8`
z historycznego bloba `8a4704e90156142bc0fd4159625e2816b5dd6c79`.
Zachowano wszystkie 5 dowodów, 3 przykłady, 2 TikZ
i 9 historycznych etykiet; w pierwszym dowodzie
jawny lokalny odsyłacz do zwinięcia drzewa oraz
kwalifikowany do twierdzenia van Kampena.
Dodano dwie topologiczne tezy o nakryciach Schreiera,
przykład nieskończonego indeksu, cztery etykiety.
Razem 7 dowodów, 4 przykłady, 2 TikZ, 13 etykiet.

Historyczne M/DG-01/R3/S3/E3:
`2026-12-24-GW-07-rozbudowa-i-audyty.md`.
M1 delty: dokładna konwencja AA-07 dla prawych warstw
H\F i krawędzi dodatnich, rzut na bukiet pętli,
lokalna bijekcja dwóch incydencji każdego generatora,
ciągłość ilorazowa, spójność także przy nieskończonej
liczbie wierzchołków. Iniektywność p_* przez
podnoszenie homotopii z AT-04, obraz H dzięki
zamknięciu podniesień słów. Rekonstrukcja:
końce podniesień g,g' identyczne wtedy i tylko
wtedy, gdy g(g')^{-1}∈H, dokładnie warunek
równości prawych warstw, surjektywność na
wierzchołki i zgodność z etykietami.
M2: pusta baza generatorów (punkt), pętla i
przeciwne etykiety, nieskończone włókna,
lokalna skończoność, dobór punktu bazowego,
prawa a lewa warstwa, jednoznaczność
podnoszenia i homotopia z ustalonymi końcami.
Dla H={1} nakrycie uniwersalne; dla H=<a>
w F(a,b) nieskończenie wiele Hb^j, lecz
nakrycie nieuniwersalne. Nie powtarzamy
algebraicznego twierdzenia Nielsena–Schreiera
i dowodu wzoru indeksu z AA-07, tylko
topologiczne powiązanie.

DG-01 dwa przejścia: grafy nieskończone z
topologią ilorazową sumy rozłącznej, typy
p_H, F(S), H, pętli i końców podniesienia,
identyfikatory incydencji, spójność i
kwalifikowane odsyłacze do AT/AA. R3/S3/E3:
odrębne przytoczenie definicji, zachowane
historyczne dowody, przykłady i ilustracje,
polska terminologia, pełne nazwy, sześć
różnych lokalnych celów i kwalifikowane
cele zweryfikowane. Brak całek.

Test `test_tgrf02_schreier.py`: 617 wszystkich
par generatorów permutacji do 4 punktów i
100 losowych działań trzech generatorów
na 5 punktach; niezależna enumeracja grupy,
stabilizatora, prawych warstw, orbit,
krawędzi i odwrotności, kryterium g(g')^-1
— PASS. Ponowione stare modele GW07:
nakrycia 4539/3150, permutacje 617/456/1107,
uniwersalne 168/481/50527/66640, kontrakcja
4554, metryka 81/1060/14540, normalizacja
1313/949/31368 oraz 490 grafów/181190 par
geodezyjnych i 301000/16853 par projekcji PASS.
Zachowana ilustracja aa_07_cayley.html
przy sec:tg-universal-cover.

Podgląd 14 stron łącznie, SHA256
`8e4f85895f56eb61f14761006a314bf63eb354d77af0c34d0efbec3585f78c4d`.
Przejrzano nowe strony, diagramy i brak
osieroconej ostatniej strony; bez ostrzeżeń
i przepełnień, dwa łagodne underfull.
Kandydat nieaktywny, bez cząstkowego PDF.
