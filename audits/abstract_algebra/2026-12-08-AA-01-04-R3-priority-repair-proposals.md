# AA-01–04 — propozycje napraw priorytetowych R3/S3 (08.12.2026)

Ref: 1f8cb843c5cbb0d02997852ea3e64ae1e0e821a8. Cztery bloby AA-01–04 zgodne z raportami diagnostycznymi. Lokalny dokument docs/pl/plan_algebry_abstrakcyjnej_aa43_plus.md (blob 8df27db959b97340662386483a3eeba83a29bda7) zawiera historyczne statusy i nie potwierdza bieżącego przydziału AA-01–04. AGENTS.md §2 zastrzega edycje matematyczne dla właściciela; brak potwierdzenia zwolnienia/przejęcia zakresu. Poniżej konkretne propozycje do przejęcia, nie zastosowane zmiany. Przed edycją właściciel potwierdza przydział, sprawdza aktualny blob i kanoniczne definicje w aktywnych/archiwalnych źródłach.

Cztery zgłoszenia priorytetowe, pięć unikatowych kotwic tekstowych. Zależność: AA01-RS07 → AA02-01 → AA04-04; AA03-01 zależy od addytywnej interpretacji klas. W AA-02 po przeniesieniu uzasadnienia mnożenia przed definicję można zastąpić powtórzenie w istniejącym dowodzie grupy jednostek krótkim odwołaniem do wcześniejszego rachunku. Nie powielać dowodów. W AA-09 sprawdzono wiersze 1–65: przykład klas modulo 8 występuje przed definicją pierścienia. Wstępny rachunek klas w AA-01/02 jest potrzebny wcześniej; nie oznacza przeniesienia całej teorii pierścieni z AA-09.

### AA01-RS07 — AA-01, od wiersza 601

Plik: `chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex`, blob `8e88435871d142f1c49fdb1c663c13fb8cba3c76`.

Zastąp dokładnie:

```latex
Jeżeli $g$ ma skończony rząd $d$, to wzór
$[n]_d\mapsto g^n$ określa izomorfizm
$\mathbb Z/d\mathbb Z\to G$, gdzie
$[n]_d$ oznacza klasę reszt liczby $n$ modulo $d$.
```

przez:

```latex
Jeżeli $g$ ma skończony rząd $d\in\mathbb N$, $d\ge1$,
to przez $\mathbb Z/d\mathbb Z$ rozumiemy zbiór klas
$[n]_d=\{n+kd:k\in\mathbb Z\}$, gdzie $n\in\mathbb Z$,
z dodawaniem $[a]_d+[b]_d=[a+b]_d$ dla $a,b\in\mathbb Z$.
Wzór $[n]_d\mapsto g^n$ określa izomorfizm grup
$\mathbb Z/d\mathbb Z\to G$.
```

### AA02-01 — AA-02, od wiersza 225

Plik: `chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex`, blob `2423971275a161e72b43a34fa15c80d47a1af6e7`.

Zastąp dokładnie:

```latex
Pokazuje ona, że dla $\gcd(a,n)=1$ istnieją
$u,v\in\mathbb Z$ z $ua+vn=1$.


\begin{definicja}[Jednostki modulo $n$]
\label{aa:def:jednostki}
Dla liczby całkowitej $n\ge2$ definiujemy
\[
 (\mathbb Z/n\mathbb Z)^\times
 =\{[a]_n\in\mathbb Z/n\mathbb Z:\gcd(a,n)=1\}.
\]
Działaniem jest mnożenie klas modulo $n$.
```

przez:

```latex
Dla $n\in\mathbb Z$, $n\ge2$, i $a\in\mathbb Z$
spełniających $\gcd(a,n)=1$ pokazuje ona, że istnieją
$u,v\in\mathbb Z$ z $ua+vn=1$.
Na zbiorze klas $\mathbb Z/n\mathbb Z$ z
Twierdzenia~\ref{aa:tw:grupy-cykliczne} określamy również
mnożenie $[a]_n[b]_n=[ab]_n$ dla $a,b\in\mathbb Z$.
Dobre określenie wynika z tożsamości
$ab-a'b'=(a-a')b+a'(b-b')$: jeżeli $a\equiv a'\pmod n$
i $b\equiv b'\pmod n$, to $ab\equiv a'b'\pmod n$.
Łączność i przemienność mnożenia oraz element neutralny
$[1]_n$ dziedziczymy z mnożenia w $\mathbb Z$.

\begin{definicja}[Jednostki modulo $n$]
\label{aa:def:jednostki}
Dla liczby całkowitej $n\ge2$ definiujemy
\[
 (\mathbb Z/n\mathbb Z)^\times
 =\{[a]_n:a\in\mathbb Z,\ \gcd(a,n)=1\}.
\]
Działaniem jest ograniczenie powyższego mnożenia klas.
```

### AA03-01 — AA-03, od wiersza 91

Plik: `chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex`, blob `d2b44890cfcb5c23363d6f587337de2d5622fe0a`.

Zastąp dokładnie:

```latex
Niech $G=\mathbb Z/4\mathbb Z$, a $X=\{u,v\}$.
```

przez:

```latex
Niech $G=\mathbb Z/4\mathbb Z$ będzie grupą addytywną,
a $X=\{u,v\}$ zbiorem dwuelementowym ($u\ne v$).
```

### AA03-01 (rho) — AA-03, od wiersza 104

Plik: `chapters/pl/abstract_algebra/03-dzialania-grup-orbity-i-rownanie-klas.tex`, blob `d2b44890cfcb5c23363d6f587337de2d5622fe0a`.

Zastąp dokładnie:

```latex
Nie jest wierne: $[2]\ne[0]$ ustala oba punkty,
a dokładnie klasy parzyste działają trywialnie,
więc $\ker\rho=\{[0],[2]\}$.
```

przez:

```latex
Nie jest wierne: $[2]\ne[0]$ ustala oba punkty.
Dla homomorfizmu $\rho:G\to\operatorname{Sym}(X)$,
$\rho([k])(x)=[k]\cdot x$ ($[k]\in G$, $x\in X$),
dokładnie klasy parzyste działają trywialnie,
więc $\ker\rho=\{[0],[2]\}$.
```

### AA04-04 — AA-04, od wiersza 616

Plik: `chapters/pl/abstract_algebra/04-twierdzenia-cauchyego-i-sylowa.tex`, blob `570163973a744a4221fd8122b90efccaaaa0ec6c`.

Zastąp dokładnie:

```latex
Dla $a\in\mathbb Z/7\mathbb Z$ i $i\in\{0,1,2\}$
rozważmy permutację zbioru $\mathbb Z/7\mathbb Z$
zadaną przez
$f_{a,i}(x)=2^i x+a\pmod7$.
Każda jest odwracalna, bo $2^i$ jest niezerowe modulo $7$.
```

przez:

```latex
Niech $X=\mathbb Z/7\mathbb Z$ z dodawaniem klas
z Twierdzenia~\ref{aa:tw:grupy-cykliczne} oraz mnożeniem klas
wprowadzonym przed Definicją~\ref{aa:def:jednostki}.
W rachunkach w $X$ zapisujemy liczby całkowite jako ich
klasy modulo $7$.
Dla $a\in X$ i $i\in\{0,1,2\}$ rozważmy odwzorowanie
$f_{a,i}:X\to X$ dane wzorem $f_{a,i}(x)=2^i x+a$ ($x\in X$).
Klasa $2^i$ jest jednostką: $2^3=1$ w $X$, więc
odwrotność $2^{-i}$ istnieje. Każde $f_{a,i}$ jest bijekcją,
z odwrotnością $x\mapsto 2^{-i}(x-a)$.
```

## Kontrola projektu (w pamięci, bez zapisu TeX)

- AA-01: 1 unikatowa(-e) kotwica(-e), 24 etykiet, sekwencje etykiet i środowisk bez zmian: PASS.
- AA-02: 1 unikatowa(-e) kotwica(-e), 33 etykiet, sekwencje etykiet i środowisk bez zmian: PASS.
- AA-03: 2 unikatowa(-e) kotwica(-e), 21 etykiet, sekwencje etykiet i środowisk bez zmian: PASS.
- AA-04: 1 unikatowa(-e) kotwica(-e), 18 etykiet, sekwencje etykiet i środowisk bez zmian: PASS.
- Pomocnicza enumeracja modelu afinicznego F_7: 21/21 różnych map, wszystkie bijekcje: PASS, 441/441 złożeń w rodzinie. Jest to kontrola skończonego przykładu, nie dowód wszystkich twierdzeń ani wykonanie CI.
- Nie sprawdzono kompilacji TeX ani wszystkich zależności kanonicznych. Kotwice sprawdzono względem przypiętego refu; przed zastosowaniem sprawdzić ponownie aktualność.
- Pozostałe 18 zgłoszeń S3: zachować wykaz z raportów [AA-01](2026-12-08-AA-01-R3-S3-central-review.md), [AA-02–04](2026-12-08-AA-02-04-R3-S3-central-review.md). Dalsze doprecyzowanie projektów wykonać w ramach potwierdzonego przydziału, nie otwierać nowej równoległej edycji.
- Status: 4/4 propozycji R3+S3 przygotowane, 0/22 napraw zastosowanych w tej kontroli. Nie zmieniano plików źródłowych, rejestrów formalnych ani lokalnego planu; CI/PDF nie uruchomiono. Nie potwierdzono niezależnych napraw ani przejęcia propozycji przez właściciela.
