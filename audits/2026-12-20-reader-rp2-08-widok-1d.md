# RP2-08 — widok czasowy pierwszej współrzędnej

Baza be5875583f5e2d41d6185c461df2548150902110; blob rozdziału fdf0edf03e3f3b8174139028c88e3f160f05468c. Rozszerzono istniejącą kartę przy przykładzie „Interaktywna trajektoria wielowymiarowego ruchu Browna”, bez ingerencji w źródło LaTeX i osadzenie.

Widok 1D przedstawia łamaną przez punkty (i/200, B¹(i/200)), od zera do wybranej chwili t. Pokazuje pierwszą współrzędną tej samej realizacji, z której korzystają widoki 2D i 3D. Dla każdej realizacji zachowano ziarno oraz kolejność trzech przyrostów na krok. Generowanie pełnej ścieżki raz na realizację pozwala wykorzystywać jej przedrostki bez przeliczania pozostałych wymiarów i zachować stałą skalę pionową widoku 1D przy zmianie czasu. Oś czasu obejmuje [0,10]; końcowy znacznik odpowiada ostatniej odsłoniętej chwili siatki.

**Odbiór:** 600 par (czas, realizacja) sprawdzonych w trzech widokach; dla wszystkich 1 200 stanów 2D/3D porównano całe dane i znaczniki z bazą, bez różnic. W Chromium przy 320, 412 i 1024 px sprawdzono istniejącą kartę przy listingu, zmianę wymiaru, czasu i realizacji, zgodność współrzędnych oraz zamykanie ramki. Zakresowe testy RP2 i rejestracji zasobów zaliczone. Bez ponawiania PDF i globalnego CI.
