# AZ1-24 — audyt naprawczy sekcji 2

12.12.2026. Wejście aca12b115625bee61a8633bf3507d8a8574c903b, stary blob 89410e25fe926526d075f31414fc7acd4e07216a, nowy 08293f99155a61821a91f37661707d3e850aef8a. Sekcja 1 bajtowo identyczna. AGENTS kandydata i ITER6, standardy R3/S3, DG-01 i CI odczytane. Pięć źródeł bezpośrednich zależności sekcji 2 zgodnych z poprzednim raportem (AM2-12, ME-21/08/12/20); nowy cel ME-12::thm:product-measure-12 istnieje, dodatkowy odsyłacz do ME-08::thm:mct. Nie uruchomiono produkcyjnego resolvera.

## Poprawki
1. S3-01: dziedzina i przeciwdziedzina energii wzajemnej
2. S3/R3-02: rozszerzenie I, typ i właściciel miary produktowej
3. S3-03: parametry przed użyciem
4. DG/R3-04: całka niewłaściwa jako całka Lebesgue’a
5. DG-05: jawne obliczenie przy r=0
6. S3-06: jawny typ Q_t
7. S3-07: typ współrzędnych i współczynników
8. R3/S3-08: istnienie M
9. S3-09: typ momentów
10. S3-10: struktura C(K,R)
11. S3-11: kwantyfikacja z,w
12. S3-12: kwantyfikacja w oszacowaniu
13. DG-13: pełne oszacowanie małych parametrów
14. R3/S3-14: całkowalność rozszerzonego jądra
15. R3-15: przypadek wartości nieskończonej przed liniowością całek
16. S3-16: jawna dziedzina energii różnicy
17. R3/S3-17: miarowość i ustalone przedstawienie
18. S3-18: typ indeksu obcięcia
19. R3/DG-19: jawna niezależność i zgodność definicji
20. DG/S3-20: jawne ścisłe oszacowanie dodatniości
21. DG-21: jawny rozkład miary produktowej

## Odczyt jednostek i dowodów
- Kontekst M_+(K), regularność i masa: ME-20 stosowalne do skończonych miar na zwartym metrycznym K; R3 bez defektu, S3 uzupełnienia w deklaracjach. 
- az1:def:mutual-logarithmic-energy: L≥−c_K, część ujemna całkowalna, masa produktu skończona; Tonelli po przesunięciu o c_K, symetria także w przypadku +∞, miara zerowa daje zero. R3/S3 doprecyzowane.
- az1:lem:log-kernel-gaussian (1/5): dla r∈[0,R], t>0 różnica wykładnicza jest nieujemna, reprezentacja przez całkę po [r²,R²] i Tonelli dają ∫1/s. r=R daje zero, r=0 daje +∞, wartość przy s=0 na zbiorze miary zero. R3/S3 uzupełniono rachunki i typy.
- az1:lem:gaussian-energy-positive (2/5): szereg w dwóch współrzędnych, majoranta exp(4tM²), ważna także M=0 z potęgą zerową. Jednostajna zbieżność i skończoność miar pozwalają całkować. Cauchy–Schwarz dla sum skończonych, granica skończona, równość drugiej tezy implikuje identyczność wszystkich momentów ważonych. Stone–Weierstrass dla rzeczywistej podalgebry zawierającej stałe i rozdzielającej punkty, aproksymacja exp(t|z|²)g, jednoznaczność miar przez ME-21. R3 bez błędu zasadniczego, S3 doprecyzowano.
- az1:thm:mutual-logarithmic-energy-finite (3/5): przesunięte jądro nieujemne, Tonelli dla skończonego produktu i sigma-skończonego dt. Małe t kontroluje R_K²; dla t>1 poprawka exp(−tR_K²)/t całkowalna z R_K≥1. Dwie energie własne skończone implikują całkowalność Q_t/t na ogonie, nierówność średniej daje energię wzajemną skończoną. R3/S3 uzupełniono kwantyfikatory, oszacowanie i przypadek przekątnej miary zero.
- az1:def:logarithmic-energy-difference oraz dowód dobrego określenia w tekście: E(K) jawnie określona, różnica jest miarą ze znakiem; dla dwóch przedstawień alfa+beta'=alfa'+beta, równość całek obciętych po obu zmiennych, Fubini, MCT po dodaniu stałej, sześć skończonych granic, brak ∞−∞. Zgodność z energią nieujemnej miary przez przedstawienie z zerem. R3/S3 uzupełniono, dowód niezależności rozpisano.
- az1:thm:logarithmic-energy-positive-zero-mass (4/5): równa masa usuwa stałe i poprawki wykładnicze w trzech skończonych całkach; nieujemny licznik, dla różnych miar ściśle dodatni, ciągłość i dolne oszacowanie na przedziale wokół 1 dowodzi ścisłej dodatniości. Nie twierdzimy, że energia każdej miary nieujemnej jest nieujemna. R3 bez błędu zasadniczego, S3 i uzasadnienie doprecyzowano.
- az1:thm:equilibrium-measure-uniqueness (5/5): istnienie z sekcji 1; minimizery o masie 1 i skończonych energiach; średnia probabilistyczna, rozkład produktu sprawdzony na prostokątach, L całkowalne względem wszystkich czterech produktów, rachunek I(tau)=V−I(mu−nu)/4. Minimalność i dodatniość wymuszają zero oraz równość miar. R3/S3 bez błędu zasadniczego, rozpisano rozkład produktu.

Audyt naprawczy 5/5 dowodów, 7/7 jednostek numerowanych, dodatkowo argument niezależności oraz tekst ciągły. 21 lokalnych grup zmian. Etykiety zachowane (15), 17 atlasref (12 celów), 12 lokalnych ref; kontrola statyczna składni i etykiet PASS. Czyste odczyty po naprawach jeszcze niezaliczone, formalne DK-01/E3/DG-01 otwarte. Brak nowych przykładów, aktywacji i zmian ITER6. CI tytułu AZ1-12: 49021232707 success na aca12b115625bee61a8633bf3507d8a8574c903b, bramki terminologiczne 49021232729/49021232695 success; wizualny odbiór PDF artefaktu 16637285324 jeszcze otwarty. Następnie sekcja 3: zbiory o pojemności zero, własności wariacyjne miary równowagi i twierdzenie Frostmana, z właściwym znakiem P z AZ1-22.
