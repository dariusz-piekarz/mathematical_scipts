# AL-18 — druga stabilizacja norm macierzowych i uwarunkowania

Data: 2026-12-07. Odrębny pełny odczyt 4/4 sekcji, 4/4 dowodów na blobie 390c29d79128505a9a09a077d1c91efd63373a46. Bez koniecznych poprawek i bez zmiany TeX.

## Kontrola matematyczna

1. Normy indukowane. Definicje obejmują puste wymiary oddzielnie; dla dodatnich wymiarów supremum skończone. Sprawdzono ostrość oszacowania kolumnowego i wierszowego: normy wektorów testowych wynoszą dokładnie 1, a iloczyn współczynnika przez jego sprzężoną fazę jest jego modułem; także dla samych zer. Norma euklidesowa zgodna z SVD; macierz zerowa przy dodatnich wymiarach ma największą wartość osobliwą zero. Z oszacowania działania na pojedynczym wektorze, także zerowym, wynikają aksjomaty i zgodność z mnożeniem dla dowolnych trzech zgodnych wymiarów. Jeśli pośredni wymiar jest zerowy, wszystkie składniki iloczynu są puste. PASS.
2. Schatten. Sprawdzono, że dla p>1 i q sprzężonego funkcja skalarna ma minimum 0 także z uwzględnieniem końca u=0, a normalizacja działa bez założenia aksjomatów normy Schattena. Alternatywna kontrola warunku równości: dla skończonego p>1 liczby a_i^p/M^p i D_ii^q są identyczne, zatem spełniają warunek równości w nierówności Younga po normalizacji; w krańcach wybór D jest odpowiednio prostokątną tożsamością lub macierzą z jednym elementem 1. Zera na przekątnej nie wymuszają dzielenia przez zero, bo A≠0; dla A=0 świadkiem maksimum jest B=0. Ślad n×n po podobieństwie jest sumą a_i D_ii, nie zależy od arbitralnego dopełnienia baz w SVD. Charakterystyka wariacyjna dowodzi nierówności trójkąta bez koła logicznego. Dla c≠0 faza jest unitarna, a dla c=0 jednorodność jest bezpośrednia. Puste wymiary i mnożenie przez macierze unitarne/ortogonalne poprawne. PASS.
3. Uwarunkowanie. Sprawdzono odwrócenie porządku dodatniej listy wartości osobliwych, normę I oraz niezmienniczość względem skali. Niezależny argument odległości: dla dowolnej osobliwej B i jednostkowego x w jej jądrze mamy ||A-B||≥||Ax||≥sigma_n(A); perturbacja -sigma_n u_n v_n* usuwa ostatnią wartość osobliwą, osiągając tę granicę. To potwierdza zastosowanie istniejącego twierdzenia Eckarta–Younga z k=n-1, bez powielania dowodu w TeX. n=1 daje B=0; wszystkie mianowniki dodatnie. Definicja nieskończonego wskaźnika dla macierzy osobliwych nie jest użyta do dzielenia przez zero. PASS.
4. Zaburzenia. Dodatkowa kontrola odwracalności bez faktoryzacji: dla każdego y mamy ||(A+E)y||≥||Ay||-||Ey||≥(1/||A^-1||-||E||)||y||, gdyż y=A^-1 Ay. Współczynnik dodatni dokładnie przy theta<1; oszacowanie odwrotności jest takie samo jak w tekście. To niezależnie potwierdza prawidłowy porządek czynników i granicę. Dla E=0 drugie oszacowanie redukuje się do pierwszego; dla delta b=0 pozostaje względne zaburzenie macierzy; dla b+delta b=0 wciąż mianownik jest pierwotnym ||b||>0. Odejmowanie równań daje (A+E)delta x=delta b-Ex bez pomijania składnika E delta x, który znajduje się po lewej. Przejście do względnej normy prawej strony poprawne. Nie założono przemienności. PASS.

## Pomocnicza kontrola numeryczna

NumPy, generator domyślny z ziarnem 20261207. Macierze rzeczywiste i zespolone o rozmiarach 0–4, kwadratowe odwracalne 1–5, całkowite współczynniki losowane z [-3,3] (część rzeczywista i urojona), dla kwadratowych dodano 10I. Dla norm indukowanych 1,2,infinity; dla Schattena p=1,1.5,2,3,7,infinity. Dla perturbacji theta od 0 do 0.9, z pominięciem zerowych wektorów rozwiązania. Porównania z tolerancją 1e-9 * max(1,|a|,|b|). Wyniki:

| Kontrola | Liczba PASS |
|---|---:|
| Zgodność norm indukowanych z mnożeniem | 750 |
| Schatten dla pustych wymiarów | 108 |
| Norma maksymalizatora | 192 |
| Ślad maksymalizatora | 192 |
| Nierówność trójkąta Schattena | 192 |
| Iloraz wartości osobliwych | 120 |
| Odległość od macierzy osobliwych (świadek) | 120 |
| Osobliwość obcięcia SVD | 120 |
| Oszacowanie normy odwrotności po perturbacji | 355 |
| Oszacowanie zmiany prawej strony | 355 |
| Oszacowanie zaburzenia obu danych | 355 |
| Razem | 2859 |

Kontrola pomocnicza, nie dowód twierdzeń ani zastępstwo audytu. Brak przykładów w szkicu, nie dodano nowych.

## Zależności i status

Pięć blobów zgodnych z poprzednim raportem:
- chapters/pl/linear_algebra/03-odwzorowania-liniowe-jadro-i-obraz.tex: 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
- chapters/pl/linear_algebra/07-przestrzen-dualna-i-odwzorowania-dualne.tex: a46d4d5447752bef389a711697654c8de3bd95e0
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: 0ebdd22af0b85d4b0f3449e257394c70258283eb
- chapters/pl/linear_algebra/17-wartosci-wlasne-i-nierownosci-macierzowe.tex: 9a4e07619eda64faff518ce4a0813e0aefd56146

12 etykiet unikalnych, 15 wystąpień odsyłaczy i 10 jednoznacznych celów w szkicu i sprawdzonych źródłach, środowiska poprawnie zagnieżdżone. Stabilizacja teorii 2/2; sceptyczny odbiór 0/1. Nie wykonywano pełnego CI, kompilacji PDF, integracji ani renumeracji. Dotychczasowe aktywne rozdziały i ich formalne statusy bez zmian.
