# AM1-03 — robocze wielomiany i funkcje wymierne

Status: poza aktywnym skryptem, audyt naprawczy zakończony, 0/3 czystych audytów. Docelowo przed sekcją Własność Archimedesa, po twierdzeniu o kanonicznym zanurzeniu Q. Zależności: `chapters/pl/mathematical_analysis_i/03-ciala-uporzadkowane-i-zupelnosc.tex` — `8b1ba4a8c381830496a4160d107721c280bfcbf7`; `chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex` — `75488e7e0ab4f72fe260628ad1c234bcd0c36f78`; `chapters/pl/abstract_algebra/11-pierscienie-wielomianow-i-kryteria-nierozkladalnosci.tex` — `62eb6a239ddcae2958c10b923b50a30dcb528ecc`; `chapters/pl/abstract_algebra/19-ciala-ulamkow-i-konstrukcje-liczb.tex` — `344b191306257f7a3c4ced24d0ef561cbcae1ac4`. AA-11 pozostaje właścicielem ogólnej teorii wielomianów, AA-19 konstrukcji ciał ułamków. AM I otrzymuje elementarną konstrukcję i własności potrzebne w analizie oraz w istniejącym przykładzie Q(t). Nie integrować przed stabilizacją. Nie przyznano E3.

```latex
\section{Wielomiany i funkcje wymierne}
Z potęg o wykładnikach naturalnych, dodawania i mnożenia przez stałe otrzymujemy funkcje wielomianowe. Ilorazy takich funkcji prowadzą do funkcji wymiernych. Będziemy odróżniać zapis formalny od funkcji otrzymanej przez podstawianie wartości zmiennej.

\begin{definicja}[Wielomian formalny i funkcja wielomianowa]
\label{ma1:def:polynomial-function}
Niech $F$ będzie ciałem uporządkowanym. Wielomianem formalnym nad $F$ nazywamy rodzinę $(a_k)_{k\in\N}$ elementów $F$, w której tylko skończenie wiele współczynników jest niezerowych. Zapisujemy ją jako
\[
 P(t)=\sum_{k=0}^n a_k t^k,
\]
gdzie $n\in\N$ jest dowolnym indeksem, powyżej którego wszystkie współczynniki są zerowe, a $t$ oznacza formalną zmienną. Dwa wielomiany formalne są równe, gdy mają równe współczynniki przy każdym indeksie. Zbiór takich wielomianów oznaczamy $F[t]$. Istnienie indeksu $n$ wynika ze skończoności zbioru indeksów niezerowych współczynników; dla wielomianu zerowego można wybrać $n=0$. Liczbę $c\in F$ utożsamiamy w zapisie formalnym z wielomianem stałym o współczynniku $c$ przy indeksie $0$ i wszystkich pozostałych współczynnikach równych zeru. W szczególności $0$ oznacza wielomian zerowy, a $1$ wielomian stały o wartości $1$.

Jeśli $P$ nie jest wielomianem zerowym, jego stopniem $\deg P$ nazywamy największy indeks $k$, dla którego $a_k\ne0$, a $a_k$ nazywamy wówczas współczynnikiem wiodącym. Stopień wielomianu zerowego nie jest określony jako liczba naturalna; wszystkie dalsze twierdzenia odwołujące się do stopnia mają jawne założenie niezerowości.

Funkcją wielomianową zadaną przez $P$ nazywamy odwzorowanie $p\colon F\to F$ określone przez
\[
 p(x)=\sum_{k=0}^n a_k x^k\qquad (x\in F).
\]
\end{definicja}
Potęgi $x^k$ są określone dzięki konstrukcji z rozdziału \ref{ma1:ch:number-systems}, w szczególności $x^0=1$ dla każdego $x\in F$. Dołączenie zerowych współczynników na końcu sumy nie zmienia wartości funkcji, więc podstawianie jest dobrze określone. Zauważmy, że wyraz stały ma wartość $a_0$ także dla $x=0$.

\begin{twierdzenie}[Działania na wielomianach]
\label{ma1:thm:polynomial-arithmetic}
Niech $P(t)=\sum_{i=0}^m a_it^i$ i $Q(t)=\sum_{j=0}^n b_jt^j$ będą wielomianami nad $F$. Po uzupełnieniu rodzin współczynników zerami dodawanie i mnożenie określamy przez
\[
\begin{aligned}
 (P+Q)(t)&=\sum_{k=0}^{\max(m,n)}(a_k+b_k)t^k,\\
 (PQ)(t)&=\sum_{k=0}^{m+n}c_kt^k,\qquad
 c_k=\sum_{i=0}^k a_i b_{k-i}.
\end{aligned}
\]
Jeżeli $p,q$ oznaczają funkcje zadane przez $P,Q$, to funkcje zadane przez $P+Q$ i $PQ$ mają wartości odpowiednio $p(x)+q(x)$ i $p(x)q(x)$ dla każdego $x\in F$. Dla niezerowych $P,Q$ iloczyn $PQ$ jest niezerowy, jego stopień jest równy $\deg P+\deg Q$, a współczynnik wiodący jest iloczynem współczynników wiodących.
\end{twierdzenie}
\begin{proof}
Współczynniki o indeksach większych niż $\max(m,n)$ w sumie są zerowe. W iloczynie dla $k>m+n$ każdy składnik $a_i b_{k-i}$ jest zerowy, ponieważ albo $i>m$, albo $k-i>n$. Oba wzory zależą tylko od rodzin współczynników, a nie od wyboru końcowego indeksu zapisu. Wielomian przeciwny do $P$ ma współczynniki $-a_k$, ponieważ dodanie go do $P$ daje wszystkie współczynniki równe zeru. Różnicę $P-Q$ określamy jako $P+(-Q)$.

Dla każdego $x\in F$, przy $N=\max(m,n)$, mamy
\[
 p(x)+q(x)=\sum_{k=0}^N(a_kx^k+b_kx^k)=\sum_{k=0}^N(a_k+b_k)x^k.
\]
Funkcja zadana przez $-P$ ma wartość $-p(x)$, gdyż $\sum_{k=0}^m(-a_k)x^k=-\sum_{k=0}^m a_kx^k$. W konsekwencji funkcja zadana przez $P-Q$ ma wartość $p(x)-q(x)$. Dla iloczynu rozdzielność i prawo $x^i x^j=x^{i+j}$ dają
\[
 p(x)q(x)=\sum_{i=0}^m\sum_{j=0}^n a_i b_j x^{i+j}
 =\sum_{k=0}^{m+n}\left(\sum_{i=0}^k a_i b_{k-i}\right)x^k.
\]
Druga równość grupuje pary indeksów według ich sumy $k=i+j$; składniki spoza pierwotnych zakresów są zerowe.

Dla $P,Q\ne0$ wybieramy teraz $m=\deg P$ i $n=\deg Q$. W sumie określającej $c_{m+n}$ jedynym potencjalnie niezerowym składnikiem jest $a_m b_n$: jeśli $i<m$, to $m+n-i>n$, a jeśli $i>m$, to $a_i=0$. Mamy więc $c_{m+n}=a_m b_n\ne0$, ponieważ $F$ jest ciałem, a współczynniki wyższych rzędów są zerowe. To dowodzi ostatniej części twierdzenia.
\end{proof}
W ogólnej teorii algebraicznej powyższe działania czynią $F[t]$ pierścieniem przemiennym z jedynką. Pełny dowód jego własności algebraicznych znajduje się w rozdziale 11 skryptu Algebra abstrakcyjna, poświęconym pierścieniom wielomianów. W szczególności powyższa własność stopnia wykazuje, że $F[t]$ nie ma dzielników zera.

\begin{twierdzenie}[Liczba miejsc zerowych wielomianu]
\label{ma1:thm:polynomial-root-bound}
Niech $p$ będzie funkcją zadaną przez wielomian formalny $P$. Jeśli $P\ne0$ i $\deg P=n$, to $P$ ma co najwyżej $n$ różnych miejsc zerowych, czyli elementów $c\in F$ spełniających $p(c)=0$. W konsekwencji dla dowolnych $P,Q\in F[t]$ funkcje $p,q$ zadane przez te wielomiany są równe na $F$ wtedy i tylko wtedy, gdy $P=Q$ jako wielomiany formalne.
\end{twierdzenie}
\begin{proof}
Jeżeli $n=0$, funkcja jest stała i niezerowa, więc nie ma miejsc zerowych. Niech $n\ge1$ i załóżmy, że twierdzenie o liczbie miejsc zerowych jest prawdziwe dla niezerowych wielomianów stopnia $n-1$. Jeśli $P$ nie ma miejsca zerowego, teza zachodzi. W przeciwnym razie wybieramy $c\in F$ takie, że $p(c)=0$.

Dla $k\ge1$ mamy formalną tożsamość
\[
 t^k-c^k=(t-c)\sum_{j=0}^{k-1}t^{k-1-j}c^j.
\]
Po pomnożeniu sumy przez $t-c$ otrzymujemy różnicę
\[
 \sum_{j=0}^{k-1}t^{k-j}c^j-\sum_{j=1}^k t^{k-j}c^j=t^k-c^k.
\]
Składniki o indeksach $1,\ldots,k-1$ znoszą się parami; gdy $k=1$, nie ma składników pośrednich. Ponieważ $p(c)=0$, otrzymujemy
\[
 P(t)=P(t)-p(c)=(t-c)H(t),\qquad
 H(t)=\sum_{k=1}^n a_k\sum_{j=0}^{k-1}t^{k-1-j}c^j.
\]
Współczynnik przy $t^{n-1}$ w $H$ to $a_n\ne0$, pochodzący z $k=n$, $j=0$; wszystkie pozostałe wyrazy mają niższe wykładniki. Zatem $H$ ma stopień $n-1$.

Jeśli $d\in F$ jest miejscem zerowym $P$ różnym od $c$, to z twierdzenia \ref{ma1:thm:polynomial-arithmetic} mamy $0=p(d)=(d-c)h(d)$, gdzie $h$ jest funkcją zadaną przez $H$. Ponieważ $d-c\ne0$, otrzymujemy $h(d)=0$. Na mocy hipotezy indukcyjnej istnieje co najwyżej $n-1$ takich $d$, co wraz z $c$ daje co najwyżej $n$ miejsc zerowych. Indukcja kończy dowód oszacowania.

Równość formalnych współczynników pociąga równość wartości w każdym punkcie. Odwrotnie, jeśli $p=q$ na $F$, to $P-Q$ ma wartość zero w każdym punkcie $F$. Ciało $F$ zawiera nieskończenie wiele elementów na mocy twierdzenia \ref{ma1:thm:rational-embedding}. Gdyby $P-Q\ne0$, udowodnione oszacowanie ograniczałoby liczbę jego miejsc zerowych do jego skończonego stopnia. Stąd $P=Q$.
\end{proof}
Nie należy przenosić ostatniego wniosku na dowolne ciała skończone. W algebrze abstrakcyjnej rozróżnienie wielomianu formalnego i funkcji wielomianowej ma znaczenie także nad takimi ciałami.

\begin{definicja}[Funkcja wymierna]
\label{ma1:def:rational-function}
Niech $P,Q\in F[t]$, gdzie $Q\ne0$ jako wielomian formalny, a $p,q$ będą odpowiadającymi im funkcjami wielomianowymi. Wyrażenie $p/q$ określa funkcję wymierną
\[
 r\colon D_q\to F,\qquad r(x)=\frac{p(x)}{q(x)},
 \qquad D_q=\{x\in F:q(x)\ne0\}.
\]
\end{definicja}
Dziedzina $D_q$ jest największym podzbiorem $F$, na którym podany wzór ilorazowy ma sens. Twierdzenie \ref{ma1:thm:polynomial-root-bound} zapewnia, że poza $D_q$ znajduje się tylko skończenie wiele punktów. W szczególności $D_q$ jest niepusta.

\begin{twierdzenie}[Działania na funkcjach wymiernych]
\label{ma1:thm:rational-function-arithmetic}
Niech $r=p/q$ i $u=v/w$ będą funkcjami wymiernymi, zadanymi przez wielomiany $P,Q,V,W$ przy $Q,W\ne0$. Na wspólnej dziedzinie $D_q\cap D_w$ zachodzą
\[
 r+u=\frac{pw+vq}{qw},\qquad
 ru=\frac{pv}{qw}.
\]
Jeśli $V\ne0$, to na zbiorze $\{x\in D_q\cap D_w:v(x)\ne0\}$ zachodzi ponadto
\[
 \frac{r}{u}=\frac{pw}{qv}.
\]
Jeśli $V=0$, iloraz $r/u$ nie jest określony w żadnym punkcie wspólnej dziedziny.
\end{twierdzenie}
\begin{proof}
Dla $x\in D_q\cap D_w$ mamy $q(x)w(x)\ne0$, więc wzory na sumę i iloczyn są prawami działań w ciele $F$. Z twierdzenia \ref{ma1:thm:polynomial-arithmetic} liczniki i mianowniki po prawej stronie są funkcjami wielomianowymi, a $QW\ne0$. Jeżeli ponadto $v(x)\ne0$, to $u(x)\ne0$ i
\[
 \frac{p(x)/q(x)}{v(x)/w(x)}
 =\frac{p(x)w(x)}{q(x)v(x)}.
\]
Dla $V\ne0$ mamy $QV\ne0$, więc również ten wzór jest ilorazem funkcji wielomianowych z niezerowym formalnym mianownikiem. Jego naturalna dziedzina to $D_q\cap D_v$, gdzie $D_v=\{x\in F:v(x)\ne0\}$. Dziedzina pierwotnego ilorazu $r/u$ to $D_q\cap D_w\cap D_v$, a zatem może być mniejsza: wzór po przekształceniu musi być ograniczony do tej dziedziny, jeśli ma przedstawiać tę samą funkcję. Jeśli $V=0$, to $v(x)=0$ dla wszystkich $x\in F$, a zatem $u(x)=0$ dla każdego $x\in D_w$.
\end{proof}
Po przekształceniach algebraicznych dziedzina nowego wzoru może być większa od dziedziny pierwotnego wyrażenia. W szczególności skrócenie wspólnego czynnika w liczniku i mianowniku nie nadaje pierwotnej funkcji wartości w punktach, w których pierwotny mianownik znikał.

Na parach $(P,Q)$ wielomianów formalnych z $Q\ne0$ określamy relację równoważności $(P,Q)\sim(V,W)$ wtedy i tylko wtedy, gdy $PW=VQ$ w $F[t]$. Klasę pary oznaczamy $P/Q$. Ciało ułamków pierścienia $F[t]$, złożone z tych klas, oznaczamy $F(t)$. Jego konstrukcję i dowody praw ciała przeprowadzono w rozdziale 19 skryptu Algebra abstrakcyjna (ciała ułamków); hipoteza braku dzielników zera wynika tutaj z twierdzenia \ref{ma1:thm:polynomial-arithmetic}.

\begin{twierdzenie}[Równość formalnych ułamków i wartości funkcji]
\label{ma1:thm:rational-function-equality}
Niech $P,Q,V,W\in F[t]$, $Q,W\ne0$, a $p,q,v,w$ oznaczają odpowiednie funkcje wielomianowe. Równość $P/Q=V/W$ w $F(t)$ zachodzi wtedy i tylko wtedy, gdy
\[
 \frac{p(x)}{q(x)}=\frac{v(x)}{w(x)}
 \quad\text{dla każdego }x\in D_q\cap D_w.
\]
\end{twierdzenie}
\begin{proof}
Jeśli $PW=VQ$, to podstawiając $x\in D_q\cap D_w$ i dzieląc przez $q(x)w(x)\ne0$, otrzymujemy żądaną równość wartości.

Odwrotnie, równość wartości na wspólnej dziedzinie daje $p(x)w(x)-v(x)q(x)=0$ w każdym jej punkcie. Z twierdzenia \ref{ma1:thm:polynomial-root-bound} zbiory zer $q$ i $w$ są skończone, zatem $D_q\cap D_w$ jest nieskończony. Wielomian $PW-VQ$ ma więc nieskończenie wiele miejsc zerowych; to samo twierdzenie daje $PW-VQ=0$. Otrzymujemy równość formalnych ułamków.
\end{proof}
Równość elementów $F(t)$ nie wymaga równości dziedzin poszczególnych wzorów. Natomiast równość funkcji rozumianych jako odwzorowania wymaga także tej samej dziedziny. Rozróżnienie będzie ważne przy badaniu granic i ciągłości. W szczególności w dalszym przykładzie dotyczącym własności Archimedesa będziemy używać ciała formalnych ułamków $\Q(t)$, a nie zbioru funkcji z dowolnymi dziedzinami.
```

## Audyt naprawczy — 04.12.2026

Odczytano całą wersję d6497b6a5c8d1f5ff429fc59cfa3c5f85ac99026 i wymienione zależności AM1-01, AM1-03, AA-11, AA-19. Sprawdzono skończoność rodzin współczynników, niezależność zapisu, podstawianie, działania i współczynnik wiodący, indukcję liczby zer, równość funkcji wielomianowych, dziedziny funkcji wymiernych, działania i równość formalnych ułamków. Uzupełniono identyfikację stałych, istnienie skończonego końcowego indeksu, odejmowanie i jego zgodność z podstawianiem, rachunek teleskopowy, kwantyfikatory oraz jawną dziedzinę ilorazu po przekształceniu. Doprecyzowano formalne ułamki jako klasy równoważności i wskazano właściciela ogólnej konstrukcji algebraicznej. Nie zmieniono istniejącego przykładu niearchimedesowego. Nie dodano odrębnych przykładów. Licznik czystych audytów wynosi 0/3, ponieważ wykonano poprawki. CI i PDF odroczone do integracji.
