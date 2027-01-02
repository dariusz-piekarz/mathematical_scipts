# ALG-21 — domknięcie drugiej stabilizacji i sceptyczny odbiór przykładów, partia 01 (07.12.2026)

Źródło: `drafts/pl/algebraic_geometry/21-geometria-toryczna-stozki-wachlarze-wielosciany.tex`, blob `a0556f5ae3927c22fcba22ce0d280fba5a3a9bf5`. Odczytane pełne bloki przykładów §22 oraz §6,7,10,14,17; bez zmian źródła.

## Lokalny ponowny odczyt §22 — PASS

Sprawdzono cztery układy Cartiera przez bezpośrednie podstawienie, łącznie z ostatnim, gdzie v5=v1 i a5=a1. W czwartym układzie m=(-a1,a4) daje wartości -a4 na v4 i -a1 na v1. Na każdym wspólnym promieniu funkcjonały mają wartość -a_i, a na zerze znikają. Wszystkie cztery pary promieni są bazami kraty (wyznacznik 1); rozkłady monoidów w mapach i przejście z=x^n y działają również dla n=0. Iloraz Z^4 przez obraz (a,b) -> (a,b,-a+nb,-b) jest wolny na D3,D4: odjęcie obrazu pierwszych dwóch współrzędnych daje jednoznacznego reprezentanta (0,0,c,d). Znak funkcji podporowej i obraz -alpha(M)=alpha(M) zgodne. Brak nowych usterek; pełna stabilizacja 2/2.

## Sceptyczny odbiór, 5 przykładów

- §6 (ga:ex:toric-cusp-saturation): niezależnie sprawdzono, że t jest całkowity (T^2-t^2), leży w ciele ułamków (t^3/t^2), lecz nie w k[t^2,t^3] przez niezależność jednomianów. Każdy element k(t) całkowity nad k[S] jest całkowity nad k[t] i z normalności k[t] należy do k[t]. Nasycenie to Z_{≥0}; lokalizacja po t² daje t oraz t^{-1}. Koakcja działa na wszystkich R-punktach. Argument nie wymaga dzielenia przez 2 ani 3. PASS.
- §7 (ga:ex:toric-affine-space-cone): dual ortantu to ortant w bazie dualnej; monoid swobodny, wielomiany niezależne, odwracalność iloczynu równoważna odwracalności czynników w pierścieniu przemiennym. Sprawdzono odzyskanie stożka przez nierówności na generatorach oraz przypadek rangi 0. PASS.
- §10 (ga:ex:toric-projective-line-plane): odtworzono stożki z parowań; dla sigma1 współczynniki w bazie dualnej to (-a-b,b), dla sigma2 (-a-b,a). Ich determinanty mają moduł 1. Pokrycie i przecięcia stożków wynikają z warunku najmniejszej współrzędnej wśród 0,c,d. Trzy lokalizacje są k[x^{±1},y], k[x,y^{±1}], k[x^{-1},(y/x)^{±1} i dają cały pierścień Laurenta na potrójnym przecięciu. Sprawdzono zgodność z mapami Proj i identyczność na torusie, a dla P1 odwrotność t. PASS.
- §14 (ga:ex:toric-p2-orbits): zbiór niezerowych współrzędnych daje siedem orbit (1+3+3); na każdej mapie sprawdzono działanie przez właściwe charaktery. Domknięcia orbit odpowiadają większym stożkom, a nie mniejszym. Stabilizatory obliczone nad dowolną przemienną k-algebrą: na [0:1:1] warunek mu/lambda=1, na [1:0:1] mu=1, na [1:1:0] lambda=1; otwarty torus ma stabilizator trywialny, trzy punkty współrzędne cały torus. Brak ukrytego ograniczenia charakterystyki. PASS.
- §17 (ga:ex:toric-singular-cone-hilbert-basis): sprawdzono nierówności a>=0, a+2b>=0, generatorów p,q,r oraz dodatnią gradację a+b; trzy elementy stopnia 1 wyczerpują nierozkładalne. Relacja p+r=2q daje UW-V²; redukcja przez UW kończy się, a obrazy normalnych postaci (i,j) i (i+2l,-l) są różne. Niezależna kontrola osobliwości: pochodne równania to W,-2V,U; nawet w charakterystyce 2 ich jednoczesne znikanie na powierzchni wymusza U=V=W=0 na punktach geometrycznych. Nie utożsamiamy zbioru osobliwego z jego strukturą schematową. Wymiar styczny 3, wymiar powierzchni 2. PASS.

## Kontrola strukturalna i zakres

Na drzewie gałęzi potwierdzono wszystkie 12 blobów zależności wskazanych w raporcie stabilization-1-01; nie ponawiano wcześniej wykonanej pełnej kontroli ich treści. 124 etykiety, wszystkie unikatowe; 67 bloków proof, 8 bloków przyklad, poprawny stos środowisk, brak brakujących lokalnych celów zwykłych ref/eqref/pageref, 57 różnych kwalifikowanych celów (liczba; ich istnienie wcześniej sprawdzone). Odczytano również hipotezy lokalnych twierdzeń normalizacji, klasyfikacji, odpowiedniości orbit i stożków, stabilizatorów, zbioru osobliwego i przechodniości ścian. Nie ponawiano odbioru całej teorii.

Stan: audyt naprawczy 8/8; pierwsza i druga stabilizacja 8/8; sceptyczny odbiór 5/8. Następnie §22,25,27. Integracja z tomem II, CI, PDF, pełna kontrola archiwów i formalne E3/DG-01 otwarte. Bez nowych rysunków.
