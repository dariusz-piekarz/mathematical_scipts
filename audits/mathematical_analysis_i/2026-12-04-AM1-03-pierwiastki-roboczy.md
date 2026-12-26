# AM1-03 — robocza konstrukcja pierwiastków

Status: poza aktywnym skryptem, audyt naprawczy zakończony, 0/3 czystych audytów. Zależności: `chapters/pl/mathematical_analysis_i/03-ciala-uporzadkowane-i-zupelnosc.tex` — `20dd1e184652006ff72411fa7d95bca49e55397b`; `chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex` — `75488e7e0ab4f72fe260628ad1c234bcd0c36f78`; `chapters/pl/mathematical_analysis_i/02-konstrukcja-liczb-rzeczywistych.tex` — `9af44491b9065eed4ae3ff6aef11358419137612`. Plan: zastąpić zakres od `\begin{lemat}[Oszacowanie przyrostu potęgi]` do (bez) `\begin{wniosek}[Gęstość liczb niewymiernych]` dokładnie zatwierdzonym blokiem. Zachowano ma1:lem:power-bound i ma1:thm:positive-root, pełny dotychczasowy dowód (jedynie lokalna zmienna e -> u dla uniknięcia kolizji z przyszłą liczbą Eulera) i identyfikację przekroju sqrt(2). Uzupełniono rozwiązania równania, dziedziny, odwrotność i prawa pierwiastków. Nie integrować przed stabilizacją. Nie przyznano E3.

```latex
\begin{lemat}[Oszacowanie przyrostu potęgi]
\label{ma1:lem:power-bound}
Niech $F$ będzie ciałem uporządkowanym, $n\in\N_+$, $M,x,y\in F$, $M>0$ oraz $0\le x\le y\le M$. Przyjmujemy konwencję $u^0=1_F$ dla wszystkich $u\in F$, również dla $u=0$. Wówczas
\[
 0\le y^n-x^n=(y-x)\sum_{k=0}^{n-1}y^{n-1-k}x^k
 \le nM^{n-1}(y-x).
\]
Jeżeli $x<y$, to $x^n<y^n$.
\end{lemat}
\begin{proof}
Po wymnożeniu otrzymujemy sumę $\sum_{k=0}^{n-1}(y^{n-k}x^k-y^{n-1-k}x^{k+1})$; wszystkie wyrazy poza $y^n$ i $-x^n$ znoszą się parami. Ponieważ $0\le x,y\le M$, mnożenie nierówności nieujemnych, stosowane indukcyjnie, daje $0\le y^{n-1-k}x^k\le M^{n-1-k}M^k=M^{n-1}$ dla każdego $0\le k<n$. Jeśli $x<y$, to $y>0$, więc pierwszy składnik $y^{n-1}$ jest dodatni (dla $n=1$ jest równy $1$). Iloczyn przez $y-x>0$ jest dodatni.
\end{proof}
\begin{twierdzenie}[Istnienie i jednoznaczność pierwiastka]
\label{ma1:thm:positive-root}
Niech $a\ge0$ będzie liczbą rzeczywistą, a $n\in\N_+$. Istnieje dokładnie jedna liczba rzeczywista $s\ge0$ taka, że $s^n=a$.
\end{twierdzenie}
\begin{proof}
Dla $a=0$ wystarczy $s=0$, a jednoznaczność wynika z dodatniości potęg liczb dodatnich. Niech $a>0$. Zbiór $E=\{x\in\R:x\ge0,\ x^n\le a\}$ zawiera zero i jest ograniczony z góry przez $M=1+a$: jeśli $x>M$, to $x>1$ i $x^{n-1}\ge1$ przez indukcję (także dla $n=1$), skąd $x^n\ge x>a$. Istnieje więc $s=\sup E$, przy czym $0\le s\le M$. Ponadto $s>0$, ponieważ $u=\min(1,a)/2>0$ spełnia $u\le1$, zatem $u^{n-1}\le1$ przez indukcję, a więc $u^n\le u\le a$. Mamy $u\in E$ i $s\ge u>0$.
Przyjmijmy $C=n(M+1)^{n-1}>0$. Jeśli $s^n<a$, wybieramy $0<h<\min(1,(a-s^n)/C)$, np. połowę tej dodatniej liczby. Z lematu \ref{ma1:lem:power-bound} dla $s+h\le M+1$ wynika
$(s+h)^n-s^n\le Ch<a-s^n$, a więc $s+h\in E$, sprzecznie z ograniczeniem górnym $s$.
Jeśli $s^n>a$, wybieramy $0<h<\min(s,(s^n-a)/C)$. Wtedy $s^n-(s-h)^n\le Ch<s^n-a$, zatem $(s-h)^n>a$. Ścisła monotoniczność potęgi na zbiorze nieujemnych liczb oznacza, że żaden $x\in E$ nie może spełniać $x\ge s-h$. Liczba $s-h$ jest więc ograniczeniem górnym $E$ mniejszym od $s$, sprzeczność. Pozostaje $s^n=a$. Jednoznaczność ponownie wynika ze ścisłej monotoniczności.
\end{proof}

\begin{twierdzenie}[Rozwiązania równania potęgowego]
\label{ma1:thm:root-equation}
Niech $n\in\N_+$ i $a\in\R$. Zbiór wszystkich rzeczywistych rozwiązań równania $x^n=a$ opisujemy następująco:
\begin{enumerate}[label=(\roman*)]
\item Jeśli $a=0$, jedynym rozwiązaniem jest $x=0$.
\item Jeśli $a>0$, niech $s$ będzie jedyną dodatnią liczbą z $s^n=a$. Dla $n$ nieparzystego jedynym rozwiązaniem jest $s$, a dla $n$ parzystego rozwiązaniami są dokładnie $s$ i $-s$.
\item Jeśli $a<0$ i $n$ jest parzyste, rozwiązań nie ma.
\item Jeśli $a<0$ i $n$ jest nieparzyste, jedynym rozwiązaniem jest $-s$, gdzie $s>0$ jest jedyną liczbą z $s^n=-a$.
\end{enumerate}
\end{twierdzenie}
\begin{proof}
Prawa potęg naturalnych oraz reguły znaku z rozdziału \ref{ma1:ch:number-systems} obowiązują w $\R$, ponieważ ich dowody wykorzystują tylko własności ciała uporządkowanego i arytmetykę wykładników. W szczególności dla $x\ne0$ mamy $x^n\ne0$, a dla $x<0$ mamy $x^n=(-1)^n(-x)^n$, gdzie $(-x)^n>0$.

Dla $a=0$ niezerowe rozwiązanie jest zatem niemożliwe, a $0^n=0$, gdyż $n\ge1$. Dla $a>0$ istnienie i jednoznaczność rozwiązania nieujemnego $s$ wynikają z twierdzenia \ref{ma1:thm:positive-root}; musi ono być dodatnie, bo $0^n=0$. Gdy $n$ jest nieparzyste, żadna ujemna liczba nie ma dodatniej $n$-tej potęgi. Gdy $n$ jest parzyste, dla $x<0$ równość $x^n=a$ jest równoważna $(-x)^n=a$. Jednoznaczność dodatniego rozwiązania daje $-x=s$, czyli $x=-s$, a podstawienie $(-s)^n=s^n=a$ potwierdza, że jest to rozwiązanie.

Dla $a<0$ i parzystego $n$ każda $n$-ta potęga jest nieujemna, więc rozwiązanie nie istnieje. Dla $a<0$ i nieparzystego $n$ każde rozwiązanie musi być ujemne, ponieważ potęgi nieujemnych liczb są nieujemne. Zatem równanie $x^n=a$ jest równoważne równaniu $(-x)^n=-a$ przy $-x>0$. Twierdzenie \ref{ma1:thm:positive-root} daje dokładnie jedno takie $-x=s$; liczba $x=-s$ spełnia $(-s)^n=-s^n=a$.
\end{proof}

\begin{definicja}[Pierwiastek rzeczywisty stopnia naturalnego]
\label{ma1:def:real-nth-root}
Dla $n\in\N_+$ określamy dziedzinę
\[
 D_n=
 \begin{cases}
 [0,+\infty),& n\text{ parzyste},\\
 \R,& n\text{ nieparzyste}.
 \end{cases}
\]
Dla $a\in D_n$ liczbą $\sqrt[n]{a}$ nazywamy jedyne rozwiązanie równania $x^n=a$ należące do $D_n$. W przypadku $n=2$ piszemy $\sqrt a$ zamiast $\sqrt[2]{a}$.
\end{definicja}
Twierdzenie \ref{ma1:thm:root-equation} zapewnia istnienie i jednoznaczność tej liczby. Dla stopnia parzystego wybieramy rozwiązanie nieujemne, nie zaś dowolne rozwiązanie równania. Dla stopnia nieparzystego wybór nie jest potrzebny, ponieważ rozwiązanie jest jedyne w całej $\R$. W szczególności $\sqrt[1]{a}=a$ dla $a\in\R$, ponieważ $a^1=a$, oraz $\sqrt[n]{0}=0$ i $\sqrt[n]{1}=1$, ponieważ $0^n=0$ i $1^n=1$ dla $n\ge1$, a dla nieparzystego $n$ mamy $\sqrt[n]{-a}=-\sqrt[n]{a}$ dla $a\in\R$: przeciwność pierwiastka spełnia równanie z prawą stroną $-a$ i korzystamy z jednoznaczności.

\begin{twierdzenie}[Monotoniczność i odwracanie potęg]
\label{ma1:thm:root-order}
Dla każdego $n\in\N_+$ funkcja $x\mapsto x^n$ jest bijekcją $D_n\to D_n$ i jest ściśle rosnąca na $D_n$. Funkcja $a\mapsto\sqrt[n]{a}$ jest jej ściśle rosnącą odwrotnością. Dla $x\in\R$ mamy
\[
 \sqrt[n]{x^n}=
 \begin{cases}
 |x|,& n\text{ parzyste},\\
 x,& n\text{ nieparzyste},
 \end{cases}
\]
a dla $a\in D_n$ zachodzi $(\sqrt[n]{a})^n=a$.
\end{twierdzenie}
\begin{proof}
Potęga przekształca $D_n$ w $D_n$, a bijektywność wynika z twierdzenia \ref{ma1:thm:root-equation}. Dla $0\le x<y$ ścisła nierówność $x^n<y^n$ wynika z lematu \ref{ma1:lem:power-bound}, na przykład dla $M=y$. Gdy $n$ jest nieparzyste oraz $x<y<0$, mamy $0<-y<-x$, więc $(-y)^n<(-x)^n$. Zmieniając znaki, dostajemy $x^n<y^n$. Jeżeli $x<0\le y$, mamy $x^n<0\le y^n$. To wyczerpuje przypadki w $D_n$.

Niech $a<b$ w $D_n$. Gdyby $\sqrt[n]{a}\ge\sqrt[n]{b}$, monotoniczność potęgi dawałaby $a\ge b$, co jest sprzecznością. Stąd $\sqrt[n]{a}<\sqrt[n]{b}$. Równość $(\sqrt[n]{a})^n=a$ wynika z definicji, a dla nieparzystego $n$ jedyne rozwiązanie równania $u^n=x^n$ to $u=x$. Dla parzystego $n$ mamy $|x|\ge0$ oraz $|x|^n=x^n$, zarówno dla $x\ge0$, jak i dla $x<0$ z prawa znaku. Jednoznaczność rozwiązania nieujemnego daje $\sqrt[n]{x^n}=|x|$.
\end{proof}

\begin{twierdzenie}[Prawa pierwiastkowania]
\label{ma1:thm:root-laws}
Dla $n\in\N_+$ i $a,b\in D_n$ zachodzą
\[
 \sqrt[n]{ab}=\sqrt[n]{a}\sqrt[n]{b},\qquad
 \sqrt[n]{a/b}=\frac{\sqrt[n]{a}}{\sqrt[n]{b}}\quad(b\ne0).
\]
Dla $a\in D_n$ i $k\in\Z$, przy czym $a\ne0$, jeżeli $k<0$, mamy
\[
 \sqrt[n]{a^k}=(\sqrt[n]{a})^k.
\]
Dla $m,n\in\N_+$ wyrażenia $\sqrt[m]{\sqrt[n]{a}}$ oraz $\sqrt[mn]{a}$ mają tę samą dziedzinę, równą $D_{mn}$, i na niej zachodzi
\[
 \sqrt[m]{\sqrt[n]{a}}=\sqrt[mn]{a}.
\]
\end{twierdzenie}
\begin{proof}
Zauważmy najpierw, że $D_n$ jest zamknięta na mnożenie oraz na dzielenie przez jej niezerowe elementy: dla parzystego $n$ oba argumenty są nieujemne, a mianownik ilorazu jest dodatni; dla nieparzystego $n$ mamy $D_n=\R$. Niech $u=\sqrt[n]{a}$ i $v=\sqrt[n]{b}$. Wówczas $uv\in D_n$, a z prawa potęgi iloczynu dla wykładników naturalnych (również przy zerowym czynniku)
\[
 (uv)^n=u^nv^n=ab.
\]
Jednoznaczność w $D_n$ daje pierwszy wzór. Dla $b\ne0$ mamy $v\ne0$, bo $v^n=b$. Ponadto $u/v\in D_n$ i z prawa potęgi ilorazu dla wykładnika naturalnego oraz niezerowego mianownika
\[
 (u/v)^n=u^n/v^n=a/b.
\]
Ponownie stosujemy jednoznaczność.

Dla $k\in\Z$ i dopuszczalnego $a$ liczby $u^k$ oraz $a^k$ są określone: jeżeli $k<0$, to $a\ne0$ i $u\ne0$. Gdy $n$ jest parzyste, potęgi o wykładnikach naturalnych nieujemnej podstawy są nieujemne, a potęgi o wykładnikach ujemnych dodatniej podstawy są dodatnie. Zatem $u^k,a^k\in D_n$; dla nieparzystego $n$ ten warunek jest automatyczny. Prawo iterowania potęg daje
\[
 (u^k)^n=u^{kn}=(u^n)^k=a^k.
\]
Przy $u=0$ stosujemy prawo potęg naturalnych, bo wtedy $k\ge0$. Jednoznaczność pierwiastka daje $\sqrt[n]{a^k}=u^k$.

Jeżeli $a\ge0$, to wewnętrzny pierwiastek jest nieujemny dla dowolnego $n$, a więc złożenie istnieje dla dowolnego $m$. Jeżeli $a<0$, to wewnętrzny pierwiastek istnieje dokładnie dla nieparzystego $n$ i jest ujemny. Zewnętrzny pierwiastek istnieje wówczas dokładnie dla nieparzystego $m$. Iloczyn $mn$ jest parzysty, jeśli co najmniej jeden czynnik jest parzysty (na przykład $m=2j$ daje $mn=2(jn)$). Jeśli oba są nieparzyste, to $m=2j+1$, $n=2k+1$ i $mn=2(2jk+j+k)+1$ jest nieparzyste. Zatem obie liczby $m,n$ są nieparzyste wtedy i tylko wtedy, gdy $mn$ jest nieparzyste. Stąd dziedzina złożenia jest równa $D_{mn}$.

Dla $a\in D_{mn}$ kładziemy $z=\sqrt[m]{\sqrt[n]{a}}$. Jeżeli $mn$ jest parzyste, to $a\ge0$, a więc $z\ge0$; dla $mn$ nieparzystego nie ma ograniczenia znaku $z$. W obu przypadkach $z\in D_{mn}$. Korzystając z praw potęg naturalnych, otrzymujemy
\[
 z^{mn}=(z^m)^n=(\sqrt[n]{a})^n=a.
\]
Jednoznaczność rozwiązania w $D_{mn}$ daje ostatnią równość.
\end{proof}
\begin{wniosek}[Porównanie pierwiastków różnych stopni]
\label{ma1:cor:root-degree-order}
Niech $m,n\in\N_+$, $m<n$. Dla $a>1$ mamy
\[
 1<\sqrt[n]{a}<\sqrt[m]{a}\le a,
\]
a dla $0<a<1$ mamy
\[
 a\le\sqrt[m]{a}<\sqrt[n]{a}<1.
\]
Dla $a=0$ lub $a=1$ wszystkie pierwiastki są równe $a$.
\end{wniosek}
\begin{proof}
Niech $v=\sqrt[n]{a}$. Z twierdzenia \ref{ma1:thm:root-order} i wartości pierwiastka w punktach $0$ i $1$ wynika, że dla $a>1$ mamy $v>1$, a dla $0<a<1$ mamy $0<v<1$. Jeśli $v>1$, to $v^m<v^n=a$, na mocy porządku potęg całkowitych z rozdziału \ref{ma1:ch:number-systems}. Stosując rosnącą funkcję pierwiastka stopnia $m$ do obu stron, otrzymujemy $v<\sqrt[m]{a}$, gdyż $v\ge0$. Dla $0<v<1$ mamy $v^m>v^n=a$, zatem $v>\sqrt[m]{a}$. Porównanie z $a$ wynika z tej samej argumentacji dla stopni $1$ oraz $m$ przy $m>1$; dla $m=1$ jest równością. Przypadki $a=0$ i $a=1$ wynikają z jednoznaczności pierwiastka.
\end{proof}

Dla $q\in\Q$, $q\ge0$, ścisła monotoniczność kwadratu daje $q<\sqrt2$ dokładnie wtedy, gdy $q^2<2$. Wszystkie ujemne $q$ także leżą poniżej $\sqrt2$. To identyfikuje przekrój z końca rozdziału \ref{ma1:ch:real-construction} jako liczbę $\sqrt2$.
```

## Audyt naprawczy — 04.12.2026

Odczytano wersję 7d5ad11c686a2058af5f1dc73e0877909bcabb3a oraz zależności wskazane w nagłówku. Sprawdzono dotychczasowe oszacowanie przyrostu potęgi, konstrukcję przez kres górny, oba przypadki sprzeczności dla s^n różnego od a i jednoznaczność. Zmienna lokalna u zastępuje e bez zmiany rachunku. Rozpatrzono wszystkie przypadki parzystości, znaku i stopnia 1, dziedziny pierwiastków i ich złożeń, monotoniczność, odwrotność i prawa działań, również przy zerowym argumencie i wykładniku ujemnym. Doprecyzowano uzasadnienia wartości szczególnych, zakres praw potęg przy zerowej podstawie i niezerowym mianowniku, dowód parzystości iloczynu stopni. Dodano porównanie pierwiastków różnych stopni jako własność przygotowującą potęgi wymierne. Zachowano identyfikację przekroju sqrt(2) i obie wcześniejsze etykiety. Wstępna kontrola wymagała uwzględnienia AM1-02 jako zależności ze względu na zachowany odsyłacz do konstrukcji R; po uwzględnieniu odsyłacz jest prawidłowy. Bez odrębnych nowych przykładów. Licznik czystych audytów 0/3, ponieważ wykonano poprawki. Nie integrowano, CI i PDF pozostają otwarte.
