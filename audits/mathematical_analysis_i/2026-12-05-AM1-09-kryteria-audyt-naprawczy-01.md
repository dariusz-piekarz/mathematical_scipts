# AM1-09 — audyt naprawczy kryteriów 05.12.2026

Projekt b945f07507e9b198ea11f23977dbf8ae38bcb7f9 → 79a506fab6d306d7371733ebe2d2c6e14bbd67bf (d2e23ed). Baza AM1-09 10251e17d1c8bb4a63730be96b3a8430caeb30c4; AM1-07 f9e23f4fff1c6f56e3aab607902115f3438ddfa3, AM1-08 1af2ecf738f6386d1f96cf56479f3bae98cd3f0c. AGENTS e04809614aa56d6c23f22238d041df655b4a62a1. Odczyt naprawczy, nie czysty.

- Kummer: dodatniość obu ciągów od m, mnożenie przez a_{n+1}, teleskopowanie z dodatnim końcem, ograniczenie sum; w części rozbieżności monotoniczność p_n a_n i porównanie z szeregiem odwrotności. Dopisano jawny wybór progu c także dla +infty oraz próg 0 dla limsup.
- Raabe: podstawienie p_n=n i K_n=R_n-1, rozbieżność harmonicznego. Doprecyzowano granicę rozszerzoną i nierozstrzygalny próg r=1.
- Gauss: kontrola błędu n epsilon_n, prawa potęg istnieją w AM1-07; dodano dokładne odsyłacze oraz indukcję wykazującą wzrost q^k bez późniejszych funkcji. Dla alfa=1 prawidłowy iloraz b_n/b_{n+1}, zbieżny majorant t_n również dla C=0, wybór ogona <1/2, indukcja iloczynowa oraz dodatnie oszacowanie harmoniczne. Nie wymaga teorii iloczynów nieskończonych z AM1-12.
- Lemat harmoniczny: H_{2^j}<=1+j przez rozłączne bloki; hipoteza nierosnącego ciągu w zagęszczaniu spełniona. Druga teza z teleskopowania odwrotności, bez przejścia przez log.
- Bertrand: p_n=nH_n, p_{n+1}=(n+1)H_n+1, dokładnie K_n=B_n-1. Przeniesiono wzmiankę o równoważności logarytmicznej do planu późniejszego dowodu (nie używać niezdefiniowanego log w aktywnym AM1-09).
- Przykłady pozostają propozycjami w komentarzach, nie są częścią odbieranego tekstu. Potrzebne do E3: Kummer (konieczność rozbieżności odwrotności); Raabe (obie strony progu); Gauss (przypadek krytyczny); Bertrand (próg 1, oba zachowania). Nie przyznano E3. 
- Późniejsze powiązanie w AM1-19 można otrzymać bez rachunku różniczkowego: po konstrukcji ciągłego log naturalnego log((1+1/n)^n)→log e=1, zatem log(1+1/n)/(1/n)→1. Sumowanie nierówności (1-eps)/n <= log(1+1/n) <= (1+eps)/n od ustalonego N, teleskopowanie, dzielenie przez H_m→infty i przejście m→infty daje log(m+1)/H_m→1; log(m+1)-log m→0. Dla przeliczenia liminf/sup użyć dodatniego czynnika H_n/log n→1. Wymaga osobnego sprawdzenia zależności AM1-19.

Stabilizacja 0/2. Bez zmiany aktywnego AM1-09, bez CI tego projektu. Odbiór migracji otwarty: Linux run 47504492130 job 145625660024, 1388 testów, 2 FAIL, 12 SKIP (AT/DG manifest unikatowych etykiet: lem:forma-lokalna-odcinajaca; TO: thm:de-rham). Nie naprawiano innych skryptów w tym zadaniu.
