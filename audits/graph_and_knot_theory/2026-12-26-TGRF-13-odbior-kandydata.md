# TGRF-13 — grafy rozkładów JSJ i rozmaitości grafowe

Kandydat nieaktywny, blob `3cd742528c05c1a74eba21ba982a322d36f92aaf`.
Dokładne audytowane źródła GW21
`720e1b154507b5d8b575f466bfa4a94feb6f67d2`,
GW24 `18fc3f3d3f9f59b733119209f6a6fbe09d443cce`.
Zachowana cała grafowa część GW21 (24 etykiety, 12 dowodów)
oraz sekcja grafów gwiaździstych GW24 (7 etykiet, 4 dowody).
Kandydat ma 34 etykiety (31 historycznych, 3 nowe),
17 dowodów, 10 przykładów, 3 TikZ. Po normalizacji
kwalifikowanych odsyłaczy wszystkie 16 historycznych
dowodów są tekstowo zachowane.

Pozostałe 15 etykiet i 7 dowodów GW24 zachowano
w dokładnych fragmentach przyszłego właściciela TD3:
- fundamenty `694efcc6fe8ced65d9c10838082560991eecd946`
(11 etykiet, rozdział i podstawowe twierdzenia Seiferta);
- orbifold i geometria `14bcfaf4f099d1dd1d4620401b3836c64fbb4ea7`
(4 etykiety).
GW24 nie jest usuwany z produkcji, ponieważ aktywny
TD3 nie ma jeszcze potwierdzonego właściciela tych treści.
Podział nie musi wymuszać ponownego pisania
materiału Seiferta; źródła zabezpieczone dla późniejszej
integracji. Nie przejmujemy obszaru Codexa.

M1 delty: graf przestrzeni z cylindrami, Mayer–Vietoris
w każdym stopniu. Oznaczenia A_k, B_k i J_± mają
jawne dziedziny; zamiana (a,b) na (c=a+b,d=b),
a (y,z) na (y+J_-z,z) przekształca mapę
w (D_k d,-c), gdzie D_k=J_+-J_-.
Jądro oraz kokern po eliminacji są dokładnie
jądrem D_k i kokernem D_k. Krótki ciąg
ze standardowej dokładności rozszczepia się,
ponieważ homologia torusów jest wolna abelowa
i jądro jest wolne; rozszczepienie niekanoniczne.
Nie używa się nieściśliwości, tylko rzeczywistych
danych sklejenia (graf bez krawędzi osobno).
Torusowa wiązka: D2=det(A)-1=0, H2=Z⊕ker(A-I),
H3=Z. W grafie theta z dwóch par spodni razy S1
każda część ma H1=Z³, relacja brzegów s1+s2+s3=0.
Trzy sklejenia zachowujące włókna dają kokern Z³,
trzy zamieniające kierunki dają (Z/3)²,
zaś b1 grafu wynosi 2, zatem całe grupy
Z^5 i Z²⊕(Z/3)². Nie utożsamiamy rozkładu
dowolnych sklejeń z minimalnym rozkładem JSJ.

M2: ponowione sprawdzenie izomorfizmów
blokowych i wszystkich znaków, niezależność
od wybranej orientacji krawędzi, także pętli
i wielokrotnych sklejeń. W pants example
bazy (f,s_j) po obu stronach mają tę samą
konwencję orientacji brzegu, więc det -1
prawidłowo zachowuje globalną orientowalność.
Relacja dla trzeciego brzegu jest zbędna
przy A1 i daje dokładnie 3f_±=0 przy A2.
Historyczne: rozróżnienie atoroidalności,
wyjątki kierunku włókna, formy sklejeń i
dopełnienie Schura, zachowane poprzednie
audyty matematyczne bez powtórnego
dowodzenia twierdzenia JSJ.
Historyczne audyty z dokładnymi blobami:
`2026-12-25-GW-21-rozbudowa-i-audyty.md`,
`2026-12-25-GW-24-rozbudowa-i-audyty.md`.

DG-01 dwa przejścia: graf przestrzeni,
skończone części spójne, orientacje,
typy homologii, k>=1, jądro wolne,
współczynniki całkowite i osobny graf pustej
rodziny. E3/R3/S3: pełne nazwy, dwa nowe
przykłady, zachowane historyczne trzy TikZ,
brak całek; kwerendy kwalifikowane
weryfikowane bezpośrednio w rzeczywistych
źródłach GW, cele lokalne istnieją.
Historyczne HTML dla grafu JSJ i pętli
gw_21_jsj_graph.html/gw_21_jsj_loop.html
zachowują kotwice i będą rozliczone
przy mapie migracji.

Test test_tgrf13_jsj_homology.py:
2 jawne modele torsji grafu theta
i 1000 dokładnych zmian macierzy
Mayera–Vietorisa oraz postaci Smitha — PASS.
Regresje GW21 851 konfiguracji
macierzy sklejeń, Grama, homologii;
GW24 2082 dokładne grupy — PASS.

Skład kumulatywny 137 stron,
SHA256 `ac0d3a5c3051d4a70da3d75576e2463569cec83f01f4f52a29187a3214854b26`.
Strony 119–137 sprawdzone wizualnie.
Brak ostrzeżeń i przepełnień, dziewięć odziedziczonych
łagodnych underfull. Bez cząstkowej wysyłki PDF.
Dwa końcowe odstępy LaTeX (\ ) w archiwalnym
fragmencie orbifoldowym są zachowane jako
część dokładnego historycznego bloba;
nie występują w nowym rozdziale.
