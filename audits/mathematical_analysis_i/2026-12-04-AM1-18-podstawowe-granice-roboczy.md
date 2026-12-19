# AM1-18 — podstawowe granice: projekt uzupełnień

04.12.2026. Źródło AM1-18 5e0cb0432fa4c2795595e2f9e4e700efa6ac7fab. Odczyt zależności AM1-07 f9e23f4fff1c6f56e3aab607902115f3438ddfa3, AM1-09 0de7598057b0960d890adb992c9e89a0ff059858, AM1-14 e2eb1166a58294d49782e5ca568f68ea33b01290; późniejszych zastosowań AM1-19 2fb19b107e5da4e589cb87dedcf3a037e2e1dd65, AM1-20 2390cd4ae30bb3a6fc18a35ab60379330c4c03e0, AM1-21 2a5919bcd4239d01d5cfbbe4420aa5283688aba5, AM1-23 7ae4f70d01a2e03c609d89a2497e64b87093d089 i AM1-26 1c95d1d9ec7d036cc379f7bfcc1f579747690472. Rejestry potwierdzają aktualny blob AM1-18 i status in_progress/E0.

## Zakres

Pięć granic w ma1:thm:elementary-limits oraz granica ciągu w ma1:cor:exponential-binomial-limit są poprawne. Zachować tezy i etykiety, rozpisać przejście od szeregów do oszacowań reszty i warunki podstawienia logarytmicznego. Granice exp i log w nieskończonościach są już w początkowej sekcji AM1-18; granice potęg i symbole nieoznaczone są omówione w AM1-07. Nie powtarzać tych dowodów. Pochodne AM1-20 używają podstawowych granic, więc nie wolno tu korzystać z pochodnych, reguły de l'Hospitala ani wzoru Taylora. Ogólne porównania wzrostu pozostawić w AM1-26.

Uzupełnić bez nowej etykiety bezpośrednie konsekwencje dla dowolnej podstawy wykładniczej i logarytmicznej, tangensa, funkcji hiperbolicznych oraz czterech odwrotności zerujących się w zerze. Zaznaczyć rzeczywistą wersję granicy potęgowej, zachowując istniejący wniosek o ciągu. Nie dodawać nowych przykładów i rysunków ani nie zmieniać innych rozdziałów.

## A. Szczegółowość podstawowego dowodu

Zastąpić treść środowiska proof bezpośrednio po twierdzeniu ma1:thm:elementary-limits. Zachować treść i etykietę twierdzenia.

```latex
Dla $0<|t|\le1$ z definicji funkcji wykładniczej (definicja \ref{ma1:def:exponential-series}) mamy
\[
 \frac{\exp t-1}{t}-1
 =\sum_{n=2}^\infty\frac{t^{n-1}}{n!}.
\]
Ponieważ $|t|^{n-1}\le |t|$ dla $n\ge2$, z oszacowania modułu sumy szeregu bezwzględnie zbieżnego (twierdzenie \ref{ma1:thm:absolute-series}, po przeindeksowaniu) otrzymujemy
\[
 \left|\frac{\exp t-1}{t}-1\right|
 \le |t|\sum_{n=2}^\infty\frac1{n!}.
\]
Suma po prawej stronie jest skończona i niezależna od $t$. Prawa strona dąży więc do zera przy $t\to0$, co dowodzi pierwszej granicy.

Z definicji \ref{ma1:def:trig-series}, dla $0<|t|\le1$,
\[
 \frac{\sin t}{t}-1
 =\sum_{n=1}^\infty\frac{(-1)^nt^{2n}}{(2n)! \,(2n+1)}.
\]
Mamy $|t|^{2n}\le t^2$ dla $n\ge1$ i $(2n)!(2n+1)=(2n+1)!$. Stąd
\[
 \left|\frac{\sin t}{t}-1\right|
 \le t^2\sum_{n=1}^\infty\frac1{(2n+1)!}
 \le t^2\sum_{k=0}^\infty\frac1{k!}.
\]
Ostatnia prawa strona dąży do zera, co daje drugą granicę. Wzór podwojenia argumentu cosinusa, wynikający z twierdzenia \ref{ma1:thm:trig-addition}, daje $1-\cos t=2\sin^2(t/2)$. Dla $t\ne0$ otrzymujemy
\[
 \frac{1-\cos t}{t^2}
 =\frac12\left(\frac{\sin(t/2)}{t/2}\right)^2
 \longrightarrow\frac12.
\]

Niech $u>-1$, $u\ne0$ i $v=\log(1+u)$. Wtedy $v\ne0$, ponieważ $\log1=0$ i $\log$ jest iniektywny. Z ciągłości $\log$ w punkcie $1$ wynika $v\to0$ przy $u\to0$, a z definicji odwrotności $u=\exp v-1$. Wobec tego
\[
 \frac{\log(1+u)}u
 =\frac{v}{\exp v-1}
 =\left(\frac{\exp v-1}{v}\right)^{-1}
 \longrightarrow1.
\]
Iloraz odwracamy przy $v\ne0$, gdyż $\exp v-1=u\ne0$, a jego granica jest niezerowa.

Ustalmy $\alpha\in\R$. Dla $\alpha=0$ iloraz $((1+u)^\alpha-1)/u$ jest równy zeru. Dla $\alpha\ne0$, z twierdzenia \ref{ma1:thm:power-laws} oraz powyższego podstawienia mamy
\[
 \frac{(1+u)^\alpha-1}{u}
 =\frac{\exp(\alpha v)-1}{\alpha v}\cdot\alpha\frac vu.
\]
Ponieważ $\alpha v\ne0$ i $\alpha v\to0$, pierwszy czynnik dąży do $1$, zaś $v/u\to1$ z udowodnionej granicy logarytmicznej. Granica całego iloczynu wynosi $\alpha$.
```

## B. Bezpośrednie konsekwencje

Po dowodzie ma1:thm:elementary-limits, przed istniejącym wnioskiem ma1:cor:exponential-binomial-limit, wprowadzić poniższe akapity (bez nowego środowiska twierdzenia). Nie powielać w AM1-20 dowodów pochodnych.

```latex
Dla ustalonej podstawy $a>0$ mamy
\[
 \lim_{t\to0}\frac{a^t-1}{t}=\log a.
\]
Jeżeli $a=1$, iloraz jest stale równy zeru. Jeżeli $a\ne1$, to $\log a\ne0$ i z reprezentacji potęgi w twierdzeniu \ref{ma1:thm:power-laws} dla $t\ne0$ otrzymujemy
\[
 \frac{a^t-1}{t}
 =\frac{\exp(t\log a)-1}{t\log a}\log a.
\]
Ponieważ $t\log a\to0$, teza wynika z granicy wykładniczej. Dla $a>0$, $a\ne1$, z definicji logarytmu o podstawie $a$ i granicy logarytmicznej mamy również
\[
 \lim_{t\to0}\frac{\log_a(1+t)}{t}
 =\frac1{\log a}\lim_{t\to0}\frac{\log(1+t)}{t}
 =\frac1{\log a}.
\]

W odpowiednio małym otoczeniu zera $\cos t\ne0$, ponieważ $\cos0=1$ i cosinus jest ciągły. Dla $t\ne0$ w tym otoczeniu mamy $\tan t/t=(\sin t/t)/\cos t$, więc
\[
 \lim_{t\to0}\frac{\tan t}{t}=1.
\]
Dla $t\ne0$ z definicji \ref{ma1:def:hyperbolic} wynika
\[
 \frac{\sinh t}{t}
 =\frac12\left(
 \frac{\exp t-1}{t}+\frac{\exp(-t)-1}{-t}
 \right).
\]
Oba ilorazy w nawiasie dążą do $1$. Ponadto wzór dodawania dla cosinusa hiperbolicznego i tożsamość $\cosh^2v-\sinh^2v=1$ dają $\cosh(2v)=1+2\sinh^2v$. Stąd dla $t\ne0$
\[
 \frac{\cosh t-1}{t^2}
 =\frac12\left(\frac{\sinh(t/2)}{t/2}\right)^2.
\]
Korzystając także z $\cosh0=1$, ciągłości $\cosh$ i niezerowości mianownika $\cosh t$, otrzymujemy
\[
 \lim_{t\to0}\frac{\sinh t}{t}=1,\qquad
 \lim_{t\to0}\frac{\cosh t-1}{t^2}=\frac12,\qquad
 \lim_{t\to0}\frac{\tanh t}{t}=1.
\]
Ostatnia granica wynika z rozkładu $\tanh t/t=(\sinh t/t)/\cosh t$.

Niech $f$ będzie kolejno ograniczeniem $\sin$ do $[-\pi/2,\pi/2]$, ograniczeniem $\tan$ do $(-\pi/2,\pi/2)$, funkcją $\sinh$ na $\R$ lub funkcją $\tanh$ na $\R$, a $g$ odpowiednią funkcją odwrotną. W każdym przypadku $f(0)=g(0)=0$, $g$ jest ciągła w zerze, a $f(t)/t\to1$ przy $t\to0$ w dziedzinie $f$. Dla $u\ne0$ z dziedziny $g$ kładziemy $t=g(u)$. Wtedy $t\ne0$, $f(t)=u$ i $t\to0$ przy $u\to0$. Zatem
\[
 \frac{g(u)}u=\frac{t}{f(t)}
 =\left(\frac{f(t)}t\right)^{-1}\longrightarrow1.
\]
W szczególności
\[
 \lim_{u\to0}\frac{\arcsin u}{u}
 =\lim_{u\to0}\frac{\arctan u}{u}
 =\lim_{u\to0}\frac{\operatorname{arsinh}u}{u}
 =\lim_{u\to0}\frac{\operatorname{artanh}u}{u}=1.
\]

Dla ustalonego $c\in\R$ i $t>-1$, $t\ne0$, mamy
\[
 (1+t)^{c/t}=\exp\left(c\,\frac{\log(1+t)}{t}\right).
\]
Z granicy logarytmicznej i ciągłości funkcji wykładniczej wynika
\[
 \lim_{t\to0}(1+t)^{c/t}=\exp c.
\]
W szczególności dla $c=1$ granica wynosi $e$; argument $t$ może dążyć do zera z obu stron. Nie jest to nowa definicja liczby $e$, lecz konsekwencja wcześniej wykazanej równości $\exp1=e$.
```

## C. Istniejący wniosek o ciągu

Zachować ma1:cor:exponential-binomial-limit i jego treść. Zastąpić wyłącznie dowód poniższym odwołaniem do właśnie uzyskanej granicy (nie powtarzać przejścia przez logarytm).

```latex
Dla $x=0$ wszystkie wyrazy wynoszą $1=\exp0$. Dla $x\ne0$ połóżmy $t_n=x/n$. Wtedy $t_n\ne0$, $t_n\to0$, a dla dostatecznie dużego $n$ mamy $1+t_n>0$. Ponieważ $x/t_n=n$, z poprzednio udowodnionej granicy dla $c=x$ otrzymujemy
\[
 \left(1+\frac{x}{n}\right)^n
 =(1+t_n)^{x/t_n}\longrightarrow\exp x.
\]
Ewentualne wyrazy o niedodatniej podstawie dla małych $n$ nie wpływają na granicę ciągu; ich wykładniki są dodatnimi liczbami całkowitymi.
```

## Odbiór

Projekt 0/3. Sprawdzić warunki wszystkich odwracanych ilorazów, przypadki t=0 (wyłączony z ilorazów), a=1, alpha=0, c=0, u z dziedzin odwrotności, znak t przy granicy dwustronnej, przejście do podciągu argumentów t_n, zakres potęg o podstawie niedodatniej dla skończonego początku ciągu. Sprawdzić bilans środowisk, cele odsyłaczy i zachowanie wszystkich 19 etykiet. Pełny odbiór AM1-18, CI, PDF i E3 pozostają otwarte.