# DG-06 — złożenie istniejącego materiału metrycznego (01.01.2027)

Kandydat nieaktywny: [DG-06](DG-06-metryki-dlugosc-i-objetosc.tex), blob `b87d3268f8d140de64ec1346ae22d58b361d61cd`. Przypięty odczyt ITER6 `3a08ab9cf43a83668fd3cc74f98ee7bf0d3fb0cd`. Właściciel: podstawowy DG. Aktywny DG11 i surowy DG11 są identyczne (`e7bc28c89740e9e183277abbfdd16862397def6c`, 2998 wierszy); nie nadpisano żadnego z nich. Nie tworzono rozdziału niezależnie od źródła.

## Rozdzielenie źródła

| Wiersze DG11 | Właściciel | Etykiety | TikZ | Dowody | Przykłady |
|---|---|---:|---:|---:|---:|
| 1–822 | DG-06 | 29 | 4 | 3 | 6 |
| 823–825 | DG-19 | 1 | 0 | 0 | 0 |
| 826–844 | DG-06 | 1 | 0 | 0 | 0 |
| 845–1131 | DG-19 | 11 | 1 | 0 | 4 |
| 1132–1477 | DG-16 | 8 | 0 | 3 | 4 |
| 1478–2998 | DG-06 | 40 | 3 | 11 | 7 |

90/90 etykiet rozliczonych: 70 fizycznie w DG-06, 12 w archiwalnym zakresie DG-19, 8 w archiwalnym zakresie DG-16. Definicję metryki pseudo-riemannowskiej i lorentzowskiej przeniesiono przed modele, natomiast Schwarzschild, Kerr, FLRW i Poincaré (urojony czas) pozostają w źródle dla DG-19. Cała sekcja spinowa, w tym Lorentzowska, pozostaje w źródle dla DG-16, do porównania z R28 i LA27. Nie tworzono konkurencyjnych kandydatów ani nie zmieniano DG4/TD4. 7/7 rysunków w kandydacie identycznych, ósmy zachowany w archiwum DG-19. 14 środowisk proof (10 identycznych, 4 powiązane delty); 13 środowisk przykładów (11 identycznych, 2 lokalne delty odsyłaczy i samodzielności rachunku gęstości). Pozostałe 3 proof i 8 przykładów mają archiwalne przypisanie. Przykład pokrycia odcinka pozostawiono wraz z oryginalnym rysunkiem. 

## Porównanie źródeł i decyzje

- GMT-04: konstrukcja miary dla dowolnej przestrzeni metrycznej, Carathéodory, mierzalność borelowska, skalowanie, kalibracja nawet na wszystkich podzbiorach R^k. Pełniejsze od odpowiednich dowodów DG11. Zastąpiono powtórzone dowody w prop:hausdorff-borel, lem:hausdorff-lipschitz oraz kalibrację euklidesową w thm:hausdorff-rownosc odsyłaczami do istniejących pełnych dowodów. Zachowano wszystkie historyczne etykiety, przypomnienie definicji, zgodność ostrych i słabych progów średnicy oraz zastosowanie do odwrotności i podprzestrzeni. To nie jest przeniesienie statusu audytu na nowy kandydat. Rejestry GMT04 wskazują zgodny blob `45c2743fb8e2a5c5d923a31967251b283316c3b2`, E3 i verified po [korekcie](../../../../audits/geometric_measure_theory/2026-12-26-GMT-korekta-terminologii.md) i [odbiorze](../../../../audits/geometric_measure_theory/2026-12-26-GMT-korekta-terminologii-odbior.md).
- GMT-07: ma regularność, gęstości, transport miar, lokalne porównanie i zgodność miar dla spójnej rozmaitości bez brzegu. DG11 ma szerszą tezę (brzeg, wymiar zero, rozmaitość zanurzona z metryką otoczenia i metryką wewnętrzną), zatem nie zastępujemy jej węższym twierdzeniem. GMT-07 powołuje konstrukcję DG; nie przeniesiono z niego założeń jako dowodu konstrukcji, brak koła dowodowego. Zachowano dowód z małymi mapami półprzestrzeni i oszacowaniami na podrozmaitości.
- GMT-05: właściciel ogólnej teorii wymiarów; dodano odsyłacz przy przypomnieniu. GMT-10 i AM2-34,37: właściciele wzoru na pole/koobszar i całek euklidesowych. DG-06 zachowuje rachunek Grama dla dowolnej metryki otoczenia, nie importuje dowodu euklidesowego jako ogólnego. Umieszczono poprawny kwalifikowany cel GMT-10 zamiast historycznego ME-28.
- GMET-03/04 i AM2-35: ogólna długość metryczna, parametryzacja i metryczny Hopf–Rinow; DG zachowuje energię i odległość z gładkiego tensora wraz z oszacowaniem w mapie. Nie zastępujemy tego dowodem o metryce wewnętrznej zakładającym już metrykę.
- GMK-31/34: pełniejsza geometria płaskich modeli i hiperboloidy; DG pozostawia istniejące ogólnowymiarowe obliczenia tensorów, macierzy odwrotnej, wyznacznika i izometrii potrzebne dalej; w szczególności nie zamienia obliczenia ogólnego w R^n na przypadek płaski. GMK-60 i LA-09/12/13 pozostają właścicielami ilorazów i algebry liniowej. Nie dublowano ich przez nowe importy.
- AM2-36/39/40: przypadki euklidesowe; DG zachowuje zwięzłe porównanie gęstości, orientacji, formy objętości i strumienia, w tym istniejące przykłady; poprawiono odsyłacz do formalnego wyniku Gaussa AM2-40 zgodnie z zamrożonym DG-05. Współrzędne przestrzennego przekroju Schwarzschilda przypomniano samodzielnie w rachunku gęstości, bez wprowadzania nowego przykładu. Stary ch:formy-de-rham zastąpiono fizycznym ch:dg-tensory-formy DG-04.

## Kontrole i ograniczenia

2282 wiersze, 70/70 etykiet unikatowych, 7/7 TikZ identycznych, wszystkie środowiska zbilansowane. 50 zwykłych wystąpień odsyłaczy, 9 unikatowych celów poza kandydatem: 6 fizycznych w nieaktywnych, zamrożonych DG02/04/05, 3 w starych DG12/14 (przyszłe DG07/09). 11/11 kwalifikowanych wystąpień, 10 unikatowych celów, odnalezione w bieżących plikach. Katalog i resolver produkcyjny niezmienione; nie potwierdzono aktywnego routingu kandydata. 

Rejestry aktualnego DG11 wskazują pending/E0. Rejestry AM2-34/35/37/39 i LA-09/12/13 wskazują historyczne odbiory na innych blobach; bez przeniesienia statusów i bez twierdzenia, że brak pokrycia oznacza błąd. W GMT04/05/07/10 i GMET03/04 rejestry mają zgodne reviewed_blob; nie ponawiano ich audytów. [Routing](routing.json) zapisuje porównane bloby i przypisania. Rozdział nie przeszedł jeszcze odczytu naprawczego, E3/DG-01, S3/R3, odbioru technicznego ani aktywacji. Następny krok: jeden audyt naprawczy, ze względu na długość najwyżej w dwóch częściach (metryki/modelowe/długość; objętość/metryka indukowana/Hausdorff/Gauss), bez powtarzania odebranych zakresów z innych skryptów.
