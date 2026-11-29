# HA-06 — audyt kontrolny i pierwsza stabilizacja

Kandydat 79b9e0493e4cde850a7070c0b2dda3591d7180a5, 34 etykiety, 24 dowody, 7 przykładów. Drugi odczyt przez tego samego asystenta, nie niezależnego zewnętrznego recenzenta.

Kontrola matematyczna:
1. Ortogonalność i Bessel: Fubini, iloczyn delt Kroneckera, rzut na skończony układ i granica rosnących sum.
2. Riemann–Lebesgue: gęstość testowych, całkowanie przez części z uwzględnieniem ścian kostki, wybór maksymalnej współrzędnej.
3. Aproksymacje jedności: Jensen i Tonelli dają kontrakcję; gęstość poprzez odcięcie od brzegu i gładką aproksymację, oszacowanie ogona jądra. Iloczynowe Fejér/Poisson: suma zbiorów, normalizacja i geometryczny majorant.
4. Riesz–Fischer: gęstość, rzut, Parseval, zupełność, granica po skończonych zbiorach; jednoznaczność L¹ i odtwarzanie przez jednostajną zbieżność.
5. Półgrupa: mnożniki r^{sum|k_j|}, Fubini i jednoznaczność; silna ciągłość. Generator: konieczność i dostateczność warunku dziedziny przez Parsevala i zbieżność zmajoryzowaną, domkniętość i samosprzężoność przez test na współrzędnych, niedodatniość. Regularyzacja: maksimum v^m exp(-v), oszacowanie ilorazów różnicowych.
6. Krata: liczba punktów powłoki w normie maksimum i warunek a>d. Fréchet: zupełność w rodzinach seminorm; izomorfizm gładkich funkcji i szybko malejących ciągów, obustronne oszacowania, zniesienie wyrazów brzegowych. Regularność przy a>m+d.
7. Dystrybucje: wzrost wielomianowy z ciągłości, parowanie bez sprzężenia z odwróconym indeksem, jednoznaczność i odwrotność. Topologie słaba-* i silna poprzez izomorfizm testowych i jego działanie na zbiorach ograniczonych. Silna bezwarunkowa zbieżność szeregu i znak pochodnej (ik)^alpha.
8. Periodyzacja: jednostajne majoranty wszystkich pochodnych; podniesienie: rozkład jedności z odcięcia, okresowość, czynnik (2π)^d, zgodność regularnych dystrybucji. Poisson: normalizacja (2π)^{-d/2}, podstawienie i Jacobian, grzebień z transpozycji.
9. Splot: iloczyn współczynników i ciągłość podwójnego parowania, element neutralny; regularyzacja i różniczkowanie, silna granica przez sumowalną majorantę niezależną od testowej ze zbioru ograniczonego.

Przykłady 7/7: iloczyn cos x sin 2y i jego cztery współczynniki; ciąg 1/n i dokładny ogon L²; generator i norma 1/(exp(2t)-1) w kwadracie; dwa mnożniki exp(-3t), exp(-sqrt(5)t) i norma 1/2; delta i jej pochodne; theta z czynnikiem a^{-d/2}; regularyzacja pochodnej delty F1'=-sin x i pochodna jądra Poissona. Sprawdzone znaki i czynniki. Bez nowych usterek matematycznych wymagających zmiany kandydata.

Pierwsza stabilizacja: przebieg 46320793128, success, artefakt 15333358739. Pobrano ZIP, rozpakowano PDF (240 stron, 1795820 B), sprawdzono spis treści: HA06 s. 27–42, HA09 s. 43. Wyrenderowano i obejrzano trzy arkusze stron 27–32, 33–38, 39–43. Nie zauważono obciętych wzorów, kolizji ani błędów marginesów. Nie sprawdzano wizualnie wszystkich 240 stron.

Bloby trzech źródeł i kandydata zgodne z manifestem przed kolejnym przebiegiem. Druga stabilizacja uruchamiana przez zmianę komentarza w workflow. HA06 pozostaje nieaktywny do jej sukcesu.
