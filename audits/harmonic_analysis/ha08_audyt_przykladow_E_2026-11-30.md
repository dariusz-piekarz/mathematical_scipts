# HA-08 — pierwszy czysty audyt przykładów E (30.11.2026)

Blob kanoniczny po aktywacji: e88eec5f7e161e4981d27dfbfcde524c1be50fa3. Odczytano wszystkie cztery przykłady.

- `ex:ha-fft-four`: podział parzyste/nieparzyste, transformaty długości 2, czynniki obrotu, cztery wyjścia i rachunek kosztu w modelu liczącym także mnożenie przez 1; zgodny z rekurencją kosztu twierdzenia.
- `ex:ha-fft-aliasing`: równość próbek częstotliwości różniących się o fs, DFT harmonicznej z ortogonalności charakterów oraz symetria cosinusa dla indeksów 3 i 5.
- `ex:ha-fft-shannon-sinc`: bezpośrednia całka dla t=0 i t≠0, próbki sinc, pojedynczy niezerowy wyraz rekonstrukcji; związek z brakiem jednoznaczności przy aliasingu.
- `ex:ha-fft-hann`: trzy sumy geometryczne w DFT okna, współczynniki 0,1,N−1, przesunięcie widma przez modulację, wartości przy N=8 i odróżnienie od okna prostokątnego.
- Tekst ciągły: przejrzano odwołania do HA-07 i twierdzeń Shannona; nie znaleziono dodatkowych odrębnych obliczeń przykładowych.

Nie znaleziono luk; pierwszy czysty odczyt 1/3. Wymagane drugi czysty odczyt, potwierdzenie sceptyczne i wspólne CI/PDF na aktualnej wersji.