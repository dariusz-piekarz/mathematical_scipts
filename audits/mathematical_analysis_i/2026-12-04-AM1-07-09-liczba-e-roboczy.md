# Konstrukcja liczby Eulera — projekt roboczy (04.12.2026)

Migawka źródeł: AM1-07 d573bdce543d49a2a20b67434dd81a2adf18e50f; AM1-09 07e35f796d660d38b6c9ef649e59db936cbc53cb; AM1-18 ac46f0b2915e22f1fa147b67b42c4037657d7d2d. Nie zmieniono jeszcze rozdziałów. Rozdzielamy istniejące dowody, zachowujemy etykiety i unikamy zależności w przód.

## AM1-07 — nowy fragment

```latex
\section{Liczba Eulera}
Poszukamy wspólnej granicy dwóch ciągów, które przybliżają tę samą liczbę odpowiednio od dołu i od góry. Dla $k\in\N_+$ oznaczamy $k!=1\cdot2\cdots k$, a ponadto $0!=1$.
\begin{twierdzenie}
\label{ma1:thm:e-sequence-construction}
Dla $n\in\N_+$ połóżmy $a_n=(1+1/n)^n$ i $b_n=(1+1/n)^{n+1}$.
Ciąg $(a_n)$ jest ściśle rosnący, ciąg $(b_n)$ ściśle malejący, a oba mają tę samą granicę.
\end{twierdzenie}
\begin{proof}
Rozwijając iloczyn $n$ czynników $1+1/n$ przez rozdzielność, grupujemy składniki według liczby $k$ nawiasów, z których wybrano składnik $1/n$. Dla $1\le k\le n$ istnieje $n(n-1)\cdots(n-k+1)$ uporządkowanych wyborów, a każdy zbiór $k$ indeksów jest liczony $k!$ razy. Dla $k=0$ istnieje jeden wybór. Otrzymujemy zatem
\[
 a_n=\sum_{k=0}^n\frac1{k!}
       \prod_{j=0}^{k-1}\left(1-\frac jn\right),
\]
gdzie iloczyn pusty jest równy $1$.
Dla $0\le k\le n$ wszystkie czynniki są dodatnie i nie większe niż $1$; przy zastąpieniu $n$ przez $n+1$ żaden nie maleje. Dodatkowy składnik o indeksie $n+1$ jest dodatni, więc $a_{n+1}>a_n$.
Dla $k\ge1$ mamy $k!\ge2^{k-1}$, ponieważ każdy czynnik od $2$ do $k$ jest nie mniejszy niż $2$. Stąd
\[
 a_n\le 1+\sum_{k=1}^n\frac1{k!}
 \le 1+\sum_{k=1}^n 2^{1-k}=3-2^{1-n}<3.
\]
Równość dla skończonej sumy otrzymujemy przez zsumowanie tożsamości $2^{1-k}=2^{2-k}-2^{1-k}$ dla $1\le k\le n$.
Ciąg $(a_n)$ jest rosnący i ograniczony z góry, więc jest zbieżny na mocy twierdzenia \ref{ma1:thm:monotone-convergence}. Oznaczmy jego granicę przez $A$. Ponieważ
$b_n=a_n(1+1/n)$ oraz $1+1/n\to1$, z twierdzenia \ref{ma1:thm:limit-arithmetic} wynika $b_n\to A$.
Niech $m=n+1\ge2$. Wtedy
\[
 \frac{b_{n+1}}{b_n}
 =\frac{((m+1)/m)^{m+1}}{(m/(m-1))^m}
 =\left(1-\frac1{m^2}\right)^m\left(1+\frac1m\right).
\]
Rozwijając iloczyn $m$ czynników, zachowujemy składnik stały i $m$ składników liniowych; wszystkie pozostałe są nieujemne. Zatem
\[
 \left(1-\frac1{m^2}\right)^{-m}
 =\left(1+\frac1{m^2-1}\right)^m
 \ge 1+\frac m{m^2-1}>1+\frac1m.
\]
Wobec dodatniości obu stron otrzymujemy
$(1-1/m^2)^m(1+1/m)<1$, czyli $b_{n+1}/b_n<1$. Ponieważ $b_n>0$, daje to $b_{n+1}<b_n$.
\end{proof}
\begin{definicja}
\label{ma1:def:euler-number}
Liczbą Eulera nazywamy liczbę
\[
 e=\lim_{n\to\infty}\left(1+\frac1n\right)^n.
\]
\end{definicja}
Dla ciągów $(a_n)$ i $(b_n)$ z twierdzenia \ref{ma1:thm:e-sequence-construction} mamy $a_n<a_{n+1}\le e$ oraz $e\le b_{n+1}<b_n$; nieostre nierówności wynikają z monotoniczności i przejścia do granicy. Zatem dla $n\ge1$
\[
 a_n<e<b_n,\qquad
 b_n-a_n=\frac{a_n}{n}<\frac3n.
\]
Stąd $0<e-a_n<3/n$ oraz $0<b_n-e<3/n$. Ponadto $2=a_1<e<b_5=46656/15625<3$, gdyż $46656<46875$.
```

## AM1-09 — powiązanie z szeregiem

W istniejącym przykładzie ma1:ex:factorial-series zastąpić lokalną definicję silni odwołaniem do AM1-07. Zachować dowód zbieżności i oszacowanie nieostre. Bezpośrednio po oszacowaniu dodać:

```latex
Ogon szeregu jest dodatni, bo zawiera dodatni wyraz $1/(N+1)!$. Dla $k=2$ nierówność porównawcza jest ścisła; różnica między prawą a lewą stroną wynosi
\[
 d_N=\frac1{N!(N+1)^2(N+2)}>0.
\]
Dla każdej sumy od $k=1$ do $M\ge2$ możemy więc odjąć od sumy majorant tę samą liczbę $d_N$. Po przejściu do granicy otrzymujemy
\[
 0<S-\sum_{n=1}^N\frac1{n!}\le\frac1{NN!}-d_N<\frac1{NN!}.
\]
```


Następnie wstawić poniższe twierdzenie i przenieść z AM1-18 dowód niewymierności z doprecyzowaniem, że $S_n$ oznacza sumę częściową z poprzedniego twierdzenia (etykieta ma1:thm:e-irrational).

```latex
\begin{twierdzenie}
\label{ma1:thm:e-series-limit}
Dla liczby Eulera z definicji \ref{ma1:def:euler-number} zachodzi
\[
 e=\sum_{k=0}^{\infty}\frac1{k!}.
\]
Jeżeli $S_n=\sum_{k=0}^n1/k!$, to dla $n\ge1$ mamy
\[
 0<e-S_n<\frac1{n\,n!}.
\]
Ciąg $(S_n)$ jest ściśle rosnący i zbieżny do $e$. Dla ciągów $(a_n)$ i $(b_n)$ z twierdzenia \ref{ma1:thm:e-sequence-construction} zachodzą również $a_n<e<b_n$, ścisła monotoniczność i zbieżność do $e$.
\end{twierdzenie}
\begin{proof}
Niech $S=\sum_{k=0}^{\infty}1/k!$; zbieżność wynika z przykładu
\ref{ma1:ex:factorial-series}. Niech $a_n=(1+1/n)^n$. Rozwinięcie iloczynu użyte w dowodzie
twierdzenia \ref{ma1:thm:e-sequence-construction} daje $a_n\le S_n\le S$,
więc $e\le S$. Dla ustalonego $m\ge1$ i $n\ge m$ mamy
\[
 a_n\ge \sum_{k=0}^m\frac1{k!}
              \prod_{j=0}^{k-1}\left(1-\frac jn\right).
\]
Dla każdego ustalonego $k\le m$ wszystkie czynniki $1-j/n$ w skończonym iloczynie dążą do $1$. Z rachunku granic skończonych sum i iloczynów prawa strona dąży do $S_m$. Przechodząc do granicy przy $n\to\infty$, otrzymujemy $e\ge S_m$.
Przechodząc do granicy przy $m\to\infty$, otrzymujemy $e\ge S$.
Zatem $e=S$. Oszacowanie reszty wynika z przykładu
\ref{ma1:ex:factorial-series}, ponieważ dodanie składnika $1/0!$ nie zmienia ogona.
Ścisła monotoniczność wynika z $S_{n+1}-S_n=1/(n+1)!>0$. Pozostałe tezy otrzymaliśmy już w AM1-07 w twierdzeniu \ref{ma1:thm:e-sequence-construction} i następującym po nim oszacowaniu.
\end{proof}
```

## AM1-18 — integracja

Zastąpić zdanie „Niech $e=\exp 1$” przez „Z twierdzenia \ref{ma1:thm:e-series-limit} i definicji funkcji wykładniczej wynika $\exp 1=e$, gdzie $e$ jest liczbą z definicji \ref{ma1:def:euler-number}.” Usunąć całą sekcję o e przeniesioną do 07/09. Zachować wniosek ma1:cor:exponential-binomial-limit dla ogólnego x. Uzgodnienie potęg AM1-16/18 jest odrębnym etapem.

## Kontrola przed audytem

- Nie korzystamy z szeregów w AM1-07: wyłącznie skończona suma geometryczna, dwumian i twierdzenie o ciągu monotonicznym. Przypadek n=1 jest poprawny.
- Skończone rozwinięcie i dwa kolejno wykonywane przejścia do granicy nie wymagają zamiany granicy z szeregiem.
- Niewymierność korzysta z zachowanej etykiety oszacowania.
- Skończoną sumę i rozwinięcie iloczynu wyprowadzono jawnie: nie wymagają wcześniejszego ogólnego wzoru dwumianowego ani teorii szeregów. Należy sprawdzić wszystkie odsyłacze i kolizje etykiet przed integracją.
- Stan: po pierwszym audycie rozwojowym i doprecyzowaniu odsyłaczy oraz kroków rachunkowych (drugi odczyt rozwojowy). Czyste audyty 2+1 jeszcze niezaliczone. CI, PDF, E3 otwarte.
