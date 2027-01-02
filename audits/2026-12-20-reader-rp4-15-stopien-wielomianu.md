# RP4-15 — dobór stopnia wielomianu w Readerze

Baza prac: edd362ef2c4c70bba8d06816c75a29c6778bd5ed; blob rozdziału: 384e16eab308bc341c26351a0c0e01d1c3c6eae2. Jeden wykres po akapicie „Interpretacja.” w laboratorium, bez zmian LaTeX-u, numeracji i dotychczasowego schematu.

Odczyt ilustracji: górny panel pokazuje pierwszy z pięciu podziałów (88 obserwacji treningowych i 22 walidacyjne). Dolny panel pokazuje średnie MSE treningu i walidacji na wszystkich pięciu podziałach; skala MSE jest logarytmiczna i stała. Sterowanie zmienia tylko stopień, nie dane i nie podziały. W przeglądarce jest 110 obserwacji i przypisania do podziałów odtworzone dokładnie z kodu rozdziału; 40 obserwacji testowych nie wchodzi do wykresu ani do żadnego dopasowania czy strojenia.

W każdym podziale średnie i odchylenia populacyjne kolumn wielomianów oraz średnią odpowiedzi wyznacza się wyłącznie na treningu tego podziału. Po standaryzacji rozwiązano układ ridge z karą 1 dla współczynników i niekaranym wyrazem wolnym (centrowanie odpowiedzi, powrót średniej po przewidywaniu). Dolny układ Cholesky’ego jest określony, bo do macierzy Grama dodajemy tożsamość. Test regresji zestawia 16 wyników MSE i 40 przewidywań z niezależnym uruchomieniem programu scikit-learn.

W tej próbie przy przejściu od stopnia 2 do 4 błąd treningu maleje z 0,30882 do 0,29930, a walidacyjny rośnie z 0,31909 do 0,32643. Najniższy wynik CV ma stopień 2; różnica względem stopnia 3 to tylko 0,00013. Nie jest to dowód, że stopień 2 musi wygrać na nowej próbie ani że błąd walidacyjny rośnie monotonicznie.

Chromium 320/412/1024 px: rzeczywisty mechanizm Reader, właściwa kotwica, osiem stopni, stała próba i skale, brak przycięć tytułu, osi i legendy oraz zamknięcie ramki. Zakresowe testy RP IV i rejestracji zasobów zaliczone. Bez ponawiania PDF i globalnego audytu matematycznego.
