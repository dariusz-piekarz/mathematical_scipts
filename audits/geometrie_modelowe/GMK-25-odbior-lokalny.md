# GMK-25 — odbiór lokalny
Baza: 371ea30e66c9b5b48fc1f69b15d93545145098a2, draft/geometrie-modelowe.
Zakres: nowy rozdział 25, master 01–25, plan. Źródła 01–24 bez zmian.
SHA256 GMK-25: dc2c6c84c3ebce38a3ddce51cea0e9da0381e6af44919967b9ba5452f2b425f4.

## Audyt naprawczy, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyka oraz hipotezy/semantyka) zakończone. Wszystkie główne twierdzenia poprawne, doprecyzowano dziedziny, typy, kierunki i warunki brzegowe. Osobny odczyt zmienionych fragmentów BBK i granicznego KBK potwierdził poprawność.
- Definicja i oznaczenia: R3 PASS (domknięty obszar wypukły, parami różne niewspółliniowe wierzchołki i geodezyjne boki, kąty niezdegenerowane); S3 PASS (d_H, długości dodatnie bez górnego ograniczenia, miary kątów w (0,π), normalizacja i forma Minkowskiego).
- Twierdzenie cosinusów dla boków, BKB i BBB: R3 PASS (jednostkowe wektory styczne, konstrukcja dowolnych danych BKB, izometryczność obrotów i odbić, konieczność i dostateczność ostrych nierówności, przypadki równości); S3 PASS (dane i odpowiadające sobie wierzchołki, dziedziny arccos i cosh, forma). Niejednoznaczność BBK: R3 PASS (dwa dodatnie rozwiązania po przekształceniu wzoru cosinusów, BKB); S3 PASS (dane i zakres parametrów).
- Twierdzenie sinusów i cosinusów dla kątów: R3 PASS (symetryczny dodatni wyznacznik D, rozwinięcia tożsamości); S3 PASS (skalary, zakresy, dodatnie mianowniki).
- Suma kątów i porównanie boków z kątami: R3 PASS (suma cotangensów dodatnia, cosinus malejący, porównanie znaku sinusów); S3 PASS (niedomiar, miary i notacja).
- KKK i KBK: R3 PASS (oba kierunki istnienia, jedyność, jawny rachunek odwrotny i brak skończonego trójkąta w przypadku granicznym, wspólny punkt idealny dla symetrycznej konfiguracji); S3 PASS (dane i argumenty funkcji odwrotnych, zakresy kątów i długości).
- Twierdzenie Pitagorasa i zależności w trójkącie prostokątnym: R3 PASS (rozwinięcie cosinusów, odwrotność, sinus, cosinus i tangens, cotangensy); S3 PASS (kąt prosty przy C oraz dodatniość boków i ostrość pozostałych kątów).
- Przykład porównawczy: E3 PASS, dane b=c=π/3 i α=π/2 w trzech geometriach dają 1.480960979, 1.318116072 i 1.593008279. Granica euklidesowa: R3 PASS (rozwinięcia Taylora, kontrola reszty przez nierówność trójkąta, granica po przeskalowaniu); S3 PASS (definicja reszty O, parametry i zmienna).
- Sześć diagramów: obie reprezentacje trójkąta, BKB, BBB z przypadkami granicznymi, porównanie geometrii, KBK i trójkąt prostokątny. Punkty idealne oznaczone pustym kołem; opis rzutu i skali.
E3: 36000 konfiguracji testowych (12000 SAS/BBB, 12000 AAA, 12000 prostokątnych), sprawdzono prawa sinusów i cosinusów, warunki istnienia, sumę kątów, zależności dla trójkątów prostokątnych. PASS. Testy liczbowe nie zastępują dowodów.

## Odbiór techniczny
Reader: 25 dokumentów, 1210 jednostek, 402 etykiety, 341/341 odsyłaczy, zero ostrzeżeń, duplikatów i brakujących celów.
PDF: 239 stron, GMK-25 od s. 231; 509 prawidłowych linków wewnętrznych, zero widocznych komend LaTeX, brak ostrzeżeń odsyłaczy i Overfull; jedno wcześniejsze Underfull w GMK-07. Ogląd wszystkich nowych stron. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-26 — dwusieczne, symetralne i okręgi trójkąta.
