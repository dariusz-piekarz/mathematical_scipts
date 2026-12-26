# HA-20 — audyt przykładów E i dodanie atomu z jawną transformatą (30.11.2026)

Blob po uzupełnieniu: edde10024b2a7d7d001fc1971d7a782d02a229ea. W pierwotnym rozdziale nie było formalnych przykładów. Dodano \`ex:ha-hardy-two-interval-atom\`, bo definicja atomu $(1,2)$ i twierdzenie o działaniu operatora osobliwego potrzebują elementarnego, ręcznie sprawdzalnego modelu.

Dla $a=\\frac12(\\chi_{(0,1)}-\\chi_{(1,2)})$ na $Q=(0,2)$ sprawdzono: nośnik, zerową średnią, $\|a\|_2^2=1/2=|Q|^{-1}$ oraz wniosek o atomowości i normie Hardy'ego nie większej niż 1. Z pierwotnej $-\\log|x-y|$ obliczono transformatę Hilberta
\[
 Ha(x)=\frac1{2\pi}\log\left|\frac{x(x-2)}{(x-1)^2}\right|,\qquad x\notin\{0,1,2\}.
\]
Sprawdzono skracanie składników $\log\\varepsilon$ w wartości głównej, lokalną całkowalność logarytmicznych osobliwości w 0,1,2 oraz ogon. Tożsamość $x(x-2)/(x-1)^2=1-(x-1)^{-2}$ daje $|Ha(x)|\le C|x|^{-2}$ dla |x|>3, więc $Ha\in L^1$. Przykład bezpośrednio ilustruje znaczenie zerowej średniej atomu.
Zależność zewnętrzna: HA-12, blob 3b8bb463b893f29c303bc55f1ceb3b873984fcdb (normalizacja transformacji Hilberta).

Jest to lokalne rozszerzenie E2. Czyste audyty po edycji: 0/2; wymagane dwa pełne odczyty i osobne sceptyczne potwierdzenie, następnie wspólne CI/PDF.