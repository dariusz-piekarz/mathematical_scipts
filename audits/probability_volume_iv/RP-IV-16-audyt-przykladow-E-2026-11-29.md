# RP IV-16 — pierwszy audyt szczegółowości przykładów

29.11.2026. Blob wejściowy 59b2eb6d1da454e1ae4501797925c28412ecfca2; blob po zmianach a670a2896c6804f1608299254a4fb50e9e7cf28c; commit 016b6ccb72a61f644513d934147111f3552ce391.

Przeczytano i rozbudowano 2/2 przykładów i 2/2 zadań rozwiązanych. Wyprowadzono dokładny i asymptotyczny iloraz wariancji średniej, liczebność efektywną oraz mnożnik błędu standardowego dla dodatniej i ujemnej autokorelacji. Dla łańcucha dwustanowego rozwiązano układ stacjonarności, sprawdzono niezależność, wyprowadzono warunkową log-wiarygodność, pochodne, maksima i przypadki brzegowe oraz rachunek dla konkretnej ścieżki. Rozpisano kowariancję, korelację i alternatywny argument przez zdarzenia zerowych zliczeń w oknach Poissona. Dla n=200 obliczono dokładną korektę AR(1). Poprawiono także literówkę w dowodzie wzoru na wariancję (mnożenie przez n, nie 1/n) i terminologię zbieżności zmajoryzowanej. Zachowano wszystkie etykiety, zagnieżdżenie i liczbę środowisk.

Faktycznie uruchomiono 10/10 grup testów Python/SymPy/Fraction: 120 porównań wzoru skończonego z bezpośrednim sumowaniem, ilorazy asymptotyczne, stacjonarność, warunek niezależności, pochodna i krzywizna log-wiarygodności, liczby przejść, monotoniczność przy przypadkach brzegowych, macierz kowariancji zliczeń Poissona, iloraz prawdopodobieństw zerowych zliczeń, korekta dla n=200. Wszystkie przeszły. Testy nie zastępują dowodów ogólnych.

Sprawdzono siedem odsyłaczy źródłowo: trzy lokalne, dwa w obrębie tomu IV (rozdziały 13 i 15) i dwa do tomu II (etykiety ch:ctmc, ch:gauss z prefiksem II- dodawanym przez externaldocument w books/pl/probability_volume_iv.tex). Początkowa kontrola dosłownej postaci prefiksowanych etykiet nie znalazła ich; weryfikacja mechanizmu xr-hyper potwierdziła ich konstrukcję. Nie potwierdzono obecności plików aux ani hiperłączy w PDF.

CI: tylko dwa przebiegi AMI i AMII skipped, brak combined statuses. Kompilacja i PDF niepotwierdzone. Pozostaje ponowny przegląd czterech rozbudowanych jednostek, siedmiu uwag, tekstu ciągłego, jednego źródła TikZ i niezależny odbiór. Status E2; audyt ogólny bez zmian.
