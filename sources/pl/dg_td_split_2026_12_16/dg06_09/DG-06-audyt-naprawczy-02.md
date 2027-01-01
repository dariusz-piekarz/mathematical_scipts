# DG-06 — audyt naprawczy, część 2/2 (01.01.2027)

Odczyt ITER6: `617ab0b143900278d30c394e146aa9c5b5e2f5f5`; kandydat przed odczytem `796f2b968d7ebc595edd2aa95defb874454b5e64`, po naprawach `c324837bc57d25a32a80757413ee459c6b2d9aff`.
Zakres: sekcje 4–7, wiersze 1318–2476 przed zmianami, 1318–2547 po zmianach, bibliografia i tekst ciągły. 20 jednostek środowiskowych (4 definicje, 4 twierdzenia, 3 stwierdzenia, 1 lemat, 1 wniosek, 1 uwaga, 6 przykładów), 9 proof, 2 TikZ. Część 1 pozostaje identyczna bajtowo. Razem obie partie: 7/7 sekcji, 37 jednostek, 14 proof, 13 przykładów, 7 TikZ, 119 grup napraw. To odczyt naprawczy, nie formalne E3/DG-01 ani DK-01.

## Rozliczenie matematyczne

| Zakres | Naprawy i sprawdzone argumenty |
| --- | --- |
| Miara objętości | Lokalna miara w mapie, zgodność w przecięciach, rozłączne borelowskie rozcięcie, niezależność pokrycia, addytywność, jednoznaczność i lokalna skończoność; bez kolistej konstrukcji. Całki nieujemne i całkowalne, orientacja, brzeg i wymiar zero, transport przez izometrię. |
| Metryka i miara indukowana | Typ inkluzji, parametryzacje, warunki całkowalności, determinant Grama i interpretacja geometryczna. Pełny dowód gładkości ortogonalnej wiązki normalnej i izomorfizmu ilorazowego istnieje już w zamrożonym DG-02; zastąpiono powtórzenie dwoma zwykłymi odsyłaczami, pozostawiając wzór na rzut styczny i odwrotność izomorfizmu. |
| Całki i krotność | Wzór na pole dla immersji z krotnościami według GMT-10 (bez brzegu), mapy dla zanurzeń, przykłady wykresu, paraboloidy, sfery, krzywej, strumienia; zakres orientacji i regularności, przypadek n=0 i zmiana orientacji. Nie przejmowano ponownie pełniejszych twierdzeń AM2/GMT. |
| Hausdorff | Definicje i konstrukcja GMT-04/05, zgodność ostrych i słabych ograniczeń średnic, przypadek s=0, przykład odcinka, ograniczenie odległości do podzbiorów. Zachowano szerszy argument DG11 (brzeg, odległość otoczenia i wewnętrzna), ponieważ GMT-07 nie pokrywa całego zakresu; pierwsze wyjście z mapy, parametryzacje przy brzegu, addytywność borelowska, składowe i granice współczynników. |
| Gradient, dywergencja, Gauss | Jednoznaczność funkcji, przypadek zerowy, lokalność, dodatni czynnik funkcji definiującej brzeg, całkowalność i zwarty nośnik, nieorientowalne rozmaitości, brzeg rzeczywisty mapy i zwarty nośnik pól po podziale jedności. Stokes w zamrożonym DG05, klasyczny Gauss–Ostrogradski w AM2-40. |

## Zmiany lokalne

1. Objętość: hipotezy i lokalna miara zamiast założenia konstrukcji.
2. Gęstość i globalna forma objętości.
3. Objętość: teza o miarze i formie.
4. Zgodność lokalnych miar i znak orientacji.
5. Rozcinanie borelowskie, niekolista konstrukcja i jednoznaczność.
6. Izometria: transport lokalny i globalny.
7. Przykład Schwarzschilda: uniknięcie symbolu M jako rozmaitości.
8. Schwarzschild: domena i macierz, nie wyznacznik tensora.
9. Metryka indukowana: poprawny typ inkluzji i całkowalność.
10. Istnienie indukowanej miary i oznaczenie pola.
11. Parametryzacja i wektory styczne.
12. Wiązka normalna: zastąpienie powtórzenia pełniejszym DG02.
13. Wzór parametryczny: hipotezy, przypadek A i całkowalność.
14. Macierz Grama: argument punktowy i k=0.
15. Macierz cofnięcia i Grama-Schmidta.
16. Uzasadnienie zmiany objętości przez operacje kolumnowe.
17. Identyczność iloczynu wektorowego.
18. Krotność: zakres pełnego twierdzenia GMT10.
19. Wykres: definicja dziedziny i wagi.
20. Paraboloida i sfera: parametr i pominięty zbiór miary zero.
21. Sfera: dokładne założenia i całka.
22. Wzór parametryczny: domknięcie zdania.
23. Całka po krzywej: parametry i klasa regularności.
24. Odwrócenie: całka skalarna i orientacja.
25. Strumień: zanurzenie, orientacja i całkowalność.
26. Wykres w strumieniu: skończoność i pole dodatnie.
27. Strumień: odróżnienie dodatniości i przypadku zerowego pola.
28. Forma i strumień: typy, orientacja, całkowalność.
29. Stwierdzenie o formach: całki i wymiar zero.
30. Kontrakcja: poprawne punkty i globalizacja.
31. Formy: globalne całkowanie i przypadek n=0.
32. Forma objętościowa w wymiarze zero.
33. Hausdorff: typ parametrów, zbiory pokrycia.
34. Normalizacja i wymiar: zakres kresu.
35. Hausdorff s=0: niepuste zbiory i N=1.
36. Przykład odcinka: średnica po przecięciu i wartość kosztu.
37. Hausdorff borelowska: zakres i mierzalność Carathéodory'ego.
38. Hausdorff: dokładna nierówność ostrych i słabych kosztów.
39. Lemat Lipschitza: iniektywność na A i metryki ograniczone.
40. Lemat Lipschitza: odwrócenie i stałe.
41. Hausdorff: precyzyjne hipotezy i składowe.
42. Hausdorff: przypadki zerowe.
43. Hausdorff: lokalna norma i wyjście z mapy.
44. Hausdorff: pierwsze wyjście.
45. Hausdorff: mapy podrozmaitości z brzegiem.
46. Hausdorff: lokalność odległości i addytywność.
47. Hausdorff: składowe i topologia.
48. Hausdorff: przykład okręgu.
49. Hausdorff: wielokrotność parametryzacji.
50. Dywergencja: n=0 i jednoznaczność.
51. Dywergencja: współczynnik formy.
52. Dywergencja: wzór lokalny.
53. Dywergencja: gładkość funkcji.
54. Normalna: dodatni czynnik.
55. Gauss: hipotezy i całkowalność.
56. Gauss: brak założenia orientowalności.
57. Gauss: podział jedności i rzeczywisty brzeg.
58. Gauss: całkowanie przez części.
59. Gauss: promień.
60. Objętość: warunek znikania funkcji poza mapą dla obu klas funkcji.

## Zachowanie materiału i zależności

- 70/70 etykiet w tej samej kolejności, 0 nowych lub zdublowanych; 14 proof, 13 przykładów, 7/7 bloków TikZ identycznych bajtowo; zrównoważone środowiska. Wstęp i sekcje 1–3 identyczne bajtowo. Nie dodano nowych twierdzeń, przykładów ani rysunków.
- 59 zwykłych i 13 kwalifikowanych wystąpień odsyłaczy; wszystkie cele istnieją źródłowo (11 unikatowych zewnętrznych zwykłych); nie jest to odbiór globalnego resolvera. Nowe cele: `def:wiazka-normalna-15`, `prop:normalna-rozszczepienie` w DG-02 (`d8907d0d22b035d655d53da89b276927eb9a89e0`) oraz `GMT-10::thm:gmt10-manifold-area` w GMT-10 (`c744356fe3c0a4e5af7ec9904f345ffd59fa59c7`).
- Zależności zgodne na przypiętych wejściach: 17/17 (DG01–05, stare DG12/DG14, GMT04/05/07/10, AM2-34/37/39/40, DG11 aktywny i archiwalny). Wcześniejsza część niezmieniona, bez powtarzania jej kontroli.
- 175 pomocniczych sprawdzeń rachunkowych (Gram, pole paraboloidy przez kwadraturę Simpsona, sferyczna i Schwarzschildowska gęstość, Gauss dla kul) przy tolerancji 1e-8; maksymalny błąd skalowany 2.805e-14. Nie zastępują dowodów.

Dalej: jeden wspólny E3/DG-01 aktualnego kandydata, następnie S3/R3 z DK-01 i odbiór techniczny. Formalne bramki, globalny resolver, CI/PDF i aktywacja pozostają otwarte. Bez zmian zamrożonych DG01–05 i odrębnych strumieni DG4/TD4/TG3, rejestrów i aktywnego katalogu.
