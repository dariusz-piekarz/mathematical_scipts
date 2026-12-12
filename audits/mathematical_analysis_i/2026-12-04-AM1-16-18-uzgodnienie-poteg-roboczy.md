# Uzgodnienie potęg rzeczywistych w AM1-16 i AM1-18 — projekt roboczy

04.12.2026. Kanoniczna konstrukcja: AM1-07, blob f9e23f4fff1c6f56e3aab607902115f3438ddfa3. Źródła do zmiany: AM1-16 71148250c7818c973c3aa7e3339f84df9fe31a61, AM1-18 929a97ca46be66c36d5de9a81933116c74678e13; AM1-25 5520fec511f6801011e06754d870c7452ae5be12 (wyłącznie odsyłacz). Zależności: AM1-06 f4719cef06416ff93dc5240b54610ffa682e562d; AM1-03 52c71bc1d79fafd7be79c27646a4bc2288466f76; AM1-15 5a5c2521cb77109af14e9040ab6ed9901525cc45. Nie zmieniono źródeł. Zachować trzy dotychczasowe etykiety, nie dodawać przykładów. Zachować konwencję 0^0=1 dla ustalonego wykładnika 0 i odrębne znaczenie symbolu nieoznaczonego.

## AM1-16

Zastąpić tekst od zdania „Potęgi o wykładnikach rzeczywistych skonstruujemy tutaj...” do końca dowodu ma1:lem:holder-powers poniższym blokiem. Pozostawić dotychczasową sekcję, definicję warunku Höldera i wszystkie przykłady.

```latex
W warunku H\"oldera wykorzystamy potęgi o wykładnikach rzeczywistych skonstruowane w definicji \ref{ma1:def:real-power-supremum}. Przypomnijmy ich własności potrzebne w tym rozdziale.

\begin{lemat}
\label{ma1:lem:holder-powers}
Dla $t>0$, $m\in\Z$, $m\ge0$, oraz $n\in\N_+$ mamy
$t^{m/n}=\sqrt[n]{t^m}$.
Jeżeli $0<\alpha\le1$ i $(q_j)$ jest ciągiem liczb wymiernych zbieżnym do $\alpha$, to dla $t>0$
\[
 t^{q_j}\longrightarrow t^\alpha>0.
\]
Funkcja $t\mapsto t^\alpha$ z wartością $0^\alpha=0$ jest niemalejąca i ciągła na $[0,+\infty)$.
\end{lemat}
\begin{proof}
Dla dodatniej podstawy potęga rzeczywista o wykładniku wymiernym jest zgodna z definicją \ref{ma1:def:rational-power}. Wartość $t^{m/n}$ jest dodatnia, a z prawa iterowania potęg \ref{ma1:cor:real-power-iteration} mamy
\[
 (t^{m/n})^n=t^m.
\]
Jednoznaczność nieujemnego pierwiastka w twierdzeniu \ref{ma1:thm:positive-root} daje pierwszą równość. Dodatniość potęgi rzeczywistej wynika z konstrukcji w definicji \ref{ma1:def:real-power-supremum}, a zbieżność dla dowolnego ciągu wymiernego z twierdzenia \ref{ma1:thm:real-power-rational-limits}.

Ponieważ $\alpha>0$, twierdzenie \ref{ma1:thm:real-power-order} daje ścisły wzrost funkcji $t\mapsto t^\alpha$ dla $t>0$. Jej wartość w zerze jest mniejsza od każdej wartości dla dodatniej podstawy, więc funkcja jest niemalejąca na całej dziedzinie.

Niech $t_j\ge0$ oraz $t_j\to t\ge0$. Dla $t>0$ od pewnego indeksu $t_j>0$, a ciąg wykładników stale równych $\alpha$ zbiega do $\alpha$. Twierdzenie \ref{ma1:thm:real-power-joint-limit} daje $t_j^\alpha\to t^\alpha$. Dla $t=0$ stosujemy twierdzenie \ref{ma1:thm:real-power-boundary-limits}, ponieważ wykładnik ma dodatnią granicę $\alpha$; otrzymujemy $t_j^\alpha\to0=0^\alpha$. Na mocy twierdzenia \ref{ma1:thm:continuity-sequential} funkcja jest ciągła w każdym punkcie swojej dziedziny.
\end{proof}
```

W przykładzie ma1:ex:uniform-no-holder zastąpić fragment od zdania „Dla dowolnego...” (po zdaniu o twierdzeniu Heinego–Cantora) do końca przykładu poniższym rachunkiem. Zachować etykietę i zakończenie środowiska:

```latex
Dla dowolnego $\alpha\in(0,1]$ z własności Archimedesa (twierdzenie \ref{ma1:thm:archimedean-equivalences}) wybieramy $m\in\N_+$ takie, że $1/m<\alpha$. Ponieważ $0<2^{-n^2}<1$ i $1/m<\alpha$, twierdzenie \ref{ma1:thm:real-power-order} daje
\[
 (2^{-n^2})^\alpha\le (2^{-n^2})^{1/m}
 =2^{-n^2/m}\le 2^{-n}\qquad(n\ge m).
\]
Równość wynika z prawa iterowania potęg \ref{ma1:cor:real-power-iteration}, a ostatnia nierówność z $-n^2/m\le -n$ i rosnącego charakteru potęg o podstawie $2$. Dla $n\ge\max\{m,2\}$ otrzymujemy oszacowanie ilorazu
\[
 \frac{|f(2^{-n^2})-f(0)|}{(2^{-n^2})^\alpha}
 \ge \frac{2^n}{n}
 \ge \frac{n-1}{2}.
\]
Ostatnie oszacowanie wynika z rozwinięcia iloczynu $n$ nawiasów $(1+1)$: składniki powstałe przez wybór drugiej jedynki z dokładnie dwóch nawiasów dają łącznie $n(n-1)/2$, ponieważ każda para różnych nawiasów występuje dokładnie raz; pozostałe składniki są dodatnie. Prawa strona jest nieograniczona, więc nie istnieje stała H\"oldera dla żadnego $\alpha\in(0,1]$.
```

## AM1-18

Zastąpić całą sekcję „Potęgi rzeczywiste” do początku sekcji sinus i cosinus poniższym blokiem. Definicję logarytmu dowolnej podstawy zachować pod dotychczasową etykietą ma1:def:real-powers, a twierdzenie ma1:thm:power-laws zachować z wcześniejszymi tezami, dodając jawne utożsamienie obu konstrukcji.

```latex
\section{Potęgi rzeczywiste i logarytmy o dowolnej podstawie}
Potęgi rzeczywiste określiliśmy już w definicji \ref{ma1:def:real-power-supremum}, niezależnie od funkcji wykładniczej. Teraz wykażemy, że można je wyrazić za pomocą funkcji $\exp$ i $\log$.

\begin{definicja}
\label{ma1:def:real-powers}
Dla $a>0$ oraz $x\in\R$ zapis $a^x$ oznacza potęgę z definicji \ref{ma1:def:real-power-supremum}; jej reprezentację za pomocą $\exp$ i $\log$ podaje następne twierdzenie.
Dla $a>0$, $a\ne1$, oraz $u>0$ definiujemy logarytm o podstawie $a$ wzorem
\[
 \log_a u=\frac{\log u}{\log a}.
\]
\end{definicja}
Ponieważ $\log$ jest ściśle rosnący i $\log1=0$, warunek $a\ne1$ zapewnia $\log a\ne0$.

\begin{twierdzenie}
\label{ma1:thm:power-laws}
Dla każdego $a>0$ oraz $x\in\R$ zachodzi
\[
 a^x=\exp(x\log a).
\]
W szczególności $e^x=\exp x$ dla każdego $x\in\R$.
Dla $a,b>0$ i $x,y\in\R$ zachodzą $a^{x+y}=a^xa^y$, $(ab)^x=a^xb^x$, $(a^x)^y=a^{xy}$ i $a^0=1$.
Funkcja $x\mapsto a^x$ jest ciągła; dla $a>1$ jest ściśle rosnąca, dla $0<a<1$ ściśle malejąca, a dla $a=1$ stała. Jeżeli $a\ne1$, jest bijekcją $\R\to(0,+\infty)$, której odwrotnością jest $\log_a$.
\end{twierdzenie}
\begin{proof}
Ustalmy $a>0$ i połóżmy $c=\log a$, zatem $\exp c=a$ na mocy twierdzenia \ref{ma1:thm:real-exp-log}.
Dla $m\in\Z$, $m\ge0$, z prawa dodawania argumentów funkcji $\exp$ (twierdzenie \ref{ma1:thm:exp-addition}) otrzymujemy indukcyjnie
\[
 \exp(mc)=a^m:
 \qquad \exp(0c)=1=a^0,
 \qquad \exp((m+1)c)=\exp(mc)\exp c=a^{m+1}.
\]
Dla $m<0$ liczba $-m$ jest dodatnią liczbą całkowitą i
\[
 \exp(mc)=\frac{1}{\exp((-m)c)}
 =\frac{1}{a^{-m}}=a^m.
\]
Dla $q=m/n\in\Q$, gdzie $m\in\Z$ i $n\in\N_+$, liczba $\exp(qc)$ jest dodatnia (argument $qc$ jest rzeczywisty). Z prawa dodawania argumentów, zastosowanego $n$ razy, otrzymujemy
\[
 (\exp(qc))^n=\exp(nqc)=\exp(mc)=a^m.
\]
Również $a^q>0$ oraz $(a^q)^n=a^m$ na mocy prawa iterowania potęg \ref{ma1:cor:real-power-iteration}. Jednoznaczność nieujemnego pierwiastka (twierdzenie \ref{ma1:thm:positive-root}) daje $\exp(qc)=a^q$.

Dla dowolnego $x\in\R$ wybieramy ciąg $(q_j)$ w $\Q$ zbieżny do $x$. Z twierdzenia \ref{ma1:thm:real-power-rational-limits} mamy $a^{q_j}\to a^x$, a z ciągłości $\exp$ i rachunku granic $\exp(q_jc)\to\exp(xc)$. Ponieważ dla każdego $j$ obie wartości są równe, jednoznaczność granicy daje $a^x=\exp(x\log a)$. W szczególności $\log e=1$, więc $e^x=\exp x$.

Prawa potęg przywołujemy z twierdzenia \ref{ma1:thm:real-power-algebra} i wniosku \ref{ma1:cor:real-power-iteration}; równość $a^0=1$ wynika z definicji \ref{ma1:def:real-power-supremum}. Monotoniczność i przypadek $a=1$ wynikają z twierdzenia \ref{ma1:thm:real-power-order}. Ciągłość funkcji wykładniczej o podstawie $a$ wynika z otrzymanej reprezentacji jako złożenia funkcji $x\mapsto x\log a$ i $\exp$, które są ciągłe.

Jeżeli $a\ne1$, to $\log a\ne0$. Dla każdego $x\in\R$ mamy $a^x>0$ i
\[
 \log_a(a^x)=\frac{\log(\exp(x\log a))}{\log a}=x.
\]
Z kolei dla każdego $u>0$ mamy
\[
 a^{\log_a u}=\exp((\log_a u)\log a)=\exp(\log u)=u.
\]
Obie tożsamości, wraz z dziedzinami funkcji, dowodzą bijektywności i identyfikują jej odwrotność.
\end{proof}
Dla podstawy zerowej zachowujemy ustalenia z AM1-07: $0^x=0$ dla $x>0$, $0^0=1$ dla ustalonego wykładnika $0$, a dla $x<0$ potęga zera nie jest określona. Wzór $a^x=\exp(x\log a)$ dotyczy wyłącznie podstaw dodatnich. Ciągłość funkcji $a\mapsto a^x$ na $[0,+\infty)$ dla ustalonego $x>0$ wynika z twierdzenia \ref{ma1:thm:real-power-joint-limit} przy $a>0$ i twierdzenia \ref{ma1:thm:real-power-boundary-limits} przy $a=0$, po zastosowaniu kryterium ciągłości \ref{ma1:thm:continuity-sequential}.
```

## AM1-25 — korekta celu odsyłacza

W dowodzie dotyczącym wypukłości funkcji potęgowej zamienić wyłącznie
`(definicja \ref{ma1:def:real-powers})` na `(twierdzenie \ref{ma1:thm:power-laws})`.
Zachować pozostały odsyłacz do praw potęgowania w nierówności Younga. W 36 aktywnych rozdziałach AM1 pozostałe użycia trzech etykiet są w AM1-16 (ciągłość przy zerze i przedłużanie funkcji Höldera) oraz w zastępowanym fragmencie AM1-18; oba zastosowania ciągłości pozostają poprawne.

## Kontrola przed audytem

- Zachowujemy trzy etykiety, korygując cel odsyłacza w AM1-25; holder-powers, real-powers, power-laws. Dawne dowody praw potęg pozostają w AM1-07, nie są odtwarzane.
- Nowy dowód tożsamości z exp przebiega dla całkowitych, wymiernych i dowolnych rzeczywistych wykładników, nie zakłada tożsamości z góry; obejmuje także a=1, x=0, x<0 i 0<a<1.
- Uzgadniamy konwencję dotyczącą 0^0 z AM1-03/07, nie rozszerzamy logarytmu na niedodatnie podstawy.
- Pierwszy audyt rozwojowy: wykryto konieczność korekty celu odsyłacza w AM1-25 i jawnego wyboru dodatniego m; doprecyzowano oszacowanie w istniejącym kontrprzykładzie. Licznik czystych audytów 0/3. Kontrola odsyłaczy między skryptami i regresji technicznej otwarta. CI, PDF, E3 otwarte.
