# Konstrukcja liczby Eulera — projekt roboczy (04.12.2026)

Migawka źródeł: AM1-07 d573bdce543d49a2a20b67434dd81a2adf18e50f; AM1-09 07e35f796d660d38b6c9ef649e59db936cbc53cb; AM1-18 ac46f0b2915e22f1fa147b67b42c4037657d7d2d. Nie zmieniono jeszcze rozdziałów. Rozdzielamy istniejące dowody, zachowujemy etykiety i unikamy zależności w przód.

## AM1-07 — nowy fragment

```latex
\section{Liczba Eulera}
\begin{twierdzenie}
\label{ma1:thm:e-sequence-construction}
Dla $n\ge1$ połóżmy $a_n=(1+1/n)^n$ i $b_n=(1+1/n)^{n+1}$.
Ciąg $(a_n)$ jest ściśle rosnący, ciąg $(b_n)$ ściśle malejący, a oba mają tę samą granicę.
\end{twierdzenie}
\begin{proof}
Ze wzoru dwumianowego otrzymujemy
\[
 a_n=\sum_{k=0}^n\frac1{k!}
       \prod_{j=0}^{k-1}\left(1-\frac jn\right),
\]
gdzie $0!=1$ i iloczyn pusty jest równy $1$.
Dla $0\le k\le n$ wszystkie czynniki są dodatnie i nie większe niż $1$; przy zastąpieniu $n$ przez $n+1$ żaden nie maleje. Dodatkowy składnik o indeksie $n+1$ jest dodatni, więc $a_{n+1}>a_n$.
Dla $k\ge1$ mamy $k!\ge2^{k-1}$, ponieważ każdy czynnik od $2$ do $k$ jest nie mniejszy niż $2$. Stąd
\[
 a_n\le 1+\sum_{k=1}^n\frac1{k!}
 \le 1+\sum_{k=1}^n 2^{1-k}=3-2^{1-n}<3.
\]
Ciąg rosnący i ograniczony z góry jest zbieżny. Ponieważ
$b_n=a_n(1+1/n)$, rachunek granic daje tę samą granicę dla $(b_n)$.
Niech $m=n+1\ge2$. Wtedy
\[
 \frac{b_{n+1}}{b_n}
 =\left(1-\frac1{m^2}\right)^m\left(1+\frac1m\right).
\]
Z rozwinięcia dwumianowego wynika
\[
 \left(1-\frac1{m^2}\right)^{-m}
 =\left(1+\frac1{m^2-1}\right)^m
 \ge 1+\frac m{m^2-1}>1+\frac1m.
\]
Wobec dodatniości obu stron daje to $b_{n+1}<b_n$.
\end{proof}
\begin{definicja}
\label{ma1:def:euler-number}
Liczbą Eulera nazywamy liczbę
\[
 e=\lim_{n\to\infty}\left(1+\frac1n\right)^n.
\]
\end{definicja}
Ścisła monotoniczność obu ciągów i ich wspólna granica dają dla $n\ge1$
\[
 a_n<e<b_n,\qquad
 b_n-a_n=\frac{a_n}{n}<\frac3n.
\]
Ponadto $2<e\le3$; dokładniej $e<b_5=(6/5)^6<3$.
```

## AM1-09 — powiązanie z szeregiem

W istniejącym przykładzie ma1:ex:factorial-series wzmocnić końcowe oszacowanie do ścisłego: pierwszy wyraz ogona jest dodatni, a oszacowanie czynnika dla k=2 jest ścisłe. Aby zachować ścisłość po przejściu do granicy, odjąć stałą dodatnią różnicę dla k=2 od wszystkich sum częściowych z M>=2. Wtedy 0<S-suma częściowa<1/(NN!). Nie powtarzać dowodu zbieżności.

Następnie wstawić poniższe twierdzenie i przenieść bez zmiany dowód niewymierności z AM1-18 (etykieta ma1:thm:e-irrational).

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
Ciąg $(S_n)$ jest ściśle rosnący i zbieżny do $e$.
\end{twierdzenie}
\begin{proof}
Niech $S=\sum_{k=0}^{\infty}1/k!$; zbieżność wynika z przykładu
\ref{ma1:ex:factorial-series}. Rozwinięcie dwumianowe użyte w dowodzie
twierdzenia \ref{ma1:thm:e-sequence-construction} daje $a_n\le S_n\le S$,
więc $e\le S$. Dla ustalonego $m\ge1$ i $n\ge m$ mamy
\[
 a_n\ge \sum_{k=0}^m\frac1{k!}
              \prod_{j=0}^{k-1}\left(1-\frac jn\right).
\]
Przy $n\to\infty$ skończona suma po prawej dąży do $S_m$, stąd $e\ge S_m$.
Przechodząc do granicy przy $m\to\infty$, otrzymujemy $e\ge S$.
Zatem $e=S$. Oszacowanie reszty wynika z przykładu
\ref{ma1:ex:factorial-series}, ponieważ dodanie składnika $1/0!$ nie zmienia ogona.
Ścisła monotoniczność wynika z $S_{n+1}-S_n=1/(n+1)!>0$.
\end{proof}
```

## AM1-18 — integracja

Zastąpić zdanie „Niech $e=\exp 1$” przez „Z twierdzenia \ref{ma1:thm:e-series-limit} i definicji funkcji wykładniczej wynika $\exp 1=e$, gdzie $e$ jest liczbą z definicji \ref{ma1:def:euler-number}.” Usunąć całą sekcję o e przeniesioną do 07/09. Zachować wniosek ma1:cor:exponential-binomial-limit dla ogólnego x. Uzgodnienie potęg AM1-16/18 jest odrębnym etapem.

## Kontrola przed audytem

- Nie korzystamy z szeregów w AM1-07: wyłącznie skończona suma geometryczna, dwumian i twierdzenie o ciągu monotonicznym. Przypadek n=1 jest poprawny.
- Skończone rozwinięcie i dwa kolejno wykonywane przejścia do granicy nie wymagają zamiany granicy z szeregiem.
- Niewymierność korzysta z zachowanej etykiety oszacowania.
- Należy sprawdzić dostępność wzoru na skończoną sumę geometryczną, wszystkie odsyłacze oraz kolizje nowych etykiet przed integracją.
- Stan: projekt przed pełnym audytem 2+1. CI, PDF, E3 otwarte.
