# RP3-03 — wariacja kwadratowa procesu Itô w czytniku

Zakres: nowa ilustracja przy istniejącym lemacie `lem:ito-qv` w RP3-03. Źródło LaTeX bez zmian, blob `6538109974231d2549acfdbcbdf4c811359f5941`. Baza `c46d4b59be1fc6aff82d0ca5e3f8b9c20e2b4385`.

- **Kontrola matematyczna i opisu:** dla stałych parametrów \(X_t=\mu t+\sigma W_t\). Na podziale dyadycznym o \(n\) przedziałach suma używa tylko przyrostów zakończonych do chwili \(t\), więc jest prawostronnie ciągłą funkcją schodkową. Na punktach siatki różnica względem \(X_t^{(0)}=\sigma W_t\) wynosi \((\mu^2t+2\mu\sigma W_t)/n\). Granica \(\sigma^2t\) nie zależy od dryfu. Wybrana realizacja generatora pozostaje niezmieniona; wykres nie sugeruje monotoniczności zbieżności względem zagęszczania.
- **Testy:** kontrola 11 podziałów i 16 par parametrów względem sum obliczanych bezpośrednio, z przypadkiem \(\sigma=0\). Zaliczono testy zasobów, rozkładów RP1 i kontraktu przeglądarkowego. Chromium: jedno osadzenie przy lemacie, trzy kontrolki, 11 stanów listy, ta sama trajektoria przy zmianie siatki, zmiany \(\mu,\sigma\) oraz zamykanie ramki; szerokości 1024 i 412 px.
- Bez zmian matematyki, preambuły i wydruku; nie ponawiano odbioru PDF ani statusu całego rozdziału. Wynik przeglądarkowy dotyczy lokalnego mechanizmu czytnika z lokalnym Plotly, nie pełnego CI aplikacji.
