# AZ1-24 — druga stabilizacja, partia 1: sekcje 1–2

12.12.2026. Przydział AZ I, gałąź az1-integration-2026-12-08. Źródło a0473e57cee7ab3d64278ef11914cdaf242cf7de (commit ff9787e9b80556753bc067e488938d04067b06a4), zgodne z pierwszą stabilizacją 7/7 sekcji. Odrębny drugi odczyt wierszy 1–995; bez zmian źródła.

| Jednostka | R3 | S3 | Wynik drugiego odczytu DG-01 |
|---|---|---|---|
| az1:def:logarithmic-energy | PASS | PASS | Niepusty zwarty K, miary probabilistyczne, Dirac, logarytm rozszerzony i znak. Przekątna domknięta, produktowe σ-ciało borelowskie przez przeliczalną bazę; dolne ograniczenie −c_K i skończona całka części ujemnej. Także K jednopunktowy. |
| az1:thm:energy-logarithmic-potential | PASS | PASS | Przedłużenie przez zero zachowuje addytywność i masę, regularność przez przecięcie domkniętego aproksymantu ze zwartym K. Znak energii przeciwny do potencjału AZ1-22; Tonelli dla L+c_K i odjęcie skończonej stałej, także dla +∞. |
| az1:thm:logarithmic-energy-lsc | PASS | PASS | L_m ciągłe również na przekątnej; dla ustalonego m zbieżność przekrojów h_j do h jednostajna dzięki wspólnemu modułowi ciągłości i skończonej sieci K. Fubini, następnie wąska zbieżność dla ciągłego h; granica dolna po j przed granicą po m, MCT dla nieujemnego przesunięcia. |
| az1:def:logarithmic-capacity | PASS | PASS | Dolne ograniczenie infimum zapobiega −∞; wykładnicza daje skończoną pojemność, dodatnia dokładnie przy istnieniu skończonej energii. Pusty zbiór osobno, nie wyróżnia się minimizera nieskończonej energii. |
| az1:thm:equilibrium-measure-existence | PASS | PASS | Skończone V, ciąg minimalizujący i zwartość ciągowa P(K); półciągłość i definicja infimum dają dokładnie V. |
| az1:def:mutual-logarithmic-energy | PASS | PASS | Skończone masy, dolne ograniczenie całki, symetria z Tonellim; energia miary zerowej i przedłużenie oznaczenia zgodne. |
| az1:lem:log-kernel-gaussian | PASS | PASS | Całka exp(−ts) po [r²,R²] daje różnicę wykładniczych podzieloną przez t. Tonelli dla nieujemnego jądra i σ-skończonych miar; MCT i całka 1/s dają czynnik 2. r=R daje zero, r=0 rozbieżność przy zerze, nie tylko nieskończoność w jednym punkcie. |
| az1:lem:gaussian-energy-positive | PASS | PASS | Rozwinięcie w dwa szeregi z dodatnimi a_{p,q}, bezwzględna jednostajna majoranta exp(4tM²), ważone momenty i Cauchy–Schwarz. Zerowa suma kwadratów wymusza równość każdego momentu; mnożenie aproksymantów Stone'a–Weierstrassa przez e^(−t|z|²) daje równość całek dowolnej rzeczywistej funkcji ciągłej. Jednoznaczność reprezentacji regularnych skończonych miar daje równość miar, również zerowych. |
| az1:thm:mutual-logarithmic-energy-finite | PASS | PASS | Reprezentacja przesuniętego jądra przez nieujemny iloraz; dla t≤1 kontrola R_K², dla t>1 całkowalna poprawka exp(−tR_K²)/t. Skończone energie własne kontrolują całki Q_t/t w ogonie, nierówność średniej daje kontrolę mieszanej. Skończoność dolnej granicy i bezwzględna całkowalność czterech jąder, przekątna miary zero. |
| az1:def:logarithmic-energy-difference | PASS | PASS | Przedstawienia różnicy równoważne równości sum miar; dwukrotna liniowość na ograniczonym L_m daje identyczne kombinacje całek. Wszystkie sześć granic skończone przez energię wzajemną i MCT po przesunięciu; zgodność z energią dodatnią przez drugą miarę zerową. Nie odejmuje się nieskończoności. |
| az1:thm:logarithmic-energy-positive-zero-mass | PASS | PASS | Równe masy dokładnie usuwają stałe i poprawki wykładnicze w kombinacji trzech skończonych całek. Pozostały licznik nieujemny, dla różnych miar ściśle dodatni przy każdym t>0. Ciągłość w t i przedział wokół 1 dają dodatnią dolną granicę całki bε/(2(1+ε)); przypadek miar równych daje zero. |
| az1:thm:equilibrium-measure-uniqueness | PASS | PASS | Średnia miar ma masę 1; cztery produkty i skończona energia mieszana uzasadniają I(τ)=V(K)−I(μ−ν)/4. Minimalność i dodatniość dla różnicy równej masy wymuszają zero, następnie równość miar. |

Tekst ciągły odczytany wraz z definicjami metryki, miar, funkcji charakterystycznej χ, zbieżności wąskiej, M_+(K), parametrów Q_t i jego ciągłości, całkowalności |L| oraz niezależności przedstawienia różnicy. Nie stwierdzono koniecznej korekty ani nowej jednostki. 8/8 dowodów, 12/12 jednostek numerowanych i tekst ciągły.

## Zależności i status

17/17 wystąpień kwalifikowanych, 12 różnych celów, 7 źródeł zgodnych z pierwszą stabilizacją: AZ1-22 8a849fff11c18af19a7ff5006a190be130d9ea8e, ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c, ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f, ME-22 cc46a9d4b50bf67e0ebc5fe7581157a88255287f, ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b, AM2-12 c846bf7f73a59bfed77b980705875842e55d5fc4, ME-21 87a497048f3ffde0bffb4898d00dfe6e92eb80be. Odczytano sformułowania, sprawdzono hipotezy zastosowań; 12/12 lokalnych ref istnieje. Nie uruchomiono produkcyjnego resolvera. 

Pierwsza stabilizacja 35/35, druga 8/35 (2/7 sekcji), sceptyczny odbiór 0/35. Bez aktywacji i zmian ITER6. Odczyt API, brak checkoutu wykonawczego, CI/PDF, pełna historia archiwalna, centralne rejestry i formalny odbiór otwarte. Następnie drugi odczyt sekcji 3–4 (12 dowodów i 14 jednostek).
