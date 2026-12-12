# HA-15 — drugi czysty odczyt E (30.11.2026)

Blob: e95bb803dcd481013ce74fff406c84f21d48e509. Ponownie sprawdzono jedyny nowy przykład maksymalnego obcięcia na funkcji charakterystycznej przedziału.

Dla x=−s warunek $s+y>ε$ daje dolną granicę max(0,ε−s); dla x=1+s warunek $1+s-y>ε$ daje górną granicę min(1,1+s−ε). Oba obliczenia prowadzą do modułu:
\[
 |T_ε f(x)|=
 \begin{cases}
 π^{-1}\log((s+1)/s),&0<ε≤s,\\
 π^{-1}\log((s+1)/ε),&s<ε<s+1,\\
 0,&ε≥s+1.
 \end{cases}
\]
Znak transformaty jest przeciwny po lewej i prawej stronie nośnika, ale supremum modułu jest identyczny. Wzór rośnie bez ograniczenia przy s↓0 i jest ciągły dla s>0, więc zbiory poziomic poza nośnikiem mają dodatnią miarę. Nie ma sprzeczności z oszacowaniem słabego typu.

Drugi czysty odczyt 2/3, bez zmian. Pozostaje sceptyczne potwierdzenie i wspólny CI/PDF.