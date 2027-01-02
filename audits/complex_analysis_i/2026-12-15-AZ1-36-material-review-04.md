# AZ1-36 — opracowanie sekcji 4

15.12.2026. Przydział: drafts/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex, gałąź az1-36-material-review-2026-12-15. Blob wejściowy f8fa84fbb7f0e264910df53e0a4d63b9e30636f5, wyjściowy 40060c9d37c6fb6827e9bbb99c14fb35e9731409, commit b285d97a1cd8f43681fedf21f2d8ca8a4487734f. Plan ITER6 f519a795a9fc842bb2f1c353a92d48e2c81c7aa4. Sekcje 1–3 zachowano bajtowo (wyłącznie dopisanie sekcji 4).

## Zakres szkicu

1. az1:lem:divisor-enumeration: wyczerpanie U istniejącym wynikiem AZ1-35; rozłączne skończone warstwy nośnika, powtórzenia z krotnościami, skumulowane długości list; każdy zwarty podzbiór U zawiera tylko skończenie wiele wyrazów ciągu. Korzystamy z własności wyczerpania, nie z warunku dotyczącego składowych dopełnienia. Nie powtarzamy dowodu Rungego.
2. az1:lem:domain-product-arguments: dla obszaru właściwego B=C\U jest niepusty domknięty. Uzasadniono istnienie punktu najbliższego b_n w B przez ograniczony ciąg minimalizujący. Dla a_n niezerowych o odległości od B >=1 stosujemy w_n(z)=z/a_n, w przeciwnym przypadku w_n(z)=(a_n-b_n)/(z-b_n). Funkcje holomorficzne na U, 1-w_n ma dokładnie jedno zero proste w a_n. Dowód p_K(w_n)->0: dla dużych |a_n| obie gałęzie mają małe argumenty; dla ograniczonych |a_n| warunek opuszczania zwartych podzbiorów U daje d_B(a_n)<eta, a mianownik jest jednostajnie ograniczony od dołu przez dodatnią odległość K od B. Rozliczono arbitralne epsilon i wszystkie dostatecznie duże n. Bieguny dotyczą w_n, nie E_n o złożonych argumentach.
3. az1:thm:weierstrass-domain: dla U=C odsyłacz do sekcji 3, dla skończonego (także pustego) nośnika ograniczenie wielomianu. Dla nieskończonego nośnika usuwamy zero w 0 i przywracamy czynnikiem z^k (k=0, gdy 0 poza U), stosujemy oba lematy i f_n=E_n(w_n). Z p_K(w_n)<=1/2 od pewnego indeksu otrzymujemy majorantę e*2^(-n-1). Twierdzenie o iloczynie holomorficznym i wniosek o krotnościach dają nieidentycznie zerowy F z dzielnikiem m', a W=z^k F ma zadany dzielnik m. Nie ma potrzeby przyjmować jednospójności.

## Zależności i kontrola

Odczyt AZ1-35 blob 77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c: az1:thm:runge-exhaustion, pełna teza i dowód wyczerpania. AZ1-02 blob 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0: az1:thm:complex-derivative-rules, iloraz i składanie. AZ1-09 blob a4d65eb2a4b36b2d7c34be313b291b8da818c559: az1:thm:local-zero-factorization, kontrakt odczytany w poprzednim etapie sekcji 3. Trzy wystąpienia kwalifikowane w sekcji 4. 3 nowe jednostki formalne, 3 dowody; łącznie 13 jednostek, 10 dowodów, 14/14 unikalnych etykiet, 20/20 lokalnych odsyłaczy bez braków, 26 wystąpień atlasref, zgodny stos środowisk. Kontrola statyczna, nie jest odbiorem wykonawczego resolvera ani PDF.

R3/S3 sekcji 4, stabilizacja 2+1, E3/DG-01 i pełna kwerenda archiwalna pozostają otwarte. Bez nowych samodzielnych przykładów, aktywacji, kompilacji, zmian ITER6, mastera i rejestrów produkcyjnych.

Następnie AZ1-36 — audyt naprawczy sekcji 4, trzy jednostki i trzy dowody: enumeracja z krotnościami, minimum odległości od dopełnienia, jednostajność na zwartych zbiorach w obu gałęziach i dla ograniczonych zer, iloczyn E_n(w_n) i czynnik z^k. Następnie sekcja 5 (realizacja i jednoznaczność dzielnika przy wykorzystaniu istniejącego lematu o ilorazie, bez powielania). Bez ponawiania sekcji 1–3.
