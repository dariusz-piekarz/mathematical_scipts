# DG-01 — odczyt naprawczy, partia 2 (28.12.2026)

Zakres wyłącznie sekcje 4–6 kandydata DG-01. Łącznie 10 sekcji (poprzednie oznaczenie zakresu 7–11 było omyłką).
Odczyt: `4d8b316a45138be2dac982515f3dfd9f1e893350`; baza zapisu: `29ca2673688219098301d07b69644e61c69a529e`.
Blob przed: `7c1376ef94e20c1c72e40a61c6f0f7dac1c074a0`; po: `01260ea1bf8c13cefa13d6077b56bf3c865a6491`.
17 jednostek (3 definicje, 4 uwagi, 6 przykładów, 3 stwierdzenia, 1 twierdzenie), 4 wyodrębnione dowody i rachunki w przykładach. 45 grup napraw. Bez nowych przykładów.

| Sekcja | Wiersze przed | Wiersze po |
| --- | --- | --- |
| 4. Rozmaitości zespolone | 901–1156 | 901–1210 |
| 5. Odwzorowania gładkie | 1157–1296 | 1211–1368 |
| 6. Przykłady rozmaitości | 1297–1877 | 1369–2032 |

## Grupy napraw

1. definicja atlasu zespolonego
2. rozmaitość rzeczywista i ograniczenie odwrotnej implikacji
3. wymiar CPn
4. relacja CPn
5. pokrycie CPn
6. niezależność map CPn
7. bijektywność map CPn
8. wzór przejścia CPn
9. topologia sklejenia CP1
10. topologia nieskończoności
11. dziedziny stereograficzne
12. przejścia CP1
13. sprawdzenie dyfeomorfizmu CP1
14. definicja gładkości
15. niezależność gładkości od map
16. dziedziny składania
17. dowód składania z brzegiem
18. topologia otwartego podzbioru
19. atlas odziedziczony
20. wymiar GL
21. ciągłość wyznacznika
22. topologia produktu
23. atlas maksymalny produktu
24. topologia sfery
25. homeomorfizmy stereograficzne
26. przypadek sfery zerowymiarowej
27. wymiar RPn
28. relacja RPn
29. bijektywność RPn
30. ograniczenie ilorazu RPn
31. wzór przejścia RPn
32. reprezentant RP2
33. pochodne RP2
34. współrzędne kątowe S1
35. homeomorfizm półsfery
36. status argumentu orientacyjnego
37. hipoteza twierdzenia rzutowego
38. metryki dobrze określone
39. aksjomaty metryk
40. drugi aksjomat przeliczalności przestrzeni rzutowych
41. lokalna struktura rozwłóknienia Hopfa
42. definicja torusa
43. dodatniość odległości od kraty
44. homeomorfizm mapy torusa
45. gładkość przejść torusa

## Kontrola delty

- Sekcje 1–3 wraz ze wstępem i 7–10 niezmienione znak w znak.
- Zachowano wszystkie 59 etykiet w tej samej kolejności, 37 środowisk proof, 15 przykładów, 13 bloków TikZ znak w znak oraz całą sekwencję begin/end. Brak nowych unikalnych celów odsyłaczy.
- Istniejący cel KAT-02::cat:ex:smooth-bijection-not-diffeo potwierdzony źródłowo w blobie `d883170c31e4e15c72bbda1d25a9d29e751eeb79`; nie jest to dowód globalnego resolvera. Odsyłacze lokalne nadal wskazują zachowane etykiety.
- 84 porównań numerycznych wzorów i lokalnych pochodnych: stereografia, CP1, RP2, kąty S1, lokalna trywializacja Hopfa. Maksymalna różnica 3.320e-9, tolerancja 1e-5. Kontrola pomocnicza, nie zastępuje dowodów.
- Plan nadrzędny zmienił się wyłącznie przez dopisanie etapu 77 TD4-14; nie narusza przydziału DG-01, zachowany bez zmian.
- Źródło nieaktywne. Nie uruchomiono CI/PDF, kompilacji, synchronizacji stylu listings ani resolvera: korzystano z konektora GitHub bez checkoutu. E3/DG-01, S3/R3 (DK-01) i odbiór techniczny pozostają otwarte.
- Formalne uzasadnienie nieorientowalności RP2 rozliczyć przy orientacji w DG-05; kanoniczny podział geometrii zespolonej DG-01/DG-17 nadal otwarty. Brak przejęcia DG4/TD4.

## Następny krok

Odczyt naprawczy sekcji 7 (przestrzeń styczna, wiersze 2033–3470 aktualnego bloba), następnie 8–10. Sekcje 1–6 bez ponawiania naprawczego odczytu; po pokryciu całości wspólny E3/DG-01, potem S3/R3 i odbiór techniczny.
