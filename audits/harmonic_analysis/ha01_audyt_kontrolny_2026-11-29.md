# HA-01 — drugi odczyt matematyczny i kontrola integracyjna

Data: 29.11.2026. Badany blob: `00d918220ca288f69ac5b4961ca1baef864496fc`, commit `df7b0067ee82c9add2691cc1e540f4f98135dd71`.

## Odczyt dowodów (12/12)
- Postać rzeczywista: sprzężenie współczynników, czynnik 1/2, znaki części urojonej i parzystość poprawne.
- Dowolny okres: podstawienie t=2π(x−a)/L i normalizacja całki zgodne; izometria L² dotyczy funkcji kwadratowo całkowalnych.
- Półokres: czynniki 2/L oraz częstotliwości nπ/L poprawne; parzystość rozumiana prawie wszędzie, niezależnie od wyboru wartości końcowych.
- Bessel: ortonormalność i rzut skończenie wymiarowy, bez użycia zupełności układu.
- Najlepsze przybliżenie: rozkład ortogonalny i jednoznaczność minimum poprawne.
- Riemann–Lebesgue: aproksymacja w L¹, wyrazy brzegowe i znak przy całkowaniu przez części poprawne.
- Dirichlet: suma geometryczna, punkty usuwalnej osobliwości, wzór splotowy i całka jądra poprawne.
- Norma Dirichleta: podział całki, oszacowania sinusa, harmoniczna suma dolna i funkcja testowa do normy operatorowej poprawne.
- Nieograniczoność: zastosowanie Banacha–Steinhausa na rzeczywistej przestrzeni Banacha do funkcjonałów ewaluacji sum.
- Torus: Fubini, ortogonalność, dowolny skończony zbiór indeksów i rozdzielenie jądra prostokątnego.
- Bessel na torusie: rosnące skończone zbiory indeksów wyczerpują kratę.
- Riemann–Lebesgue na torusie: wybór maksymalnej współrzędnej, dwa wyrazy brzegowe i oszacowanie pochodnej poprawne.

## Odczyt przykładów (5/5)
- Półokres: A0=L, A_n=2L((−1)^n−1)/(n²π²), B_n=2L(−1)^(n+1)/(nπ). Kryterium Weierstrassa i argument przez granicę przy L sprawdzone; poprawnie odroczono identyfikację sumy.
- Prostokąt: współczynniki 4/(πn) dla nieparzystych n, sumy S1=S2, S3(π/2)=8/(3π) oraz wartości w punktach skoku poprawne.
- Funkcja liniowa: całkowanie przez części, znak i znikanie w punktach skoku poprawne.
- Funkcja kwadratowa: a0=2π²/3, a_n=4(−1)^n/n², użycie poprzedniego przykładu i kryterium Weierstrassa poprawne.
- Iloczyn na torusie: całkowalność przez Tonellego, rozkład Fubiniego, cztery współczynniki ±1/(4i) oraz rozróżnienie prostokątów sumowania poprawne.

## Integracja i ograniczenia
18 etykiet, brak duplikatów wewnątrz pliku, brak niezbilansowanych środowisk. [CI integracji DT/HA 46306495827](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46306495827) PASS dla badanego commitu; oba etapy (master/katalog/etykiety oraz SQLite/odsyłacze) zakończone sukcesem. Workflow nie kompiluje PDF i nie opublikował artefaktów PDF. Nie zaliczono kontroli wizualnej ani pełnego odbioru E3. Drugi odczyt przez tego samego asystenta nie jest recenzją zewnętrzną.

## Następny etap
Po kontroli PDF i domknięciu HA-01: wydzielenie jądra Dirichleta do HA-02 i materiału torusowego do HA-06, z zachowaniem etykiet, aliasów i mapy właścicieli. Przy relokacji ponowić audyt zależności oraz sprawdzić, czy HA-03 nie odwołuje się do wyników HA-06 bez uprzedniego wprowadzenia.
