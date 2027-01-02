# DT-26 — audyt szczegółowy DG-01 i przegląd przykładów, 04.12.2026

Odczyt wszystkich 1722 linii. Blob przed 08155dc4bc3f6e89c7c86662ebb3b9807ac8ffe4, po c513879a9b61d8a9eb6d26fa4452ace9394cfcbf. Korekta 066dc4a1fda8f046ede172b5bc3e5d8ba0ae760b.

## Matematyka — 16 dowodów
1. Odcięcie półprostej: konstrukcja eta i indukcja po pochodnych w zerze, dodatni mianownik, właściwe położenie nośnika, wszystkie seminormy Schwartza skończone po tłumieniu.
2. Monotoniczność dopuszczalnych tłumień: mnożnik Schwartz działa ciągle na S, tożsamość w D', właściwy infimum także dla -nieskończoności.
3. Niezależność definicji: różnica odcięć ma zwarty nośnik i znika przy nośniku dystrybucji; zgodność dwóch tłumień przez dodatkowe odcięcie rho, gęstość D w S.
4. Zwarty nośnik: działanie na C-infty i zgodność z S, znak argumentu Fouriera -is oraz czynnik sqrt(2*pi).
5. Holomorficzność: reszta Taylora w seminormach S, dodatni margines części rzeczywistej, mnożenie przez wielomian, włączenie zbiorów tłumień.
6. Wzrost: skończona suma seminorm, jednostajne oszacowanie na ograniczonym domkniętym podpasie, osobne zastosowanie do pochodnych.
7. Prosta pionowa: normalizacja Fouriera, sumy Riemanna w każdej seminormie, zanikanie ogonów z szybkiego zaniku funkcji testowej. Parowanie nie jest działaniem na samym wykładniku.
8. Jednoznaczność: iniektywność Fouriera w S', odwrócenie tłumienia na D, twierdzenie o identyczności we wspólnej spójnej półpłaszczyźnie.
9. Brzeg: tylko gdy sigma jest dopuszczalne; jednolita kontrola seminorm na zbiorach ograniczonych przez rozbicie na zwarty przedział i ogon, silna ciągłość Fouriera.
10. Liniowość i pochodne: wspólne tłumienie, znak w e^(-at)T'=U'+aU, odcięcie pochodnej poza nośnikiem, indukcja.
11. Przesunięcie i modulacja: odwracalne operatory na S, czynnik e^(-sh) i argument s-z, dokładne zbiory dopuszczalnych tłumień.
12. Splot: właściwość dodawania nośników jednostronnych, konstrukcja temperowanego iloczynu tensorowego, ciągłość J dzięki oszacowaniu |x|+|y| przez |x+y| na odciętym obszarze; zgodność z definicją w D', tłumienie splotu; usunięcie odcięcia w S przez aproksymację zwartymi odcięciami. Iloczyn transformat na wspólnej półpłaszczyźnie, nie na dowolnym przedłużeniu.
13. Zgodność całkowa: A(f) zawiera się w A_S'(T_f), równość ciągłych reprezentantów przez Fourier i równość p.w., wymóg wnętrza dziedziny dystrybucyjnej.
14. Odwracanie: obcięcie widma w L¹, właściwa stała 1/(2*pi), ogon 2CM_B/(1+R) jednolity na zbiorach ograniczonych; silne przejście do D' przez ciągłe mnożenie na D.
15. Rozwiązanie fundamentalne: przypadek stałego P, faktoryzacja wielomianu i sploty K_z, jednoznaczność z transformaty, dokładna odcięta przez sprzeczność 0=1 w pierwiastku o maksymalnej części rzeczywistej.
16. Równanie niejednorodne: istnienie E*G i zachowanie dolnej granicy nośnika, jednoznaczność na wspólnej prawej półpłaszczyźnie.

## Przykłady — 10/10
1. Delta i pochodne: dwa znaki (-1)^k znoszą się, wynik s^k exp(-sx), wszystkie tłumienia.
2. Heaviside z wykładnikiem: dokładny zbiór [p,+infty), nieciągłość hipotetycznego funkcjonału wykazana ciągiem testów dążącym do zera, transformata 1/(s-p).
3. exp(sqrt(t)): dokładnie (0,+infty), testy przesunięte z tłumieniem exp(-sqrt(n)/2) wykazują brak temperowalności w zerze.
4. exp(t²): dla każdego a testy z czynnikiem exp(-n²/4), wartości rosną do nieskończoności, pusty zbiór tłumień.
5. Wzrost na pionowej prostej: dokładny moduł e^(-bx)(b²+xi²)^(k/2), brak ogólnego zaniku.
6. Pochodna przedłużenia zerem: pT+delta, poprawny składnik brzegowy i odróżnienie od pochodnej klasycznej.
7. H*H=tH: Fubini po kontroli całki z modułu, niezależne sprawdzenie przez różniczkowanie transformaty.
8. Ostra inkluzja: T=e^(pt)H, S=delta'-p delta, splot delta z jednoznaczności; różne dziedziny.
9. Odwracanie delty: sin(Rt)/(pi*t), R/pi w zerze, dwa ciągi dowodzą braku granicy punktowej, silna granica delta; niezależne sprawdzenie na funkcji Schwartza.
10. Oscylator: 1/(s²+omega²), poprawne całkowania przez części i składnik delta, opóźnienie daje skok klasycznej pochodnej 0 -> 1.

Jeden diagram odcięcia: poprawna kolejność c-2,c-1,c, odcięcie równe 1 przed nośnikiem. Odbiór źródłowy, nie wizualny PDF. Poprawiono dwa związki gramatyczne (jego -> jej, równy -> równa), drugi w przykładzie 9. Nie zmieniono wzorów, tez ani przykładów merytorycznie. Nie dodano przykładów.

## Zależności i integralność
Bezpośrednio sprawdzono 10 różnych celów 11 odsyłaczy atlasref:
- DT-06 e3b0e34782710d3ab3c32b024c2680459382dbc4
- DT-07 3a7c49fb086bc2ff9da2e3e8923991fc1e294087
- DT-10 c404a71c4f029968538eab07a92fd5a4ef14516e
- DT-16 d165f9fbe2b766891a19e01333d1a4c114ea65b1
- DT-21 5d39bbe3529280fb82e31d8d0b96ff75170074bc
- DT-24 4ca5266db90c42893873bc17bd14dc7890e701c5

29 unikatowych etykiet, 35 lokalnych odsyłaczy, 11 atlasref, 29 wystąpień int ze wskazanym obszarem, środowiska zrównoważone. Nie powtarzano audytów źródeł wcześniejszych twierdzeń. Stabilizacja ogólna 0/2. Po korekcie językowej przykład 9 wymaga krótkiego potwierdzenia, pozostałych 9 bloków nie zmieniono. CI/PDF otwarte.
