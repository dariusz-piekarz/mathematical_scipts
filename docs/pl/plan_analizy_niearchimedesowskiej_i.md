# ANI1 — analiza p-adyczna i ultrametryczna

Zatwierdzony przez Dariusza 30 XII 2026 o 07:46 CET plan 38 rozdziałów. TCN odebrany i dostarczony 30 XII o 09:00 CET, rejestry 912ffd22575e24c4173ad62c4b674033586b2660. Nowy tom rozwija własności analityczne, nie powtarza konstrukcji algebraicznych.

## I. Wspólne podstawy

01. Przestrzenie unormowane niearchimedesowskie; równoważność norm w skończonym wymiarze nad zupełnym ciałem o rzeczywistej wartości bezwzględnej.
02. Ciągłość, zwartość i punkty stałe.
03. Zbieżność funkcyjna, zbieżność jednostajna.
04. Rodziny sumowalne, iloczyny nieskończone i iloczyny Cauchy'ego.
05. Funkcje ciągłe na Z_p i ciałach lokalnych, przestrzenie C_0.
06. Aproksymacja funkcji ciągłych.

## II. Rachunek p-adyczny

07. Pochodna p-adyczna, różniczkowalność ścisła, niestałe funkcje o zerowej pochodnej.
08. Ilorazy różnicowe i klasy C^r.
09. Twierdzenia o funkcji odwrotnej i uwikłanej.
10. Rachunek wielu zmiennych, pochodna Frécheta, macierz Jacobiego i stała ranga.
11. Rozwinięcia Mahlera, pełny dowód.
12. Rozwinięcia Yvette Amice i funkcje lokalnie analityczne.
13. Szeregi potęgowe.
14. Wielokąty Newtona dla szeregów, zera i twierdzenie Strassmanna.
15. Twierdzenia o identyczności: hipotezy, ograniczenia i kontrprzykłady.
16. Funkcje specjalne p-adyczne: gamma Mority i interpolacja arytmetyczna.
17. Równania różniczkowe p-adyczne.

## III. Rozszerzenia lokalne, C_p i charakterystyka dodatnia

18. Analiza nad skończonymi rozszerzeniami Q_p: normy, zbieżność i rozwinięcia w jednostajniku.
19. Funkcje analityczne nad C_p i konsekwencje braku lokalnej zwartości.
20. Zera, krotności i lokalne rozwinięcia nad C_p.
21. Analiza nad F_q((t)) i rozszerzeniami.
22. Pochodne Hassego i rachunek w charakterystyce dodatniej.
23. Szeregi potęgowe i podstawienia w charakterystyce dodatniej.
24. Funkcja wykładnicza i logarytmiczna Carlitz'a.
25. Równania różniczkowe, Frobenius i ograniczenia rachunku.
26. Analiza szeregów Puiseux: niezupełność, rozwinięcia i przejście do uzupełnienia.

## IV. Analiza nad ciałem Leviego-Civity

27. Zbieżność mocna i słaba, kryteria Cauchy'ego.
28. Szeregi potęgowe i promienie zbieżności.
29. Funkcje analityczne i rozwinięcia wokół innych punktów.
30. Funkcje elementarne i przedłużanie funkcji rzeczywistych.
31. Różniczkowalność, Taylor, twierdzenia o wartości pośredniej i średniej przy właściwych dodatkowych hipotezach.
32. Twierdzenia o funkcji odwrotnej i uwikłanej oraz przyrosty nieskończenie małe.

## V. Analiza nad ciałami Hahna

33. Topologia wartościowania dowolnej rangi, sieci i zbieżność.
34. Sumowalność rodzin szeregów uogólnionych.
35. Podstawianie, składanie i rozwijanie w szeregi Hahna.
36. Różniczkowanie, funkcje wykładnicze i logarytmiczne przy odpowiednich założeniach.
37. Równania analityczne, punkty stałe i rola zupełności sferycznej.
38. Porównanie wszystkich teorii, wspólne twierdzenia, zakresy ich obowiązywania i kontrprzykłady.

## Właściciele i granice zakresu

- TCN-01–03: wartościowania, topologia ciał i uzupełnienia; ANI1-01–02 rozwija przestrzenie liniowe i odwzorowania, nie powtarza konstrukcji ciał.
- TCN-05–10: arytmetyka p-adyczna, szeregi liczbowe, iloczyny oraz podstawowy exp/log i Laurent. ANI1 rozwija analizę funkcji, różniczkowanie i aproksymację, nie kopiuje tych dowodów.
- TCN-15: wielokąty Newtona wielomianów; w ANI1-14 wersja dla szeregów.
- TCN-16–18: konstrukcja C_p, brak lokalnej zwartości, zupełność, klasyfikacja ciał lokalnych. ANI1-18–20 bada ich konsekwencje analityczne.
- TCN-30–31 i DA-26: konstrukcja Hahn/Puiseux/Levi-Civita, formalne działania i derywacje; ANI1-26–37 rozróżnia konwergencje i rozwija własności funkcji, bez powielania algebry.
- TCN-36–41: hiperrzeczywiste, transfer i hiperskończoność. Osobny tom analizy niestandardowej; nie zastępujemy go przez ANI1.
- ANI2: miary, całki, analiza harmoniczna; ANI3: analiza funkcjonalna; ANI4: geometria analityczna. ANI2 zatwierdzony 30 XII o 20:48 CET, rozpocząć po pełnym odbiorze i dostarczeniu ANI1. Nie rozpoczynać ANI3 ani ANI4 bez dalszej decyzji użytkownika.
- Weryfikacja źródeł: przed każdym rozdziałem ponownie sprawdzić aktualne bloby właścicieli i dokładne etykiety, uwzględnić zakres istniejącej analizy funkcjonalnej i geometrii metrycznej. Wstępny przegląd repo nie wykazał istniejącej odrębnej serii rozdziałów ANI1; trafienia "Mority" w teorii kategorii nie dotyczą p-adycznej funkcji gamma.

## Zasady odbioru

Praca po jednym rozdziale. Pełne dowody, matematyczna kontrola naprawcza, DG-01/E3 oraz S3/R3 z aktualnymi SHA; dokładne hipotezy i kontrprzykłady, jawne źródło twierdzeń zewnętrznych. Wspólne argumenty tylko raz, zastosowania i ograniczenia osobno dla konkretnych ciał. Lokalny skład i regresje nie zastępują dowodów. Po 38 rozdziałach globalny odbiór, centralny resolver, aktywacja, rejestry, CI/PDF i pełny tom. Nie dostarczać częściowych PDF.

Stan 31 XII 11:35 CET: 38/38 i wprowadzenie, 364 dowody, 176 przykładów, 1198/1198 odsyłaczy, 8/8 CI SUCCESS na ee75a782e22d2af07921134b75021ba1a92674cf. PDF 316 stron sprawdzony i dostarczony. Rejestry odbioru w niniejszej aktualizacji przyrostowej; dalszy zatwierdzony zakres ANI2.
