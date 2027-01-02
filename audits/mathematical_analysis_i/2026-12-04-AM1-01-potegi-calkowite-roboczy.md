# AM1-01 — robocze potęgi całkowite

Status: poza aktywnym skryptem, audyt naprawczy zakończony, 0/3 czystych audytów. Zależność: `0d05f05daecc0ed34a9450af94cae84ca5e6884d`. Docelowe miejsce: po dowodzie `ma1:thm:rational-order`, przed przykładem `ma1:ex:sqrt-two`. Umieszczenie po konstrukcji Q jest konieczne dla ujemnych wykładników. Nie importować przed stabilizacją. Przy integracji sprawdzić, czy skrócić powtórzenie klasyfikacji parzystości w istniejącym przykładzie sqrt-two (bez utraty treści; oddzielna kontrola zmiany). Nie przyznano E3.

```latex
\subsection{Potęgi o wykładnikach całkowitych}
Konstrukcja liczb wymiernych pozwala nadać znaczenie potędze o ujemnym wykładniku. Dla liczby całkowitej $2$ nie istnieje całkowita odwrotność: dla $z\le0$ mamy $2z\le0$, a dla $z>0$ mamy $z\ge1$, więc $2z\ge2$. W $\Q$ odwrotnością $2$ jest natomiast $1/2$. Aby zachować prawo dodawania wykładników, chcemy mieć $a^n a^{-n}=a^0=1$, co wymusza wybór odwrotności $a^n$.

\begin{definicja}[Potęga o wykładniku całkowitym]
\label{ma1:def:integer-power}
Dla $a\in\Q$ i $n\in\N$ zachowujemy definicję \ref{ma1:def:natural-power}, stosowaną do mnożenia w $\Q$. Dla $a\in\Q\setminus\{0\}$ i $n\in\N_+$ określamy
\[
 a^{-n}=\frac{1}{a^n}.
\]
\end{definicja}
Jeżeli $a\ne0$, to $a^n\ne0$ dla każdego $n\in\N$: wartość początkowa jest równa $1\ne0$, a krok indukcyjny wynika z braku dzielników zera w ciele $\Q$. Każdy ujemny wykładnik ma dokładnie jedną postać $-n$, gdzie $n\in\N_+$, zatem definicja jest jednoznaczna. Dla podstawy $0$ potęgi o ujemnych wykładnikach nie są określone, ponieważ $0^n=0$ dla $n\in\N_+$, a zero nie ma odwrotności. W szczególności nie należy utożsamiać potęgi $a^{-n}$ z liczbą przeciwną do $a^n$.

\begin{lemat}[Potęga a różnica wykładników naturalnych]
\label{ma1:lem:integer-power-difference}
Dla $a\in\Q\setminus\{0\}$ i $p,q\in\N$ zachodzi
\[
 a^{p-q}=\frac{a^p}{a^q}.
\]
\end{lemat}
\begin{proof}
Jeżeli $p\ge q$, to $p=q+k$ dla $k=p-q\in\N$. Z twierdzenia \ref{ma1:thm:natural-power-laws} mamy $a^p=a^qa^k$. Dzieląc przez $a^q\ne0$, otrzymujemy tezę.
Jeżeli $p<q$, to $q=p+k$ dla $k=q-p\in\N_+$. Wówczas $a^q=a^pa^k$, a więc
\[
 \frac{a^p}{a^q}=\frac{a^p}{a^pa^k}
 =\frac{1}{a^k}=a^{-k}=a^{p-q}.
\]
\end{proof}

\begin{twierdzenie}[Prawa potęg całkowitych]
\label{ma1:thm:integer-power-laws}
Niech $a,b\in\Q\setminus\{0\}$ oraz $m,n\in\Z$. Wówczas
\[
\begin{aligned}
 a^{m+n}&=a^ma^n,&
 a^{-m}&=\frac{1}{a^m},&
 a^{m-n}&=\frac{a^m}{a^n},\\
 (ab)^n&=a^nb^n,&
 (a/b)^n&=\frac{a^n}{b^n},&
 (a^m)^n&=a^{mn}.
\end{aligned}
\]
\end{twierdzenie}
\begin{proof}
Każda liczba całkowita jest różnicą dwóch liczb naturalnych (konstrukcja $\Z$ w tym rozdziale). Zapiszmy $m=p-q$ i $n=r-s$ dla $p,q,r,s\in\N$. Z lematu \ref{ma1:lem:integer-power-difference} i praw potęg naturalnych otrzymujemy
\[
 a^{m+n}=a^{(p+r)-(q+s)}
 =\frac{a^{p+r}}{a^{q+s}}
 =\frac{a^p}{a^q}\frac{a^r}{a^s}
 =a^ma^n.
\]
Dla $m$ i $-m$ pierwsza równość daje $a^ma^{-m}=a^0=1$. Wszystkie potęgi niezerowej podstawy są niezerowe: dla wykładników naturalnych wykazaliśmy to po definicji, a odwrotność elementu niezerowego nie może być zerem, gdyż jej iloczyn z tym elementem wynosi $1$. Stąd $a^{-m}=1/a^m$, a zastosowanie pierwszej równości do $m$ i $-n$ daje wzór na $a^{m-n}$.

Dla potęgi iloczynu korzystamy ponownie z $n=r-s$:
\[
 (ab)^n=\frac{(ab)^r}{(ab)^s}
 =\frac{a^rb^r}{a^sb^s}
 =a^nb^n.
\]
Ponieważ $b(1/b)=1$, z udowodnionej równości wynika $b^n(1/b)^n=1^n=1$ (dla wykładnika ujemnego $1^n=1$ z definicji). Wobec tego $(1/b)^n=1/b^n$. Zastosowanie prawa potęgi iloczynu do $a$ i $1/b$ daje wzór na potęgę ilorazu.

Pozostaje prawo iterowania potęg. Ustalamy $m\in\Z$ i dowodzimy go najpierw dla $n\in\N$. Dla $n=0$ obie strony są równe $1$. Jeżeli $(a^m)^n=a^{mn}$, to
\[
 (a^m)^{n+1}=a^{mn}a^m
 =a^{mn+m}=a^{m(n+1)},
\]
gdzie użyliśmy udowodnionego prawa dodawania wykładników całkowitych. Indukcja daje tezę dla wszystkich $n\in\N$. Dla $n=-k$, $k\in\N_+$, otrzymujemy
\[
 (a^m)^{-k}=\frac{1}{(a^m)^k}
 =\frac{1}{a^{mk}}=a^{-mk}=a^{m(-k)}.
\]
\end{proof}
Dla podstawy zerowej i wykładników naturalnych obowiązują prawa z twierdzenia \ref{ma1:thm:natural-power-laws}, w tym prawo potęgi iloczynu, nawet gdy jeden z czynników jest zerem. Jeżeli $a\in\Q$, $b\ne0$ i $n\in\N$, wzór $(a/b)^n=a^n/b^n$ wynika z twierdzenia dla $a\ne0$; dla $a=0$ i $n>0$ obie strony są zerem, a dla $a=0$ i $n=0$ obie wynoszą $1$. Nie rozszerzamy tych równości na przypadki zawierające nieokreślone potęgi zera.

Powyższe dowody wykorzystują tylko własności ciała i arytmetykę wykładników. Dlatego działają również dla podstaw niezerowych w innych ciałach. Zanurzenie ciał zachowujące jedynkę zachowuje także odwrotności: obraz równości $aa^{-1}=1$ wskazuje, że obraz $a^{-1}$ jest odwrotnością obrazu $a$. Wraz z zachowaniem potęg naturalnych daje to zgodność potęg całkowitych przy kolejnych zanurzeniach systemów liczbowych.

\begin{twierdzenie}[Znak i parzystość potęgi]
\label{ma1:thm:integer-power-sign}
Niech $a\in\Q$ i $n\in\Z$, przy czym jeśli $n<0$, to $a\ne0$. Gdy $a>0$, mamy $a^n>0$. Ponadto
\[
 (-a)^n=
 \begin{cases}
 a^n,& n\text{ parzyste},\\
 -a^n,& n\text{ nieparzyste}.
 \end{cases}
\]
W szczególności dla $a<0$ potęga o wykładniku parzystym jest dodatnia, a o nieparzystym jest ujemna.
\end{twierdzenie}
\begin{proof}
Liczba całkowita jest parzysta, gdy ma postać $2k$, a nieparzysta, gdy ma postać $2k+1$ dla $k\in\Z$. Każda liczba naturalna należy do jednej z tych klas: zero jest parzyste, a następnik zamienia postać $2k$ na $2k+1$ i postać $2k+1$ na $2(k+1)$. Indukcja daje klasyfikację dla liczb naturalnych. Zmiana znaku zachowuje parzystość, gdyż $-2k=2(-k)$ i $-(2k+1)=2(-k-1)+1$. Klasy są rozłączne: gdyby $2k=2l+1$, to $k\le l$ dawałoby $2k\le2l$, a $k>l$ dawałoby $k\ge l+1$ i $2k\ge2l+2$; oba przypadki są sprzeczne z równością. Używamy tu faktu, że dodatnia liczba całkowita odpowiada dodatniej liczbie naturalnej, a ta jest następnikiem pewnej liczby naturalnej i jest nie mniejsza od $1$.

Dla $a>0$ potęgi o wykładnikach naturalnych są dodatnie przez indukcję: $a^0=1>0$, a iloczyn dodatnich liczb wymiernych jest dodatni. Odwrotność liczby dodatniej $c$ jest dodatnia, ponieważ $c^{-1}\ne0$ i przy $c^{-1}<0$ mielibyśmy $cc^{-1}<0$, wbrew $cc^{-1}=1$. Wobec tego również potęgi o wykładnikach ujemnych są dodatnie.

Z praw znaków mamy $(-1)^2=1$. Dla $n=2k$ prawa potęg całkowitych dają $(-1)^{2k}=((-1)^2)^k=1$. Dla $n=2k+1$ otrzymujemy $(-1)^{2k+1}=(-1)^{2k}(-1)=-1$. Jeżeli $a\ne0$, stosujemy prawo potęgi iloczynu do $-1$ i $a$, uzyskując $(-a)^n=(-1)^na^n$. Gdy $a=0$, dozwolone są tylko $n\ge0$: dla $n=0$ obie strony wzoru parzystego są równe $1$, a dla $n>0$ obie strony odpowiedniego wzoru są zerem. Dla $a<0$ liczba $-a$ jest dodatnia; zastosowanie wzoru do dodatniej podstawy $-a$ daje żądany znak potęgi $a^n$.
\end{proof}

\begin{twierdzenie}[Porządek potęg całkowitych]
\label{ma1:thm:integer-power-order}
Dla $a,b\in\Q$ takich, że $0<a<b$, oraz $n\in\Z$ zachodzą nierówności
\[
 a^n<b^n\quad(n>0),\qquad a^n>b^n\quad(n<0),
 \qquad a^0=b^0=1.
\]
Dla dowolnych $a\in\Q$, $m,n\in\Z$ takich, że $m<n$, mamy $a^m<a^n$, jeśli $a>1$, oraz $a^m>a^n$, jeśli $0<a<1$. Dla $a=1$ wszystkie potęgi są równe $1$.
\end{twierdzenie}
\begin{proof}
Jeżeli $0<a<b$, to dla $n=1$ mamy $a^1<b^1$. Jeżeli $a^k<b^k$ dla $k\in\N_+$, to dodatniość $a$ i $b^k$ daje
\[
 a^{k+1}=a^ka<b^ka<b^kb=b^{k+1}.
\]
Indukcja dowodzi pierwszej nierówności. Dla $n=-k$, $k\in\N_+$, mnożymy $a^k<b^k$ przez dodatnią liczbę $1/(a^kb^k)$, otrzymując $1/b^k<1/a^k$, czyli $b^n<a^n$. Równość dla $n=0$ jest częścią definicji.

Jeśli $m<n$, to $k=n-m\in\N_+$. Gdy $a>1$, z pierwszej części twierdzenia wynika $a^k>1^k=1$; mnożąc przez $a^m>0$, dostajemy $a^n=a^ma^k>a^m$. Gdy $0<a<1$, w ten sam sposób z $a^k<1$ i dodatniości $a^m$ otrzymujemy $a^n=a^ma^k<a^m$. Dla $a=1$ potęgi naturalne i ich odwrotności są równe $1$.
\end{proof}
Dla $n>0$ ścisły wzrost względem podstawy zachodzi również na zbiorze nieujemnym, gdyż $0^n=0<b^n$ dla $b>0$. Na zbiorze podstaw ujemnych znak i monotoniczność wynikają z twierdzenia \ref{ma1:thm:integer-power-sign}: dla $a<b<0$ mamy $0<-b<-a$, więc dla $n>0$ zachodzi $(-b)^n<(-a)^n$, a dla $n<0$ nierówność odwrotna. Po uwzględnieniu parzystości oznacza to, że dla dodatniego wykładnika potęga jest ściśle rosnąca na podstawach ujemnych przy $n$ nieparzystym i ściśle malejąca przy $n$ parzystym; dla ujemnego wykładnika kierunki są odwrotne. Jeżeli $n>0$ jest nieparzyste, potęga jest ściśle rosnąca na całym $\Q$: poza udowodnionymi nierównościami dla dwóch podstaw o tym samym znaku mamy $a^n<0$ dla $a<0$, $0^n=0$ i $b^n>0$ dla $b>0$. Przy $n>0$ parzystym wartości w punktach $a$ i $-a$ są jednakowe, więc potęga nie jest ściśle monotoniczna na całym $\Q$. Dla $n<0$ i $n$ nieparzystego potęga jest ściśle malejąca na każdym z dwóch przedziałów podstaw o ustalonym znaku, ale nie na całej dziedzinie $\Q\setminus\{0\}$, ponieważ dla $a<0<b$ mamy $a^n<0<b^n$. Nie jest też na całej dziedzinie niemalejąca, co wynika z jej ścisłego spadku na podstawach dodatnich. Dla $n<0$ parzystego potęga ma te same wartości dla $a$ i $-a$, a przeciwne kierunki ścisłej monotoniczności na obu częściach dziedziny. Przy $n=0$ potęga jest stała na $\Q$.

Wszystkie powyższe własności porządkowe wykorzystują jedynie prawa ciała uporządkowanego i arytmetykę wykładników; będą więc obowiązywały również dla podstaw rzeczywistych po konstrukcji $\R$.
```

## Pierwszy audyt naprawczy — 04.12.2026

Odczytano całą wersję 53a822288e0214c260325c70ca4eb3914a542ed6 oraz zależność AM1-01 0d05f05daecc0ed34a9450af94cae84ca5e6884d. Sprawdzono definicję i istnienie odwrotności, lemat o różnicy wykładników w obu przypadkach, sześć praw, przeniesienie do innych ciał, klasyfikację parzystości, znak i monotoniczność podstawy oraz wykładnika. Uzupełniono dowód braku całkowitej odwrotności 2, jawne uzasadnienie niezerowości odwrotności, zakończenie indukcji iterowania, zakres praw z podstawą zerową, podstawę rozumowania o parzystości, kwantyfikatory oraz zachowanie na całej dziedzinie i po obu stronach zera. Nie dodano odrębnych przykładów. Dotychczasowy przykład sqrt-two pozostaje w aktywnym skrypcie; przy integracji zachować jego argument, skrócić jedynie powtórzenie klasyfikacji po udokumentowanym przeglądzie. Audyt zawiera poprawki, więc licznik czystych audytów nadal 0/3. Nie integrowano i nie uruchomiono CI/PDF.
