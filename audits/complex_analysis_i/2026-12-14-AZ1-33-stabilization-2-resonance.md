# AZ1-33 — domknięcie drugiej stabilizacji twierdzenia rezonansowego (14.12.2026)

Zakres wyłącznie az1:thm:frobenius-resonant, wiersze 1207–1347, jedno twierdzenie i jeden dowód. Źródło drafts/pl/complex_analysis_i/33-holomorficzne-rownania-rozniczkowe.tex, blob 7b86f853e9d3e47082502f424063390d88ebaff8, zgodny z pierwszym pełnym czystym odczytem po naprawie f1212fb, raport 55cebfbc3f87162efe352dc15bd2cc6321a9ba8e. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DK-01 8efe8e6c92bec3ce23a40b6ed805ed5e6589402e. Odrębny drugi pełny odczyt, nie powtórzenie rewalidacji ani recenzja ludzka.

R3 PASS, S3 PASS, stabilizacja II PASS. Sprawdzono:
- p,q holomorficzne na D(0,R), R dodatni skończony, pierwiastki uporządkowane z różnicą m w N_0, gałąź potęgi na S_r ustalona wcześniej. I(rho_1+k)=k(k+m) jest niezerowe dla dodatniego k również przy m=0. Normalizacja phi(0)=1 umożliwia wybór r bez zer phi.
- B istnieje na całym D(0,r) przez całkowanie szeregu (p-p_0)/z z usuwalnym zerem; B(0)=0. H=exp(-B)/phi^2 jest holomorficzna i bez zer, h_0=1. Suma pierwiastków daje -p_0-2rho_1=-m-1.
- F dobrze określona na S_r: skończona część ujemna, holomorficzna część dodatnia o promieniu co najmniej r, wyłączony indeks m i osobny log. Pochodna log dostarcza brakującego wyrazu h_m/z; stąd F'=z^(-m-1)H, niezerowa. Tożsamość z z^(-p_0)exp(-B)/y_1^2 korzysta z jednej ustalonej gałęzi log.
- Różniczkowanie iloczynu i ilorazu daje F''/F'=-p/z-2y_1'/y_1; wszystkie dzielniki niezerowe. Po podstawieniu y_2=y_1F do równania składnik z F znika z równania dla y_1, pozostałe z równania dla F.
- psi=phi razy szereg z pominięciem k=m jest holomorficzna również w zerze. Dla m=0 h_m=1 i psi(0)=0; dla m>=1 h_0=1 daje psi(0)=-1/m. Możliwość C=0 udowodniona przy stałych p,q o tych samych współczynnikach indykcyjnych: rekurencja wymusza a_k=0 dla k>=1, B=0, H=1. Nie twierdzi się, że C zawsze jest zero.
- Wrońskian y_1^2F'=z^(-p_0)exp(-B) nie znika. Wektory danych niezależne, dowolne dane mają jedną kombinację; lokalna jednoznaczność i identyczność na spójnym S_r dają rozpinanie. Odesłanie do poprzedniego wniosku dotyczy metody dowodu rozpinania, nie zakłada nierezonansowości.

Brak nowych defektów, zmian źródła i przykładów. Zależności AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8, AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 ponownie pobrano i są zgodne; zależności lokalne na tym samym blobie. Statyka zachowuje ważność (25 etykiet, 45 lokalnych odsyłaczy, środowiska). Audyt naprawczy, stabilizacja I i II po 18/18 jednostek, 14/14 dowodów, 5/5 sekcji. Sceptyczny odbiór 0%. Formalny DK-01/E3/DG-01, właściciele/archiwa, resolver, CI/PDF i aktywacja otwarte. Bez zmian ITER6 i PR #61. Odczyt API, nie produkcyjny resolver.

AZ1-33 — Następnie: sceptyczny odbiór sekcji 1–2 (cztery jednostki i trzy dowody), potem sekcje 3–5; bez ponawiania zakończonych stabilizacji.
