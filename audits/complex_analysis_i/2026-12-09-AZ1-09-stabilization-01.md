# AZ1-09 — pierwsza czysta stabilizacja teorii

Wejście 558434f2588189378767b2fa336d7d199c85f0aa, niezmieniony blob f19902d8567bb532817c8e7b965e4466107565d5. Odrębny pełny odczyt po dwóch raportach naprawczych. 22/22 grup w tej samej inwentaryzacji; R3/S3 PASS w zakresie odczytanym. Nie dokonano zmian TeX.

| Grupa | Wynik i niezależna kontrola |
|---|---|
| 1. Wstęp i konwencje | PASS. d_C o jawnej dziedzinie, przypadek K=E=C, w^0=1 także dla w=0 przed pierwszym użyciem. |
| 2. Taylor na kole | PASS. Z domknięcia w U wynika c∈U, dla ustalonego z wewnątrz żaden mianownik nie znika na okręgu. q<1, oszacowanie reszty także dla z=c; f ograniczona na zwartym śladzie. S_N ciągłe, jednostajna granica na tym samym śladzie, zastosowanie AZ1-05 do N≥1, liniowość, współczynnik 1/(2πi), n! z AZ1-08. Promień ≥r przez sprzeczność i normalna zbieżność z AM2-11. |
| 3. R_U(c) | PASS. Infimum dodatnie z otwartości, skończone dla niepustego dopełnienia, +∞ dla U=C. Każde domknięte koło o mniejszym promieniu w U. |
| 4. Największe koło | PASS. Dla dowolnego z∈W_c dobór skończonego r pomiędzy odległością a R_U(c), niezależność współczynników. Supremum dolnych ograniczeń promienia, w tym przypadek nieskończony. |
| 5. Maksymalność i rozróżnienie promieni | PASS. Dla t>R_U(c) punkt dopełnienia w D(c,t), brak twierdzenia o równości promienia szeregu z odległością i o zbieżności brzegowej. |
| 6. Oszacowania współczynników | PASS. n! dodatnie, M_r istnieje, dla koła otwartego ograniczenie f spełnia hipotezy AZ1-08; n=0 i M=0 dopuszczalne. |
| 7. Definicja analityczności | PASS. Lokalny ciąg zespolony, dodatni skończony r, zbieżność w każdym punkcie koła, bez zakładania holomorficzności. |
| 8. Równoważność | PASS. Puste U, dla pozostałych punktów kierunek Taylor; odwrotnie zbieżność w całym kole wymusza ρ≥r>0, AM2-11 daje pochodną zespoloną, lokalność ilorazów różnicowych. |
| 9. Jednoznaczność | PASS. Wystarcza lokalna analityczność w c, pochodne ograniczenia; oba szeregi na wspólnym kole, AM2-11 gwarantuje identyczne współczynniki. |
| 10. Akapity końcowe sekcji 2 | PASS. Lokalność wszystkich pochodnych oraz różnica między analitycznością zespoloną i rzeczywistą; C-liniowość w każdym punkcie. |
| 11. Lokalny rozkład | PASS. Pierwszy niezerowy współczynnik istnieje z dobrego uporządkowania. Przesunięty ogon zbieżny także w c; promień ≥s. m=0 nie jest zerem, m≥1 daje zero, h(c)≠0 i mniejsze koło niezerowania. Rozłączność z lokalnie zerową funkcją. Jednoznaczność przez Taylor g na D(c,t/2), porównanie współczynników i iloraz poza c. |
| 12. Definicja krotności | PASS. Wyłącznie dla zera funkcji niezerowej lokalnie; m≥1, pochodne istnieją, brak skończonej krotności dla funkcji lokalnie zerowej. |
| 13. Charakterystyka krotności | PASS. (1)→(2) z definicji, (2)→(1) wyklucza lokalne zerowanie, (2)→(3) z rozkładu, (3)→(2) przez zmniejszenie koła i jednoznaczność. Izolowanie. |
| 14. Punkt skupienia | PASS. Każde koło zawiera inny punkt A; punkt skupienia nie musi leżeć w A. |
| 15. Zasada identyczności | PASS. F=f-g, lokalny rozkład wyklucza przypadek (2) przy punkcie skupienia; B niepusty, otwarty i względnie domknięty w U, spójność daje B=U. |
| 16. Izolowanie i skończoność | PASS. Funkcja nieidentycznie zerowa na obszarze, brak punktu skupienia wewnątrz. Zwartość K daje skończone podpokrycie kół z najwyżej jednym zerem; K puste dopuszczalne. |
| 17. Identyczność z pochodnych | PASS. Wszystkie rzędy także zero, wspólny szereg w otoczeniu c, zasada identyczności. |
| 18. Niespójne U | PASS. Koło i składowa spójna z punktem wspólnym mają spójną sumę, maksymalność daje otwartość składowej; punkt skupienia pozostaje na tej składowej. |
| 19. Lokalna odwrotność | PASS. C∞ w sensie rzeczywistym z AZ1-08 spełnia C¹ w AZ1-02; niezerowanie pochodnej i wzór na pochodną odwrotności. |
| 20. Lokalna postać potęgowa | PASS. Krotność f-f(c) istnieje. h(c)≠0, a^m=h(c) z wykładniczej, h/h(c) w D(1,1/2) z dodatnią częścią rzeczywistą. Log dobrze określony, holomorficzny, u^m=h, u(c)=a, ψ'(c)=a≠0. W otwarte jako przeciwobraz koła, φ bijekcja z holomorficzną odwrotnością, f=f(c)+φ^m. |
| 21. Lokalna liczba przeciwobrazów | PASS. ε=ρ^m, wartość centralna ma dokładnie jeden przeciwobraz, dla v≠0 dokładnie m różnych pierwiastków z AM1-19 i każdy ma moduł <ρ. Bijekcja przenosi wszystkie rozwiązania do W; obraz całego W jest kołem. |
| 22. Lokalna różnowartościowość i zakończenie | PASS. Niezerowa pochodna wystarcza; różnowartościowość na N wyklucza lokalną stałość, f'(c)=0 dawałoby m≥2. Obraz N∩W otwarty przez ciągłą odwrotność φ; m pierwiastków wartości (t/2)^m wewnątrz koła, sprzeczność w N. Nie użyto późniejszych twierdzeń. |

Kontrola statyczna PASS: 17 etykiet, 14 dowodów, 25 lokalnych i 38 kwalifikowanych wystąpień (28 różnych kwalifikowanych celów); brak kolizji z ośmioma sprawdzonymi zależnościami, brak brakujących i przyszłych lokalnych celów, środowiska poprawnie zagnieżdżone. Wszystkie osiem blobów zgodne z raportem naprawczym. Na ITER6 ea74e1a14a7f603d9879acb406abf0eaa55a4e48 potwierdzono identyczne AM1-19 (86d78d009448c7fd734a7bd1c85c22112aa5c95a), AM2-11 (e44d2457e289f3ddaf34a90d937859e61bdc5c70), GT-08 (51b5cd2adf19a0345510bd14d5c0ac318cef3ae1).

Pierwsza czysta stabilizacja 22/22; nie stwierdzono konieczności zmian matematycznych. Bez nowych przykładów, CI, PDF, aktywacji i formalnych awansów. Pełne archiwa, wykonawczy resolver oraz odbiory centralne otwarte. Następnie drugi odrębny czysty odczyt wszystkich 22 grup.
