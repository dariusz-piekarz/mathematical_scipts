# AZ1-08 — druga czysta stabilizacja teorii

Wejście c8c947652850be0d3a10075be0ae8410a5d90263, źródło drafts/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex, blob ef92fab91e4c586a2c6f4d2b47a7015d13536905. Odrębny pełny odczyt po stabilization-01, bez poprawek.

| Grupa | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Wstęp i konwencje | PASS | PASS | d_C ma jawny typ, argumenty i wzór; O(U) określona dla otwartego U, orientacja i notacja kół przywołane. Zakres nie obejmuje indeksu drogi. |
| az1:thm:cauchy-integral-disk | PASS | PASS | Podpokrycie istnieje także dla U=C; dodatnie minimum promieni i rzut promieniowy gwarantują D(c,R) w U bez niejawnego założenia niepustego dopełnienia U. z jest w większym kole, g_z ma wartość w z i jest ciągła, holomorficzna poza z. Hipotezy wersji jednopunktowej Cauchy'ego są spełnione; całka jądra ma właściwy znak i orientację. |
| Uwaga brzegowa | PASS | PASS | Nieokreśloność jądra na brzegu nie jest utożsamiana z twierdzeniem o nieistnieniu jakiegokolwiek przedłużenia całki. |
| az1:thm:cauchy-kernel-derivative | PASS | PASS | Ślad może mieć samoprzecięcia lub być punktem; dowód używa wyłącznie zwartości, ciągłości i długości. Dla m≥1 rozkład różnicy potęg po podzieleniu daje wykładniki m-j oraz j+1, łącznie m+1. Dla h=0 Q jest określona niezależnie od ilorazu różnicowego. Jednostajna ciągłość Q daje wspólne tau dla wszystkich ζ, a ML pozwala przejść do granicy bez dzielenia przez M lub L. |
| Notacja pochodnych wyższych | PASS | PASS | Rekurencja na funkcjach o wspólnej otwartej dziedzinie, nie zakłada istnienia kolejnych pochodnych; rząd zerowy określony. |
| az1:cor:cauchy-kernel-higher-derivatives | PASS | PASS | Indukcja jednocześnie zapewnia istnienie i holomorficzność pochodnej, współczynnik (n+1)! i potęgę n+2 w kolejnym kroku. |
| az1:thm:cauchy-higher-derivatives | PASS | PASS | Równość funkcji na otwartym kole można różniczkować lokalnie, bez różniczkowania zmiennej drogi. Każde p ma koło o domknięciu w U; globalne pochodne wynikają indukcyjnie z lokalnych, niezależnie od spójności U. Przypadek pusty nie wymaga wyboru koła. |
| Uwaga o regularności | PASS | PASS | Ciągłość f′ uzyskana po dowodzie wzoru; wzmianka o Greenie nie stanowi przesłanki. |
| az1:cor:holomorphic-real-smooth | PASS | PASS | U_R jest otwarty dzięki identyfikacji liniowej izometrycznej. Różniczka G_n wynika z różniczkowalności zespolonej f^{(n)}. Każda kolejność iteracji pochodnych cząstkowych daje czynnik i za każde różniczkowanie po y; wszystkie pochodne ciągłe, co spełnia kryterium AM2-17. |
| az1:cor:cauchy-mean-value | PASS | PASS | Parametr rzeczywisty t, pochodna ire^{it}, mianownik re^{it} niezerowy. Zmiana skończonej liczby wartości na końcach zgodna z AM1-30 składowo. Ciągłość funkcji podcałkowej i czynnik 1/(2π). |
| az1:thm:cauchy-estimates | PASS | PASS | M_r z twierdzenia o maksimum, skończony i nieujemny. L=2πr, mianownik r^{n+1}; ML daje r^{-n}. Przypadki n=0 i M_r=0 nie wymagają dodatkowych hipotez. |
| az1:cor:cauchy-estimates-open-disk | PASS | PASS | Promienie r_j należą do (0,R), ciągłość r↦n!M/r^n przy R>0; brak niedozwolonego podstawienia wartości f na brzegu. |
| Zapowiedź Liouville'a | PASS | PASS | Nie ma odwołania dowodowego do przyszłego twierdzenia. |
| az1:thm:morera | PASS | PASS | Każdy trójkąt w lokalnym kole jest trójkątem w U, ciągłość g odziedziczona, kryterium funkcji pierwotnej nie wymaga holomorficzności g. F jest holomorficzna z definicji pierwotnej; jej pochodna jest holomorficzna z wcześniejszego wyniku. |
| az1:cor:holomorphic-local-characterization | PASS | PASS | Wszystkie cztery implikacje rozliczone, wspólny warunek ciągłości pozwala zastosować Morerę; (2) wymaga funkcji pierwotnej jedynie na lokalnym kole. |
| Ograniczenie lokalności | PASS | PASS | 1/z na C bez zera jest przypadkiem pierścienia z promieniami 0 i +∞ z AZ1-05; historyczny kontrprzykład bez ponawiania obliczenia. |
| Zapowiedź analityczności | PASS | PASS | Przyszłe zastosowanie bez cyklu dowodowego. |

Sprawdzono zgodność wszystkich ośmiu blobów zależności z stabilization-01. AM1-30, AM2-17, AM2-35 identyczne także z aktualnym na moment kontroli ITER6 490f9b5415b65fc2d73ae8c44f808356863a602f. Kontrola statyczna źródła: 4 sekcje, 11/11 unikatowych etykiet, 10 dowodów, 13 lokalnych wystąpień (wszystkie cele przed użyciem), 26 kwalifikowanych wystąpień, 20 różnych kwalifikowanych celów; ich istnienie zachowane na zgodnych blobach. Stos środowisk pusty, brak błędów zagnieżdżenia.

Wynik: druga czysta stabilizacja 17/17; teoria 2/2 na niezmienionym blobie. Nie nadawano formalnych statusów, nie uruchamiano CI, bez aktywacji i zmian ITER6. Pełne archiwa, wykonawczy resolver i odbiór techniczny otwarte. Brak nowych przykładów. Następnie odrębny sceptyczny odbiór wszystkich 17 grup.
