# Etap 79 — DG4-10/11: audyt naprawczy GW-28–30 (28.12.2026)

Odczyt semantyczny rozpoczęto na `b9ad15fdd9f94285fbffd2b160fe83e439128099`. Przypięta baza zapisu `946ef0621bed93fd161cb0b1204fa53e24eecfae`: sprawdzono ponownie bloby kandydatów, mapy, planu, źródeł GW-28/29/30 i rzeczywistych zależności; zgodne z odczytem. Rejestry odczytano w aktualnej wersji; zachowano historyczne dowody DG-01/E3 GW-29/30 i nie otwarto ich niezmienionych jednostek jako odrębnych audytów. Przeanalizowano delty powstałe przy scaleniu z etapu 74 i kontrakty po etapie 78. Zakres DG4-10: GW-29 (1–328, 375–601), GW-30 (206–983); DG4-11: GW-28 (382–426), GW-29 (602–1133), GW-30 (984–1274).

## 82 grupy napraw

### DG4-10
1. typy i stały kontekst.
2. norma Sobolewa.
3. grupa i topologia.
4. nieredukowalne.
5. parametr mapy.
6. cechowanie słabe.
7. operator i różniczka.
8. linearyzacja poza rozwiązaniami.
9. warunek kompleksu tylko na zerach.
10. hipoteza w dowodzie.
11. kohomologie.
12. typ IFT.
13. otwarty model ilorazu.
14. Hausdorff.
15. rzeczywista różnica.
16. generator kraty.
17. typ parametru.
18. symbol: normalizacja.
19. iloczyny wierszy.
20. Fredholm: skala.
21. kontrakt indeksu bez cyklu.
22. przykład: klasa i indeks.
23. przykład: ograniczenie zaniku.
24. hipotezy zwartości.
25. typy Hodge.
26. oszacowanie modulo jądro.
27. bootstrap.
28. topologia obu modeli.
29. jawna zwartość zmiennych perturbacji.
30. regularność: IFT i wymiar.
31. uniwersalny cokernel.
32. test lokalny.
33. pokrycie rozwiązań.
34. rozdzielenie P od operatora.
35. różniczka rzutowania.
36. znaczenie cokernelu.
37. parametry skończeniewymiarowe.
38. kolejność μ.
39. terminologia i działanie.

### DG4-11
1. kontekst formy i indeksów.
2. linia Fredholma.
3. potęga najwyższa.
4. orientacja i zgodność.
5. orientacja styczna.
6. odróżnienie dodatnich podprzestrzeni.
7. zliczanie i przypadek pusty.
8. komory przed użyciem SW±.
9. rzuty harmoniczne.
10. znak i przypadek b+=0.
11. torus afiniczny.
12. odwrotność konstrukcji.
13. jednolita notacja prostej.
14. oznaczenie znaków.
15. hipoteza kobordyzmu.
16. relatywna transwersalność i ściana.
17. zwartość rodziny metryk.
18. brzeg i orientacja.
19. typ klasy małej perturbacji.
20. wymiar zero i komora.
21. prosta harmoniczna.
22. zakres zliczenia.
23. pusty przypadek.
24. indeks Diraca.
25. hipotezy modelu ściany.
26. typy modelu.
27. izomorfizm krzywizny.
28. kontrakt analityczny.
29. opis rysunku.
30. dobór surjektywnego Diraca i regularnego przejścia.
31. źródło formuły vs dowód doboru.
32. jednoznaczność cytowania.
33. CP2: istnienie struktury.
34. CP2: generyczność i komora.
35. Xk: typ klasy.
36. Xk: indeks struktury.
37. Xk: skok i wcześniejszy rachunek.
38. kontrakcja: hipoteza.
39. E(4): kierunek i konieczność.
40. aktualizacja zakresu dowodów.
41. odjęcie dowiedzionego kroku.
42. granice przyjętych wyników.
43. transwersalność także nad ścianą.

Istotna naprawa DG4-11: rozpisano dobór połączenia z surjektywnym Dirakiem dla przejścia przez ścianę przy b₁=0, b₂⁺=1 i d=0. Wariacje połączenia wraz z Dirakiem na sferze spinorów L² realizują cały cokernel (izomorfizm mnożenia Clifforda dla niezerowego spinora, jednoznaczne przedłużenie); z kompaktowości jednostkowej sfery jądra i oszacowań eliptycznych uzyskuje się skończoną rodzinę perturbacji, do której stosuje się Sard. Indeks rzeczywisty na sferze to 2−1=1; każde jądro jest niezerowe, więc regularność wartości nie jest próżna. Następnie wybór perturbacji z krzywizny dobranego połączenia i przejście poprzeczne; relatywna transwersalność na części nieredukowalnej z zachowaniem poprzeczności i surjektywności Diraca. Ogólne twierdzenia analityczne (m.in. parametryczna transwersalność, oszacowania eliptyczne, jednoznaczne przedłużenie) pozostają jawnie przyjęte. Nie dodano twierdzenia ani odrębnej przykładowej jednostki poza uzgodnionym zakresem. Sprawdzono konwencję komór w cytowanych wykładach Fintushela–Sterna, arXiv:math/0610700v2, s. 33–34: znak ich funkcji przeciwny do naszej, wartość bezwzględna skoku zgodna; cytowanie nie zastępuje argumentu o doborze połączenia.

W DG4-10 rozpisano otwartość lokalnego modelu ilorazu, warunek kompleksu dokładnie na rozwiązaniach, indeks bez logicznego koła, zwartość dla zbieżnych gładkich perturbacji i identyfikację modeli Sobolewa oraz C∞. Sprawdzono wszystkie 6 iloczynów wierszy macierzy symbolu, dodatkowo 2401 podstawień całkowitych z [-3,3]⁴ bez rozbieżności (to kontrola rachunku, nie zamiennik dowodu). CP²: d=0, ściana przy −6π, pochodna −1; E(4) po wymiernej kontrakcji: 2e+3σ=1; indeks zespolony Diraca w punkcie redukowalnym = 1. Nie powtarzano rachunków historycznych pozbawionych zmiany.

## Kontrola źródłowa

| Właściciel | Stary → nowy blob | Etykiety | Lokalne | Kwalifikowane | TikZ |
|---|---|---:|---:|---:|---:|
| DG4-10 | `4b6756d32bb6b300509fe003c2114d4735427bd9` → `927855db8e9f2be6126ec737ae28ad8bd73900b0` | 25/25 | 22/22 | 13/13 | 1/1 |
| DG4-11 | `fbd2742de33841ac703856b5eab97f4465720710` → `ba1811e17d9325cc7816291bcdaa1b80c8ba8388` | 16/16 | 15/15 | 24/24 | 2/2 |
| Razem | | 41/41 | 37/37 | 37/37 | 3/3 |

40/40 etykiet historycznych GW i jedna kotwica DG4-11; deklaracje niezmienione i unikatowe. 3/3 bloki TikZ identyczne z kandydatami i źródłowymi GW-29/30. Środowiska i klamry zbilansowane. 36/36 kwalifikowanych wystąpień przychodzących w DG4-09/12/13/14, TD4-12/14 ma zachowane cele; sprawdzono kontrakty (normalizacja funkcji ściany, znak komory Taubesa, indeks, warunki modelu lokalnego). Odsyłacz do E(4) jest prospektywny, a konieczny warunek wymiarowy nie jest równoważny formule sklejenia. Nie jest to formalne E3, DG-01, DK-01 ani produkcyjny resolver. Kompilację, CI i PDF odroczono do odbioru technicznego.

## Następnie

DG4-12/14 i odsyłacze DG4-13: audyt naprawczy delty GW-28; dalej wspólne E3/DG-01 i S3/R3 z DK-01 tylko brakującego i zmienionego zakresu, techniczny odbiór i przekazanie centralne. Bez aktywacji; 10/16 źródeł residualnych, 188/254 etykiet i 20/27 TikZ.
