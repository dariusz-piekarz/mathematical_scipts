# DG-03 — audyt naprawczy, część 2/2 (30.12.2026)
 
Zakres: kandydat podstawowego DG, sekcje 4–7, wiersze wejściowe 1479–2814, wyjściowe 1479–2958. Odczyt od źródła 562b4486fa4bcad5fd7deb0d1de77274778f4f05 na commicie 6d1de1bf7c696ca20ed77831559d33eb7c7a33ae; baza zapisu 9bf786899d00e741253ccf067350192aba149085; źródło wynikowe 7b4d7f40037927576cd75f2185f2f12b40af5870. Część 1: [raport](DG-03-audyt-naprawczy-01.md); pierwsze 1478 wierszy identyczne. Właściciel: podstawowe DG, bez zmian DG4/TD4, aktywnych źródeł i centralnych rejestrów. Nie jest to formalne E3, DG-01 ani DK-01.

## Pokrycie jednostek

| Wiersz wyjściowy | Jednostka / sprawdzone przejścia i naprawy |
| ---: | --- |
| 1486 | Przedział otwarty zawierający 0, warunek początkowy dla każdego p; typ przepływu i zupełność. |
| 1514 | Sprawdzone sklejenie ODE na nakładających się przedziałach, indukcja na wspólnych dziedzinach, zarówno znaki czasu, otwartość i gładkość łączna, przesunięcie przedziału Iq=Ip−s, odwrotność i różniczkowanie dla małego s; brak cyklu z prawem grupowym. |
| 1854 | Różniczka po czasie jest w T_pM, gładkie składowe w wspólnej mapie, równanie generatora z H_{t+h}=H_h∘H_t, rozwiązanie na R. |
| 1942 | Przesunięcie, skalowanie, obrót: pochodne v, e^t x, macierz obrotu z generatora; warunek początkowy, pełne przedziały; odsyłacz do wcześniejszego rachunku obrotu, bez powtarzania go. |
| 1955 | x′=x², (1/x)′=−1, wzór x₀/(1−tx₀), biegun i maksymalność przedziałów dla obu znaków, x₀=0 osobno, D_X: 1−tx₀>0. |
| 1993 | Kompaktowy podciąg i lokalny wspólny czas dają przedłużenie; odwrócenie czasu; nośnik nieopuszczany przez jednoznaczność z krzywą stałą; jawne założenie braku brzegu. |
| 2049 | Obrót ma zero; wcześniejszy rachunek tan daje niezupełność bez zer. Przy brzegu styczność i jednoznaczność lokalna, jednostronny czas dla ściśle wewnętrznego pola, przykład półprostej. |
| 2081 | Zbiór orbit jest rozbiciem, Iq=Ip−s; pas R×(0,1) uzyskany z przesunięcia w x. |
| 2106 | Parametryzacja przekroju, poprzeczność, gładka dziedzina F, odwracalna różniczka i twierdzenie o funkcji odwrotnej; wzór lokalny, także n=1. |
| 2151 | x′=1, y′=y, F=(t,e^t z), F⁻¹=(x,e^(−x)y), X(z)=0, pas wyznaczony przez nierówności a<z<b. |
| 2213 | Niezerowość jest konieczna, ponieważ różniczka dyfeomorfizmu odwzorowuje 0 na 0. |
| 2220 | Indukcja po rzędzie, macierz B pełnego rzędu, gładka A z odwracalnego minora, rozwiązanie Q w czasoprzestrzeni, (BQ)′=0, nawiasy ograniczone do t=0 oraz indukcja na przekroju. |
| 2286 | Reguła łańcucha, równanie wariacyjne i jednoznaczność na kolejnych mapach, równość maksymalnych przedziałów dzięki globalnej odwrotności, lokalny wariant na wspólnej prostokątnej dziedzinie czasów. |
| 2367 | [X,Y]=0, oba złożenia (x+t,e^(t+s)y), pola w prostujących współrzędnych; przy z=0 pole Y znika. |
| 2389 | R(f)=−2xy+2xy=0, poziomice dodatnie okręgi, zero punkt, ujemne puste; h=y² ma dwie orbity w poziomicy 1. |
| 2412 | Cofnięcie przez odwrotną różniczkę jako pole na M_t; oba wektory w T_pM, gładkość pochodnej; pochodna funkcji przez łańcuch. |
| 2501 | Wzór Z_t(p)(f), rozdzielenie pochodnych czasowej i przestrzennej, dopuszczalność zamiany, znaki X(Yf)−Y(Xf), lokalne współrzędne z odcięciem rozróżniają wektory. |
| 2563 | Cofnięcie składu ma odwróconą kolejność; przy ustalonym p i t w I_p różniczkujemy prawo grupowe po małym h; liniowość ustalonego cofnięcia. |
| 2588 | J_t=I+tDX+o(t), J_t⁻¹=I−tDX+o(t), mnożenie z Y(Φ_t(x)) prowadzi do DY X−DX Y. |
| 2622 | Przesunięcie ma macierz różniczki I; Y_q=(x+t)∂y, pochodna ∂y. |
| 2636 | Skalowanie e^t, cofnięcie e^(−t), pochodna −∂x; niezależna weryfikacja nawiasem na funkcji. |
| 2749 | Znaki: cofnięcie różnicy Y_q−dΦ_t(Y_p) daje Φ_t*Y−Y, a odwrócenie różnicy zmienia znak. Przy przesunięciu t∂y. |
| 2773 | Jawny warunek początkowy w chwili s i przedział względny, gładkość z przepływu w czasoprzestrzeni i lokalnych przedłużeń, prawo ewolucji na dziedzinie złożenia; wspólne K daje osiągnięcie także końców 0 i 1. |
| 2829 | Nośniki zawarte w przesuwanych odcinkach (1−t)⁻¹+[-R,R], niezerowość w ich środkach, gładkość lokalnie przy t=1 przez zerowe pole, x′(t)=(1−t)⁻² i ucieczka przy t↑1. |
| 2860 | Izotopia jako gładkie odwzorowanie produktu, każde h_t dyfeomorfizm, każde i_t zanurzenie w przyjętej terminologii, nośnik jako domknięcie zbioru punktów poruszanych. |
| 2874 | Całka z u du = (t²−s²)/2, prawa ewolucji, różnica grupowa st, generator X_t, gładkość odwrotności jako funkcji (t,q). |

Zakresy sekcji: 4: 1479–2077; 5: 2078–2401; 6: 2402–2764; 7: 2765–2958. Łącznie 26 jednostek, 8 środowisk proof, 9 przykładów i tekst ciągły.

## Tekst ciągły, rachunki i ilustracje

- Dowód otwartości maksymalnej dziedziny: osobno lokalny wspólny czas, skończone podpokrycie, ograniczenia U_j, sklejenie krzywych, gładkość względem czasu przez ostatni lokalny przepływ, przejście do pola przeciwnego dla ujemnych czasów. To uzupełnia dowód ODE z części 1 bez ponawiania jego rachunków. W dowodzie prawa grupowego nie korzystamy z własności jeszcze niedowiedzionej.
- Przekrój sinusoidalny: x′=1 i y′=Aκ cos(κ x), całka A[sin(κ(x+s))−sin(κx)], niezmiennik y−A sin(κx), κ=38π/180 zgodny z konwencją stopni TikZ, t=3.6 między x=−1.8 i x=1.8.
- Komutator przepływów: po X,Y,−X,−Y dla X=∂x i Y=(1+x)∂y od (0,0) kończy się (0,t²). Rozwinięcia ogólne do rzędu drugiego: po drugim kroku (DX X/2 + DY X + DY Y/2), po trzecim (DY X+DY Y/2−DX Y), po czwartym (DY X−DX Y). Reszta O(t³) w ustalonej mapie, z lokalnym wspólnym ograniczeniem pochodnych czasowych. Znaki zgodne z definicją nawiasu i z pochodną Liego.
- Sprawdzono źródłowo siedem ilustracji: (1) pokrycie zwartego śladu i podział czasu, (2) zagnieżdżone U_j i ich obrazy, (3) przekroje sinusoid, (4) prostowanie y=Ce^x, (5) cofnięcie wektora i różnica w jednym T_pM, (6) schemat komutatora, (7) trajektorie a+t²/2. Zachowano wszystkie bloki TikZ i ich podpisy; bez renderowania. Obliczenia analityczne, nie deklaruje się testów numerycznych. Przykłady nie zostały dodane ani wymienione.
- Generator izotopii: H(t,p)=(t,h_t(p)) ma odwracalną różniczkę blokową, z lokalnym przedłużeniem na końcach. Każde h_t(p) spełnia ODE i H odwrotne jest gładkie lokalnie, odwrotność globalna w każdej chwili; generator jednoznaczny.
- 55 lokalnych zmian: definicja przepływu: dane i warunek początkowy; wspólna dziedzina rozwiązań; niezmiennik indukcji; sklejenie i maksymalność w indukcji; gładkość łączna: przedłużenie przez punkt końcowy; ujemny czas i maksymalność; właściwa krzywa maksymalna; dziedzina różniczkowania prawa grupowego; terminologia; gładkość generatora; odsyłacz do rachunku obrotu; maksymalność przedziałów na przykładzie; hipotezy i kwantyfikatory kryterium; zwartość ciągowa; dowód nieopuszczania nośnika; wykorzystanie wcześniejszego kontrprzykładu; lokalny jednostronny czas; dane orbity; typy i dziedzina flowbox; parametryzacja i rozróżnienie punktu od współrzędnych; istnienie dziedziny F; pierwsza całka lokalna; rama Frobeniusa; typ macierzy; gładkość A i zgodność całego układu; argument parametryczny Q; precyzja kierunków; inwolutywność na przekroju; hipotezy zachowania pól; lokalny zakres komutowania; przypadek zera w komutującym przykładzie; dane pochodnej Liego; cofnięcie pola i gładkość; typy twierdzenia Liego; globalne funkcje testowe; lokalna dziedzina ewolucji; typy pullback; lokalna mapa Taylora; przestrzenie styczne przesunięcia; typ x w komutatorze; reszta Taylora i punkty pośrednie; dziedzina uwagi o znaku; definicja ewolucji; gładkość całej ewolucji, a nie tylko lokalnego ODE; prawo ewolucji i dziedziny; włączenie końców przedziału ewolucji; typ funkcji odcięcia; nośniki przesuwające się; brak wspólnej zwartości; izotopia jako gładka rodzina; generator i jednoznaczność; terminologia: prawo grupowe; uzasadnienie podciągu bez założenia metryki; oznaczenia komutowania przed użyciem; końce przedziału sformułowanie.

## Kontrole i granice odbioru

- Łączny rozdział: 7/7 sekcji, 47/47 jednostek, 11/11 proof, 17/17 przykładów, 10/10 TikZ, 46/46 etykiet, brak duplikatów i błędów bilansu środowisk. Zachowano 71 wcześniejszych zwykłych i 1 kwalifikowane wystąpienie odsyłacza; obecnie 74 zwykłe, w tym 2 cele poza pakietem (istnienie potwierdzone), oraz 1 kwalifikowany. Sekcje 1–3 identyczne. Suma zmian w obu częściach: 146.
- Rzeczywiste zależności (SHA zgodne na bazie zapisu, włącznie z częścią 1):
  - `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-01-rozmaitosci-gladkie.tex` — `8903ab26a5e4b474c284344ea41f1a7b850bcde7`
  - `sources/pl/dg_td_split_2026_12_16/dg01_03/DG-02-wiazki-wektorowe.tex` — `c7120705c353adf4db0b6cf28383debae6574cdc`
  - `sources/pl/dg_td_split_2026_12_16/dg01_03/fragment-TD-04-rozszerzanie-izotopii-i-kolnierz.tex` — `085e2414a30ea7cd3b64dc63e7943c4e6b4f0efa`
  - `chapters/pl/differential_geometry_and_topology/17-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` — `11e21d14486676e9f61a332fdf096daf7a652231`
  - `chapters/pl/differential_geometry_and_topology/14-krzywizna-od-transportu-rownoleglego-do-tensorow.tex` — `3273de577f24aadcc87866a52cd897c5c8ceb80f`
  - `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex` — `185d0df723aa0fea74bfe9782bbe824f105e7e2c`
  - `chapters/pl/algebraic_topology/22-indeks-pol-wektorowych-i-twierdzenie-poincarego-hopfa-z-brzegi.tex` — `b92c55ce34fc378e4235b616f74763ea884bbb6b`
  - `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` — `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`
- Standardy i plan globalny odczytane na commicie wejściowym, zweryfikowane bez zmian na bazie zapisu:
  - `application/docs/MATHEMATICAL_WRITING_GRANULARITY_STANDARD.md` — `3db4df91a4c393ed60f441b8d0582ec51a9d5804`
  - `docs/pl/CI_STANDARDY_MATEMATYCZNE.md` — `b7ae067ff9575e2a780c40f31ab8fda928e6c0f4`
  - `docs/pl/AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md` — `73d1d51d9343f6edad122a1658797d223060c5af`
  - `docs/pl/AUDYT_PRZYKLADOW.md` — `9a7d4f61d740b1a0ef53452473587edc2c048ddb`
  - `docs/pl/PLAN_GLOBALNY_BIBLIOTEKI_MATEMATYCZNEJ.md` — `91fd41e4e9cd9ca1c15dd456187b030df566557b`
  - `catalog/global_library_inventory.json` — `4b89b305deb33720b3b1fe70eedf8fb9f2e2c476`
- Centralny routing pozostaje otwarty: `thm:poincare-hopf-16` (AT-11), `AA-57::aa:def:lie-algebra` (Algebry Liego 02), `thm:holonomia-lokalny-produkt` (docelowo DG-11). Nie zmieniano identyfikatorów ani nie kopiowano wyników. Ostatnie równoległe commity dotyczą AZ2 oraz TD4/TG3; bez kolizji z wejściami DG-03.

**Wynik:** pełny odczyt naprawczy DG-03 zakończony. Następny krok: jeden wspólny E3/DG-01 (jeśli niezbędny podział długości, 2 części), następnie jeden wspólny S3/R3 z DK-01. Formalne bramki, odbiór techniczny i aktywacja pozostają otwarte. Bez PDF, CI i globalnego resolvera.
