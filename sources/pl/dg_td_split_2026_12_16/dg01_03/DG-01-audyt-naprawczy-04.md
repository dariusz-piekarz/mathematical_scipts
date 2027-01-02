# DG-01 — odczyt naprawczy, partia 4 (28.12.2026)

Zakres: cała sekcja 8 (przestrzeń kostyczna) oraz początek sekcji 9 (różniczka, immersja, submersja, zanurzenie; przed podsekcją o rzędzie stałym) kandydata DG-01.
Odczyt: `d8ac770e1b525f6441c7b095cf1e2717fc3dd503`; baza zapisu: `c951997161c49341ceb61b1ae317083c6414b005`.
Blob przed: `7ebff6c4712582aa1f5d1f35ac6af297cd32fe1e`; po: `e20e1cb70c4e0eb3e1022276fc1020ceea4ed538`.
12 jednostek w środowiskach (sekcja 8: 4, sekcja 9: 8), 7 wyodrębnionych dowodów, 1 przykład w środowisku i 3 rachunki/przykłady w tekście (transformacja kowektora, różniczka funkcji, nawinięcie niewymierne). 38 grup napraw, bez nowych przykładów.

| Zakres | Wiersze przed | Wiersze po |
| --- | --- | --- |
| 8. Przestrzeń kostyczna | 3628–3745 | 3628–3797 |
| 9. Różniczka, immersje i zanurzenia (pierwsza część) | 3746–4204 | 3798–4334 |

## Grupy napraw

1. definicja przestrzeni kostycznej
2. różniczka funkcji lokalnej i przy brzegu
3. różniczki współrzędnych i symbol Kroneckera
4. kwantyfikatory dualności
5. pochodna względem zmiennej euklidesowej
6. dualność przy brzegu
7. istnienie i jednoznaczność bazy dualnej
8. konstrukcja bazy dualnej
9. przypadek zerowymiarowy
10. usunięcie nieaktualnego odsyłacza do wstępu
11. wymiar przestrzeni kostycznej
12. hipoteza i oznaczenie różniczki
13. zastosowanie transformacji przy brzegu
14. kolumny współrzędnych kowektora
15. dowód niezmienniczości parowania
16. rachunek transformacji kowektora
17. różniczka na kiełkach i ograniczenie modelu krzywych
18. liniowość derywacji
19. liniowość różniczki
20. dziedzina zapisu różniczki
21. pochodne w mapie półprzestrzennej
22. definicja rzędu
23. lokalna dziedzina działania różniczki
24. rozróżnienie różniczki odwzorowania i kowektora
25. zastosowanie identyfikacji przestrzeni docelowej
26. mapa w przykładzie różniczki
27. reguła łańcucha przy brzegu
28. wymiary immersji i submersji
29. gładkość krzywej ósemkowej
30. jawny ciąg w kontrprzykładzie
31. gładkość i rząd nawinięcia torusa
32. część całkowita i ułamkowa
33. dodatnia odległość od liczb całkowitych
34. zbieżność w topologii ilorazowej
35. topologia okręgu
36. dowód gęstości w topologii torusa
37. definicja odwrotnej transpozycji przed pierwszym użyciem
38. gęstość okręgu w topologii ilorazowej

## Kontrola delty

- Sekcje 1–7, wstęp, część sekcji 9 od twierdzenia o rzędzie stałym i sekcja 10 niezmienione znak w znak. 59/59 historycznych etykiet w tej samej kolejności, 37/37 środowisk proof, 15/15 przykładów, 13/13 bloków TikZ identyczne. Jedynie dodano dwa jawne bloki pmatrix do istniejącego rachunku; wszystkie środowiska zbilansowane, brak błędów stosu.
- Jedyny nowy unikalny odsyłacz lokalny: prz:torus, cel sprawdzony w sekcji 6. Bez nowych kwalifikowanych odsyłaczy.
- 81 pomocniczych porównań/warunków numerycznych: parowanie kowektora i wektora oraz transformacje odwrotne dla kilku odwracalnych macierzy, pochodne funkcji wielomianowej, pochodne krzywej ósemkowej, przybliżenia niewymiernych wielokrotności z zasady szufladkowej. Maksymalna różnica 3.043e-10, tolerancja 1e-5. Nie zastępują dowodów.
- Uzupełniono definicję różniczki dla rozmaitości z brzegiem, na kiełkach i globalnych reprezentantach, z ograniczeniem modelu dwustronnych krzywych. Twierdzenie o rzędzie stałym pozostaje do odczytu; trzeba sprawdzić wprost hipotezę rozmaitości bez brzegu dla jego klasycznej postaci.
- Źródło nieaktywne. Nie uruchomiono CI/PDF, kompilacji, synchronizacji stylu listings ani resolvera (konektor GitHub bez checkoutu). Formalne E3/DG-01, S3/R3 z DK-01 i odbiór techniczny pozostają otwarte. Bez zmian w DG4/TD4.

## Następny krok

Sekcja 9 od podsekcji o twierdzeniu o rzędzie stałym (wiersze 4335–4713 aktualnego bloba), następnie sekcja 10. Ukończono naprawczy odczyt 8/10 sekcji oraz pierwszej części sekcji 9. Nie ponawiać odebranego zakresu; po pokryciu całości wspólny E3/DG-01, następnie S3/R3 i odbiór techniczny.
