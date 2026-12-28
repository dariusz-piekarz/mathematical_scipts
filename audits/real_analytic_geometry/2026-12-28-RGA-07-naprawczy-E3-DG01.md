# RGA-07 — recenzja naprawcza, E3/DG-01
Źródło c1b45f4bea5e2419b4a6940f99a98928b4d25936. Przejście naprawcze po przygotowaniu: szczególna uwaga na różnicę między generowaniem w punkcie a generowaniem wszystkich włókien w otoczeniu. Nie stwierdzono potrzeby zmiany matematyki przygotowanego źródła.

## Kontrola dowodów
1. Jądro macierzy z koherencji wiersza: indukcja na liczbie wierszy, G generuje pierwsze jądro, D generuje jądro ostatniego wiersza po złożeniu z G. Równości obrazów w każdym włóknie, nie globalne podnoszenie sekcji.
2. Prezentacja: w jednoczesnym otoczeniu podnosi się tylko skończoną rodzinę obrazów generatorów; jądro dowolnego morfizmu jest rzutem jądra macierzy (H,-L). Oba kierunki.
3. Operacje: podsnop typu skończonego koherentny z relacji w snopie nadrzędnym, jądro jako obraz jądra z prezentacji, obraz i kojądro, przecięcie jako jądro różnicy na sumie prostej. Nie użyto fałszywego twierdzenia, że dowolny podsnop koherentnego snopa jest koherentny.
4. Lemat o rozkładzie czynnika w dowolnym q: Q0=(T-b)^e, S0(b)≠0; różniczka mnożenia monicznych wielomianów ma jądro zero przez względną pierwszość i ograniczenia stopni, wymiary obu stron d. Przypadek e=d osobno. Nad C rzeczywista analityczna odwrotność ma C-liniową różniczkę, więc holomorficzna przez rozwinięcie w z i sprzężone z.
5. Twierdzenie o koherencji O: n=0 i wiersz zerowy/jednostka/s=0 osobno. Normalizacja przez WPT, odwracalne operacje i wspólne otoczenie. Macierz współczynników ma (2d+1) wierszy i s(d+1) kolumn, zatem indukcja rzeczywiście w wymiarze n−1. Najważniejsza kontrola: przy q, gdy P(q)=0, nie wolno dzielić przez P jako wyróżniony w q; zastosowano Q stopnia e, S jest jednostką w q. Reszta z dzielenia wielomianowego F przez Q jest również resztą WDT w q, stąd zero. F=QH, H stopnia ≤d−2 przy F≠0, wektor (-H,Sr_j) stopnia ≤d, należy do jądra macierzy w a. W q po ewaluacji i dzieleniu przez jednostkę S różnice składowych są wielokrotnościami P; reszta pierwszej składowej znika przez dziedzinowość i niezerowość monicznego P. Przy P(q)≠0 relacje Koszula wprost. Dla s=1 puste sumy prawidłowe. To daje wspólną rodzinę generatorów na całym iloczynie, nie tylko dla początku.
6. Model ilorazowy: lift sekcji lokalnie przy p, w dowolnym q relacja modulo J równoważna relacji wiersza rozszerzonego o generatory J, rzuty generatorów dają wspólne relacje modelu.
7. Kryterium I_X: skończone generowanie lokalne równoważne koherencji jedynie dzięki koherencji O. Włókna pełne również poza X. 
8. Przypadki koherentne: prostowanie domkniętej podrozmaitości, poza nią ideał jednostkowy; suma skończona jako przecięcie snopów.
9. Zmiana wymiaru i kompleksyfikacji parasola: gładki fragment dowolnie blisko początku, brak wnętrza na mocy identyczności f; wymiar 1 na ujemnej osi; w C wykresy lokalnego holomorficznego pierwiastka przy a<0, obliczona minimalna kompleksyfikacja nie jest ograniczeniem pierwotnego modelu.
10. Twierdzenie Cartana (zewnętrzne) sprawdzone w źródle: 1950, tw.2 nr 12, s.42–45; lokalne zastosowanie w mapach M i koherencja O. Nie przypisujemy własnego dowodu pełnego twierdzenia Cartana.

## E3 – wszystkie trzy przykłady
- Relacja (x,y): poza początkiem generator jednostkowy; w początku podstawienie y=0, dziedzinowość w jednej zmiennej, podzielność przez y ze szeregu i skrócenie y. Nie mylimy rzędu macierzy i liczby generatorów snopa.
- Dwie osie: główny ideał w początku, poza początkiem odwracalna druga współrzędna, poza X ideał jednostkowy; przecięcie osie daje punkt, bez nieuprawnionej ogólnej tezy o przecięciach.
- Parasol: WDT daje g=qf+A+zB; oba znaki dla x>0 i y≠0, wspólny prostokąt i twierdzenie o identyczności A,B. Na ujemnej osi f ma rząd 2, y rząd 1; dowolna skończona rodzina generatorów przy 0 jest lokalnie wielokrotnością f, więc nie generuje (y,z) w bliskim p_a. Zbiór algebraiczny nadal ma koherentny snop zadanych równań.

Wynik lokalny: 10 środowisk dowodu (w tym jedno jawne zastosowanie wyniku zewnętrznego), 3 przykłady z pełnymi argumentami. Nie wykryto dalszej luki wymagającej naprawy. Centralny odbiór książki jeszcze nie nastąpił.
