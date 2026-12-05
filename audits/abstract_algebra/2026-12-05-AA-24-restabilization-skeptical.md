# AA-24 — sceptyczne potwierdzenie +1 po naprawie, 2026-12-05

Odrębny odczyt na 186d5255797016a2ec9f25cd7991f33e7c12e24e, zapis na 186d5255797016a2ec9f25cd7991f33e7c12e24e. Blob 5966b50b98f2de8ae8c857f15af6707a38968f8a oraz wszystkie 12 zapisanych zależności zgodne z dwiema stabilizacjami po naprawie. Uwzględniono AGENTS.md i aktualne standardy DG-01 oraz E. Ponownie pobrano źródło, odczytano 11 dowodów, 9 przykładów i uwagę. Nie wykryto koniecznej poprawki.

## Próby podważenia
- Pierścień zerowy: wspólna jedynka wymusza A=B=0, definicja całkowitości jest wyrażona przez równanie z n≥1; n=1, a_0=0 działa niezależnie od konwencji stopnia wielomianu zerowego. Wszystkie trzy warunki lematu prawdziwe. Dla A≠0, M zawierający 1 nie może być generowany przez rodzinę pustą. Argument wyznacznikowy nie wymaga wolności ani wierności działania na dowolnym module: tutaj 1∈M zapewnia przejście od anihilacji generatorów do równania w B. Macierz dołączona i wyznacznik działają nad pierścieniem przemiennym, współczynnik najwyższej potęgi jest 1.
- Przechodniość: nie zakłada skończoności całego B; wystarczają współczynniki jednego równania, ich skończona podalgebra i iloczyny generatorów. Przypadek m=0 jest jawny.
- Maksymalność: kontrakcja ideału pierwszego jest pierwsza; ilorazy są niezerowymi dziedzinami. Przy minimalnym równaniu c_0≠0, dla n=1 poprawiony wzór daje b⁻¹=-c_0⁻¹, dla n≥2 zwykłą sumę. Nie używa się odwracalności b w dowodzie jej istnienia. W drugą stronę odwrotność a istnieje w ciele B/q i całkowitość przenosi ją do A/p.
- Lying over: S może zawierać dzielniki zera, ale nie zawiera zera. Iniekcja lokalizacji opiera się na istnieniu t∈S i iniekcji A→B, nie na skracaniu t. S⁻¹B niezerowy; pA_p maksymalny przez opis jednostek. Going up zachowuje ścisłość przez różne kontrakcje, także dla łańcucha długości 0. Nieporównywalność: skracanie odbywa się dopiero w dziedzinie B/q_1; n=1 daje 1=0 po skróceniu, a wyższy stopień przeczy minimalności.
- Skończone włókna: tensorowanie nie wymaga płaskości; obie mapy opisane przez reprezentantów, czynnik t z lokalizacji staje się jednostką w ciele reszt. Niezerowość wynika z istnienia ideału nad p. CRT stosowane do różnych maksymalnych ideałów, r=1 bezpośrednio; ograniczenie r≤m także gdy rozważamy dowolną skończoną podrodzinę. Bez utożsamiania liczby punktów z krotnościami. Wymiar Krulla: obie nierówności dotyczą dowolnych skończonych łańcuchów, również przy nieskończonym supremum.
- Wymiar wielomianów: dla n≥2 moniczność po zmianie trójkątnej daje zarówno skończoność modułową, jak iniekcję; f z p_1 jest niezerowy i niestały, iloraz niezerowy. Łańcuch w ilorazie zachowuje r-1 ścisłych inkluzji. AA-22 nie wymaga twierdzenia o wymiarze z AA-24, AA-23 daje niezależne podstawy, więc brak kołowego dowodzenia. Stopień transcendencji wyłącznie w przypadku dziedziny.
- Przykłady: sprawdzono moniczne równanie 3+2√2 i sprzeczność parzystości dla 1/2, istnienie dowolnie dużych podciał domknięcia F2 oraz brak skończonej liczby generatorów modułu; rozkłady 5,3,2 w Z[i] (dla 5 co najwyżej dwa ideały z bazy 1,i, dla 3 iloraz jest ciałem, dla 2 jedyny ideał pierwszy i jego kwadrat); lokalizacja Z[1/2] niecałkowita i bez ideału nad (2). Ostrze: dowód nie wymaga charakterystyki różnej od 2 lub 3, rozdzielenie parzystych i nieparzystych potęg, Frac(A)=K(t), całkowite domknięcie K[t] z PID, niegłówność przez brak wykładnika 1, poprawna kontrakcja ideału (t). Kontrprzykład z Q rozróżnia algebraiczność rozszerzenia ciał i całkowitość pierścieni.

25/25 wystąpień odsyłaczy rozstrzygniętych jednoznacznie w 13 sprawdzonych źródłach, środowiska zbilansowane. Zależności:
- chapters/pl/abstract_algebra/09-pierscienie-idealy-i-homomorfizmy.tex: ee2571b14268c5b02146afc91da7cea83eb03fa7
- chapters/pl/abstract_algebra/10-podzielnosc-dziedziny-euklidesowe-i-idealy-glowne.tex: 5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc
- chapters/pl/abstract_algebra/11-pierscienie-wielomianow-i-kryteria-nierozkladalnosci.tex: 2f2acd42686a863c26294c0dcdf44ccad76a0954
- chapters/pl/abstract_algebra/12-pierwiastniki-idealow-i-lokalizacja-pierscieni.tex: 3b434de8c555b8ed7c86141e4f25947a94a77f74
- chapters/pl/abstract_algebra/16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex: c5875d5f80df3dfc69a7842c8afc1b8c22c1a794
- chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex: f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f
- chapters/pl/abstract_algebra/19-ciala-ulamkow-i-konstrukcje-liczb.tex: 6c3168fdb5170625112b35f855137f31011dc7ee
- chapters/pl/abstract_algebra/22-lemat-normalizacyjny-noether.tex: bdc116b28c4518d16167e295ef5fd15c055cdb9d
- chapters/pl/abstract_algebra/23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex: 89246f6082d4d103f9d43dcc6c9c5c628983b21e
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: ca2041609035de1bbe8ce390ccc23c0369d726fb
- chapters/pl/galois_theory/01-rozszerzenia-cial-i-ciala-rozkladu-wielomianow.tex: 7f5a40d32455edb3dd1958b3f1561892d33b8218
- chapters/pl/algebraic_geometry/03-punkty-osobliwe-i-geometria-lokalna-krzywych-algebraicznych.tex: 0c592cd50458d9d4b24101e242012de536a46bf3

**2+1 PASS merytorycznie dla AA-24.** AA-22,23,25 mają wcześniejsze potwierdzenia. Cała partia AA-22–25 domknięta merytorycznie; formalne E3/DG-01 pozostają otwarte do odbioru technicznego. Bez zmian TeX i przykładów. Manifest AA do aktualizacji; nie wykonano pełnego CI ani kontroli finalnego PDF. Globalny audyt odłożony do ukończenia całego AA.
