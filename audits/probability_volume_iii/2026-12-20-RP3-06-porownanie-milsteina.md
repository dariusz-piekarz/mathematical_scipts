# RP3-06 — Milstein obok Eulera–Maruyamy

Rozszerzono istniejący wykres przy schemacie Eulera–Maruyamy, identyfikator rp3_euler_maruyama.html, bez duplikatu i bez zmiany źródła LaTeX (blob 7f3c0feab43b0358f80124758ddd153f45480882). Baza 865f37d87590cfef64a339674e4a18e74c70d797.

- **Rachunek:** dla \(dX=\mu X\,dt+\sigma X\,dW\), \(X_0=1\), schemat Milsteina ma dodatkowy składnik \(\sigma^2 X_k((\Delta W_k)^2-h)/2\), ponieważ w skalarnej formule współczynnik \(g(X_k)g'(X_k)\) wynosi \(\sigma^2 X_k\). Odniesienie: \(\exp((\mu-\sigma^2/2)t+\sigma W_t)\). Oba przybliżenia i ich bezwzględne błędy są oceniane w tych samych węzłach dla tych samych przyrostów; skala błędu nie obcina żadnej z krzywych. Ilustracja pokazuje jedną realizację, nie stwierdza empirycznego rzędu zbieżności ani punktowej przewagi metody w każdym przypadku.
- Źródło wzoru: [D. J. Higham, *An Algorithmic Introduction to Numerical Simulation of Stochastic Differential Equations*, §6](https://doi.org/10.1137/S0036144500378302).
- **Kontrole:** 11 podziałów i 16 par parametrów względem niezależnie zapisanych rekurencji; dla \(\sigma=0\) oba schematy pokrywają się. Testy RP (7/7), zasobów (3/3) i kontraktu przeglądarkowego (6/6). Chromium 1024 i 412 px: jedna ramka, oba błędy, niezmienione odniesienie przy zmianie siatki, działanie suwaków i zamknięcie ramki.
- Bez ponawiania PDF ani odbioru rozdziału. To rozszerzenie zarejestrowanego wykresu; licznik pozostał 361.
