# DG-06 — audyt naprawczy, część 1/2 (01.01.2027)

Odczyt ITER6: `8c850138df9d6f5edd119b5210274a2d267445a3`; kandydat przed odczytem `b87d3268f8d140de64ec1346ae22d58b361d61cd`, po naprawach `796f2b968d7ebc595edd2aa95defb874454b5e64`.
Zakres: wstęp i sekcje 1–3 (wiersze 1–1123 przed zmianami, 1–1317 po zmianach). Odczyt wszystkich 17 jednostek środowiskowych (5 definicji, 3 stwierdzenia, 2 twierdzenia, 7 przykładów), 5 bloków proof, 5 rysunków i tekst ciągły (ramka, Nil/Sol, podniesienie poziome, energii i niezupełności). Jeden odczyt naprawczy, podzielony dla długości rozdziału. To nie jest E3/DG-01 ani DK-01. Nie nadano PASS formalnego. Bez dodawania przykładów i twierdzeń niezwiązanych z istniejącymi lukami.

## Rozliczenie matematyczne

| Zakres | Naprawy i sprawdzone argumenty |
| --- | --- |
| Metryka i izomorfizmy | Realna wiązka tensorowa, niezdegenerowanie, typy wektorów, kowektorów i indeksów; przeniesienie definicji pseudo-riemannowskiej przed jej pierwszym użyciem; zakres kąta z Cauchym–Schwarzem, odróżnienie metryki tensora od odległości. Przykład macierzy diag(1,4) i Minkowskiego z c>0. |
| Cofnięcie, przeniesienie, izometrie | Gładkość i dodatnia określoność dla immersji, przypadek jądra różniczki; poprawne typy i konwencja macierzowa. Jawne przeniesienie koneksji, aksjomaty, torsja, zachowanie pochodnej wzdłuż krzywej w ramce i wszystkich składników operatora krzywizny. Zarówno operator, jak i tensor z opuszczonymi indeksami. Nie powtarzano dowodu istnienia koneksji. |
| Istnienie metryki | Zgodność z zamrożonym DG05, nośniki i lokalna skończoność, nieujemność przedłużonego tensora również poza mapą. |
| Sfera i modele hiperboliczne | Regularne dziedziny współrzędnych; stereografia z właściwą odwrotnością i pominiętym biegunem; hiperboloida jako wykres oraz jawne uzasadnienie dodatniej określoności. P oraz F i ich odwrotności w obu kierunkach, właściwe przestrzenie, polaryzacja w przejściu od norm do izometrii. Zachowano obliczenia ogólnowymiarowe DG, których nie zastępowaliśmy płaskim przypadkiem GMK. |
| Nil i Sol | Krótkie uzasadnienie już deklarowanej jednorodności przez istniejące metryki; określenie ramki, opis podniesienia poziomego, stosowalność właściwego Greena z AM2-40. Niecałkowalność z nawiasu i z różniczki zewnętrznej; wszystkie wzory na objętości i półosie zachowane. |
| Długość, energia, odległość | Jawne założenia dla odcinkowych krzywych, końce podprzedziałów, zmiana parametru w obu kierunkach i odcinkowa odwrotność parametru długości. Infimum na ustalonym przedziale, sklejanie, ścisła dodatniość, względny brzeg półkuli, zawierania kul, rozszerzona metryka na niespójnej rozmaitości. Nierówność energii i warunek równości zachowane. |
| Przykład niezupełności | Uzasadnienie odległości i warunku Cauchy'ego; pionowa odległość w półprzestrzeni, brzeg nie jest dowodem zupełności; bezwzględna ciągłość promienia w kuli i przypadek u=0. |

## Zmiany lokalne

1. Kontekst rozmaitości i oznaczenia.
2. Definicja metryki, włókna i kąt.
3. Zakres kąta.
4. Oznaczenia mapy i ramki.
5. Oznaczenie kwadratów form.
6. Ramka i przykład.
7. Przeniesienie wcześniejszej definicji, bez tworzenia drugiej.
8. Metryka pseudoriemannowska przed użyciem.
9. Typ izomorfizmów muzycznych.
10. Włóknowy warunek sharp.
11. Powtarzane indeksy i pola.
12. Identyczność i typ tensorów.
13. Minkowski: dziedzina i parametr.
14. Zapowiedź zastosowania zamiast niezdefiniowanego obiektu.
15. Przejście między mapami.
16. Polska nazwa cofnięcia i przeniesienia.
17. Immersja i gładkość cofnięcia.
18. Zmienne pushforward.
19. Typy metryk i definicja izometrii.
20. Kąt, długość i odległość: jawne wynikanie.
21. Koneksja: typ i aksjomaty.
22. Krzywizna i geodezyjne: jawne transporty.
23. Lokalne współrzędne f.
24. Partycja jedności: składniki poza mapą.
25. Własności metryki konforemnej.
26. Model euklidesowy i zakres indeksów.
27. Sfera: regularna dziedzina.
28. Stereografia: bijektywność i definicja.
29. Model półprzestrzeni: symbol i norma.
30. Kula: dziedzina.
31. Hiperboloida: regularność i przypadek w=0.
32. Jakobian P: jawne obrazy i odwrotność.
33. Cayley: definicja dziedziny i przeciwdziedziny.
34. Odwrotność Cayleya: obie kompozycje.
35. Przejście od kwadratów norm do izometrii.
36. Nil/Sol: dziedziny, homogeniczność i krzywizna.
37. Nil/Sol: warunek orientacji i wzór.
38. Poziome podniesienie: punkt początkowy.
39. Green: jednorazowe wejście AM2 i hipotezy.
40. Nil: kontakt i dowód niecałkowalności.
41. Definicja długości: regularność odcinkowa i metryka.
42. Odległość: parametry i składowe.
43. Odległość: dziedzina infimum.
44. Reparametryzacja: jawne hipotezy.
45. Regularność odcinkowa: niezerowe pochodne jednostronne.
46. Kawałkowa reparametryzacja i minimalność.
47. Odległość: założenia twierdzenia i składowe.
48. Stereografia: zapis identyczności wprost.
49. Sklejanie krzywych na ustalonym przedziale.
50. Półkula i punkt wyjścia.
51. Jednoznaczność i zakres parametru macierzy.
52. Punkt wewnątrz mapy przy oszacowaniu.
53. Topologia: jawne zawierania kul.
54. Niezupełność: dowód Cauchy'ego i granicy.
55. Hiperboliczna krzywa: rozróżnienie stałych i zmiennych.
56. Pionowy odcinek i odległość.
57. Brzeg: rozgraniczenie długości od zupełności.
58. Promień Poincarégo: Lipschitz normy, bezwzględna ciągłość.
59. Reguła łańcuchowa i skrajne przypadki.

## Zachowanie materiału i zależności

- 70/70 etykiet rozdziału identycznych jako zbiór, 0 nowych lub zdublowanych; 14 proof, 13 przykładów, 7/7 bloków TikZ identycznych bajtowo. Sekcje 4–7 i bibliografia **identyczne bajtowo** (1159 wierszy od nagłówka sekcji o objętości), bez odczytu naprawczego tej części.
- Zgodność 13/13 przypiętych plików: zamrożone DG01–05, stare DG12/DG14, DG11 (aktywny i archiwalny), GMET03, GMK31/34, AM2-40. Cel nowego odsyłacza `AM2-40::ma2:thm:green-circulation` istnieje w aktualnym źródle, hipotezy sprawdzone. Nie przypisujemy kandydatowi odbioru zależności. 9 unikatowych zwykłych celów poza kandydatem pozostaje źródłowo pokrytych; trzy z nich korzystają ze starego DG12/14. Formalne aliasy otwarte.
- Pomocnicza kontrola numeryczna: 325 równości na deterministycznych próbkach dla n=2,3,5 (metryka stereograficzna, kula–hiperboloida, kula–półprzestrzeń, izometrie Nil/Sol oraz energia 13/24). Maksymalna różnica bezwzględna 5.329070518200751e-15; tolerancja 1e-10. Kontrola nie zastępuje dowodów.
- Środowiska LaTeX zbilansowane. Skład i testy produkcyjne nieuruchomione. Brak zmian w centralnych rejestrach i zamrożonych DG01–05 oraz DG4/TD4/TG3.

Następnie: część 2/2 od objętości (nowy wiersz 1318); potem wspólny E3/DG-01 i S3/R3 z DK-01, izolowany odbiór techniczny i przekazanie centralne. Bez ponawiania poprzednich odbiorów.
