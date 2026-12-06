# AM1-01 — roboczy fragment: potęgi naturalne

Status: poza aktywnym skryptem; audyt naprawczy zakończony, licznik czystych audytów 0/3. Docelowe miejsce: po dowodzie `ma1:thm:nat-order`, przed sekcją Liczby całkowite. Zależność: `01-konstrukcja-systemow-liczbowych.tex`, blob `10e89b233c269782cb23e27ccee6aa451c85c8dd`. Nie importować do książki przed pełną stabilizacją. Nie przyznano E3.

```latex
\subsection{Potęgi o wykładnikach naturalnych}
Mnożenie pozwala skrócić zapis iloczynu, w którym wszystkie czynniki są równe. Aby także iloczyn bez czynników miał wartość zgodną z prawami mnożenia, przypiszemy mu element neutralny.

\begin{definicja}[Potęga naturalna]
\label{ma1:def:natural-power}
Dla każdego $a\in\N$ określamy potęgi rekurencyjnie:
\[
 a^0=1,\qquad a^{n+1}=a^n a\quad(n\in\N).
\]
Liczbę $a$ nazywamy podstawą, a liczbę $n\in\N$ wykładnikiem potęgi $a^n$.
\end{definicja}
Dla ustalonego $a$ twierdzenie o rekursji na $\N$, zastosowane do wartości początkowej $1$ i odwzorowania $u\mapsto ua$ zbioru $\N$ w siebie, zapewnia istnienie i jednoznaczność odwzorowania $n\mapsto a^n$. W szczególności $a^1=1a=a$. Dla $n\ge1$ liczba $a^n$ jest iloczynem $n$ czynników równych $a$: dla $n=1$ wynika to z poprzedniej równości, a dołączenie kolejnego czynnika daje dokładnie $a^{n+1}=a^na$. Indukcja uzasadnia tę interpretację. Definicja przyjmuje $0^0=1$ w znaczeniu potęgi o ustalonym wykładniku naturalnym zero. Nie jest to stwierdzenie o granicy potęg o zmiennych podstawach i wykładnikach.

\begin{twierdzenie}[Prawa potęg naturalnych]
\label{ma1:thm:natural-power-laws}
Dla $a,b,m,n\in\N$ zachodzą
\[
 a^{m+n}=a^ma^n,\qquad
 (a^m)^n=a^{mn},\qquad
 (ab)^n=a^nb^n.
\]
\end{twierdzenie}
\begin{proof}
Ustalamy $a,b,m$ i przeprowadzamy trzy osobne indukcje względem $n$. Korzystamy z twierdzenia \ref{ma1:thm:nat-laws}.

Dla pierwszej równości przy $n=0$ mamy $a^{m+0}=a^m=a^m a^0$. Jeżeli równość zachodzi dla $n$, to z łączności mnożenia i $m+(n+1)=(m+n)+1$ otrzymujemy
\[
 a^{m+(n+1)}=a^{m+n}a=(a^ma^n)a
 =a^m(a^na)=a^ma^{n+1}.
\]
Indukcja dowodzi pierwszej równości dla każdego $n$.

Dla drugiej równości przy $n=0$ mamy $(a^m)^0=1=a^{m\cdot0}$. Jeśli $(a^m)^n=a^{mn}$, to z definicji potęgi, udowodnionej pierwszej równości i rozdzielności mnożenia liczb naturalnych otrzymujemy
\[
 (a^m)^{n+1}=(a^m)^na^m
 =a^{mn}a^m=a^{mn+m}=a^{m(n+1)}.
\]
Indukcja dowodzi drugiej równości.

Dla trzeciej równości przy $n=0$ mamy $(ab)^0=1=a^0b^0$. Jeżeli $(ab)^n=a^nb^n$, to dzięki przemienności i łączności mnożenia
\[
 (ab)^{n+1}=(a^nb^n)(ab)
 =(a^na)(b^nb)=a^{n+1}b^{n+1}.
\]
To kończy trzecią indukcję.
\end{proof}
Dowody używają jedynie łącznego i przemiennego mnożenia z elementem neutralnym oraz działań na wykładnikach naturalnych. Dlatego ta sama definicja i te same prawa obowiązują dla podstaw w każdej później skonstruowanej strukturze z takim mnożeniem, w szczególności dla podstaw całkowitych, wymiernych i rzeczywistych. Istnienie potęg w każdej z tych struktur wynika z twierdzenia o rekursji zastosowanego do mnożenia przez ustaloną podstawę. Jeżeli odwzorowanie $j$ między dwiema takimi strukturami zachowuje mnożenie i ich elementy neutralne (oznaczane przez $1$), to zachowuje także potęgi naturalne: $j(a^0)=j(1)=1=j(a)^0$, a z $j(a^n)=j(a)^n$ wynika $j(a^{n+1})=j(a^na)=j(a)^nj(a)=j(a)^{n+1}$. Indukcja pokazuje zgodność potęg przy kolejnych zanurzeniach systemów liczbowych.

\begin{twierdzenie}[Potęgi naturalne a porządek]
\label{ma1:thm:natural-power-order}
Niech $a,b\in\N$. Dla każdego $n\in\N_+$ mamy $0^n=0$, a dla każdego $n\in\N$ mamy $1^n=1$. Jeśli $a>0$, to $a^n>0$ dla wszystkich $n\in\N$. Jeśli $a<b$, to $a^n<b^n$ dla każdego $n\in\N_+$. Jeśli $a>1$, to $a^m<a^n$ dla wszystkich $m,n\in\N$ takich, że $m<n$.
\end{twierdzenie}
\begin{proof}
Równości $0^1=0$ i $1^0=1$ są konsekwencją definicji. Kroki indukcyjne to $0^{n+1}=0^n0=0$ dla $n\ge1$ oraz $1^{n+1}=1^n1=1$ dla $n\ge0$. Dla $a>0$ mamy $a^0=1>0$, ponieważ $1=S(0)\ne0$ i $0+1=1$. Jeżeli $a^n>0$, to mnożąc $0<a^n$ przez $a>0$ na mocy twierdzenia \ref{ma1:thm:nat-order}, otrzymujemy $0=0a<a^na=a^{n+1}$. Indukcja daje dodatniość dla wszystkich wykładników naturalnych.

Niech $a<b$. Dla $n=1$ mamy $a^1=a<b=b^1$. Jeżeli $a^n<b^n$ dla $n\ge1$, to $b>0$. Gdy $a=0$, mamy $a^{n+1}=0<b^{n+1}$ z już udowodnionej dodatniości. Gdy $a>0$, mnożąc $a^n<b^n$ przez $a>0$, a $a<b$ przez $b^n>0$, otrzymujemy
\[
 a^{n+1}=a^na<b^na<b^nb=b^{n+1}.
\]
Indukcja daje ścisłą monotoniczność względem podstawy.

Dla $a>1$ i każdego $n\in\N$ mamy $a^n>0$. Mnożąc nierówność $1<a$ przez $a^n$, otrzymujemy $a^n<a^{n+1}$. Dla $m<n$ istnieje $k\in\N_+$ takie, że $n=m+k$ (z definicji porządku naturalnego). Stosując nierówność dla kolejnych wykładników $m,m+1,\ldots,m+k-1$ oraz przechodniość porządku, otrzymujemy $a^m<a^{m+k}=a^n$.
\end{proof}
Dla podstawy $0$ wartości potęg wynoszą kolejno $1,0,0,\ldots$, zatem ścisła monotoniczność względem wykładnika nie zachodzi. Przy wykładniku $0$ funkcja podstawy jest stała, więc także warunek $n>0$ w twierdzeniu jest istotny.
```

## Audyt naprawczy 04.12.2026

Pierwsza wersja dokumentu: `a7c81b6280c8bbef495c8d8f05f50b2d83e215e1`. Sprawdzono definicję i rekursję, trzy indukcje, przeniesienie praw między strukturami, zgodność z zanurzeniami, dodatniość, monotoniczność podstawy i wykładnika, przypadki 0 i 1. Uzupełniono interpretację iloczynu n czynników, jawne kwantyfikatory w twierdzeniu o porządku, dodatniość jedynki i iloczynu, domknięcie drugiej indukcji, formalny krok od kolejnych wykładników do dowolnych m<n i zakres odwzorowania j. Wyeliminowano przedwczesne użycie pojęcia ciągu. To audyt z poprawkami, nie czysty przebieg. Kolejne pełne 2+1 na niezmienionym fragmencie; nie przeniesiono żadnej treści do AM1-01.
