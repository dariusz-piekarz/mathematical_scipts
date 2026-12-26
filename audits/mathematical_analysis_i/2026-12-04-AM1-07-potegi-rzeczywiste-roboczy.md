# AM1-07 — robocze potęgi rzeczywiste

Status: poza aktywnym skryptem, audyt naprawczy zakończony, 0/3 czystych audytów. Zależności: `chapters/pl/mathematical_analysis_i/07-podciagi-ciagi-cauchyego-i-zupelnosc.tex` — `1c4cfcafd7ea4e8b5dd42debc0f7f6d2a1a8bf09`; `chapters/pl/mathematical_analysis_i/06-ciagi-w-przestrzeniach-metrycznych.tex` — `f4719cef06416ff93dc5240b54610ffa682e562d`; `chapters/pl/mathematical_analysis_i/03-ciala-uporzadkowane-i-zupelnosc.tex` — `52c71bc1d79fafd7be79c27646a4bc2288466f76`. Docelowo przed końcową uwagą rozdziału AM1-07. Konstrukcja bez funkcji wykładniczej, logarytmu i pochodnych. W AM1-18 zachować etykiety definicji i twierdzenia, zastępując definicję odsyłaczem do wcześniejszej konstrukcji i dowodem zgodności z exp/log; AM1-16 analogicznie zachować etykietę lematu. Konwencję 0^0 uzgodnić w tych rozdziałach. Nie integrować przed audytem 2+1. Nie przyznano E3.

```latex
\section{Potęgi o wykładnikach rzeczywistych}
Dotychczas umiemy potęgować dodatnią liczbę przez dowolną liczbę wymierną. Chcemy rozszerzyć tę operację na wszystkie wykładniki rzeczywiste tak, aby przybliżanie wykładnika liczbami wymiernymi prowadziło do jednoznacznego wyniku. Nie będziemy korzystać z funkcji wykładniczej ani logarytmu.

\begin{lemat}[Potęgi wymierne z wykładnikami zmierzającymi do zera]
\label{ma1:lem:rational-powers-at-zero}
Dla każdego $a>0$ mamy $\sqrt[n]{a}\to1$ przy $n\to\infty$. Jeżeli $(q_j)$ jest ciągiem liczb wymiernych zbieżnym do $0$, to $a^{q_j}\to1$.
\end{lemat}
\begin{proof}
Niech $a\ge1$. Dla $u_n=\sqrt[n]{a}-1\ge0$ nierówność Bernoulliego \ref{ma1:thm:bernoulli-natural} daje
\[
 a=(1+u_n)^n\ge1+nu_n,\qquad
 1\le\sqrt[n]{a}\le1+\frac{a-1}{n}.
\]
Twierdzenie o trzech ciągach \ref{ma1:thm:sequence-squeeze} daje pierwszą granicę. Dla $0<a<1$ stosujemy wynik do $1/a>1$ oraz prawo pierwiastka ilorazu \ref{ma1:thm:root-laws}; przejście do odwrotności jest dozwolone, ponieważ granica wynosi $1$.

Dla $a\ge1$ i dowolnego $n\in\N_+$ od pewnego indeksu $-1/n\le q_j\le1/n$. Z porządku potęg wymiernych \ref{ma1:thm:rational-power-order} mamy
\[
 \frac{1}{\sqrt[n]{a}}\le a^{q_j}\le\sqrt[n]{a}.
\]
Dla danej dokładności $\varepsilon>0$ wybieramy najpierw $n$ tak duże, by oba końce przedziału różniły się od $1$ o mniej niż $\varepsilon$, a następnie indeks, od którego zachodzi oszacowanie. To dowodzi $a^{q_j}\to1$. Dla $0<a<1$ korzystamy z $a^{q_j}=1/(1/a)^{q_j}$ oraz rachunku granic \ref{ma1:thm:limit-arithmetic}.
\end{proof}

\begin{definicja}[Potęga rzeczywista]
\label{ma1:def:real-power-supremum}
Dla dodatniej podstawy $a$ i wykładnika $x\in\R$ określamy potęgę rzeczywistą następująco. Jeśli $a\ge1$, definiujemy
\[
 a^x=\sup\{a^q:q\in\Q,\ q\le x\}.
\]
Dla $0<a<1$ definiujemy $a^x=1/(1/a)^x$.
\end{definicja}
Definicja jest poprawna: z własności Archimedesa (twierdzenie \ref{ma1:thm:archimedean-equivalences}) wybieramy $k,l\in\Z$ z $k\le x\le l$. Zbiór w definicji zawiera $a^k>0$ i jest ograniczony z góry przez $a^l$ na mocy porządku potęg wymiernych. Zupełność $\R$ zapewnia istnienie kresu, a $a^x\ge a^k>0$. Dlatego również definicja dla $0<a<1$ ma sens. Dla $x\in\Q$ i $a\ge1$ kres jest równy największemu elementowi, czyli wcześniej określonej wartości $a^x$. Dla $0<a<1$ zgodność wynika z prawa potęgi odwrotności dla wykładników wymiernych. W szczególności zachowujemy $a^0=1$, $a^1=a$ oraz $1^x=1$ dla każdego $x\in\R$.

\begin{twierdzenie}[Przybliżanie wykładnika liczbami wymiernymi]
\label{ma1:thm:real-power-rational-limits}
Dla $a>0$, $x\in\R$ i dowolnego ciągu $(q_j)$ w $\Q$ zbieżnego do $x$ mamy
\[
 a^{q_j}\longrightarrow a^x.
\]
Dla każdego $x\in\R$ istnieje taki ciąg wymierny; granica nie zależy od jego wyboru.
\end{twierdzenie}
\begin{proof}
Niech $a\ge1$ i oznaczmy $A=a^x>0$. Dla ustalonego $n\in\N_+$ od pewnego indeksu mamy $q_j-1/n\le x\le q_j+1/n$. Ponieważ $q_j-1/n$ jest dopuszczalnym wykładnikiem w definicji kresu,
\[
 a^{q_j-1/n}\le A.
\]
Z drugiej strony każdy wymierny $r\le x$ spełnia $r\le q_j+1/n$, więc $a^{q_j+1/n}$ ogranicza z góry zbiór definiujący $A$. Stąd
\[
 a^{q_j-1/n}\le A\le a^{q_j+1/n},
 \qquad
 \frac{A}{a^{1/n}}\le a^{q_j}\le Aa^{1/n},
\]
gdzie zastosowaliśmy prawa potęg wymiernych. Oba końce ostatniego oszacowania zmierzają do $A$, gdy $n\to\infty$, na mocy lematu \ref{ma1:lem:rational-powers-at-zero} i rachunku granic. Dla dowolnego $\varepsilon>0$ wybieramy najpierw $n$ tak duże, by oba końce różniły się od $A$ o mniej niż $\varepsilon$. Następnie wybieramy indeks, od którego $|q_j-x|\le1/n$. To daje $|a^{q_j}-A|<\varepsilon$.

Dla $0<a<1$ stosujemy udowodniony wynik do $1/a>1$. Zbieżność $(1/a)^{q_j}\to(1/a)^x>0$ i rachunek granic dają
\[
 a^{q_j}=\frac1{(1/a)^{q_j}}\longrightarrow
 \frac1{(1/a)^x}=a^x.
\]
Ciągi wymierne zbieżne do dowolnego $x$ istnieją: korzystając z części całkowitej wprowadzonej w rozdziale \ref{ma1:ch:ordered-fields}, kładziemy $q_j=\lfloor jx\rfloor/j$ dla $j\ge1$. Mamy $q_j\le x<q_j+1/j$, więc $q_j\to x$. Udowodniona równość granicy dla każdego ciągu wymiernego zbieżnego do $x$ zapewnia niezależność wyboru.
\end{proof}

\begin{twierdzenie}[Prawa potęg rzeczywistych]
\label{ma1:thm:real-power-algebra}
Dla $a,b>0$ i $x,y\in\R$ zachodzą
\[
 a^{x+y}=a^xa^y,\qquad
 a^{-x}=\frac1{a^x},\qquad
 a^{x-y}=\frac{a^x}{a^y},\qquad
 (ab)^x=a^xb^x,\qquad
 (a/b)^x=\frac{a^x}{b^x}.
\]
\end{twierdzenie}
\begin{proof}
Wybieramy ciągi wymierne $q_j\to x$ i $r_j\to y$. Z rachunku granic $q_j+r_j\to x+y$. Z twierdzenia \ref{ma1:thm:real-power-rational-limits}, praw potęg wymiernych oraz rachunku granic mamy
\[
 a^{x+y}=\lim_j a^{q_j+r_j}
 =\lim_j(a^{q_j}a^{r_j})=a^xa^y.
\]
Stąd $a^xa^{-x}=a^0=1$, więc $a^{-x}=1/a^x$; następnie $a^{x-y}=a^xa^{-y}=a^x/a^y$. Analogicznie
\[
 (ab)^x=\lim_j(ab)^{q_j}
 =\lim_j(a^{q_j}b^{q_j})=a^xb^x.
\]
Ponieważ $b^x>0$, z prawa iloczynu podstaw mamy $b^x(1/b)^x=1^x=1$. Zatem $(1/b)^x=1/b^x$, a ponowne użycie prawa iloczynu daje wzór dla ilorazu.
\end{proof}

\begin{twierdzenie}[Porządek potęg rzeczywistych]
\label{ma1:thm:real-power-order}
Dla $0<a<b$ i $x\in\R$ mamy $a^x<b^x$ dla $x>0$, $a^x>b^x$ dla $x<0$, a dla $x=0$ obie wartości są jedynką. Dla $a>0$ i $x,y\in\R$ takich, że $x<y$, mamy $a^x<a^y$ dla $a>1$ oraz $a^x>a^y$ dla $0<a<1$. Dla $a=1$ wartości są stałe.
\end{twierdzenie}
\begin{proof}
Dla $c>1$ i $h>0$ wybieramy wymierne $0<q<h$. Z definicji kresu $c^h\ge c^q>1$, gdzie ścisła nierówność wynika z porządku potęg wymiernych. Jeśli $0<c<1$, stosujemy ten fakt do $1/c$ i otrzymujemy $c^h<1$.

Dla $a>1$ i $x<y$ mamy $a^{y-x}>1$, a więc z twierdzenia \ref{ma1:thm:real-power-algebra} wynika $a^y=a^xa^{y-x}>a^x$. Dla $0<a<1$ mamy $a^{y-x}<1$, zatem kierunek nierówności jest przeciwny. Dla $a=1$ stałość wynika z definicji. Dla $0<a<b$ iloraz $c=b/a$ jest większy od $1$. Jeśli $x>0$, to $c^x>1$ i $b^x=a^xc^x>a^x$. Jeśli $x<0$, to $c^{-x}>1$, a stąd $c^x=1/c^{-x}<1$ i $b^x<a^x$. Przy $x=0$ korzystamy z $a^0=b^0=1$.
\end{proof}

\begin{twierdzenie}[Granice potęg przy zmiennym wykładniku i podstawie]
\label{ma1:thm:real-power-joint-limit}
Niech $a_j>0$, $a_j\to a>0$ oraz $x_j\to x$ w $\R$. Wtedy
\[
 a_j^{x_j}\longrightarrow a^x.
\]
\end{twierdzenie}
\begin{proof}
Najpierw dla ustalonego $a>0$ i $h_j\to0$ wykażemy $a^{h_j}\to1$. Dla $a\ge1$ i ustalonego $n\ge1$ od pewnego indeksu $|h_j|\le1/n$, a z twierdzenia \ref{ma1:thm:real-power-order} mamy
\[
 a^{-1/n}\le a^{h_j}\le a^{1/n}.
\]
Oba końce zmierzają do $1$ przy $n\to\infty$ na mocy lematu \ref{ma1:lem:rational-powers-at-zero}. Wybieramy najpierw $n$ dla zadanej dokładności, a następnie indeks $j$. Dla $0<a<1$ stosujemy oszacowanie do $1/a$ i przechodzimy do odwrotności. W konsekwencji dla $x_j\to x$ mamy $a^{x_j}=a^xa^{x_j-x}\to a^x$.

Dla zmiennych podstaw kładziemy $b_j=a_j/a\to1$. Z ograniczoności zbieżnego ciągu $(x_j)$ (twierdzenie \ref{ma1:thm:convergent-bounded}) i własności Archimedesa istnieje całkowite $M\ge1$ takie, że $|x_j|\le M$ dla każdego $j$. Z porządku potęg rzeczywistych, zarówno gdy $b_j\ge1$, jak i gdy $b_j<1$, wynika
\[
 \min(b_j^{-M},b_j^M)\le b_j^{x_j}\le
 \max(b_j^{-M},b_j^M).
\]
Obie potęgi całkowite zbiegają do $1$: dla $M$ dodatniego wynika to z powtarzanego prawa granicy iloczynu, a dla $-M$ z granicy odwrotności. Dla dowolnego $\varepsilon>0$ od pewnego indeksu obie należą do $(1-\varepsilon,1+\varepsilon)$, a więc także $b_j^{x_j}$. Stąd $b_j^{x_j}\to1$. Wreszcie prawo iloczynu podstaw daje
\[
 a_j^{x_j}=b_j^{x_j}a^{x_j}\to1\cdot a^x=a^x.
\]
\end{proof}

\begin{wniosek}[Iterowanie potęg rzeczywistych]
\label{ma1:cor:real-power-iteration}
Dla $a>0$ i $x,y\in\R$ mamy $(a^x)^y=a^{xy}$.
\end{wniosek}
\begin{proof}
Wybieramy wymierne $q_j\to x$ i $r_j\to y$. Na mocy twierdzenia \ref{ma1:thm:real-power-rational-limits} mamy $a^{q_j}\to a^x>0$, a $q_jr_j\to xy$ na mocy rachunku granic. Twierdzenie \ref{ma1:thm:real-power-joint-limit} oraz prawo iterowania potęg wymiernych dają
\[
 (a^x)^y=\lim_j(a^{q_j})^{r_j}
 =\lim_j a^{q_jr_j}=a^{xy}.
\]
\end{proof}

Przed dalszymi obliczeniami ustalamy znaczenie granic niewłaściwych ciągów rzeczywistych. Zapis $z_j\to+\infty$ oznacza, że dla każdego $L>0$ istnieje indeks $J$ taki, że $z_j>L$ dla wszystkich $j\ge J$. Zapis $z_j\to-\infty$ oznacza, że dla każdego $L>0$ istnieje indeks $J$ taki, że $z_j<-L$ dla wszystkich $j\ge J$. Nie są to granice w metryce na $\R$, ponieważ symbole $\pm\infty$ nie oznaczają liczb rzeczywistych.

Dla podstawy zerowej i rzeczywistego $x>0$ określamy $0^x=0$. Zachowujemy także konwencję $0^0=1$ dla ustalonego wykładnika $0$; dla $x<0$ potęga zera nie jest określona. Dla $a<0$ pozostawiamy wcześniej ustalony zakres wykładników wymiernych o nieparzystych mianownikach i nie definiujemy tutaj potęg o wykładnikach niewymiernych.

\begin{twierdzenie}[Granice przy podstawie zerowej i nieograniczonym wykładniku]
\label{ma1:thm:real-power-boundary-limits}
Dla $a_j\ge0$, $a_j\to0$ i $x_j\to x>0$ mamy $a_j^{x_j}\to0$ (od indeksu, od którego $x_j>0$). Jeżeli $a_j>0$, $a_j\to0$ i $x_j\to x<0$, to $a_j^{x_j}\to+\infty$.

Dla ustalonego $a>1$ i ciągu $x_j\to+\infty$ mamy $a^{x_j}\to+\infty$, a dla $x_j\to-\infty$ mamy $a^{x_j}\to0$. Dla $0<a<1$ granice te są zamienione miejscami; dla $a=1$ ciąg jest stały.
\end{twierdzenie}
\begin{proof}
Dla $x>0$ wybieramy $n\in\N_+$ z $1/n<x/2$. Od pewnego indeksu $x_j>x/2$ i $0\le a_j\le1$. Jeżeli $a_j>0$, to
\[
 0\le a_j^{x_j}\le a_j^{1/n}.
\]
Dla $a_j=0$ obie wartości są zerem. Dla dowolnego $\varepsilon>0$ od pewnego indeksu $a_j<\varepsilon^n$, stąd $a_j^{1/n}<\varepsilon$ z monotoniczności pierwiastka. Otrzymujemy zbieżność do zera. Dla $x<0$ i dodatnich $a_j$ stosujemy poprzedni przypadek do $-x_j\to-x>0$. Dodatnie liczby $a_j^{-x_j}$ zmierzają do zera, więc ich odwrotności przekraczają dowolne $L>0$ od indeksu, od którego $a_j^{-x_j}<1/L$.

Niech teraz $a>1$. Dla dowolnego $L>0$ istnieje $N\in\N_+$ z $1+N(a-1)>L$. Z nierówności Bernoulliego $a^N\ge1+N(a-1)>L$. Gdy $x_j\to+\infty$, od pewnego indeksu $x_j\ge N$, a więc $a^{x_j}\ge a^N>L$. Gdy $x_j\to-\infty$, stosujemy ten wynik do $-x_j$ i bierzemy odwrotność: dla $\varepsilon>0$ od pewnego indeksu $a^{-x_j}>1/\varepsilon$, zatem $a^{x_j}<\varepsilon$. Dla $0<a<1$ stosujemy wynik do $1/a>1$ i prawo odwrotności podstawy. Dla $a=1$ wszystkie potęgi są jedynką.
\end{proof}
Powyższe rozszerzenie na podstawę $0$ jest zgodne z potęgami wymiernymi. Dla ustalonego wykładnika $0$ zachowujemy $0^0=1$, a ujemna potęga zera nie jest określona. Nie wynika stąd jednak granica potęg przy jednoczesnym zmierzaniu podstawy i wykładnika do zera. Na przykład
\[
 (2^{-j})^{1/j}=\tfrac12,\qquad
 (2^{-j})^{1/j^2}=2^{-1/j}\to1,\qquad
 (2^{-j^2})^{1/j}=2^{-j}\to0.
\]
W każdym przypadku podstawa i wykładnik zmierzają do zera: dla podstaw stosujemy wynik o $2^x$ przy wykładnikach zmierzających do $-\infty$, a dla wykładników granicę $1/j\to0$. Granice potęg są różne. Jest to sens symbolu nieoznaczonego $0^0$ w zagadnieniach granicznych, odrębny od konwencji dotyczącej ustalonego wykładnika.

Analogicznie symbole $1^\infty$ oraz $\infty^0$ nie wyznaczają granicy potęg. Dla $b_j=2^{1/j^2}$ mamy $b_j\to1$ oraz
\[
 b_j^j=2^{1/j}\to1,\qquad
 b_j^{j^2}=2,\qquad
 b_j^{j^3}=2^j\to+\infty.
\]
We wszystkich trzech przypadkach wykładniki zmierzają do $+\infty$. Dla $c_j=2^j\to+\infty$ i wykładników zmierzających do zera mamy
\[
 c_j^{1/j^2}=2^{1/j}\to1,\qquad
 c_j^{1/j}=2,\qquad
 c_j^{1/\sqrt j}=2^{\sqrt j}\to+\infty.
\]
Tutaj $\sqrt j\to+\infty$, ponieważ dla dowolnego $L>0$ z $j>L^2$ wynika $\sqrt j>L$, oraz $1/\sqrt j\to0$. Każdy rachunek korzysta wyłącznie z prawa iterowania potęg i udowodnionych granic; symbole nieoznaczone nie są działaniami na liczbach rzeczywistych.

\begin{wniosek}[Pierwiastek stopnia $n$ z liczby $n$]
\label{ma1:cor:nth-root-of-n}
Zachodzi $\sqrt[n]{n}\to1$.
\end{wniosek}
\begin{proof}
Niech $\varepsilon>0$. Dla $n\ge2$ kładziemy $k=\lfloor n/2\rfloor$. Z nierówności Bernoulliego oraz $2k\le n$ otrzymujemy
\[
 (1+\varepsilon)^n\ge (1+\varepsilon)^{2k}
 \ge(1+k\varepsilon)^2\ge k^2\varepsilon^2.
\]
Dla $n\ge4$ z definicji części całkowitej mamy $k>n/2-1\ge n/4$. Zatem dla $n\ge4$ oraz $n>16/\varepsilon^2$ zachodzi $(1+\varepsilon)^n>n$. Monotoniczność pierwiastka daje $1\le\sqrt[n]{n}<1+\varepsilon$. To dowodzi granicy.
\end{proof}
```

## Audyt naprawczy — 04.12.2026

Odczytano wersję d740c11b0adb8f65dc053c4fa596a6caf8bc298e oraz wskazane zależności AM1-03, AM1-06, AM1-07. Sprawdzono dziewięć jednostek: granicę pierwiastków z ustalonej dodatniej liczby przez Bernoulliego; kres niepustego i ograniczonego zbioru potęg wymiernych, dodatniość, zgodność z Q; oszacowanie A/a^(1/n) <= a^q_j <= A a^(1/n) dla dowolnego ciągu wymiernego; pięć praw algebraicznych z rachunku granic; ścisłość porządku przez dodatni wymierny wykładnik mniejszy od różnicy; granicę przy zmiennych podstawach z ograniczeniem wykładników przez +/-M; iterowanie dopiero po dowodzie tej granicy (bez kołowości); granice przy zerze i nieograniczonym wykładniku; pierwiastek stopnia n z n przez Bernoulliego. Uzupełniono jawne kwantyfikatory, odsyłacze, konstrukcję ciągu wymiernego przez część całkowitą, lokalne znaczenie granic niewłaściwych, zakres potęg podstaw niedodatnich, rachunki uzasadniające symbole 0^0, 1^infty, infty^0 oraz oszacowanie części całkowitej n/2. Uzgodnienie AM1-16 i AM1-18 pozostaje odrębnym etapem. Nie zmieniono aktywnych źródeł. Kontrola statyczna: 9 nowych etykiet i 15 odsyłaczy, środowiska poprawnie zagnieżdżone. Licznik czystych audytów 0/3 z uwagi na poprawki. Następny etap: pełne 2+1 w jednej iteracji z odrębnymi odczytami, zgodnie z decyzją użytkownika. CI, PDF i E3 pozostają otwarte.
