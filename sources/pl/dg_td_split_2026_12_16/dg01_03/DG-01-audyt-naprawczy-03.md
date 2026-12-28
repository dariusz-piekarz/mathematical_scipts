# DG-01 — odczyt naprawczy, partia 3 (28.12.2026)

Zakres wyłącznie sekcja 7 (przestrzeń styczna) kandydata DG-01. Odczyt: `3c26eee4681e97146cb0daed5a9493ace4c9ca1e`; baza zapisu: `fb59ab2337d9e8c5e31e58e02695e3c315fe71f5`.
Blob przed: `01260ea1bf8c13cefa13d6077b56bf3c865a6491`; po: `7ebff6c4712582aa1f5d1f35ac6af297cd32fe1e`. 3 modele definicyjne poza środowiskami; 12 jednostek w środowiskach (6 faktów, 2 lematy, twierdzenie, wniosek, przykład, stwierdzenie), 10 wyodrębnionych dowodów. 55 grup napraw. Bez nowych przykładów.

| Zakres | Wiersze przed | Wiersze po |
| --- | --- | --- |
| Wstęp i trzy definicje przestrzeni stycznej | 2033–2280 | 2033–2318 |
| Lemat Hadamarda | 2281–2309 | 2319–2352 |
| Od krzywych do derywacji | 2310–2894 | 2353–2978 |
| Zmiana współrzędnych | 2895–3276 | 2979–3377 |
| Przestrzeń styczna w punkcie brzegu | 3277–3470 | 3378–3627 |

## Grupy napraw

1. zakres trzech modeli
2. dziedzina zapisu krzywej
3. podpis rysunku krzywych
4. dziedziny przejścia dla krzywych
5. relacja styczności
6. reparametryzacja krzywej
7. niezależność działań od mapy
8. dziedziny przejść w modelu B
9. zwrotność relacji w modelu B
10. reprezentant i działania w modelu B
11. surjektywność modelu B
12. działania na derywacjach
13. hipoteza lematu Hadamarda
14. twierdzenie użyte w lemacie Hadamarda
15. różniczkowanie pod całką
16. dziedziny wzoru na derywację
17. definicja pochodnych współrzędnych przed użyciem
18. gładkość funkcji odcinającej w zerze
19. zakres i nośnik funkcji odcinającej
20. wybór mapy pod funkcję odcinającą
21. zwartość nośnika
22. domknięcie nośnika
23. rozszerzanie funkcji lokalnych
24. baza dla dowolnej mapy
25. składnia twierdzenia
26. oznaczenie przed utożsamieniem
27. pochodne cząstkowe są derywacjami
28. funkcja odcinająca bez zmiany bazy
29. lokalna równość funkcji
30. dziedzina lematu Hadamarda w twierdzeniu
31. krzywa realizująca derywację
32. rachunek niezależności bazy
33. przypadek zerowymiarowy
34. interpretacja rysunku przestrzeni stycznej
35. lokalna dziedzina transformacji
36. odwołanie do już udowodnionej równoważności
37. dziedzina działania derywacji
38. wyprowadzenie transformacji kolumn
39. kierunek transformacji baz i współrzędnych
40. rachunek współrzędnych RP2
41. spójna notacja różniczki
42. algebra kiełków i derywacje
43. znaczenie przedłużenia w twierdzeniu
44. derywacja na kiełkach
45. przeniesienie równości kiełków z mapy
46. działanie derywacji na kiełku
47. współczynniki derywacji na kiełku
48. definicja współczynników
49. jednoznaczność współczynników
50. przejścia półprzestrzenne
51. gęstość wnętrza
52. transformacja derywacji i inkluzja brzegu bez wyprzedzania definicji różniczki
53. kanoniczna równoważność globalnych derywacji i kiełków
54. składowa poprzeczna bez metryki
55. właściwy typ odsyłacza do brzegu

## Kontrola delty

- Sekcje 1–6 oraz 8–10 (i wstęp) niezmienione znak w znak. 59/59 historycznych etykiet w tej samej kolejności, 37/37 środowisk proof, 15/15 przykładów, 13/13 bloków TikZ identyczne; sekwencja begin/end zachowana, brak błędów stosu.
- Jedyny nowy unikalny odsyłacz lokalny: prop:brzeg-niezalezny-1, cel sprawdzony w sekcji 3. Bez nowych kwalifikowanych odsyłaczy.
- 54 pomocnicze porównania numeryczne: różniczkowa transformacja RP2 wraz z odwrotnością i ilorazami różnicowymi, wartości, zakres i symetria funkcji odcinającej. Maksymalna różnica 4.406e-9, tolerancja 1e-5. Nie zastępują dowodów.
- Przejścia przy brzegu: dowód odwracalności macierzy uzupełniony o rzeczywistą transformację współczynników derywacji; inkluzja brzegu przez ograniczenie kiełków bez wyprzedzania późniejszej definicji różniczki; dowód kanonicznej równoważności derywacji globalnych i derywacji kiełków.
- Źródło nieaktywne. Nie uruchomiono CI/PDF, kompilacji, synchronizacji stylu listings ani resolvera (konektor GitHub bez checkoutu). Formalne E3/DG-01, S3/R3 z DK-01 i odbiór techniczny pozostają otwarte. Bez zmian w DG4/TD4.

## Następny krok

Sekcja 8 (przestrzeń kostyczna, wiersze 3628–3745 aktualnego bloba), następnie 9–10. Sekcje 1–7 bez ponawiania naprawczego odczytu. Po pokryciu całości wspólny E3/DG-01, następnie S3/R3 i odbiór techniczny.
