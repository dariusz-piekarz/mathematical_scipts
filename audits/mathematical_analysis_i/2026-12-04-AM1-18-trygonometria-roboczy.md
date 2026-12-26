# AM1-18 — kontrola kompletności konstrukcji trygonometrycznej i projekt uzupełnień

04.12.2026. Źródło AM1-18: 8749bddaa06a6c246ab44830b927c257842ea74f. Zależności: AM1-03 52c71bc1d79fafd7be79c27646a4bc2288466f76; AM1-05 8c2905ea778667102e05d6b495d4121963db1c7a; AM1-09 0de7598057b0960d890adb992c9e89a0ff059858; AM1-10 cb3d4e8d8342734407ff41be85baca9f403d83ae; AM1-11 0ed2e9cbbddcc2f22c84daad4eeb70a18f747ab6; AM1-15 5a5c2521cb77109af14e9040ab6ed9901525cc45; AM1-17 4cd1bac718427e66e10bfd67dea13dc24f58d4da. Zastosowania różniczkowe w AM1-20 (2390cd4ae30bb3a6fc18a35ab60379330c4c03e0) nie stanowią przesłanek konstrukcji.

## Wynik inwentaryzacji

- Sinus i cosinus z szeregów, wzór Eulera, ciągłość, parzystość, wzory dodawania, tożsamość kwadratów i wzory podwojenia: istnieją. Nie powtarzać dowodów. Uściślić rozdzielenie szeregu na dwa szeregi i jawny odsyłacz do wcześniejszego wyniku.
- Liczba pi: konstrukcja przez najmniejsze dodatnie zero cosinusa jest niekołowa. Zbieżność bezwzględna zapewnia znikanie modułów wyrazów, a kryterium Leibniza na odpowiednim ogonie daje znak cos(2) i sinusa na (0,2]. Dowody istnienia najmniejszego zera, wartości w pi/2 i pi, okresowości oraz najmniejszego okresu sinusa i cosinusa już istnieją. Dodać tylko odsyłacze oraz jawny dolny szacunek sinusa.
- Monotoniczność podstawowych ograniczeń sinusa i cosinusa jest udowodniona. Brakuje jawnego przejścia do wszystkich przedziałów monotoniczności przez przesunięcia.
- Tangens i cotangens: dziedziny, okres pi, ciągłość, bijekcje na przedziałach podstawowych i ich odwrotności już są. Brakuje dowodu minimalności okresu pi, pełnych przedziałów monotoniczności i jawnych granic jednostronnych przy wszystkich biegunach. Wzory dodawania dla ilorazów nie są zapisane z warunkami dziedziny.
- Funkcje cyklometryczne: istnienie i ciągłość wszystkich czterech ustalono poprawnie; dopisać dokładne przeciwdziedziny ograniczeń, monotoniczność arctan i arccot oraz zakres odwracania funkcji, aby nie sugerować globalnej tożsamości arcsin(sin t)=t.
- Postać trygonometryczna liczby zespolonej, de Moivre i pierwiastki n-tego stopnia istnieją w AM1-18; AM1-05 świadomie odkłada liczbowy argument do tego miejsca. Nie przenosić i nie powielać tych dowodów.
- Nie rozstrzygamy tutaj geometrycznej identyfikacji liczby pi przez długość okręgu ani miary kąta przez długość łuku (wymaga odrębnych pojęć). Nie dodajemy przykładów, rysunków ani nowych etykiet. Projekt przed 2+1, CI i PDF otwarte.

## A. Uściślenie istniejącego wywodu po definicji ma1:def:trig-series

Zastąpić pierwsze dwa zdania akapitu zaczynającego się „Bezwzględna zbieżność wynika...” poniższym tekstem. Resztę akapitu (ciągłość i parzystość) pozostawić.

```latex
Dla $t\in\R$ i $N\ge0$ zachodzą oszacowania
\[
 \sum_{k=0}^N\frac{|t|^{2k}}{(2k)!}
 \le\sum_{n=0}^{2N+1}\frac{|t|^n}{n!}\le\exp(|t|),
 \qquad
 \sum_{k=0}^N\frac{|t|^{2k+1}}{(2k+1)!}
 \le\exp(|t|).
\]
Oba ciągi sum częściowych modułów są niemalejące i ograniczone z góry. Z twierdzenia \ref{ma1:thm:positive-series} (po przeindeksowaniu od zera) wynika bezwzględna zbieżność obu szeregów. Dla $N\ge0$ mamy
\[
 \sum_{n=0}^{2N+1}\frac{(it)^n}{n!}
 =\sum_{k=0}^{N}\frac{(-1)^kt^{2k}}{(2k)!}
 +i\sum_{k=0}^{N}\frac{(-1)^kt^{2k+1}}{(2k+1)!},
\]
ponieważ $i^{2k}=(-1)^k$ i $i^{2k+1}=i(-1)^k$. Przechodząc do granicy po obu stronach, otrzymujemy wzór Eulera $\exp(it)=\cos t+i\sin t$.
```

W dowodzie ma1:thm:pi-construction zamienić zdanie „Z oszacowania reszty otrzymujemy...” na tekst:

```latex
Moduły wyrazów dążą do zera z bezwzględnej zbieżności. Stosując kryterium Leibniza \ref{ma1:thm:leibniz-series} do ogona rozpoczynającego się od wyrazu o indeksie $n=3$ (po zmianie jego znaku), otrzymujemy, że suma tego ogona jest niedodatnia. Zatem $\cos2\le1-2+2/3=-1/3$.
```

Zastąpić zdanie „Stąd $\sin t\ge t-t^3/6>0$.” tekstem:

```latex
Moduły tych wyrazów dążą do zera, więc z kryterium Leibniza \ref{ma1:thm:leibniz-series} suma szeregu jest nie mniejsza od sumy jego dwóch pierwszych wyrazów. Ponieważ $t^2\le4$, otrzymujemy
\[
 \sin t\ge t-\frac{t^3}{6}
 =t\left(1-\frac{t^2}{6}\right)\ge\frac{t}{3}>0.
\]
```

## B. Monotoniczność na wszystkich przedziałach

Bezpośrednio po dowodzie ma1:thm:trig-monotonicity, przed istniejącym rysunkiem, dodać akapit:

```latex
Z twierdzenia \ref{ma1:thm:trig-monotonicity} oraz wzorów dodawania otrzymujemy pełny opis monotoniczności. Dla każdego $k\in\Z$ sinus jest ściśle rosnący na
$[-\pi/2+2k\pi,\pi/2+2k\pi]$ i ściśle malejący na
$[\pi/2+2k\pi,3\pi/2+2k\pi]$.
Cosinus jest ściśle malejący na $[2k\pi,(2k+1)\pi]$
i ściśle rosnący na $[(2k+1)\pi,(2k+2)\pi]$.
Istotnie, przesunięcie argumentu o $2k\pi$ zachowuje wartość funkcji, więc zachowuje także kierunek monotoniczności na przesuniętym przedziale. Przesunięcie argumentu o $\pi$ zmienia znak wartości obu funkcji, ponieważ $\cos\pi=-1$ oraz $\sin\pi=0$; odwraca zatem kierunek monotoniczności. Na każdym z wymienionych przedziałów obraz jest równy $[-1,1]$, gdyż taki jest obraz przedziału podstawowego i pozostaje on niezmieniony po zmianie znaku wartości.
```

## C. Ilorazy i odwrotności

W pierwszym akapicie o dziedzinach tangensa i cotangensa zastąpić zdanie „Są ciągłe na swoich dziedzinach i mają okres $\pi$.” zdaniem „Są ciągłe na swoich dziedzinach na mocy twierdzenia \ref{ma1:thm:continuity-algebra}, ponieważ mianowniki nie zerują się w tych dziedzinach.” Przed twierdzeniem ma1:thm:tan-inverse dodać poniższy blok:

```latex
Z parzystości cosinusa i nieparzystości sinusa wynika, że tangens i cotangens są nieparzyste. Ich dziedziny są symetryczne względem zera. Dla funkcji $f:D\to\R$ okresem nazywamy liczbę $T$, dla której $D+T=D$ i $f(t+T)=f(t)$ dla każdego $t\in D$, gdzie $D+T=\{t+T:t\in D\}$. Przesunięcie argumentu o $\pi$ zachowuje obie dziedziny i zmienia znaki licznika i mianownika każdego ilorazu, więc $\pi$ jest okresem obu funkcji. Jest to ich najmniejszy dodatni okres. Istotnie, jeżeli $T>0$ jest okresem tangensa, to $\tan T=\tan0=0$ i $\cos T\ne0$, stąd $\sin T=0$, czyli $T\in\pi\Z$. Jeżeli $T>0$ jest okresem cotangensa, to $\cot(\pi/2+T)=\cot(\pi/2)=0$ i $\sin(\pi/2+T)\ne0$. Zatem $\cos(\pi/2+T)=0$, czyli $\pi/2+T\in\pi/2+\pi\Z$. Ponownie $T\in\pi\Z$. W obu przypadkach dodatni okres jest więc nie mniejszy niż $\pi$.

Dla $u,v\in\R$, jeżeli $\cos u$, $\cos v$ i $\cos(u+v)$ są niezerowe, to
\[
 \tan(u+v)=\frac{\tan u+\tan v}{1-\tan u\tan v}.
\]
Wzory dodawania \ref{ma1:thm:trig-addition} pozwalają zapisać iloraz $\sin(u+v)/\cos(u+v)$, po podzieleniu licznika i mianownika przez $\cos u\cos v$, w podanej postaci. Mianownik $1-\tan u\tan v$ jest niezerowy, ponieważ jest równy $\cos(u+v)/(\cos u\cos v)$.

Dla $u,v\in\R$, jeżeli $\sin u$, $\sin v$ i $\sin(u+v)$ są niezerowe, to
\[
 \cot(u+v)=\frac{\cot u\cot v-1}{\cot u+\cot v}.
\]
Otrzymujemy tę równość z ilorazu $\cos(u+v)/\sin(u+v)$, dzieląc licznik i mianownik przez $\sin u\sin v$. Mianownik jest równy $\sin(u+v)/(\sin u\sin v)$, więc nie jest zerem. Wzory różnic otrzymujemy przez zastąpienie $v$ przez $-v$ i użycie nieparzystości, pod odpowiednimi warunkami niezerowości mianowników.
```

Po dowodzie ma1:thm:tan-inverse i istniejących dwóch tożsamościach łączących funkcje cyklometryczne dodać:

```latex
Okresowość i twierdzenie \ref{ma1:thm:tan-inverse} dają dla każdego $k\in\Z$ ściśle rosnącą bijekcję
\[
 \tan:(-\pi/2+k\pi,\pi/2+k\pi)\to\R
\]
oraz ściśle malejącą bijekcję
\[
 \cot:(k\pi,(k+1)\pi)\to\R.
\]
Na przedziale podstawowym tangensa granice na lewym i prawym końcu wynoszą odpowiednio $-\infty$ i $+\infty$, jak wykazano w dowodzie. Po przesunięciu o $k\pi$ otrzymujemy
\[
 \lim_{t\to(-\pi/2+k\pi)^+}\tan t=-\infty,
 \qquad
 \lim_{t\to(\pi/2+k\pi)^-}\tan t=+\infty.
\]
Dla $0<t<\pi$ tożsamość $\cot t=\tan(\pi/2-t)$ zamienia granicę przy $0^+$ na granicę tangensa przy $(\pi/2)^-$, a granicę przy $\pi^-$ na granicę przy $(-\pi/2)^+$. Po przesunięciu o $k\pi$ mamy
\[
 \lim_{t\to(k\pi)^+}\cot t=+\infty,
 \qquad
 \lim_{t\to((k+1)\pi)^-}\cot t=-\infty.
\]

Dokładne dziedziny i obrazy funkcji cyklometrycznych są następujące:
\[
\begin{aligned}
 \arcsin &: [-1,1]\to[-\pi/2,\pi/2],\\
 \arccos &: [-1,1]\to[0,\pi],\\
 \arctan &: \R\to(-\pi/2,\pi/2),\\
 \operatorname{arccot} &: \R\to(0,\pi).
\end{aligned}
\]
Wszystkie są ciągłymi bijekcjami; $\arcsin$ i $\arctan$ są ściśle rosnące, a $\arccos$ i $\operatorname{arccot}$ ściśle malejące. Wynika to z twierdzeń \ref{ma1:thm:trig-monotonicity}, \ref{ma1:thm:tan-inverse} i \ref{ma1:thm:strict-monotone-inverse}.

Dla $f$ równej kolejno $\sin,\cos,\tan,\cot$ niech $I$ oznacza odpowiedni przedział podstawowy wymieniony w definicji jej odwrotności $g$, a $J=f(I)$ jej obraz. Z definicji funkcji odwrotnej mamy $f(g(y))=y$ dla każdego $y\in J$ oraz $g(f(t))=t$ dla $t\in I$. Druga tożsamość poza $I$ nie zachodzi: jeśli $t$ należy do dziedziny $f$, ale $t\notin I$, to $g(f(t))\in I$, a więc $g(f(t))\ne t$. W ten sposób odróżniamy odwracanie ograniczenia funkcji od odwracania funkcji okresowej na całej dziedzinie.
```

## Kontrola przed audytem

Sprawdzić warunki kryterium Leibniza (znak ogona i indeks pierwszego wyrazu), granice końców przedziałów cotangensa, minimalność okresów na dziedzinach z wyłączeniami, warunki dzielenia w obu wzorach dodawania i zakres każdej tożsamości odwrotności. Sprawdzić wszystkie cele odsyłaczy i zachowanie wszystkich etykiet AM1-18. Audyt rozwojowy: doprecyzowano ograniczoność sum częściowych zamiast zakładania istnienia sum, przeniesiono definicję okresu dla niepełnej dziedziny do bloku TeX, usunięto powtórzenie zdania o okresie oraz wskazano twierdzenie o ciągłości ilorazu i zakres u,v. Nie zmieniono źródeł TeX; licznik czystych audytów 0/3.
