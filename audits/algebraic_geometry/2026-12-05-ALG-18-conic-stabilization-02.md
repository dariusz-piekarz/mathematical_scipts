# ALG-18 — lokalna stabilizacja 2/2 przykładu stożkowej

Data: 2026-12-05. Aktualne źródło: e49feb3d9db6f111ce15db6dc76d3ebc7a49fcd1; zależność ALG-12: af684ec0835a528e895e07805d4a25257a7bdb53. Oba bloby zgodne z pierwszym czystym odczytem. Zakres: ga:ex:family-projective-conic. Drugi odczyt, bez zmian.

## Kontrola
- Dla dowolnego ciała k baza standardowych jednomianów wynika z monicznego jednomianu wiodącego XY i redukcji XY=tZ². Porządek jednomianów jest zgodny z mnożeniem; współczynniki należą do dziedziny k[t]. Kryterium PID stosuje się także do części stopnia zero lokalizacji, niezależnie od skończonego generowania jako k[t]-modułu.
- Po dowolnym rozszerzeniu ciała reszt F, dla a≠0, dwie standardowe mapy nadal są prostymi afinicznymi. Pokrywają stożkową, a ich przecięcie zawiera [1:a:1]. Wniosek o gładkości i geometrycznej nieprzywiedlności nie wymaga założenia o charakterystyce ani istnienia pierwiastka kwadratowego z a.
- Dla t=0 na mapie Z≠0 również po rozszerzeniu k do domknięcia algebraicznego otrzymujemy pierścień wielomianowy w x,y modulo xy. W punkcie (x,y) wymiar Krulla wynosi 1, a wymiar przestrzeni m/m² wynosi 2. Odczytane cele ALG-12: ga:ex:flat-nodal-family oraz ga:thm:smooth-flat-geometric. Rachunek jest niezależny od ciała; geometryczna regularność nie zachodzi. Nie ma luki w zastosowaniu kryterium gładkości.
- Niezależny rachunek wymiarów: w stopniu m standardowe jednomiany z wykładnikiem X=0 tworzą rodzinę m+1 elementów, podobnie z wykładnikiem Y=0, a przecięcie obu rodzin to Z^m. Otrzymujemy 2(m+1)-1=2m+1. Dla m≥2 zgodne z różnicą dwumianów w tekście; dla m=0,1 wyniki 1 i 3. Enumeracja 41 stopni (0–40) potwierdziła rachunek. To kontrola pomocnicza, nie zastępuje dowodu.
- Dokładny ciąg dla dwóch prostych: pary zgodne modulo (X,Y) mają wspólnego reprezentanta; jądro odwzorowania diagonalnego to (XY), a odwzorowanie różnicowe jest surjekcją. Skręcenie i addytywność dają ten sam wielomian. Nie stwierdzono brakujących przypadków ani koniecznych korekt.

Kontrola statyczna: 66 unikatowych etykiet, 33 lokalnych odsyłaczy, brak brakujących celów. Nie powtarzano odbioru pozostałych 12 przykładów i 34 dowodów. Lokalna stabilizacja 2/2 PASS; osobne potwierdzenie sceptyczne pozostaje otwarte. Bez integracji, pełnego CI, PDF i formalnych statusów E3/DG-01.
