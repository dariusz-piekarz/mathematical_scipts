# AM1-03 — robocze potęgi wymierne

Status: poza aktywnym skryptem, 0/3 czystych audytów. Zależności: `chapters/pl/mathematical_analysis_i/03-ciala-uporzadkowane-i-zupelnosc.tex` — `61e71315144d515ce158bb6aec7cc4a348260968`; `chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex` — `75488e7e0ab4f72fe260628ad1c234bcd0c36f78`. Docelowe miejsce: po wniosku o gęstości niewymiernych, przed `\section{Jednoznaczność zupełnego ciała uporządkowanego}`. Zachowano konwencję 0^0 dla ustalonego wykładnika całkowitego; późniejsza definicja potęg rzeczywistych wymaga uzgodnienia z AM1-18. AM1-16 i AM1-18 pozostają na razie niezmienione; zastąpienie lokalnych konstrukcji nastąpi po przygotowaniu potęg rzeczywistych. Nie integrować przed stabilizacją. Nie przyznano E3.

```latex
\section{Potęgi o wykładnikach wymiernych}
Pierwiastkowanie pozwala rozszerzyć potęgowanie na wykładniki wymierne. Dla podstawy dodatniej chcemy, aby potęga o wykładniku $m/n$ była dodatnią liczbą, której $n$-ta potęga wynosi $a^m$. Istotne jest, aby wartość zależała od liczby wymiernej, a nie od jej zapisu jako ilorazu liczb całkowitych.

\begin{definicja}[Potęga wymierna podstawy dodatniej]
\label{ma1:def:rational-power}
Dla $a>0$, $m\in\Z$ i $n\in\N_+$ określamy
\[
 a^{m/n}=(\sqrt[n]{a})^m.
\]
\end{definicja}
Pierwiastek jest dodatni na mocy twierdzenia \ref{ma1:thm:positive-root}, zatem również ujemne wykładniki całkowite po prawej stronie są dopuszczalne.

\begin{twierdzenie}[Niezależność od zapisu wykładnika]
\label{ma1:thm:rational-power-welldefined}
Dla $a>0$ i $m,p\in\Z$, $n,l\in\N_+$, jeśli $m/n=p/l$, to
\[
 (\sqrt[n]{a})^m=(\sqrt[l]{a})^p.
\]
Ponadto dla $m\in\Z$, $n\in\N_+$ zachodzi
\[
 a^{m/n}=\sqrt[n]{a^m}>0,\qquad (a^{m/n})^n=a^m.
\]
Dla wykładników całkowitych nowa definicja jest zgodna z dotychczasową.
\end{twierdzenie}
\begin{proof}
Niech $u=(\sqrt[n]{a})^m$ i $v=(\sqrt[l]{a})^p$. Obie liczby są dodatnie. Stosując prawa potęg całkowitych z rozdziału \ref{ma1:ch:number-systems}, otrzymujemy
\[
 u^{nl}=( (\sqrt[n]{a})^n)^{ml}=a^{ml},
 \qquad
 v^{nl}=((\sqrt[l]{a})^l)^{pn}=a^{pn}.
\]
Równość ułamków oznacza $ml=pn$, więc $u^{nl}=v^{nl}$. Ścisły wzrost potęgi na liczbach dodatnich, z twierdzenia \ref{ma1:thm:root-order}, daje $u=v$.

Z praw potęg całkowitych mamy $(a^{m/n})^n=a^m$, a dodatniość $a^{m/n}$ i jednoznaczność nieujemnego pierwiastka dają $a^{m/n}=\sqrt[n]{a^m}$. Dla wykładnika całkowitego $m$ wybieramy zapis $m/1$. Ponieważ $\sqrt[1]{a}=a$, uzyskujemy zwykłą potęgę całkowitą.
\end{proof}

\begin{twierdzenie}[Prawa potęg wymiernych]
\label{ma1:thm:rational-power-laws}
Dla $a,b>0$ oraz $q,r\in\Q$ zachodzą
\[
\begin{aligned}
 a^{q+r}&=a^qa^r,&
 a^{-q}&=\frac1{a^q},&
 a^{q-r}&=\frac{a^q}{a^r},\\
 (ab)^q&=a^qb^q,&
 (a/b)^q&=\frac{a^q}{b^q},&
 (a^q)^r&=a^{qr}.
\end{aligned}
\]
Ponadto $a^0=1$, $a^1=a$ i $1^q=1$.
\end{twierdzenie}
\begin{proof}
Wszystkie występujące podstawy są dodatnie. Z twierdzenia \ref{ma1:thm:rational-power-welldefined} można wybrać wspólny mianownik: dla $q=m/n$, $r=p/l$ bierzemy $N=nl$, $M=ml$, $P=pn$. Kładąc $c=\sqrt[N]{a}$, mamy
\[
 a^{q+r}=c^{M+P}=c^Mc^P=a^qa^r.
\]
Zgodność z wykładnikami całkowitymi daje $a^0=1$ i $a^1=a$. Z prawa sumy wykładników mamy $a^qa^{-q}=1$, zatem $a^{-q}=1/a^q$. Stosując pierwsze prawo do $q$ i $-r$, otrzymujemy wzór na różnicę wykładników.

Dla $q=m/n$ z twierdzenia \ref{ma1:thm:root-laws} oraz praw potęg całkowitych wynika
\[
 (ab)^q=(\sqrt[n]{ab})^m
 =(\sqrt[n]{a}\sqrt[n]{b})^m=a^qb^q.
\]
Podobnie, wykorzystując wprost prawo pierwiastka ilorazu i prawo potęgi ilorazu, mamy
\[
 (a/b)^q
 =\left(\frac{\sqrt[n]{a}}{\sqrt[n]{b}}\right)^m
 =\frac{a^q}{b^q}.
\]
Ponieważ $\sqrt[n]{1}=1$, mamy $1^q=1$ również dla ujemnych $q$.

Dla ostatniej równości przyjmijmy $q=m/n$, $r=p/l$ oraz $w=\sqrt[nl]{a}>0$. Prawa pierwiastkowania i potęg naturalnych dają $(w^l)^n=a$, a więc $w^l=\sqrt[n]{a}$. Stąd $a^q=w^{lm}$. Ponieważ $(w^m)^l=w^{lm}=a^q$ i $w^m>0$, mamy $\sqrt[l]{a^q}=w^m$. W konsekwencji
\[
 (a^q)^r=(\sqrt[l]{a^q})^p=(w^m)^p=w^{mp}=a^{qr}.
\]
\end{proof}

\begin{twierdzenie}[Porządek potęg wymiernych]
\label{ma1:thm:rational-power-order}
Dla $0<a<b$ oraz $q\in\Q$ zachodzi
\[
 a^q<b^q\quad(q>0),\qquad a^q>b^q\quad(q<0),
 \qquad a^0=b^0=1.
\]
Dla $q,r\in\Q$ z $q<r$ mamy $a^q<a^r$, gdy $a>1$, oraz $a^q>a^r$, gdy $0<a<1$. Dla $a=1$ funkcja wykładnika jest stała.
\end{twierdzenie}
\begin{proof}
Zapiszmy $q=m/n$, $n>0$. Z twierdzenia \ref{ma1:thm:root-order} wynika $0<\sqrt[n]{a}<\sqrt[n]{b}$. Jeżeli $q>0$, to $m>0$, a porządek potęg całkowitych daje $(\sqrt[n]{a})^m<(\sqrt[n]{b})^m$. Jeśli $q<0$, to $m<0$ i ten sam wynik dla ujemnych wykładników odwraca nierówność. Dla $q=0$ obie wartości są jedynką.

Jeśli $q<r$, to $r-q>0$. Dla $a>1$ pierwsza część daje $a^{r-q}>1^{r-q}=1$. Zatem $a^r=a^qa^{r-q}>a^q$, ponieważ $a^q>0$. Dla $0<a<1$ mamy $a^{r-q}<1$ i $a^r<a^q$. Przypadek $a=1$ wynika z twierdzenia \ref{ma1:thm:rational-power-laws}.
\end{proof}

\begin{definicja}[Potęgi wymierne podstaw niedodatnich]
\label{ma1:def:rational-power-nonpositive}
Dla $q\in\Q$, $q>0$, określamy $0^q=0$. Zachowujemy konwencję $0^0=1$ dla ustalonego wykładnika całkowitego $0$; dla $q<0$ nie określamy $0^q$.

Dla $a<0$ i $q\in\Q$ dopuszczamy potęgę rzeczywistą $a^q$ wtedy, gdy $q$ ma zapis $m/n$ z $m\in\Z$ i nieparzystym $n\in\N_+$. Dla takiego zapisu określamy
\[
 a^q=(\sqrt[n]{a})^m.
\]
\end{definicja}
W przypadku podstawy zerowej i $q>0$ definicja zgadza się z $(\sqrt[n]{0})^m$, ponieważ każdy zapis $q=m/n$ z $n>0$ ma $m>0$. Przy $q=0$ wartość wynika z wcześniejszej konwencji potęg naturalnych, a nie z jakiegokolwiek twierdzenia o granicach.

\begin{twierdzenie}[Potęga podstawy ujemnej]
\label{ma1:thm:rational-power-negative}
Dla $a<0$ wartość $a^q$ nie zależy od wyboru zapisu $q=m/n$ o dodatnim nieparzystym mianowniku. W takim zapisie
\[
 a^q=(-1)^m|a|^q,\qquad (a^q)^n=a^m.
\]
Jeżeli zapis $m/n$ jest nieskracalny i ma parzysty mianownik, to równanie $x^n=a^m$ nie ma rozwiązań rzeczywistych i $a^q$ nie jest określone.
\end{twierdzenie}
\begin{proof}
Dla nieparzystego $n$ twierdzenie \ref{ma1:thm:root-equation} daje $\sqrt[n]{a}=-\sqrt[n]{|a|}$. Z praw potęg całkowitych dla podstaw niezerowych otrzymujemy
\[
 (\sqrt[n]{a})^m=(-1)^m(\sqrt[n]{|a|})^m=(-1)^m|a|^{m/n}.
\]
Jeżeli $m/n=p/l$ i $n,l$ są nieparzyste, to $ml=pn$. Iloczyn przez nieparzystą liczbę zachowuje parzystość, więc $m,p$ mają tę samą parzystość. Zatem $(-1)^m=(-1)^p$, a dodatnia potęga $|a|^{m/n}$ nie zależy od zapisu na mocy twierdzenia \ref{ma1:thm:rational-power-welldefined}. Wzór na $(a^q)^n$ wynika z prawa iterowania potęg całkowitych i definicji pierwiastka.

Jeżeli $m/n$ jest nieskracalny i $n$ jest parzyste, to $m$ jest nieparzyste, bo w przeciwnym razie można skrócić obie liczby przez $2$. Stąd $a^m<0$, podczas gdy $x^n\ge0$ dla każdego $x\in\R$. Ponadto nie istnieje zapis $m/n=p/l$ z nieparzystym $l$: wtedy $ml$ byłoby nieparzyste, a $pn$ parzyste, wbrew równości $ml=pn$.
\end{proof}
W szczególności nie należy podstawiać do wzoru z pierwiastkiem dowolnego zapisu ułamka przy ujemnej podstawie. Zapis o nieparzystym mianowniku jest konieczny; np. $1/3=2/6$, lecz $\sqrt[6]{-8}$ nie jest liczbą rzeczywistą. Ponadto nie wszystkie prawa potęg dodatniej podstawy zachowują się dla ujemnej podstawy nawet wtedy, gdy obie strony mają sens: dla $a=-1$ mamy
\[
 ((-1)^2)^{1/2}=1,\qquad (-1)^{2\cdot(1/2)}=-1.
\]
Pierwsza wartość jest nieujemnym pierwiastkiem kwadratowym z $1$, druga zwykłą potęgą całkowitą o wykładniku $1$.

\begin{twierdzenie}[Skończone sumy potęg wymiernych]
\label{ma1:thm:rational-power-sums}
Niech $s\in\N_+$, $c_1,\ldots,c_s\in\R$ i $q_1,\ldots,q_s\in\Q$. Wyrażenie
\[
 f(x)=\sum_{j=1}^s c_j x^{q_j}
\]
określa funkcję na wspólnej dziedzinie wszystkich potęg w sumie, która zawiera $(0,+\infty)$. Istnieją $N\in\N_+$, $K\in\N$ oraz wielomian $P$ nad $\R$ takie, że
\[
 f(x)=\frac{P(\sqrt[N]{x})}{(\sqrt[N]{x})^K}
 \qquad (x>0).
\]
\end{twierdzenie}
\begin{proof}
Dla każdego $j$ wybieramy zapis $q_j=m_j/n_j$, gdzie $m_j\in\Z$, $n_j\in\N_+$. Niech $N=n_1\cdots n_s$, a $M_j=m_j(N/n_j)\in\Z$. Wówczas $q_j=M_j/N$. Dla $x>0$ kładziemy $t=\sqrt[N]{x}>0$. Niezależność zapisu potęgi daje
\[
 f(x)=\sum_{j=1}^s c_j t^{M_j}.
\]
Wybieramy $K=\max(0,-M_1,\ldots,-M_s)\in\N$. Wszystkie liczby $M_j+K$ są naturalne, więc
\[
 P(t)=\sum_{j=1}^s c_j t^{M_j+K}
\]
jest wielomianem w sensie definicji \ref{ma1:def:polynomial-function}, po zgrupowaniu wyrazów o jednakowych wykładnikach. Ponieważ $t>0$, dzielenie przez $t^K$ jest dopuszczalne i daje żądaną równość.
\end{proof}
Zwykły wielomian w zmiennej $x$ jest szczególnym przypadkiem takiej sumy, gdy wszystkie wykładniki są liczbami naturalnymi. Ogólna skończona suma potęg wymiernych nie musi być wielomianem w $x$; dopiero odpowiednie podstawienie i ewentualne przemnożenie przez potęgę nowej zmiennej sprowadza ją do wielomianu. Powyższa reprezentacja jest udowodniona dla $x>0$ i nie zmienia dziedziny pierwotnego wyrażenia.
```
