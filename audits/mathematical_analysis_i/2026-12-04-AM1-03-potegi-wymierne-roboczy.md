# AM1-03 — robocze potęgi wymierne

Status: poza aktywnym skryptem, audyt naprawczy zakończony, 0/3 czystych audytów. Zależności: `chapters/pl/mathematical_analysis_i/03-ciala-uporzadkowane-i-zupelnosc.tex` — `61e71315144d515ce158bb6aec7cc4a348260968`; `chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex` — `75488e7e0ab4f72fe260628ad1c234bcd0c36f78`. Docelowe miejsce: po wniosku o gęstości niewymiernych, przed `\section{Jednoznaczność zupełnego ciała uporządkowanego}`. Zachowano konwencję 0^0 dla ustalonego wykładnika całkowitego; późniejsza definicja potęg rzeczywistych wymaga uzgodnienia z AM1-18. AM1-16 i AM1-18 pozostają na razie niezmienione; zastąpienie lokalnych konstrukcji nastąpi po przygotowaniu potęg rzeczywistych. Nie integrować przed stabilizacją. Nie przyznano E3.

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
Ponieważ $\sqrt[n]{1}=1$ i każda potęga całkowita jedynki jest jedynką, mamy $1^q=1$ również dla ujemnych $q$.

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
Dla $a>0$ i $q,r\in\Q$ z $q<r$ mamy $a^q<a^r$, gdy $a>1$, oraz $a^q>a^r$, gdy $0<a<1$. Dla $a=1$ funkcja wykładnika jest stała.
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
W przypadku podstawy zerowej i $q>0$ definicja zgadza się z $(\sqrt[n]{0})^m$, ponieważ każdy zapis $q=m/n$ z $n>0$ ma $m>0$. Przy $q=0$ wartość wynika z wcześniejszej konwencji potęg naturalnych, a nie z jakiegokolwiek twierdzenia o granicach. Dla $q>0$ i $0\le a<b$ zachodzi $a^q<b^q$: przy $a=0$ mamy $0^q=0<b^q$, a dla $a>0$ stosujemy twierdzenie \ref{ma1:thm:rational-power-order}. Dla $q=0$ obie wartości są równe $1$.

\begin{twierdzenie}[Potęga podstawy ujemnej]
\label{ma1:thm:rational-power-negative}
Dla $a<0$ i $q\in\Q$ mającego zapis o dodatnim nieparzystym mianowniku wartość $a^q$ nie zależy od wyboru takiego zapisu $q=m/n$. W takim zapisie
\[
 a^q=(-1)^m|a|^q,\qquad (a^q)^n=a^m.
\]
Jeżeli zapis $m/n$ z $n>0$ jest nieskracalny (licznik i mianownik nie mają wspólnego dzielnika większego od $1$) i ma parzysty mianownik, to równanie $x^n=a^m$ nie ma rozwiązań rzeczywistych i $a^q$ nie jest określone.
\end{twierdzenie}
\begin{proof}
Dla nieparzystego $n$ twierdzenie \ref{ma1:thm:root-equation} daje $\sqrt[n]{a}=-\sqrt[n]{|a|}$. Z praw potęg całkowitych dla podstaw niezerowych otrzymujemy
\[
 (\sqrt[n]{a})^m=(-1)^m(\sqrt[n]{|a|})^m=(-1)^m|a|^{m/n}.
\]
Jeżeli $m/n=p/l$ i $n,l$ są nieparzyste, to $ml=pn$. Iloczyn przez nieparzystą liczbę zachowuje parzystość: dla $l=2j+1$ mamy $(2k)l=2(kl)$ i $(2k+1)l=2(2kj+k+j)+1$ dla $j,k\in\Z$. Zatem z $ml=pn$ wynika, że $m,p$ mają tę samą parzystość. Stąd $(-1)^m=(-1)^p$, a dodatnia potęga $|a|^{m/n}$ nie zależy od zapisu na mocy twierdzenia \ref{ma1:thm:rational-power-welldefined}. Wzór na $(a^q)^n$ wynika z prawa iterowania potęg całkowitych i definicji pierwiastka. Dla całkowitego $q=m$ zapis $m/1$ daje $a^m=(\sqrt[1]{a})^m$, czyli dotychczasową potęgę całkowitą.

Każda liczba wymierna $q$ ma zapis nieskracalny z dodatnim mianownikiem. Istotnie, zbiór dodatnich mianowników wszystkich zapisów $q$ jest niepustym podzbiorem $\N_+$, zatem ma element najmniejszy $n$. Wybieramy $m\in\Z$ takie, że $q=m/n$. Gdyby liczby $m,n$ miały wspólny dzielnik całkowity $d>1$, to zapis $(m/d)/(n/d)$ miałby mniejszy dodatni mianownik, wbrew wyborowi $n$. Jeżeli w zapisie nieskracalnym $m/n$ mianownik $n$ jest parzysty, to $m$ jest nieparzyste, bo w przeciwnym razie można skrócić obie liczby przez $2$. Stąd $a^m<0$, podczas gdy $x^n\ge0$ dla każdego $x\in\R$. Ponadto nie istnieje zapis $m/n=p/l$ z nieparzystym $l$: wtedy $ml$ byłoby nieparzyste, a $pn$ parzyste, wbrew równości $ml=pn$.
\end{proof}
W szczególności nie należy podstawiać do wzoru z pierwiastkiem dowolnego zapisu ułamka przy ujemnej podstawie. Mimo że $1/3=2/6$, dla podstawy $-8$ mamy $(-8)^{1/3}=-2$, ponieważ $(-2)^3=-8$. Natomiast $\sqrt[6]{-8}$ nie istnieje w $\R$, a $\sqrt[6]{(-8)^2}=2$, ponieważ $2^6=64$ i wybieramy pierwiastek nieujemny. Wzór $a^{m/n}=\sqrt[n]{a^m}$ nie jest więc poprawny dla wszystkich reprezentacji przy $a<0$. Ponadto nie wszystkie prawa potęg dodatniej podstawy zachowują się dla ujemnej podstawy nawet wtedy, gdy obie strony mają sens: dla $a=-1$ mamy
\[
 ((-1)^2)^{1/2}=1,\qquad (-1)^{2\cdot(1/2)}=-1.
\]
Pierwsza wartość jest nieujemnym pierwiastkiem kwadratowym z $1$, druga zwykłą potęgą całkowitą o wykładniku $1$.

\begin{twierdzenie}[Prawa potęg przy nieparzystych mianownikach]
\label{ma1:thm:rational-power-odd-denominators}
Niech
\[
 S=\{m/n:m\in\Z,\ n\in\N_+,\ n\text{ nieparzyste}\}.
\]
Zbiór $S$ jest zamknięty na dodawanie, odejmowanie i mnożenie oraz zawiera $\Z$. Dla $a,b\in\R\setminus\{0\}$ i $q,r\in S$ zachodzą wszystkie sześć równości z twierdzenia \ref{ma1:thm:rational-power-laws}.
\end{twierdzenie}
\begin{proof}
Dla $q=m/n$, $r=p/l$ o nieparzystych dodatnich mianownikach liczby $q+r$, $q-r$ i $qr$ mają zapisy o mianowniku $nl$, który jest nieparzysty. Dla $m\in\Z$ zapis $m/1$ daje $m\in S$. Wszystkie potęgi niezerowych podstaw z wykładnikami w $S$ są niezerowe, ponieważ pierwiastek z niezerowej liczby jest niezerowy.

Wybieramy wspólny mianownik $N=nl$ oraz liczniki $M=ml$, $P=pn$. Dla dowolnego $a\ne0$ liczba $c=\sqrt[N]{a}$ istnieje i jest niezerowa. Niezależność zapisu (twierdzenia \ref{ma1:thm:rational-power-welldefined} i \ref{ma1:thm:rational-power-negative}) oraz prawa całkowite dają
\[
 a^{q+r}=c^{M+P}=c^Mc^P=a^qa^r.
\]
Z $a^0=1$ otrzymujemy $a^qa^{-q}=1$, a więc $a^{-q}=1/a^q$. Z prawa sumy wykładników zastosowanego do $q$ i $-r$ wynika wzór na $a^{q-r}$. Z twierdzenia \ref{ma1:thm:root-laws} dla nieparzystego stopnia $n$, w połączeniu z prawami potęg całkowitych, mamy
\[
 (ab)^q=(\sqrt[n]{a}\sqrt[n]{b})^m=a^qb^q,\qquad
 (a/b)^q=\left(\frac{\sqrt[n]{a}}{\sqrt[n]{b}}\right)^m=\frac{a^q}{b^q}.
\]
Dla iterowania kładziemy $w=\sqrt[nl]{a}\ne0$. Mamy $(w^l)^n=a$, a jednoznaczność pierwiastka nieparzystego stopnia daje $w^l=\sqrt[n]{a}$. Zatem $a^q=w^{lm}$. Ponieważ $(w^m)^l=a^q$, jednoznaczność pierwiastka nieparzystego stopnia $l$ daje $\sqrt[l]{a^q}=w^m$, niezależnie od znaku $w^m$. Wobec tego $(a^q)^r=(w^m)^p=w^{mp}=a^{qr}$.
\end{proof}
Dla podstawy zerowej nie przenosimy praw zawierających odwrotność zera. Przy $q,r\ge0$ prawo $0^{q+r}=0^q0^r$ zachodzi: jeśli $q=r=0$, obie strony są jedynką, a w przeciwnym razie co najmniej jeden czynnik jest zerem i $q+r>0$. Prawo $(0^q)^r=0^{qr}$ zachodzi dla $q,r\ge0$: przy $q=0$ obie strony są jedynką, przy $q>0$ i $r=0$ również, a przy $q,r>0$ obie są zerem. Dla nieujemnych podstaw prawo potęgi iloczynu zachodzi dla $q\ge0$: jeżeli obie podstawy są dodatnie, stosujemy wcześniejsze twierdzenie; jeżeli jedna jest zerem, dla $q>0$ obie strony są zerem, a dla $q=0$ jedynką. Prawo ilorazu dla podstawy nieujemnej i dodatniego mianownika obowiązuje dla $q\ge0$: dla dodatniego licznika stosujemy poprzedni wynik, dla zerowego licznika i $q>0$ obie strony są zerem, a dla $q=0$ jedynką.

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
Zwykły wielomian w zmiennej $x$ jest szczególnym przypadkiem takiej sumy, gdy wszystkie wykładniki są liczbami naturalnymi. Ogólna skończona suma potęg wymiernych nie musi być wielomianem w $x$. Istotnie, gdyby funkcja $x\mapsto x^{1/2}$ dla $x>0$ była zadana przez wielomian $P$, to $P(x)^2=x$ dla każdego $x>0$. Wielomian formalny $P(t)^2-t$ miałby nieskończenie wiele miejsc zerowych, więc na mocy twierdzenia \ref{ma1:thm:polynomial-root-bound} byłby zerowy. Wtedy $P\ne0$ i z twierdzenia \ref{ma1:thm:polynomial-arithmetic} wynikałoby $2\deg P=1$, co jest niemożliwe dla stopnia naturalnego. Dopiero odpowiednie podstawienie i ewentualne przemnożenie przez potęgę nowej zmiennej sprowadza ogólną sumę do wielomianu. Powyższa reprezentacja jest udowodniona dla $x>0$ i nie zmienia dziedziny pierwotnego wyrażenia.
```

## Audyt naprawczy — 04.12.2026

Odczytano całą wersję 18b98959e8f8c7b8f0c65e1b5e20a5121b896b9e oraz wskazane zależności AM1-01 i AM1-03. Sprawdzono dodatniość, niezależność reprezentacji przez potęgę nl, zgodność z wykładnikami całkowitymi, wszystkie sześć praw, porządek podstaw i wykładników, dziedziny podstaw niedodatnich, parzystość liczników, ograniczenie do nieparzystych mianowników oraz podstawienie w skończonych sumach potęg. Uściślono kwantyfikację a>0, przypadki 0 i 1, uzasadnienie parzystości, kontrprzykład dla zamiany reprezentacji przy ujemnej podstawie. Dodano twierdzenie o sześciu prawach dla wykładników o nieparzystych mianownikach i niezerowych podstawach oraz jawne przypadki dopuszczalnych praw dla zera. Nie rozszerzano bezwarunkowo prawa iterowania na wszystkie wykładniki przy podstawie ujemnej. Nie zmieniono AM1-16 ani AM1-18: uzgodnienie lokalnych definicji, w tym 0^0, jest odłożone do konstrukcji potęg rzeczywistych. Wymaga to kontroli przed końcowym odbiorem całego projektu. Licznik czystych audytów 0/3, ponieważ dokonano uzupełnień. Bez integracji, CI i PDF.

## Ponowny audyt naprawczy — 04.12.2026

Odczytano całą wersję 969563ed5918ea28ab4784944707bf445a200b05 i aktualne zależności 61e71315144d515ce158bb6aec7cc4a348260968 (AM1-03) oraz 75488e7e0ab4f72fe260628ad1c234bcd0c36f78 (AM1-01). Osiem jednostek: definicja potęgi dodatniej podstawy, niezależność zapisu (równość ml=pn i jednoznaczność dodatniego pierwiastka stopnia nl), sześć praw (w tym iterowanie przez pierwiastek stopnia nl bez założenia późniejszych praw), monotoniczność podstawy i wykładnika, definicja przy podstawach niedodatnich, znak i niezależność zapisu nieparzystego, zamknięcie S na działania i sześć praw przy nieparzystych mianownikach, skończone sumy potęg (wspólny mianownik N i K zapewniający nieujemne wykładniki). Sprawdzono kontrprzykłady (-8)^(1/3)=-2 i pierwiastek szóstego stopnia z 64 równy 2, oraz ((-1)^2)^(1/2)!=(-1)^1. Rachunki poprawne. Dwie luki w uzasadnieniu: istnienie zapisu nieskracalnego nie było wykazane lokalnie; stwierdzenie, że ogólna suma potęg wymiernych nie musi być wielomianem, nie miało dowodu. Dodano argument przez najmniejszy dodatni mianownik oraz krótki dowód dla sqrt(x) przez liczbę zer wielomianu i stopień iloczynu, wykorzystując już ustabilizowane twierdzenia AM1-03. Doprecyzowano kwantyfikację i zgodność ujemnej podstawy z potęgą całkowitą oraz usunięto dwie drobne niezręczności językowe. Nie dodano odrębnego środowiska przykładu. Kontrola statyczna: 8 unikatowych etykiet, 17 odsyłaczy rozwiązuje się do wcześniejszych deklaracji; zagnieżdżenie środowisk poprawne. Licznik czystych audytów pozostaje 0/3 z powodu zmian merytorycznych. Aktywny skrypt bez zmian; CI, PDF i E3 pozostają otwarte. Kolejny etap: pierwszy czysty audyt poprawionej wersji.
