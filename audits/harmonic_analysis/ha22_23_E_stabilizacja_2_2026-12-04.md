# HA-22 i HA-23 — drugi czysty odczyt E (2026-12-04)

Powtórny odczyt przykładów i obliczeń towarzyszących na niezmienionych źródłach. Zakres E, nie pełny audyt wszystkich dowodów.

## HA-22 — 0e8fb7ffdc27f06f05b3f7abd2d726205451d75e
ex:ha-power-weights: dla β>−d całka po kuli wynosi dv_d r^(d+β)/(d+β), po podzieleniu przez v_d r^d średnia to d r^β/(d+β). Dla β=−d rozbieżność logarytmiczna, dla β<−d potęgowa. Warunek lokalnej całkowalności dwóch potęg daje α>−d i −α/(p−1)>−d, czyli α<d(p−1); oba krańce wykluczone. Dla kuli oddalonej od zera potęgi |z| skracają się w iloczynie Ap, niezależnie od znaku α; dla kuli zawartej w B(0,3r) skracają się potęgi r. Dla A1 i α>0 kres dolny istotny na kuli centralnej wynosi 0, przy dodatniej średniej. Dla −d<α≤0 porównanie średniej z kresem dolnym daje w dalekiej kuli iloraz ≤3^(−α); dla bliskiej kuli średnia ≤C r^α i kres dolny ≥(3r)^α. α=0 daje wagę 1 i stałą 1.
Obliczenia w tekście: ε=−logρ/(2logL)>0 przy 0<ρ<1<L, L^ερ=√ρ, więc szereg geometryczny zbieżny. W nierówności good-λ wybór γ=min(1/2,(2L^p C_w)^(-1/δ)) zapewnia absorpcję najwyżej połowy I(R); C_w=0 rozpatrzono oddzielnie. Odjęcie I(R)/2 jest legalne, ponieważ rozpatrywane I(R) skończone przed przejściem do granicy. Nie wykryto nowej usterki.
Zarejestrowana mapa zależności dla tej partii E jest pusta, zachowano ją bez zmian.

## HA-23 — df18628da3d2b4332d05a29b55cb0e604a81abb3
ex:ha-lp-band-selection: dla wybranego e jednostkowego η(e)=1, η(2e)=0, ψ(0)=0. Pośrednia wartość 1/2 istnieje na odcinku; przez ciągłość można wybrać otwartą kulę D zawartą w obszarze 0<ψ<1. Test φ∈C_c^∞(2^jD) niezerowy istnieje, a odwrotna transformata należy do S. Na otwartym zbiorze, na którym φ≠0, symbol ψ_j²−ψ_j nie znika, więc różnica jest niezerowa w L², a z ciągłości również jako element pozostałych Lp. Zmiana jednego znaku ma symbol 1−2ψ_j; jego kwadrat jest ściśle mniejszy niż 1 na 2^jD, zatem operator nie jest inwolucją. Wniosek o ograniczoności odnosi się do zakresu p poprzedzającego twierdzenia, nie do wszystkich wykładników krańcowych. Obliczenie ciągłości parowania: rozpisanie różnicy u_n v_n−uv na (u_n−u)v_n+u(v_n−v) daje przez Höldera sumę dwóch iloczynów norm, pierwszy dąży do zera dzięki ograniczoności norm zbieżnego v_n. Nie wykryto nowej usterki.
Zarejestrowana zależność HA-16 101d554d874e5cceb26bf690ec8acfb074940af0 — zgodna.

Wynik: drugi czysty odczyt E dla obu rozdziałów; bez zmian TeX. Pozostaje sceptyczne potwierdzenie i odbiór techniczny. Nie przyznano E3.
