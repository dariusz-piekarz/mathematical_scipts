# ALG — pierwsza czysta stabilizacja lokalna, partia A (07.12.2026)

Migawka wejściowa 6a7b2f627735a82b1debcc28de0f4b9d91a35228; brak równoległych zmian w chwili rozpoczęcia. Zakres określono na podstawie porównania dec1401660188dfc4ea382140fb359efc052b428...6a7b2f627735a82b1debcc28de0f4b9d91a35228. Uwzględniono pełne środowiska zawierające zmienione wiersze, odpowiadające tezy/dowody i bezpośrednie przesłanki. Nie wykonywano pełnego DG-01 ani E3 po raz kolejny. Numery wierszy odnoszą się do migawki wejściowej.

| Rozdział | Środowiska z dodanymi/zmienionymi wierszami | Wynik |
|---|---:|---|
| ALG-04 | 1 | PASS |
| ALG-06 | 12 | PASS |
| ALG-07 | 4 | PASS |
| ALG-08 | 7 | PASS |
| ALG-09 | 11 | PASS po równoważnej korekcie symbolu |
| ALG-10 | 13 | PASS po równoważnej korekcie wskazania rozdziału |
| Razem | 48 | 6/6 rozdziałów |

Ponadto odczytano zmieniony komentarz w ALG-07 w.1228 oraz nagłówek i zdanie wprowadzające ALG-10 w.464,471. Licznik 48 oznacza środowiska z dodanymi wierszami, nie liczbę niezależnych dowodów ani przykładów.

## Odczyt i wyniki

- ALG-04, w.2923–2952, dodatkowo 2988–3019: pięć przesłanek z ALG-14 jest jawnie przyjętych, nie są wnioskami z rozdziału o krzywych. Krzywa rzutowa jest noetherowska i rozdzielona; skończoność pochodzi z twierdzenia Serre'a, znikanie z acyklicznego pokrycia. Zgodność zakresu dualności Serre'a dla gładkiej krzywej i snopa odwracalnego zachowana. Blob ae439f8c70f08db07b339bf94118b71202a7ca52.
- ALG-06, w.241–255,582–596,704–715,717–725,727–776,778–788,793–890,912–953,970–1010: forma przecięć jako wynik przyjęty, porównanie w ALG-07 nie jest przesłanką odwrotną. W klasyfikacji 27 prostych warunek 3a²−6a−5≤0 daje a=1,2 i odpowiednio 15 oraz 6 krzywych oprócz 6 wyjątkowych. Rachunki dotychczasowe niezmienione. W poprawionej uwadze w.941–953 sprawdzono od nowa klasę H−ΣE_i, jej kwadrat 1−|I|, przecięcie z −K równe 3−|I|; dla 3,4,5,6 punktów odpowiednio (−2,0),(−3,−1),(−4,−2),(−5,−3). Każdy przypadek wyklucza obfitość; zakres obejmuje wszystkie sześć punktów. Pierwszy odczyt rachunkowy tej lokalnej korekty PASS; niezależny sceptyczny odbiór pozostaje. W dowodzie K3 znikanie H¹(O), H²(O(-4)) oraz H¹(O(-4)) i H⁰(O)=C zgodne z ALG-14. Blob 559b2657062a3114bab9407e9d75cbf209070f80.
- ALG-07, w.266–301,507–579,810–927,982–1004: stopień wiązki na normalizacji nie wymaga klas Cherna przed ich wprowadzeniem. Dla filtracji liniowej wzór na klasy Cherna jest jawnie przyjętym składnikiem konstrukcyjnym; iniektywność nie jest przedstawiana jako dowód tego wzoru. W lemacie przyrostu RR dokładny ciąg po zastosowaniu iloczynu tensorowego z wiązką odwracalną i adjunkcja dają D·C+(C²−K·C)/2. Dwie bardzo obfite klasy z ALG-16, Bertini i niezmienniczość Q przy ±C dają Q(D)=0. Blob 40e05404d3f68f90cf3baa5c56ca45fa6e854cea.
- ALG-08, w.150–172,586–630,734–814,824–896: dla C całkowitej RR z −C daje 2p_a−2=C²+K·C, dwa ujemne całkowite przecięcia i nieujemność p_a wymuszają obie wartości −1; zerowy defekt normalizacji daje gładkość. W plurigenera normalność i kowymiar dwa pozwalają przedłużyć funkcję, a wzór projekcji działa dla wiązki odwracalnej. W MMP każdy krok biwymierny zmniejsza rho, przypadek fibracji nad krzywą ma ujemny stopień mK na ogólnym włóknie, a nad punktem −K obfity. Zmiany terminologiczne nie zmieniają rachunku. Blob 1458e32ba9242911759cd7031cba8c9a7a66eb47.
- ALG-09, w.384–474,735–812,872–935,1055–1069: w aktualnym dowodzie Chowa pełna wierność i równoważność kategorii zachowują monomorfizm, po generowaniu I(d) surjekcja O(-d)^r→I daje dokładnie snop ideałów jednorodnych równań stopnia d. Graf holomorficzny jest zamknięty i zredukowany, jego algebraiczna projekcja właściwa. Kryterium Kodairy jest analityczne i nie używa GAGA przed rzutowością; znak zmiany formy Cherna poprawny. Przy nierówności liczb Bettiego stwierdzono pojedynczą niespójność symbolu M zamiast X; poprawiono na X^an, bez zmiany dowodu (L^{n-k} jest iniektywne, więc L jest iniektywne dla k<n). Przykłady z torusem, powierzchnią Hopfa i krzywą eliptyczną zmienione jedynie terminologicznie; historyczny E3 zachowany. Blob po korekcie e40a0729808cb6dc923f38cf67d4fd88c79e3c6f.
- ALG-10, w.247–280,305–343,464–585,602–679,727–773,954–975,1027–1041: słabe twierdzenie Lefschetza dla przekroju zanurzenia Veronese'a stopnia d, n=3; izomorfizm π₁ i dualność dają b₁=b₃=0. Jawne porównanie klas Cherna, stopień h²=d, rozwinięcie (1+h)^4/(1+dh). Wskazanie „poprzedniego rozdziału o klasach Cherna” zmieniono na ALG-07 (nie ALG-09); treść przesłanki ta sama. Rozkład Lefschetza: dla k=0,1 baza, dla k≥2 izomorfizm L^{n-k+2} rozdziela H^k na P^k i LH^{k-2}. W liczbie Picarda forma Kählerowska reprezentująca dokładnie c₁(H) uzasadnia zastosowanie relacji Hodge'a–Riemanna; jądra równoważności numerycznej i c₁ zgodne. Dla rodzaju geometrycznego H⁰ oraz H¹(O(-4)) znikają, zatem restrykcja jest izomorfizmem, także d=4 daje 1. Dla d<4 stopień ujemny na ogólnej krzywej. Blob po korekcie da30dd342cfb349fcf852615137c720a1429d66f.

## Techniczne rozliczenie dwóch równoważnych korekt

f7575f0fa6763b944cb5aefeaa4f25b875f2e514 (ALG-09: symbol X^an zamiast M);
ed023dc10097697247c040d22b8228d15eaeea34 (ALG-10: wskazanie ALG-07 zamiast poprzedniego rozdziału).
Porównanie wejścia z ed023dc wykazało dokładnie dwa zmienione pliki, każdy +1/−1; sekwencje label/begin/end zachowane. Nie zmieniono tez, rachunków, przesłanek matematycznych ani etykiet. Korekty równoważne redakcyjnie, nie resetują stabilizacji. Bez nowych usterek matematycznych w odczytanym zakresie. Nie uruchomiono CI ani kompilacji, nie odebrano PDF; nie nadano nowych formalnych statusów rejestrowych.

Pierwsza czysta stabilizacja: 6/12 rozdziałów. Następna partia ALG-16,19,21–24. Drugi czysty odczyt i sceptyczny odbiór dotkniętych jednostek otwarte.