# AA-01–04 — propozycje napraw pozostałych S3 (08.12.2026)

Ref: 4b5d4e4dc9755e4a64771481bf97a41472ebbf8b. HEAD zmienił się z powodu niezależnej pracy LIE-11; bloby AA-01–04 niezmienione. AGENTS.md nadal b9180ceb9c8dbc8140749b6c7837749ba1759d59. Plan historyczny AA nadal 8df27db959b97340662386483a3eeba83a29bda7, bez potwierdzonego aktualnego przydziału. To propozycje dla właściciela, nie edycje TeX. Czytać razem z [pakietem R3](2026-12-08-AA-01-04-R3-priority-repair-proposals.md). Właściciel ma zweryfikować kanoniczne definicje i aktualne bloby przed zastosowaniem. AA01-S06 zachowuje interpretację rzędu jako liczności podgrupy cyklicznej (nieskończona podgrupa cykliczna jest przeliczalna), bez zmiany teorii. AA04-05: jeżeli definicja grupy prostej ma wcześniejszego kanonicznego właściciela, zastąpić propozycję odpowiednim odsyłaczem; uzgodnić z AA-05, bez dublowania definicji. AA01-S02: zamiast przenoszenia środowiska użyto wyłącznie warunku odwracalności, zachowując położenie etykiety. W AA02-06 zdanie o dowolnej grupie G należy czytać jako osobny lokalny kontekst (właściciel może dopisać „Niech G będzie grupą” przed nim).

## AA-01

Plik `chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex`, blob `8e88435871d142f1c49fdb1c663c13fb8cba3c76`.

### AA01-S01, wiersz 16

Zastąp:

```latex
a w ogólności jego moc. Funkcje składamy od prawej do lewej:
$(f\circ g)(x)=f(g(x))$.
```

przez:

```latex
a w ogólności jego moc. Dla zbiorów $X,Y,Z$ oraz odwzorowań
$g:X\to Y$, $f:Y\to Z$ składamy funkcje od prawej do lewej:
$f\circ g:X\to Z$, $(f\circ g)(x)=f(g(x))$ dla $x\in X$.
```

### AA01-S02, wiersz 31

Zastąp:

```latex
lecz nie jest grupą: równanie $2+x=0$ nie ma rozwiązania w $\mathbb N$.
```

przez:

```latex
ale nie każdy element ma odwrotność: równanie $2+x=0$ nie ma rozwiązania w $\mathbb N$.
```

### AA01-S02, wiersz 48

Zastąp:

```latex
Dla jednoelementowego $X$ monoid funkcji jest natomiast grupą trywialną.
```

przez:

```latex
Dla jednoelementowego $X$ monoid funkcji składa się natomiast
wyłącznie z identyczności, która jest własną odwrotnością.
```

### AA01-S03, wiersz 78

Zastąp:

```latex
\item równania $ax=b$ oraz $ya=b$ mają odpowiednio dokładnie jedno
rozwiązanie $x=a^{-1}b$ oraz $y=ba^{-1}$.
```

przez:

```latex
\item dla dowolnych $a,b\in G$ równania $ax=b$ oraz $ya=b$
mają odpowiednio dokładnie jedno rozwiązanie w $G$:
$x=a^{-1}b$ oraz $y=ba^{-1}$.
```

### AA01-S04, wiersz 186

Zastąp:

```latex
(dla $i<k$), $a_k$ na $a_1$, a inne punkty pozostawia bez zmian.
```

przez:

```latex
(dla $1\le i<k$), $a_k$ na $a_1$, a inne punkty pozostawia bez zmian.
Cykl długości dwa nazywamy transpozycją.
```

### AA01-S04, wiersz 286

Zastąp:

```latex
Niech $s_i=(i\ i+1)$ oznacza transpozycję sąsiednich
numerów.
```

przez:

```latex
Dla $i\in\{1,\ldots,n-1\}$ niech $s_i=(i\ i+1)$ oznacza
transpozycję sąsiednich numerów.
```

### AA01-S05, wiersz 409

Zastąp:

```latex
Niech $r$ oznacza obrót kwadratu o $90^\circ$,
a $s$ odbicie względem ustalonej osi symetrii przechodzącej
przez środek.
```

przez:

```latex
Niech $Q\subseteq\mathbb R^2$ będzie kwadratem.
Rozpatrujemy grupę wszystkich izometrii płaszczyzny euklidesowej
$\mathbb R^2$ zachowujących $Q$, z działaniem składania i
elementem neutralnym $e=\operatorname{id}_{\mathbb R^2}$.
Niech $r$ oznacza obrót o $90^\circ$ wokół środka $Q$,
a $s$ odbicie względem ustalonej osi symetrii $Q$.
```

### AA01-S05, wiersz 413

Zastąp:

```latex
przez $v_j=r^j(v_0)$, gdzie indeksy rozumiemy modulo $4$.
```

przez:

```latex
przez $v_j=r^j(v_0)$, gdzie $v_0$ jest ustalonym wierzchołkiem
$Q$, a $j\in\mathbb Z$ rozumiemy modulo $4$.
```

### AA01-S05, wiersz 446

Zastąp:

```latex
\qquad \varepsilon,\delta\in\{0,1\},
```

przez:

```latex
\qquad i,j\in\mathbb Z,\quad\varepsilon,\delta\in\{0,1\},
```

### AA01-S05, wiersz 451

Zastąp:

```latex
wierzchołków. Istotnie, jeśli punkty $p,q$ mają te same odległości
od każdego z trzech niewspółliniowych punktów $a,b,c$, to
```

przez:

```latex
wierzchołków. Istotnie, jeśli $p,q\in\mathbb R^2$ mają te same
odległości od każdego z trzech niewspółliniowych punktów
$a,b,c\in\mathbb R^2$, to (przy euklidesowym iloczynie skalarnym)
```

### AA01-S06, wiersz 558

Zastąp:

```latex
jest liczba elementów $\langle g\rangle$.
```

przez:

```latex
jest liczność $\langle g\rangle$, przy czym jej przeliczalnie
nieskończoną wartość oznaczamy symbolem $\infty$.
Zatem $\operatorname{ord}(g)\in\mathbb N_{>0}\cup\{\infty\}$.
```

## AA-02

Plik `chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex`, blob `2423971275a161e72b43a34fa15c80d47a1af6e7`.

### AA02-02, wiersz 370

Zastąp:

```latex
Dla liczby całkowitej $m\ge2$ kongruencja
```

przez:

```latex
Dla liczb całkowitych $m\ge2$ i $a$ kongruencja
```

### AA02-03, wiersz 441

Zastąp:

```latex
Dla każdego ciała $K$ i $n\ge1$ wzór
```

przez:

```latex
Niech $K$ będzie ciałem, $K^\times=K\setminus\{0\}$ jego
grupą multiplikatywną, a $n\ge1$ liczbą całkowitą.
Wzór
```

### AA02-04, wiersz 668

Zastąp:

```latex
naturalny izomorfizm $H/(H\cap N)\cong HN/N$.
```

przez:

```latex
naturalny izomorfizm $H/(H\cap N)\to HN/N$,
$h(H\cap N)\mapsto hN$ dla $h\in H$.
```

### AA02-05, wiersz 771

Zastąp:

```latex
\emph{Komutatorem} elementów $x,y$ nazywamy
```

przez:

```latex
\emph{Komutatorem} elementów $x,y\in G$ nazywamy
```

### AA02-06, wiersz 205

Zastąp:

```latex
podgrupy rzędu $d$: kierunek od elementu do podgrupy zachodzi
przez $\langle g\rangle$, lecz odwrotnie podgrupa może nie być cykliczna.
```

przez:

```latex
podgrupy rzędu $d$, gdzie $d$ jest dodatnią liczbą całkowitą:
jeżeli $g\in G$ ma rząd $d$ w grupie $G$, to $\langle g\rangle$
jest podgrupą rzędu $d$. W przeciwnym kierunku sama podgrupa
rzędu $d$ nie musi być cykliczna.
```

## AA-03

Plik `chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex`, blob `d2b44890cfcb5c23363d6f587337de2d5622fe0a`.

### AA03-02, wiersz 20

Zastąp:

```latex
Zbiór $X$ z takim działaniem nazywamy \emph{$G$-zbiorem}.
```

przez:

```latex
Takie działanie oznaczamy $G\curvearrowright X$,
a zbiór $X$ z tym działaniem nazywamy \emph{$G$-zbiorem}.
```

### AA03-03, wiersz 402

Zastąp:

```latex
$gZ(G)\mapsto(x\mapsto gxg^{-1})$. Jest on dobrze określony
```

przez:

```latex
$gZ(G)\mapsto(x\mapsto gxg^{-1})$, gdzie $g,x\in G$.
Jest on dobrze określony
```

### AA03-04, wiersz 504

Zastąp:

```latex
Grupy nie są izomorficzne: izomorfizm $f$ zachowuje rząd,
ponieważ $f(g)^k=f(g^k)=e$ dokładnie wtedy, gdy $g^k=e$.
```

przez:

```latex
Grupy nie są izomorficzne, ponieważ izomorfizm grup
addytywnych $f:G_1\to G_2$ zachowuje rząd: dla $g\in G_1$
i dodatniej liczby całkowitej $k$ mamy
$kf(g)=f(kg)=0_{G_2}$ dokładnie wtedy, gdy $kg=0_{G_1}$.
```

## AA-04

Plik `chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex`, blob `570163973a744a4221fd8122b90efccaaaa0ec6c`.

### AA04-01, wiersz 179

Zastąp:

```latex
Niech $p$ będzie liczbą pierwszą, $a\ge0$ i $m\ge1$,
gdzie $p\nmid m$.
```

przez:

```latex
Niech $p$ będzie liczbą pierwszą, a $a,m\in\mathbb Z$
spełniają $a\ge0$, $m\ge1$ i $p\nmid m$.
```

### AA04-02, wiersz 135

Zastąp:

```latex
$e$ staje się warunkiem sumy współrzędnych równej $[0]$.
Dla $p=2$ mamy $|X|=6$,
```

przez:

```latex
$e$ staje się warunkiem sumy współrzędnych równej $[0]_6$.
Dla $p\in\{2,3\}$ połóżmy
$X_p=\{(x_1,\ldots,x_p)\in G^p:x_1+\cdots+x_p=[0]_6\}$.
Dla $p=2$ mamy $|X_2|=6$,
```

### AA04-02, wiersz 140

Zastąp:

```latex
więc istotnie $|X|=2+2\cdot2$.
Dla $p=3$ mamy $|X|=6^2=36$.
```

przez:

```latex
więc istotnie $|X_2|=2+2\cdot2$.
Dla $p=3$ mamy $|X_3|=6^2=36$.
```

### AA04-03, wiersz 496

Zastąp:

```latex
$\{\{1,4\},\{2,3\}\}$.
Stabilizator podziału
```

przez:

```latex
$\{\{1,4\},\{2,3\}\}$.
Na zbiorze tych trzech podziałów grupa $S_4$ działa przez
$\sigma\cdot\{A,B\}=\{\sigma(A),\sigma(B)\}$, gdzie
$\sigma(C)=\{\sigma(c):c\in C\}$ dla $C\subseteq\{1,2,3,4\}$.
Jest to działanie, ponieważ permutacje zachowują rozłączność
i liczność par, a składanie permutacji odpowiada składaniu
odwzorowań podziałów.
Stabilizator podziału
```

### AA04-05, wiersz 650

Zastąp:

```latex
\begin{twierdzenie}[Nie istnieje grupa prosta rzędu $30$]
```

przez:

```latex
Grupę $G$ nazywamy prostą, jeżeli jest nietrywialna i jej
jedynymi podgrupami normalnymi są $\{e\}$ i $G$,
gdzie $e$ jest elementem neutralnym.

\begin{twierdzenie}[Nie istnieje grupa prosta rzędu $30$]
```

## Kontrola projektu

- AA-01: 11 unikatowych kotwic, 24 etykiet, sekwencje etykiet i środowisk zachowane: PASS.
- AA-02: 5 unikatowych kotwic, 33 etykiet, sekwencje etykiet i środowisk zachowane: PASS.
- AA-03: 3 unikatowych kotwic, 21 etykiet, sekwencje etykiet i środowisk zachowane: PASS.
- AA-04: 5 unikatowych kotwic, 18 etykiet, sekwencje etykiet i środowisk zachowane: PASS.
- 18 unikatowych zgłoszeń S3, 24 zamian; z wcześniejszym pakietem 22/22 zgłoszeń pierwszej partii mają propozycje. Zmiany sprawdzono w pamięci na oryginalnym źródle oddzielnie od pakietu R3. Nie jest to dowód wspólnej aplikowalności obu pakietów ani odbiór matematyczny.
- Otwarte: konwencja pustej półgrupy; uzgodnienie kanonicznego właściciela grupy prostej; potwierdzenie zakresu przydziału i łączna walidacja przed zapisem. Nie uruchomiono CI/PDF ani formalnego odbioru. 0/22 napraw zastosowanych w tej kontroli.
