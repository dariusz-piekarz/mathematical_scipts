# AT — wymierna teoria homotopii: pierwszy niezależny odbiór przykładów sekcji 5

08.12.2026. Blob d3af05b8e25ae7e2b247713717daf9050738f673, po domknięciu teorii 2+1. Zakres czterech przykładów, nie ponawia się audytów teorii. TeX niezmieniony.

| Przykład | Wynik niezależnego obliczenia |
|---|---|
| ex:at-rat-odd-sphere | PASS: m nieparzyste ≥3, Λ(x_m)=Q⊕Qx, dx=0, x²=0. Mapa x→a istnieje, gdyż a jest nieparzystym kocyklem, indukuje izomorfizm w 0 i m. Jedyny generator daje π_m⊗Q=Q. |
| ex:at-rat-even-sphere | PASS: m parzyste ≥2, y stopnia 2m−1, d(x^ky)=x^{k+2}, d(x^k)=0; cykle Q[x], brzegi (x²); H*=Q[x]/(x²). W m=2 trzy podane różniczki poprawne. Grupy homotopii wymiernej w m i 2m−1, niezależnie od tego, że y nie jest kocyklem. |
| ex:at-rat-projective | PASS: komórki w 0,2,...,2k, brak nieparzystych, przejście współczynników zachowuje iloczyn; model dx=0, dy=x^{k+1}, |y|=2k+1. d(x^jy)=x^{j+k+1}, H*=Q[x]/(x^{k+1}). k=2 daje trzy klasy, k=1 zgadza się z S², k=0 punkt i model Q, nie model minimalny z dy=x. Wymierne grupy w 2 i 2k+1 dla k≥1. Źródło Hatcher 3.19 zachowano z wcześniejszego odbioru, bez ponownego odczytu. |
| ex:at-rat-s2-product | PASS: cztery generatory w stopniach 2,2,3,3. H*=Q[x1,x2]/(x1²,x2²), baza 1,x1,x2,x1x2. Bezpośrednio w stopniu 4 wymiar cykli 3 i brzegów 2; x1x2 nie jest brzegiem. d(y1y2)=x1²y2−y1x2², więc d²=0. Wymierne grupy Q² w 2 i 3, zgodne z produktem grup homotopii. |

## Kontrola obliczeniowa
W JavaScript enumerowano monomiany wolnych algebr z uwzględnieniem parzystości, zbudowano macierze koróżniczek do stopnia 25; rangi obliczono eliminacją na całkowitych współczynnikach BigInt bez zaokrągleń. Sprawdzono wymiary H^n=dim C^n−rank d_n−rank d_{n−1} dla n=0,…,24 w 15 modelach: S³,S⁵,S⁷,S⁹; S²,S⁴,S⁶,S⁸; CP^0,…,CP^5; S²×S². 375 porównań wymiarów i 4434 współczynniki złożeń d_{n+1}d_n: zero rozbieżności. Kontrola skończona uzupełnia, ale nie zastępuje rachunków ogólnych. Rachunek iloczynu x1x2 i identyfikację grup homotopii oceniono ręcznie.

Wynik: pierwszy niezależny odbiór 4/7 przykładów, sceptyczny odbiór przykładów 0/7. Teoria 2+1 pozostaje 29/29 jednostek, 13/13 dowodów, 7/7 sekcji. Zachowano wszystkie 43 etykiety, 13 dowodów, 7 przykładów. Bez zmian TeX, CI, PDF, integracji i globalnej kontroli zależności. Następnie pierwszy niezależny odbiór pozostałych trzech przykładów sekcji 6–7.
