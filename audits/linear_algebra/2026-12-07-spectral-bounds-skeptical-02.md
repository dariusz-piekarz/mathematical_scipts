# Blok spektralny AL — sceptyczny odbiór sekcji 5–7

07.12.2026. Odrębny odczyt po dwóch czystych stabilizacjach. Źródło drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex, blob ab6e36514a5dbdd9e61a093b33fde9bee654cdbc, odczyt na f70a06678537da0fa9d390d27f598e7a7198a68b. Zakres: 3 sekcje, 5 dowodów oraz rachunki towarzyszące. Bez koniecznych korekt.

- Ky Fan: sprawdzono poprawność rozwinięcia w pełnej bazie, ograniczenia 0<=w_j<=1 i sumę wag równą k. Rozkład różnicy po odjęciu lambda_k działa również dla ujemnego lambda_k oraz wielokrotności. Minimum przez -T ma odwróconą kolejność indeksów; ślad U*AU jest poprawnie określony dla prostokątnego U.
- Minimax osobliwy: A*A ma wymiar n, a indeks k nie przekracza min(m,n). Monotoniczność pierwiastka zachowuje oba poziomy osiąganych ekstremów, także dla wartości zerowej i dodatkowych zer A*A. Nie wymaga się odwracalności.
- Suma: drugi minimaks, przecięcie o wymiarze co najmniej n-i-j+2, właściwy kierunek nierówności i norma w przeciwdziedzinie. Hipoteza k<=min(m,n) gwarantuje dopuszczalność obu indeksów i niezerową podprzestrzeń.
- Iloczyn: F:W→K^r/U ma obraz wymiaru najwyżej i-1. Jądro zawiera wymaganą podprzestrzeń wymiaru n-k+1 także gdy k>r; nie dzielimy przez normę Bx. Nierówność działa dla czynników niepełnego rzędu i wartości osobliwych równych zero.
- Von Neumann: poprawne rozmiary i sprzężenia A*B, osobne układy ortonormalne w K^m i K^n. Bessel daje nierówności, nie nieuzasadnione równości sum wag przy niepełnych układach. Rozkład różnicy zawiera nieujemny dodatkowy składnik b_k(k-suma wag). Sumowanie częściowe nie wymaga uporządkowania z_i, bo korzysta z początkowych sum w kolejności a_i i nieujemnych różnic a_k-a_{k+1}. Osiągalność dla prostokątnych macierzy diagonalnych i oba przypadki p=0 prawidłowe. Jest to nierówność śladowa, nie wielomianowa nierówność dla kontrakcji.

## Kontrole faktycznie wykonane

NumPy, ziarno 20261207, tolerancja bezwzględna 1e-10. Ky Fan: 26 kontroli osiągania i 26 ograniczeń dla zespolonych układów ortonormalnych, wymiary 1,2,4,6, widmo z wielokrotnościami, zerami i liczbami ujemnymi. Iloczyn: 15 dopuszczalnych nierówności dla rozmiarów (m,r,n)=(1,1,1),(4,1,5),(2,5,4),(5,2,3),(3,3,3), z niepełnym rzędem gdy r>1. Dla rozmiarów (m,n)=(0,3),(3,0),(1,4),(5,2),(2,5),(3,3): 6 kontroli śladowych, 13 sumy, 8 częściowych sum w dowodzie von Neumanna oraz po 8 kontroli osiągania obu minimaksów osobliwych na podprzestrzeniach z SVD. Razem 110/110 PASS, pomocniczo, nie CI.

Odczytano dziesięć plików zależności AL-01,02,03,04,06,07,12,13,14,15, porównano ich SHA z drzewem oraz aktualnymi E3/DG-01: 10/10 zgodnych. Sprawdzono programowo 35 różnych celów zwykłych odsyłaczy (15 w sekcjach 5–7), brak brakujących lub wieloznacznych w badanych źródłach, 20 etykiet i 10 środowisk proof. Właściciele: AL-07 ślad, AL-12 Bessel i Cauchy–Schwarz, AL-13 sprzężenie, AL-14 twierdzenie spektralne, AL-15 SVD i wartości osobliwe; AL-01–04 i AL-06 podstawy liniowe. Nie powtarzano ich audytów.

## Integracja i ograniczenia

Główne wyniki: 7/7 sekcji i 10/10 dowodów po 2+1. Brak osobnych środowisk przykładów; sprawdzono rachunki w tekście, w tym osiągalność, przypadki zerowe i brzegowe. Wcześniejsze propozycje przykładów nie są zatwierdzone i nie dodano ich. Pełne przeszukanie aktywnych i archiwalnych źródeł Biblioteki pozostaje otwarte: próba odczytu 98 plików przekroczyła limit wywołań konektora, nie zaliczono jej jako zakończonej. Wstępna lokalizacja integracji: AL-27 po AL-26, dopiero po rozliczeniu właścicieli i przykładów. Katalog książek oraz wejście TeX mają obecnie 26 rozdziałów. Bez zmian TeX, bez CI/PDF, bez formalnego E3/DG-01.
