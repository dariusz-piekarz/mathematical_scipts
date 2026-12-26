# LIE-20 — drugi lokalny czysty odczyt i domknięcie stabilizacji 2/2 (09.12.2026)

Właściciel LIE-owner. Źródło drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex, blob 874dc9a53b47c5ff7da00e20798862e61823222a niezmieniony od poprawki 8f9015878b7cfed610d29c049a7998cc482b426b. Poprzedni czysty odczyt: afba97df184ed2de1eb3357d97df4f073e342692, blob raportu e7ff2915534c35b74a27e441e8e9f71666b163d7. Zakres: wyłącznie dwie jednostki poprawione podczas drugiej stabilizacji, z pełnymi dowodami. Pozostałe 31 grup i 15 dowodów zachowują 2/2 na podstawie raportu 78e7caee78e81092b90cd31b978a553f0b0c6d8d.

| Jednostka | R3 | S3 | Dowód | Czyste odczyty |
|---|---|---|---|---|
| lie:thm:whitehead-two, w. 285–406 | PASS | PASS | PASS | 2/2 |
| lie:lem:levi-nilpotent-operators, w. 558–609 | PASS | PASS | PASS | 2/2 |

## Drugi odrębny odczyt Whiteheada II
Sprawdzono cztery kroki dowodu:
1. W przypadku współczynników trywialnych alternujący kocykl określa D przez niezdegenerowaną formę Killinga. Cykl omega([x,y],z)+omega([y,z],x)+omega([z,x],y)=0 daje dokładnie tożsamość derywacji przez niezmienniczość formy; wewnętrzność D prowadzi do b=−kappa(a,·), zatem d¹b=omega, a nie −omega.
2. Dla niezerowego nieprzywiedlnego modułu o nietrywialnym działaniu, nad ciałem algebraicznie domkniętym, ideał l dopełniający ker rho jest niezerowy i półprosty. Wierność ograniczenia rho|l pozwala zastosować lemat o formie śladu. Dobór B ma znaczenie: na jądrze jest formą Killinga, na l formą śladu. Para baz sprzężonych może być dobrana zgodnie z rozkładem ortogonalnym. C_B komutuje z rho, więc niezerowa przestrzeń własna jest całym M; I_M zdefiniowano przed jądrem operatora. W śladzie C_B składniki z ker rho są zerowe, pozostałe dają po 1. Stąd c=dim(l)/dim(M) w K i c≠0; nie używa się porządku ciała ani dodatniej określoności formy. d¹(b₀/c)=omega.
3. Weyl stosuje się do całego skończenie wymiarowego M; na trywialnym nieprzywiedlnym składniku wymiar wynosi 1. Projekcje i zanurzenia respektują działanie, więc sumowanie kobrzegów zachowuje d¹.
4. W kroku nad dowolnym K rozszerzenie skalarów zachowuje niezdegenerowanie macierzy Killinga i półprostotę. omega_L jest naprzemienne i spełnia warunek kocyklu przez trójliniowość. Rozwiązanie nad L implikuje rozwiązanie skończonego układu nad K, bo sprzeczny wiersz eliminacji Gaussa pozostałby sprzeczny po rozszerzeniu. Nie wymaga się nieprzywiedlności M_L.

R3: pełne hipotezy i przypadki zerowe. S3: konteksty czterech kroków, I_M, zakresy argumentów, bazy i działanie jawne. Znaki CE i hipotezy zależności zgodne. Brak nowych usterek.

## Drugi odrębny odczyt lematu o nilpotentności
Ideałowość n=[g,r] wynika z Jacobiego i ideałowości r. Przy d>0 rozszerzenie skalarów daje rozwiązalny ideał r_L i reprezentację na d-wymiarowej g_L spełniającą hipotezy twierdzenia Liego. Wspólna baza trójkątna dotyczy całej reprezentacji r_L, nie tylko pojedynczego elementu. Dla x∈g_L, y∈r_L operator D=ad_x zachowuje r_L; I i D⁰ oraz centralna zmienna formalna t są jawnie określone przed E(t). Iloczyn E(t)E(−t)=I wynika z współczynników dwumianowych; odwrotna kolejność identyczna, bo oba szeregi mają współczynniki będące potęgami D. Reguła iterowanej derywacji zapewnia zachowanie nawiasu współczynnikowo. Podobieństwo operatorów dołączonych jest nad przemiennym L[[t]], więc zachowuje wielomian charakterystyczny. Dla ustalonego i podstawienie X=λ_i(E(t)y) daje iloczyn skończonej liczby czynników równy zero; dziedzina całkowitości L[[t]] wymusza zerowość jednego z nich, nie wymaga rozłączności wartości własnych. Stałość λ_i(E(t)y) i współczynnik t dają λ_i([x,y])=0. Liniowość zapewnia zanikanie na rozpiętości nawiasów. Iloczyn d macierzy ściśle górnotrójkątnych w tej samej bazie jest zerowy, a zerowość macierzy po rozszerzeniu implikuje zerowość nad K. Dolny szereg centralny n ma gamma_{d+1}=0, zgodnie z indeksowaniem LIE-02; przypadek d=0 osobno. R3 i S3 PASS, dowód PASS; brak nowych usterek.

## Stan łączny
Pierwsza i druga czysta stabilizacja 33/33 grup teorii (21 jednostek formalnych + 12 grup tekstu ciągłego) oraz 17/17 dowodów. R3/S3 33/33 w obu czystych odczytach. Nie powtarzano 31 niezmienionych jednostek. TeX niezmieniony. Kontrola statyczna PASS: 23 unikalne etykiety, 51/51 różnych celów odsyłaczy źródłowo, zbilansowane środowiska; zależności 4/4 zgodne: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c; LIE-03 62c47b460862349d6fae32fa07697839883cb791; LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994; LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b. Sceptyczny odbiór 0/33, formalny DK-01 i E3/DG-01 otwarte. Bez P2, globalnego resolvera, CI/PDF, zmian rejestrów i aktywacji; pełny skan historii Git pozostaje otwarty. Integracja LIE-18–19 niezależna.

Następnie sceptyczny odbiór całego LIE-20: 33 grupy i 17 dowodów, przypadki brzegowe, sprawdzenie pełnego pokrycia DK-01 i formalne rozliczenie po uzyskaniu odpowiednich dowodów odbioru.
