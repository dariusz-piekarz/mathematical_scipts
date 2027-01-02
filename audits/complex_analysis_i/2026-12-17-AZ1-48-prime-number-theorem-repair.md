# AZ1-48 — pojedynczy audyt naprawczy rozszerzenia o twierdzenie o liczbach pierwszych

17.12.2026. Baza odczytu `d628902532e83f7e96bbe92c27c716dd3ea8cdd8`. Jednostki i dowody: 5/5, trzy nowe sekcje oraz cały tekst ciągły między nimi. Szkic `drafts/pl/complex_analysis_i/48-rozszerzenie-twierdzenie-o-liczbach-pierwszych.tex`, blob `0aabe5285f3acb10ae377c920b3e27bebcbafbe6` → `75adae993d4ceb5cedc6b0263139bdea4d5ebcb3`. Aktywny rozdział `4243185a48ab1836fd493dd08ea35715b680f5a4` niezmieniony. Wpisy E3/DG-01/S3/R3 z poprzedniego odbioru 43 rozdziałów zachowane; audyt wyłącznie delty.

## Wynik odczytu i naprawy

| Jednostka (az1:) | Odczyt i naprawa |
|---|---|
| lem:zeta-euler-log-derivative | Obie majoranty są skończone dla sigma>1: pochodna z k=1 na osi rzeczywistej jest szeregiem o składnikach jednego znaku. Doprecyzowano enumerację par (p,k), typ L i funkcji von Mangoldta, różniczkowanie B oraz dzielenie przez niezerową funkcję dzeta. Normalna zbieżność pozwala przegrupować i różniczkować, wyłączenie n=1 zachowane. Dodano rzeczywiste odsyłacze AM1-09, AM2-11. |
| thm:zeta-zero-free-line | Nieujemny wielomian trygonometryczny daje nierówność iloczynową. Biegun prosty w 1, zero co najmniej pierwszego rzędu w 1+it, holomorficzność w 1+2it (t≠0) dają oszacowanie O(sigma−1) i sprzeczność. Dopisano wyraźnie przejście od exp L do log modułu. |
| Tekst o pasie krytycznym | Zapisano rozkład Lambda(1−it), sprawdzono skończoność i niezerowość wszystkich czynników (argument Gamma o Re=1/2), F(it/2) nie jest zerem dla t≠0, wartość zeta(0) wyklucza pozostały punkt. Hipoteza Riemanna pozostaje hipotezą; nie używana w dowodzie. |
| lem:newman-tauberian | Zdefiniowano całki Riemanna składowo i transformatę, podano współczynniki szeregu g_T oraz majorantę, jawne przejście do całkowitości g_T i holomorficzności g przez ciąg g_m. Parametryzacje obu półokręgów i łamanej, zbiór K częściowo prostokątny, dodatnia odległość od dopełnienia U (również U=C), przyrost argumentu 2pi, homotopia do stałej dla punktów poza U. Wyraźne hipotezy twierdzenia o residuach, residua g_T(0),g(0), addytywność całki. Na półokręgach majoranta 2M/R² poprawna, na końcach jądro znika. Dla łamanej odcięcie po ell/2 daje Re z ≤ −ell/2 i ograniczenie B(2delta+2R)exp(−Tell/2)+Bell; wyraźna kolejność T→∞, ell→0, a potem dowolny R. Zastąpiono niezdefiniowany operator length długością łamanej. |
| Kontekst pi, theta, psi i lem:chebyshev-estimates | Zdefiniowano typy, indeksy i pustą sumę, jawnie uzasadniono podzielność iloczynu różnych liczb pierwszych. Dyadyczne oszacowanie 4x log2 oraz suma wyższych potęg ≤C0 sqrt(x) log(x)/log2; przypadki x=1 i 1≤x<2 uwzględnione. |
| thm:prime-number-theorem | Doprecyzowano dziedzinę f, całkę wykładniczej i skończone przybliżenia transformaty. Całka ogona od log N zanika dla Re s>1; znak i czynnik 1/s poprawne. Ekspansja zeta=h/(s−1) daje dokładnie −1/(1+z)−h'(1+z)/((1+z)h(1+z)), więc osobliwość usuwalna. Zweryfikowano hipotezy Newmana, obie alternatywy monotoniczności oraz kryterium Cauchy'ego z AM1-32. Końcowe oszacowania liminf ≥1 i limsup ≤1/a dla każdego a∈(0,1) dają żądaną granicę. |

Nie wykryto błędnej tezy ani błędu rachunkowego. Naprawiono niepełne uzasadnienia, typy i odsyłacze. Nie dodano niezleconych przykładów ani nowych wyników. Odczyt naprawczy zakończony; nie jest to formalne E3, DG-01 ani DK-01.

## Zależności i rozpoznanie materiału

Aktualny blob aktywnego AZ1-48 i dwa wcześniej przypięte bloby AZ1-11/16 zgodne. Wszystkie cele poniżej odczytano na bazie audytu, a ich hipotezy porównano z konkretnymi zastosowaniami. Wykorzystano ogólne narzędzia już należące do innych rozdziałów; nie kopiowano ich dowodów.

- AZ1-05 — `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex`, `6222a5802e34522ed653c221130382be4ec78243`.
- AZ1-07 — `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`, `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`.
- AZ1-11 — `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`, `d65646d3192f9a5a5396e7f7d8767c84af357ffe`.
- AZ1-16 — `chapters/pl/complex_analysis_i/16-teoria-residuow.tex`, `d1a4fdb4883d3250f72366190751fe294fb2c04e`.
- AZ1-47 — `chapters/pl/complex_analysis_i/47-funkcje-gamma-i-beta.tex`, `9cb1657189ff34fe95e59511961d280ab1f4cc0a`.
- AM1-09 — `chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex`, `4b9c0d0e64d07e895df55dee35619bfa91183783`.
- AM1-32 — `chapters/pl/mathematical_analysis_i/32-calki-niewlasciwe.tex`, `21a26f2ab5f4bea21ed0d36fe13f83334b276af7`.
- AM2-11 — `chapters/pl/mathematical_analysis_ii/11-szeregi-potegowe.tex`, `f56c1a4531d06da2d374a634544f40f5dc2fb273`.

Kwerenda aktualnego drzewa `473e9e507ab3d945a59703c65d7b740d44c93a17` (nietrunkowane): wszystkie 27/27 źródeł TeX pod archive/pl pobrano z zgodnym SHA. Trafienia symbolu zeta w pięciu archiwach ALG-04 są zmiennymi całkowania we wzorze Cauchy'ego; dodatkowe przeszukanie tych pięciu plików pod kątem liczb pierwszych, Newmana, Mangoldta, Taubera i funkcji dzeta nie wykazało trafień. W pozostałych 22 plikach brak trafień użytego filtra. Razem z wcześniejszą kwerendą aktywnego AZ I i indeksu kodu brak wykazanego konkurencyjnego właściciela dowodu. Nie był to pełny skan treści wszystkich gałęzi historycznych; ograniczenie zachowano jawnie.

## Statyka i następny krok

Pięć zachowanych etykiet, brak kolizji z aktywnym AZ1-48, 9/9 lokalnych wystąpień ref, 11/11 kwalifikowanych atlasref do 8 właścicieli, stos środowisk zbilansowany; 5/5 dowodów. Kontrola statyczna lokalna, nie produkcyjny resolver. Bez uruchamiania CI/PDF, zmiany aktywnego rozdziału lub rejestrów formalnych. Przed aktywacją rozliczyć równoległy zakres galerii kolorowania dziedziny bez nadpisywania cudzych zmian.

Następnie: jeden wspólny E3/DG-01 dla pięciu nowych dowodów i całego tekstu ciągłego, wraz z krytycznym odczytem; potem jeden wspólny S3/R3 z osobnym wynikiem obu kryteriów.
