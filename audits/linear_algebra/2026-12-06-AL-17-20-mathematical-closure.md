# AL-17–20 — zamknięcie merytoryczne i przygotowanie manifestu

Migawka 387005b1f61f3f6e119e296501309df2cd057f12. Bloby AL-17–20: 5c175e72b264b00124b370fb703c6626f6e80abf, 5585eb9cacb929cdb2e8aefc8469a94d7a3e7472, 3b988ec0881dbe7c9b0583b7362adbf05bd92eb7, a893350161a66a54ba6d664a8738dd3409f07581. Zależności AL-14, AL-16, AA-17: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7, f69eea630279c7d78d4b85dea9e5fe9293f66d22, b15987f20c458a3c1ac64ba62edd548f10af2563 — zgodne. AL-17–19: 2+1 zachowane z raportów 2026-12-06-AL-17-20-skeptical-02-01.md i 2026-12-06-AL-19-skeptical-AL-20-notation-02.md. Nie powtarzano ich audytów.

## AL-20 — sceptyczny odczyt 2+1

Odczytano cały rozdział. Rozkład na moniczne czynniki nierozkładalne: indukcja po stopniu oraz lemat Euklidesa z tożsamości Bézouta. Klasy [g]_f: warunek równości klas, także jednostkowy mianownik. CRT: dobrze określoność, liniowość, podzielność przez iloczyn parami względnie pierwszych czynników, konstrukcja e_i=u_i h_i o kongruencjach 1 dla i i 0 dla pozostałych; s=1 obejmuje pusty iloczyn h_1=1. Jednoznaczność bloków pierwotnych: uzupełnianie zerami z lewej daje łańcuch podzielności, a czynnik o maksymalnej liczbie bloków zapewnia dodatni stopień każdego g_i; jednoznaczność AL-19 i rozkład na nierozkładalne odzyskują wszystkie krotności. Wymiar zero osobno. Filtracja jąder: izomorfizm przez mnożenie p^(a-k), dobrze określoność i skracanie w K[t], k=0 oraz k>=a, blok innego czynnika daje odwracalność z Bézouta; brak p daje pustą sumę, przyrosty zliczają bloki. Baza odwróconych potęg u=t-lambda daje jedynki nad przekątną, również a=1; zgodność z Jordanem.

Sześć przykładów: CRT nad Q (q(1)=2); J3(0)+J1(0) (0,2,3,4,4); diag(1,1,2) (wyrównanie (1,1),(0,1), błędne p²,q nie tworzą łańcucha); q=t²+1 nad R (0,4,6,6); p=t²+t+1 nad F2 (0,2,4,4, p²=t⁴+t²+1); J3+J3 kontra J3+J2+J1 (jądra 2 i 3 mimo identycznych chi i m). Bez nowych usterek; wcześniejsze 2/2 potwierdzone. Nie zmieniono źródeł TeX.

## Manifest

Porównano drzewo z ostatnim zaakceptowanym manifestem z a3930498346d600f76b6d67c567bbfba8a7f6371: zmienione wyłącznie AL-17–20, pozostałych 21 źródeł bez zmian. Porównano kolejność z katalogiem books.json. Odtworzono SHA-256 i długość UTF-8 dla czterech źródeł zgodnie z algorytmem tools/generate_measure_manifests.py; implementację kontrolnie zweryfikowano na abc oraz wszystkich czterech poprzednich blobach względem starego manifestu. Wynik:
- chapters/pl/linear_algebra/17-postac-jordana.tex ed5446a27d9262f44730f0931df5a187240e1e343809ccd3dcf51dcf27a9ec32 23551 B
- chapters/pl/linear_algebra/18-rozklad-jordana-chevalleya-i-funkcje-macierzy.tex b77e18618aeb63415ecb44de4cacae012d99c074e1949535ac3408e37c42d203 22768 B
- chapters/pl/linear_algebra/19-postac-frobeniusa-i-czynniki-niezmiennicze.tex 54adbe1eaf4c29a943aa55108fe87a77744281e84c570c8404863090b4dd367c 22999 B
- chapters/pl/linear_algebra/20-dzielniki-elementarne-i-bloki-pierwotne.tex e97e1c6159cc745fe4a2cea33096f806d356132c59e76b232807798f33cfde10 22368 B
Nie uruchomiono samego generatora w checkoutcie; zgodność sprawdzi właściwa bramka CI.

Wynik: AL-17–20 merytorycznie 2+1; E3/DG-01 formalnie nadal 16/25. CI, PDF i wykonanie listingu AL-17 oczekują. Zapis raportu i manifestu wyzwala workflow AL/TS i standardy.
