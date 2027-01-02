# AA-01–04 — wspólna walidacja projektów R3/S3 (08.12.2026)

Ref: ae675b32bf7cd3789b713b8f0a20536cb5679b04. Oba pakiety odczytano z repozytorium i zastosowano **wyłącznie w pamięci** do źródeł z tego refu, po doprecyzowaniu czterech zamian i dodaniu trzech zamian porządkujących. 29 pierwotnych zamian + 3 uzupełniające = 32 kotwice; 22 zgłoszenia. Każda kotwica wystąpiła dokładnie raz w oryginale i w chwili zastosowania. Zachowano sekwencje etykiet i środowisk, sprawdzono nowe cele ref w AA-01–05. Nie jest to kompilacja ani formalny odbiór.

## Uzgodnienie pojęcia grupy prostej

AA-01–03: nie znaleziono wcześniejszego użycia definicji w odczytanych źródłach. AA-04 wiersze 650–658: definicja pojawia się dopiero w dowodzie. AA-05 wiersze 16–23: kanoniczna etykieta aa:def:prosta przy definicji grupy prostej i maksymalnej właściwej podgrupy normalnej. Proponujemy przenieść potrzebne minimum z dowodu AA-04 przed twierdzenie i dodać jawny odsyłacz do AA-05, bez przenoszenia etykiety, bez drugiego dowodu i bez zmian AA-05. Jest to lokalne wprowadzenie potrzebnego pojęcia, nie nowy kanoniczny właściciel. Archiwalnej historii właścicieli nie sprawdzono w całości.

## Kontrola wspólnego projektu

| Rozdział | Blob | Zamiany | Etykiety zachowane | Sekwencje środowisk | Nowe cele ref |
|---|---|---:|---:|---|---|
| AA-01 | 8e88435871d142f1c49fdb1c663c13fb8cba3c76 | 12 | 24/24 | PASS | — |
| AA-02 | 2423971275a161e72b43a34fa15c80d47a1af6e7 | 7 | 33/33 | PASS | aa:tw:grupy-cykliczne, aa:def:jednostki |
| AA-03 | d2b44890cfcb5c23363d6f587337de2d5622fe0a | 5 | 21/21 | PASS | — |
| AA-04 | 570163973a744a4221fd8122b90efccaaaa0ec6c | 8 | 18/18 | PASS | aa:tw:grupy-cykliczne, aa:def:jednostki, aa:def:prosta |
| Razem | | 32 | 96/96 | PASS | Wszystkie istnieją w AA-01–05 |

## Ostateczny wspólny pakiet do przejęcia

Poniższe zamiany zastępują wcześniejsze propozycje, nie stosować obu wersji. Przed zapisem ponownie sprawdzić aktualne bloby i przydział. Zamiany w kolejności podanej dla rozdziału.

## AA-01

Plik `chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex`, blob `8e88435871d142f1c49fdb1c663c13fb8cba3c76`.

### AA01-RS07 — AA-01, od wiersza 601

Zastąp:

```latex
Jeżeli $g$ ma skończony rząd $d$, to wzór
$[n]_d\mapsto g^n$ określa izomorfizm
$\mathbb Z/d\mathbb Z\to G$, gdzie
$[n]_d$ oznacza klasę reszt liczby $n$ modulo $d$.
```

przez:

```latex
Jeżeli $g$ ma skończony rząd $d\in\mathbb N$, $d\ge1$,
to przez $\mathbb Z/d\mathbb Z$ rozumiemy zbiór klas
$[n]_d=\{n+kd:k\in\mathbb Z\}$, gdzie $n\in\mathbb Z$,
z dodawaniem $[a]_d+[b]_d=[a+b]_d$ dla $a,b\in\mathbb Z$.
Wzór $[n]_d\mapsto g^n$ określa izomorfizm grup
$\mathbb Z/d\mathbb Z\to G$.
```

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

### AA02-01 — AA-02, od wiersza 225

Zastąp:

```latex
Pokazuje ona, że dla $\gcd(a,n)=1$ istnieją
$u,v\in\mathbb Z$ z $ua+vn=1$.


\begin{definicja}[Jednostki modulo $n$]
\label{aa:def:jednostki}
Dla liczby całkowitej $n\ge2$ definiujemy
\[
 (\mathbb Z/n\mathbb Z)^\times
 =\{[a]_n\in\mathbb Z/n\mathbb Z:\gcd(a,n)=1\}.
\]
Działaniem jest mnożenie klas modulo $n$.
```

przez:

```latex
Dla $n\in\mathbb Z$, $n\ge2$, i $a\in\mathbb Z$
spełniających $\gcd(a,n)=1$ pokazuje ona, że istnieją
$u,v\in\mathbb Z$ z $ua+vn=1$.
Dla każdego $n\in\mathbb Z$, $n\ge2$, na zbiorze klas $\mathbb Z/n\mathbb Z$ z
Twierdzenia~\ref{aa:tw:grupy-cykliczne} określamy również
mnożenie $[a]_n[b]_n=[ab]_n$ dla $a,b\in\mathbb Z$.
Dobre określenie wynika z tożsamości
$ab-a'b'=(a-a')b+a'(b-b')$: jeżeli $a\equiv a'\pmod n$
i $b\equiv b'\pmod n$, to $ab\equiv a'b'\pmod n$.
Łączność i przemienność mnożenia oraz element neutralny
$[1]_n$ dziedziczymy z mnożenia w $\mathbb Z$.

\begin{definicja}[Jednostki modulo $n$]
\label{aa:def:jednostki}
Dla liczby całkowitej $n\ge2$ definiujemy
\[
 (\mathbb Z/n\mathbb Z)^\times
 =\{[a]_n:a\in\mathbb Z,\ \gcd(a,n)=1\}.
\]
Działaniem jest ograniczenie powyższego mnożenia klas.
```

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
jeżeli $G$ jest grupą i $g\in G$ ma rząd $d$, to $\langle g\rangle$
jest podgrupą rzędu $d$. W przeciwnym kierunku sama podgrupa
rzędu $d$ nie musi być cykliczna.
```

### AA02-01 — usunięcie powtórzonego dowodu

Zastąp:

```latex
Również mnożenie klas jest dobrze określone: jeśli $a\equiv a'\pmod n$
i $b\equiv b'\pmod n$, to
$ab-a'b'=(a-a')b+a'(b-b')$ jest podzielne przez $n$.
Zatem $[ab]_n=[a'b']_n$.
```

przez:

```latex
Dobre określenie mnożenia klas wykazaliśmy bezpośrednio
przed Definicją~\ref{aa:def:jednostki}.
```

## AA-03

Plik `chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex`, blob `d2b44890cfcb5c23363d6f587337de2d5622fe0a`.

### AA03-01 — AA-03, od wiersza 91

Zastąp:

```latex
Niech $G=\mathbb Z/4\mathbb Z$, a $X=\{u,v\}$.
```

przez:

```latex
Niech $G=\mathbb Z/4\mathbb Z$ będzie grupą addytywną,
a $X=\{u,v\}$ zbiorem dwuelementowym ($u\ne v$).
```

### AA03-01 (rho) — AA-03, od wiersza 104

Zastąp:

```latex
Nie jest wierne: $[2]\ne[0]$ ustala oba punkty,
a dokładnie klasy parzyste działają trywialnie,
więc $\ker\rho=\{[0],[2]\}$.
```

przez:

```latex
Nie jest wierne: $[2]\ne[0]$ ustala oba punkty.
Dla homomorfizmu $\rho:G\to\operatorname{Sym}(X)$,
$\rho([k])(x)=[k]\cdot x$ ($[k]\in G$, $x\in X$),
dokładnie klasy parzyste działają trywialnie,
więc $\ker\rho=\{[0],[2]\}$.
```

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
addytywnych $f:G_1\to G_2$, gdzie $G_1=\mathbb Z/4\mathbb Z$
i $G_2=(\mathbb Z/2\mathbb Z)^2$, zachowuje rząd: dla $g\in G_1$
i dodatniej liczby całkowitej $k$ mamy
$kf(g)=f(kg)=0_{G_2}$ dokładnie wtedy, gdy $kg=0_{G_1}$.
```

## AA-04

Plik `chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex`, blob `570163973a744a4221fd8122b90efccaaaa0ec6c`.

### AA04-04 — AA-04, od wiersza 616

Zastąp:

```latex
Dla $a\in\mathbb Z/7\mathbb Z$ i $i\in\{0,1,2\}$
rozważmy permutację zbioru $\mathbb Z/7\mathbb Z$
zadaną przez
$f_{a,i}(x)=2^i x+a\pmod7$.
Każda jest odwracalna, bo $2^i$ jest niezerowe modulo $7$.
```

przez:

```latex
Niech $X=\mathbb Z/7\mathbb Z$ z dodawaniem klas
z Twierdzenia~\ref{aa:tw:grupy-cykliczne} oraz mnożeniem klas
wprowadzonym przed Definicją~\ref{aa:def:jednostki}.
W rachunkach w $X$ zapisujemy liczby całkowite jako ich
klasy modulo $7$.
Dla $a\in X$ i $i\in\{0,1,2\}$ rozważmy odwzorowanie
$f_{a,i}:X\to X$ dane wzorem $f_{a,i}(x)=2^i x+a$ ($x\in X$).
Klasa $2^i$ jest jednostką: $2^3=1$ w $X$, więc
odwrotność $2^{-i}$ istnieje. Każde $f_{a,i}$ jest bijekcją,
z odwrotnością $x\mapsto 2^{-i}(x-a)$.
```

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
gdzie $e$ jest elementem neutralnym. Do tej definicji
wrócimy w Definicji~\ref{aa:def:prosta}.

\begin{twierdzenie}[Nie istnieje grupa prosta rzędu $30$]
```

### AA04-05 — usunięcie powtórzenia z dowodu

Zastąp:

```latex
Przypomnijmy, że grupa \emph{prosta} to grupa $G\ne\{e\}$,
której jedynymi normalnymi podgrupami są $\{e\}$ i $G$.
Załóżmy przeciwnie, że $G$ jest prosta.
```

przez:

```latex
Załóżmy przeciwnie, że $G$ jest prosta.
```

### AA04-04 — indeksy złożenia

Zastąp:

```latex
Składanie daje
$f_{a,i}\circ f_{b,j}=f_{a+2^ib,\,i+j\ (\mathrm{mod}\ 3)}$,
```

przez:

```latex
Dla $a,b\in X$ i $i,j\in\{0,1,2\}$ składanie daje
$f_{a,i}\circ f_{b,j}=f_{a+2^ib,\,i+j\ (\mathrm{mod}\ 3)}$,
gdzie drugi indeks po redukcji wybieramy z $\{0,1,2\}$,
```

## Status i blokada

Aktualny plan historyczny AA pozostaje bez potwierdzenia przydziału (blob 8df27db959b97340662386483a3eeba83a29bda7). Nie ma potwierdzenia przejęcia zakresu przez ten czat. AGENTS §2: nie edytować źródeł właściciela. Zatem 22/22 projektów przygotowano, 32/32 zamian sprawdzono łącznie, 0/22 napraw zastosowano w tej kontroli. Nie wykonano CI/PDF, nie zmieniono źródeł, formalnych statusów ani lokalnego planu. Konwencja pustej półgrupy pozostaje otwarta. Przejście do edycji wymaga jednoznacznego przydziału przez użytkownika lub przekazania zakresu od właściciela, nie kolejnego automatycznego odczytu identycznego planu.
