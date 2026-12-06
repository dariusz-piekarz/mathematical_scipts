# HA-07 — pierwszy czysty audyt przykładów E (30.11.2026)

Blob kanoniczny po aktywacji: 6233ccd528e8ab65b0217487cddaf629f0c8f539. Odczytano wszystkie trzy przykłady i obliczenia bezpośrednio w pliku kanonicznym.

- `ex:ha-dft-four-samples`: sprawdzono wszystkie cztery współczynniki DFT z normalizacją bez czynnika w transformacie prostej, wszystkie cztery współrzędne wzoru odwrotnego oraz Parsevala z czynnikiem 1/N.
- `ex:ha-dft-harmonic`: zweryfikowano rozkład Eulera, trzy sumy geometryczne, indeksy 0,1,7, symetrię zespoloną, fazy po przesunięciu o dwie próbki, odtworzenie sinusa i Parsevala.
- `ex:ha-dft-padding`: obliczono splot liniowy, zawijanie dla N=2, transformaty dopełnionych wektorów, cztery iloczyny współrzędnych i cztery współrzędne odwrotnej DFT; wynik (3,10,8,0) jest zgodny ze splotem liniowym.
- Tekst ciągły: sprawdzono zgodność z definicją DFT, wzorem odwrotnym i twierdzeniem o splocie; nie ma odrębnych obliczeń przykładowych poza trzema wskazanymi przykładami.

Nie znaleziono luk; pierwszy czysty odczyt 1/3. Wymagane drugi czysty odczyt, potwierdzenie sceptyczne i wspólne CI/PDF na aktualnej wersji.