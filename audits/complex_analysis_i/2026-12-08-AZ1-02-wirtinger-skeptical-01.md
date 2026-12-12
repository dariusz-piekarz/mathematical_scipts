# AZ1-02 — sceptyczny odbiór punktowy kryterium Wirtingera

Wejście b7421e03ae1e83a2d7466f10d23dc01f34cede25, źródło 1f18f8213b47507ba248a7efe6deb56025efd2e1. Odrębny odczyt po dwóch zapisanych czystych stabilizacjach, ukierunkowany na przypadki brzegowe i próbę obalenia wniosku.

| Jednostka | R3 | S3 | Próba podważenia |
|---|---|---|---|
| Wniosek az1:cor:wirtinger-holomorphic | PASS | PASS | Przy rzeczywistej różniczkowalności przyrost ma postać ah+b·bar(h)+o(|h|). Dla niezerowych h iloraz daje a+b·bar(h)/h+o(1); osie rzeczywista i urojona prowadzą do a+b i a−b. Wspólna granica dokładnie przy b=0 i wtedy równa a. Współczynniki mają typ C i są danymi pochodnymi Wirtingera. Nie potrzeba C¹ ani spójności U; pusty U jest dopuszczalny w części globalnej. |
| Dowód | PASS | PASS | Bezpośrednie twierdzenie o rozkładzie ma wystarczające hipotezy i poprzedza wniosek. Rzeczywista różniczkowalność na U zapewnia punktowe założenie dla każdego z; definicja holomorficzności na U nie wymaga dodatkowego założenia ciągłości pochodnej. Nie wyprowadza się wniosku z samego równania CR w punkcie. |
| Uwaga po dowodzie | PASS | PASS | Historyczny kontrprzykład ma f_x(0)=f_y(0)=0; stąd f_bar z(0)=0, ale brak pochodnej zespolonej. Nie używa się tego jako kontrprzykładu do globalnego kryterium pod słabszymi hipotezami. Nie powtarzano jego rachunków. |

3/3 jednostek po 2+1. Pozostałe źródło identyczne z wersją po korekcie terminologii; nie ponawiano odbioru dotychczasowych dowodów i przykładów. AZ1-03 korzysta wyłącznie z niezmienionych reguł różniczkowania. Formalne rejestry centralne nadal otwarte.
