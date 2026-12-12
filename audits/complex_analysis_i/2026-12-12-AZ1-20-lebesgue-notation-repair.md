# AZ1-20 — korekta notacji miary Lebesgue'a

12.12.2026. Wejście 54e0b7f769aaa6f692b220a7b9d38b56b846780b. Standard docs/pl/standardy_terminologiczne.md, blob a09487138bef62b7716ad6de62d533ed31a3e01a, w. 72–77 wymaga jawnego dλ_n w całkach Lebesgue'a, zachowuje dt w całkach Riemanna i w innych właściwych kontekstach. W AZ1-20 przeoczono 11 wystąpień w całkach Lebesgue'a. Naprawiono oba identyczne źródła aktywne i szkic, wprowadzono λ₁ przy pierwszym użyciu oraz przypomnienie jej zakresu w sekcji 3.

| Wiersz | Przed | Po |
|---:|---|---|
| 34 | `miary Lebesgue'a na przedziale $[0,2\pi)$,` | `miary Lebesgue'a $\lambda_1$ na przedziale $[0,2\pi)$,` |
| 41 | `=\frac1{2\pi}\int_0^{2\pi}g(e^{it})\,\mathrm dt.` | `=\frac1{2\pi}\int_0^{2\pi}g(e^{it})\,\mathrm d\lambda_1(t).` |
| 599 | `=\frac1{2\pi}\int_0^{2\pi}P_r(\theta-t)f([t])\,\mathrm dt,` | `=\frac1{2\pi}\int_0^{2\pi}P_r(\theta-t)f([t])\,\mathrm d\lambda_1(t),` |
| 639 | `w $\C$. W tej sekcji $\lambda_1$ oznacza miarę` | `w $\C$. Jak w sekcji 1, $\lambda_1$ oznacza miarę` |
| 668 | `=\int_{\R}Q(z,t)g(t)\,\mathrm dt.` | `=\int_{\R}Q(z,t)g(t)\,\mathrm d\lambda_1(t).` |
| 677 | `\int_{\R}Q(z,t)\,\mathrm dt=1.` | `\int_{\R}Q(z,t)\,\mathrm d\lambda_1(t)=1.` |
| 728 | `=\frac1{\pi}\int_{\R}\frac{b(C(t))}{1+t^2}\,\mathrm dt.` | `=\frac1{\pi}\int_{\R}\frac{b(C(t))}{1+t^2}\,\mathrm d\lambda_1(t).` |
| 788 | `P(C(z),C(t))g(t)\frac{\mathrm dt}{1+t^2}\\` | `P(C(z),C(t))g(t)\frac{\mathrm d\lambda_1(t)}{1+t^2}\\` |
| 789 | `&=\int_{\R}\frac{y}{\pi((t-x)^2+y^2)}g(t)\,\mathrm dt\\` | `&=\int_{\R}\frac{y}{\pi((t-x)^2+y^2)}g(t)\,\mathrm d\lambda_1(t)\\` |
| 833 | `\int_{\|t-a\|\ge\delta} Q(z,t)\,\mathrm dt` | `\int_{\|t-a\|\ge\delta} Q(z,t)\,\mathrm d\lambda_1(t)` |
| 834 | `\le\frac{y}{\pi}\int_{\|v\|\ge\delta/2}\frac{\mathrm dv}{v^2}` | `\le\frac{y}{\pi}\int_{\|v\|\ge\delta/2}\frac{\mathrm d\lambda_1(v)}{v^2}` |
| 841 | `&\le\int_{\|t-a\|<\delta}Q(z,t)\|g(t)-L\|\,\mathrm dt\\` | `&\le\int_{\|t-a\|<\delta}Q(z,t)\|g(t)-L\|\,\mathrm d\lambda_1(t)\\` |
| 842 | `&\quad+\int_{\|t-a\|\ge\delta}Q(z,t)\|g(t)-L\|\,\mathrm dt\\` | `&\quad+\int_{\|t-a\|\ge\delta}Q(z,t)\|g(t)-L\|\,\mathrm d\lambda_1(t)\\` |

Stary blob f6d5020713482d22259fcfd315407d11f3017ddf; nowy f5684106a455b6923256794dcad82f508d7867aa. Po odwróceniu wyłącznie powyższych zmian treść identyczna bajtowo na odczytanym tekście; liczba wierszy, 24 etykiety, 16 lokalnych i 28 kwalifikowanych wystąpień odsyłaczy oraz wszystkie konstrukcje/dowody/przesłanki bez zmian. Różniczka w rachunku jakobianu (w. 724) pozostaje zwykłym dθ i dt, ponieważ nie jest zapisem całki. Miara probabilistyczna m na okręgu pozostaje m, nie λ₁. Stabilizacja 2+1 zachowana zgodnie z AGENTS §5.1. Poprzedni CI/PDF pozostaje historyczny; wymaga odświeżenia po zmianie wejścia TeX.

Wykonano skan wszystkich 24 aktywnych rozdziałów AZ I pod kątem notacji miary Lebesgue'a i różniczek w całkach. W AZ1-06/07/12 jawna notacja λ₂/λ₁; w AZ1-19 λ₂ oraz jawnie wskazane całki Riemanna w parametrze, w tym po przejściu od całki Lebesgue'a przez zgodność całek; w AZ1-05 jawna konwencja Riemanna, pozostałe całki krzywoliniowe, różniczki form, Riemanna lub niewłaściwe Riemanna nie podlegają mechanicznym zmianom. Nie jest to globalna wykonawcza bramka całej biblioteki ani pełna rewalidacja matematyczna wszystkich rozdziałów. Bez zmian innych skryptów, formalnych statusów centralnych i ITER6. Następnie odświeżenie zakresowego CI/PDF i kontrola zmienionych stron; dopiero potem AZ1-21. W AZ1-21 stosować jawne λ₁ i λ₂ od pierwszej definicji, w szczególności w średnich, całkach biegunowych, splotach i parowaniu dystrybucyjnym.
