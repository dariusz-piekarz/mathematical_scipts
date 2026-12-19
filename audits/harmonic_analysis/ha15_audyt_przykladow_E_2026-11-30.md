# HA-15 — audyt przykładów E i dodanie przykładu bazowego (30.11.2026)

Blob po dodaniu przykładu: e95bb803dcd481013ce74fff406c84f21d48e509. W wersji poprzedniej nie było formalnego środowiska \`przyklad\`; tekst odwoływał się do przykładów HA-12/13/14. Dla samodzielności rozdziału dodano jeden konkretny przykład maksymalnego obcięcia.

Dla jądra Hilberta $k(z)=1/(\pi z)$ i $f=\chi_{[0,1]}$ obliczono bez wartości głównej, w punktach $x=-s$ i $x=1+s$, $s>0$:
\[
 |T_\varepsilon f(x)|=
 \begin{cases}
 \pi^{-1}\log((s+1)/s),&0<\varepsilon\le s,\\
 \pi^{-1}\log((s+1)/\varepsilon),&s<\varepsilon<s+1,\\
 0,&\varepsilon\ge s+1.
 \end{cases}
\]
Sprawdzono granice całkowania wynikające z $|x-y|>\varepsilon$, znaki po obu stronach nośnika i monotoniczność w przedziale $s<\varepsilon<s+1$. Supremum wynosi $\pi^{-1}\log((s+1)/s)$, rośnie bez ograniczenia przy $s\downarrow0$, a ciągłość dla $s>0$ daje zbiory poziomic dodatniej miary. Przykład pokazuje nieograniczoność istotną $T_*f$ dla ograniczonego f, bez fałszywego wniosku o sprzeczności z oszacowaniem słabego typu.

Pozostałe odwołania HA-13/14 są zastosowaniami wcześniejszych przykładów, nie dodatkowymi samodzielnymi przykładami. Po tej zmianie wymagane są dwa czyste audyty, osobne potwierdzenie sceptyczne i CI/PDF.