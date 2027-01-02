# AM1-18 — funkcje hiperboliczne: projekt uzupełnień

04.12.2026. Źródło AM1-18: b1c33d6739937d958e04f1a72ea977122ab1818d. Zależności: AM1-03 52c71bc1d79fafd7be79c27646a4bc2288466f76, AM1-14 e2eb1166a58294d49782e5ca568f68ea33b01290, AM1-15 5a5c2521cb77109af14e9040ab6ed9901525cc45, AM1-17 4cd1bac718427e66e10bfd67dea13dc24f58d4da. AM1-20 (2390cd4ae30bb3a6fc18a35ab60379330c4c03e0) zawiera późniejsze pochodne wszystkich czterech funkcji i ich odwrotności, nie stanowi przesłanki konstrukcji. Nie zmieniano źródeł.

## Inwentaryzacja

Istnieją poprawne definicje przez exp, tożsamość kwadratów, wzory dodawania sinh i cosh, konstrukcja odwrotności arsinh, arcosh, artanh i arcoth oraz zasadnicze dowody monotoniczności i bijektywności. Nie dublować ich. Doprecyzować dobrze określoność ilorazów jeszcze przed ich użyciem, jawne przejścia algebraiczne, dziedziny wzorów dodawania tanh i coth, monotoniczność cosh na ujemnej półosi, granice funkcji na krańcach dziedzin i wybór właściwego pierwiastka w równaniach dla odwrotności. Dodać warunki odwracania ograniczenia cosh i jawne obrazy gałęzi coth. Nie dodawać przykładów, nowych etykiet ani rysunków. Nie używać pochodnych ani całek. Nie rozszerzać zakresu do funkcji zespolonych.

## A. Definicje i podstawowe prawa

Zastąpić treść definicji ma1:def:hyperbolic (zachować etykietę i środowisko) oraz następujący po niej akapit do początku wzorów dodawania sinh i cosh poniższym tekstem. Zachować istniejące wzory dodawania obu funkcji i ich uzasadnienie.

```latex
Dla $x\in\R$ przyjmujemy
\[
 \sinh x=\frac{\exp x-\exp(-x)}2,\qquad
 \cosh x=\frac{\exp x+\exp(-x)}2.
\]
Tangens hiperboliczny określamy wzorem
$\tanh x=\sinh x/\cosh x$ dla $x\in\R$, a cotangens hiperboliczny wzorem
$\coth x=\cosh x/\sinh x$ dla $x\in\R\setminus\{0\}$.
\end{definicja}
Z twierdzenia \ref{ma1:thm:real-exp-log} wynika $\exp x>0$ dla każdego $x\in\R$, więc $\cosh x>0$. Ponadto $\sinh x=0$ wtedy i tylko wtedy, gdy $\exp x=\exp(-x)$, co z iniektywności $\exp$ jest równoważne $x=0$. Oba ilorazy są zatem dobrze określone na podanych dziedzinach. Z definicji mamy $\sinh0=0$ i $\cosh0=1$.
Z prawa dodawania argumentów funkcji wykładniczej (twierdzenie \ref{ma1:thm:exp-addition}) otrzymujemy
\[
 \cosh^2x-\sinh^2x
 =\frac{(\exp x+\exp(-x))^2-(\exp x-\exp(-x))^2}{4}
 =\exp x\exp(-x)=1.
\]
Ponieważ $\cosh x>0$, wynika stąd $\cosh x=\sqrt{1+\sinh^2x}\ge1$, przy czym równość zachodzi dokładnie dla $x=0$. Dzieląc tożsamość przez $\cosh^2x$, otrzymujemy
\[
 1-\tanh^2x=\frac{1}{\cosh^2x}>0
 \qquad(x\in\R).
\]
Dla $x\ne0$ możemy również podzielić przez $\sinh^2x$, co daje
\[
 \coth^2x-1=\frac{1}{\sinh^2x}>0.
\]
Funkcja $\sinh$ jest nieparzysta, a $\cosh$ parzysta, co wynika z podstawienia $-x$ w definicjach. Zatem również $\tanh$ i $\coth$ są nieparzyste na swoich symetrycznych dziedzinach. Wszystkie cztery funkcje są ciągłe na swoich dziedzinach z twierdzenia \ref{ma1:thm:continuity-algebra} i ciągłości $\exp$: w ilorazach mianowniki są niezerowe.
Rozwijając iloczyny i grupując składniki według sum oraz różnic argumentów, otrzymujemy
```

Uwaga integracyjna: blok sam zawiera \end{definicja}; zastępuje fragment od „Dla $x\in\R$ przyjmujemy” do tekstu bezpośrednio przed \begin{align*} z wzorami dodawania. Nie pozostawiać drugiego \end{definicja}.

Po istniejącym uzasadnieniu wzorów dodawania sinh i cosh, a przed twierdzeniem ma1:thm:hyperbolic-inverse, dodać:

```latex
Dla $x,y\in\R$ mamy
\[
 \tanh(x+y)=
 \frac{\tanh x+\tanh y}{1+\tanh x\tanh y}.
\]
Istotnie, dzieląc wzory dodawania $\sinh(x+y)$ oraz $\cosh(x+y)$ przez dodatni iloczyn $\cosh x\cosh y$, otrzymujemy powyższy iloraz. Jego mianownik wynosi
$\cosh(x+y)/(\cosh x\cosh y)>0$.
Dla $x,y\in\R$ takich, że $x\ne0$, $y\ne0$ i $x+y\ne0$, mamy
\[
 \coth(x+y)=
 \frac{\coth x\coth y+1}{\coth x+\coth y}.
\]
Tym razem dzielimy odpowiednie wzory dodawania przez $\sinh x\sinh y\ne0$. Mianownik $\coth x+\coth y$ jest równy
$\sinh(x+y)/(\sinh x\sinh y)$, a więc nie jest zerem. Wzory dla różnic argumentów wynikają z zastąpienia $y$ przez $-y$ i nieparzystości $\tanh,\coth$; w przypadku $\coth$ wymagamy wówczas $x\ne0$, $y\ne0$ i $x-y\ne0$.
```

## B. Monotoniczność, obrazy i wzory odwrotności

W istniejącym dowodzie ma1:thm:hyperbolic-inverse zastąpić zdanie „Granice w nieskończonościach wynoszą odpowiednio ...” poniższym tekstem, zachowując sąsiednie zdania.

```latex
Dla $x\to+\infty$ mamy $\exp x\to+\infty$ i $\exp(-x)\to0$, a zatem $\sinh x\to+\infty$. Nieparzystość daje $\sinh x\to-\infty$ dla $x\to-\infty$.
```

W tym samym dowodzie zastąpić akapit zaczynający się „Mamy $\tanh x=...$” następującym blokiem:

```latex
Mnożąc licznik i mianownik wzoru na $\tanh x$ przez $\exp x$, otrzymujemy
\[
 \tanh x=\frac{\exp(2x)-1}{\exp(2x)+1}.
\]
Funkcja $t\mapsto(t-1)/(t+1)=1-2/(t+1)$ jest ściśle rosnąca dla $t>0$. Jej wartości należą do $(-1,1)$, ponieważ $0<2/(t+1)<2$. Dla każdego $y\in(-1,1)$ równanie $y=(t-1)/(t+1)$ jest równoważne $t=(1+y)/(1-y)>0$. Funkcja $x\mapsto\exp(2x)$ jest ściśle rosnącą bijekcją z $\R$ na $(0,+\infty)$, więc $\tanh$ jest ściśle rosnącą bijekcją z $\R$ na $(-1,1)$. Rozwiązując $\exp(2x)=(1+y)/(1-y)$ za pomocą logarytmu, otrzymujemy wzór dla $\operatorname{artanh}y$.
```

W dowodzie tego samego twierdzenia zastąpić ostatni akapit rozpoczynający się „Podstawmy $t=\exp x>0$...” poniższym tekstem:

```latex
Podstawmy $t=\exp x>0$ w równaniu $\sinh x=y$. Na mocy prawa wykładniczego $\exp(-x)=1/t$. Równanie jest więc równoważne
\[
 t-\frac1t=2y
 \quad\Longleftrightarrow\quad
 t^2-2yt-1=0
 \quad\Longleftrightarrow\quad
 (t-y)^2=y^2+1.
\]
Ponieważ $\sqrt{y^2+1}>|y|$, rozwiązanie $y+\sqrt{y^2+1}$ jest dodatnie, a $y-\sqrt{y^2+1}$ jest ujemne. Jedynym dopuszczalnym rozwiązaniem dla $t$ jest więc $t=y+\sqrt{y^2+1}$; jego logarytm daje $\operatorname{arsinh}y$.

Dla $\cosh x=y$ przy $x\ge0$ i $y\ge1$ mamy $t=\exp x\ge1$. Równanie przyjmuje postać
\[
 t+\frac1t=2y
 \quad\Longleftrightarrow\quad
 (t-y)^2=y^2-1.
\]
Dla $y=1$ jedynym rozwiązaniem jest $t=1$. Dla $y>1$ liczba $t_+=y+\sqrt{y^2-1}$ jest większa od $1$, a drugi pierwiastek $t_-=y-\sqrt{y^2-1}$ spełnia $t_+t_-=1$. Zatem $0<t_-<1$ i tylko $t_+$ należy do obrazu $\exp$ ograniczonej do $[0,+\infty)$. W obu przypadkach otrzymujemy wzór $\operatorname{arcosh}y=\log(y+\sqrt{y^2-1})$. Wszystkie przejścia w równaniach były odwracalne dla dopuszczalnych wartości $t$. Ciągłość i ścisły wzrost trzech odwrotności wynikają z twierdzenia \ref{ma1:thm:strict-monotone-inverse}, zastosowanego do odpowiednich przedziałów podstawowych.
```

## C. Cotangens hiperboliczny

Zastąpić istniejący dowód ma1:cor:hyperbolic-cotangent (wyłącznie treść środowiska proof):

```latex
Na dziedzinie $\coth$ mamy $\coth x=1/\tanh x$. Z twierdzenia \ref{ma1:thm:hyperbolic-inverse} oraz $\tanh0=0$ wynika, że ograniczenia $\tanh$ do $(-\infty,0)$ i $(0,+\infty)$ są ściśle rosnącymi bijekcjami odpowiednio na $(-1,0)$ i $(0,1)$. Funkcja $t\mapsto1/t$ jest ściśle malejąca na każdym z przedziałów $(-\infty,0)$ i $(0,+\infty)$: dla $s<t$ o tym samym znaku mamy $1/s-1/t=(t-s)/(st)>0$. Przekształca ona $(-1,0)$ bijektywnie na $(-\infty,-1)$, a $(0,1)$ bijektywnie na $(1,+\infty)$, co można sprawdzić, stosując odwrotność ponownie. Zatem $\coth$ jest ściśle malejąca na każdej z dwóch gałęzi i ma rozłączne obrazy tych gałęzi, więc jest bijekcją na $(-\infty,-1)\cup(1,+\infty)$.

Dla $|y|>1$ mamy $0<|1/y|<1$. Równanie $\coth x=y$ jest równoważne $\tanh x=1/y$, a jego jedyne rozwiązanie to $x=\operatorname{artanh}(1/y)\ne0$. Po podstawieniu wzoru z twierdzenia \ref{ma1:thm:hyperbolic-inverse} otrzymujemy
\[
 \operatorname{arcoth}y=\frac12\log\frac{1+1/y}{1-1/y}
 =\frac12\log\frac{y+1}{y-1}.
\]
Iloraz pod logarytmem jest dodatni: dla $y>1$ licznik i mianownik są dodatnie, a dla $y<-1$ oba są ujemne. Ciągłość odwrotności wynika z ciągłości złożenia $\operatorname{artanh}$ z funkcją $y\mapsto1/y$ na podanej dziedzinie. Ścisłe malenie na każdej gałęzi wynika również z twierdzenia \ref{ma1:thm:strict-monotone-inverse}.
```

## D. Granice i zakresy odwracania

Po końcu dowodu ma1:cor:hyperbolic-cotangent, przed sekcją Podstawowe granice, dodać:

```latex
Parzystość $\cosh$ i twierdzenie \ref{ma1:thm:hyperbolic-inverse} dają ścisłe malenie tej funkcji na $(-\infty,0]$, ścisły wzrost na $[0,+\infty)$ oraz obraz $[1,+\infty)$. Z tożsamości $\cosh^2x=1+\sinh^2x$ i dodatniości $\cosh x$ mamy $\cosh x\ge|\sinh x|$. Z tej nierówności i granic $\sinh$ otrzymujemy
\[
 \lim_{x\to-\infty}\cosh x
 =\lim_{x\to+\infty}\cosh x=+\infty.
\]
Ze wzoru $\tanh x=1-2/(\exp(2x)+1)$ wynikają granice
\[
 \lim_{x\to-\infty}\tanh x=-1,\qquad
 \lim_{x\to+\infty}\tanh x=1.
\]
Ponieważ $\coth x=1/\tanh x$ dla $x\ne0$, mamy również
\[
 \lim_{x\to-\infty}\coth x=-1,\qquad
 \lim_{x\to+\infty}\coth x=1.
\]
Przy $x\to0^+$ funkcja $\tanh x$ przyjmuje wartości dodatnie i dąży do zera przez ciągłość. Dla dowolnego $M>0$ z ciągłości $\tanh$ w zerze wybieramy $\delta>0$ takie, że dla $0<x<\delta$ mamy $0<\tanh x<1/M$, więc $\coth x>M$. Nieparzystość daje drugą granicę:
\[
 \lim_{x\to0^+}\coth x=+\infty,\qquad
 \lim_{x\to0^-}\coth x=-\infty.
\]

Wprowadzone funkcje odwrotne mają następujące dokładne dziedziny i obrazy:
\[
\begin{aligned}
 \operatorname{arsinh}&:\R\to\R,\\
 \operatorname{arcosh}&:[1,+\infty)\to[0,+\infty),\\
 \operatorname{artanh}&:(-1,1)\to\R,\\
 \operatorname{arcoth}&:\{y\in\R:|y|>1\}\to\R\setminus\{0\}.
\end{aligned}
\]
W szczególności $\operatorname{arcosh}$ jest odwrotnością ograniczenia $\cosh$ do $[0,+\infty)$, a nie funkcji $\cosh$ na całej $\R$. Dla dowolnego $x\in\R$ mamy $\cosh x=\cosh|x|$, więc
$\operatorname{arcosh}(\cosh x)=|x|$.
Z kolei $\cosh(\operatorname{arcosh}y)=y$ dla $y\ge1$. Pozostałe trzy funkcje odwracają odpowiednio $\sinh$, $\tanh$ i $\coth$ na ich całych dziedzinach, co wynika z wykazanych bijekcji.
```

## Odbiór

Audyt rozwojowy: poprawiono składnię nazw ilorazów, kwantyfikację granicy cotangensa przy zerze, uzasadnienie nierówności cosh >= |sinh| i sformułowanie o ograniczeniu cosinusa hiperbolicznego. Licznik czystych audytów 0/3. Sprawdzić znak każdego pierwiastka, obrazy i monotoniczność oddzielnych gałęzi coth, nieujemność i dodatniość argumentów logarytmów, warunki dzielenia w każdym wzorze oraz zgodność wszystkich odsyłaczy. Sprawdzić dokładne kotwice i zachowanie wszystkich 19 etykiet. Nie uznawać pełnego audytu rozdziału ani E3; CI i PDF otwarte.
