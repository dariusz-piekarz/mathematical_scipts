# DT-24 — audyt szczegółowy DG-01 i odrębny przegląd przykładów, 04.12.2026

Pełny odczyt 1956 linii źródła chapters/pl/distribution_theory/24-transformacja-laplacea.tex, blob 43d3237f074b17719e2344b9e7638253d6335e10, po poprawkach b9a25e60c687e2d507f0b56cba021dd180375b93. Historyczny raport z 29.11 nie stanowi bieżącego zaliczenia 2+1. Sprawdzono rzeczywiste definicje i twierdzenia w DT-09 oraz DT-15. DT-23 nie jest matematyczną przesłanką tej teorii funkcji mierzalnych.

## Dowody i definicje (24 dowody)
- 1–297: jednostronny zbiór zbieżności jest górnym odcinkiem R; przypadki pusty i cała prosta poprawne. Całkowalność aż do zera, nie tylko lokalna na otwartym (0,infty), rzeczywiście wynika z ograniczenia odwrotnej wagi. W przypadku dwustronnym rozdzielenie półprostych daje odbicie drugiego zbioru; równe skończone odcięte mogą dać singleton albo zbiór pusty, równe nieskończone dają pusty.
- 298–443: lokalna majoranta t^n exp(-delta*t) ograniczona przez n! delta^-n, dla ujemnej półprostej właściwy koniec b. Iloraz różnicowy po zespolonym h przez całkę po [0,1] uzasadnia pochodną; szereg zdominowany przez G. Ciąg wraz z granicą zwarty, jego min i max należą do A, więc ciągłość również na dołączonym brzegu i przy singletonie.
- 444–583: czynnik sqrt(2*pi) zgodny z unitarną normalizacją; jednostajna ciągłość z DCT niezależnym od xi, Riemann–Lebesgue i różnowartościowość potwierdzone w DT-09. Identyczność wymaga punktu skupienia we wspólnym otwartym pasie. Zwartość obrazu [a,b] w L¹ i skończona sieć dają jednostajny zanik, także a=b. Dodano dwa konkretne odsyłacze do DT-09.
- 585–751: przesunięcie argumentu s-z, czasu exp(-hs), skalowanie r^-1 i s/r oraz odbicie mają poprawne znaki; jednostronne opóźnienie h>=0 zachowuje nośnik, r>0 również. Liniowość tylko na wspólnym obszarze; nie założono równości obszarów.
- 752–1016: AC i u,u' w L¹ dają granicę zero przez kryterium Cauchy'ego; po obu stronach przez odbicie. Waga zespolona e^-st zachowuje lokalną AC, całkowalne u i u', więc całkowanie przez części nie gubi składnika brzegowego. Wyższe pochodne przez indukcję, ostatnia lokalnie AC, wcześniejsze C¹. Pierwotne: dla a>0 jądro jednostronne z całką 1/a, w dwustronnym a<0 całka od t do infty ze znakiem minus daje F'=f i 1/(-a). Warunek a!=0 uzasadnia dzielenie przez s. Wartość początkowa należy do ciągłego reprezentanta, nie arbitralnego punktu klasy L¹.
- 1017–1126: borelowscy reprezentanci zapewniają mierzalność iloczynu w dwóch zmiennych; zmiana reprezentanta nie zmienia całki dla ustalonego t. Tonelli ważony daje iloczyn norm i istnienie splotu p.w., Fubini dopiero po uzyskaniu całkowalności modułu. Splot przyczynowy przez przedłużenia zerem.
- 1344–1404: okresowość p.w. iteruje się dzięki przesunięciom zbiorów zerowych; B_a>0 dla niezerowej funkcji, dokładna zbieżność geometryczna a>0. Funkcja zerowa osobno. Mianownik nie znika w prawej półpłaszczyźnie.
- 1449–1548: wartość początkowa: część bliska <epsilon, ogon a exp(-(a-b)delta) znika nawet przy b<0. Abelowska wartość końcowa: ograniczona część zanika z a, ogon <=epsilon; nie twierdzi się odwrotności.
- 1773–1842: r=e^-t odwraca kierunek, jakobian e^-t daje wagę e^-at, (-t)^n=(log r)^n. Mierzalność Lebesgue'a przez lokalnie Lipschitzowską odwrotność i przeliczalne pokrycie. DT-15 potwierdza normalizację Hankela, przestrzeń L²(r d lambda_1) i unitarne przedłużenie; ograniczenie jądra na zwartym przedziale oraz Cauchy–Schwarz wystarczają do całkowalności. Transformata Hankela nie jest utożsamiana z Laplace'em.

## Przykłady — pełny bezpośredni przegląd jakości E3
16 środowisk, wraz z obliczeniami i kontrprzykładami w ich wnętrzu; każdy sprawdzono bez potrzebnych zmian:
1. Pusty zbiór: 1/t przy zerze i e^(t²) na ogonie, oba odmienne mechanizmy rozbieżności.
2. Dwie funkcje o odciętej c: na brzegu jedna rozbieżna, druga całka 1; q³t/24 poprawnie dowodzi rozbieżności poniżej c.
3. Dwustronne wykładniki: -p<a<q, wynik (p+q)/((s+p)(q-s)), przypadek p=q=1.
4. (1+|t|)^-2: całka 2 dla a=0, oba znaki a!=0 dają rozbieżność na odpowiedniej półprostej.
5. Przeciwne półproste: znak minus przy g daje identyczne wyrażenie 1/(s-c), ale rozłączne obszary, więc bez sprzeczności z jednoznacznością.
6. Splot wykładniczych: różnica przez q-p, p=q daje t e^-pt; dokładna odcięta -min(p,q), także brzeg.
7. Splot z kompensacją: trójkąt 0–1–2, zwarty nośnik, transformata (1-e^-s)^2/s² przedłużona wartością 1; poprawnie odróżniona od iloczynu poza wspólnym obszarem.
8. Potęgi i gamma: nu>-1, dokładny obszar a>0, podstawienie tylko dla s>0, potem identyczność; właściwa gałąź log i indukcja Gamma(n+1)=n!.
9. Trygonometryczne i hiperboliczne: poprawne znaki w mianownikach, całka modułu po okresie 4/omega, dolne oszacowania hiperbolicznych dają dokładne odcięte.
10. Okresowy impuls: 0<d<P, całka po pierwszym okresie (1-e^-sd)/s i mianownik 1-e^-sP; punkty skoków bez wpływu.
11. Odwrotność Abelowskiego: sin t, a/(a²+1)→0, dwie sekwencje dają ±1.
12. Równanie pierwszego rzędu: formalne wyprowadzenie oddzielone od istnienia, różniczkowanie czynnika całkującego i ważony splot potwierdzają założenia transformat, jednoznaczność niezależna od nich.
13. Oscylator rezonansowy: t sin(omega*t)/(2omega), pierwsza i druga pochodna poprawne, zerowe dane, oszacowania liniowe, energia dla zespolonych rozwiązań przez część rzeczywistą.
14. Volterra: rozkład na ułamki, c=p osobno, równanie dla z i odtworzenie splotu dowodzą istnienia i jednoznaczności. Dokładna odcięta max(0,c-p), c<p granica p/(p-c)>0, c>p dolne ograniczenie wykładnicze.
15. Gamma jako Mellin: przy zerze a>0, ogon dla każdego a przez dominację potęgą; holomorficzne przedłużenie z dodatniej półprostej.
16. Pas Mellina: p,q dowolne rzeczywiste, brzegi logarytmicznie rozbieżne, pusty gdy p+q<=0; oba wyrazy wymierne i podstawienie zgodne z dwustronnym Laplace'em.
Trzy diagramy: pas zbieżności, dwa rozłączne obszary, impuls okresowy, zgodne z tekstem i zachowane w całości. Odrębny przegląd E nie wymaga stabilizacji, ponieważ żaden przykład nie wymaga poprawki; programowo porównano wszystkie 16 bloków przed i po korektach. E3 formalne dopiero po CI i PDF.

## Poprawki
Trzy miejsca terminologiczne (cztery wystąpienia słowa mapa), zastąpiono odwzorowaniem, w tym odwrócone odwzorowanie w Mellinie; dwa odsyłacze do DT-09. Nie zmieniano tez, dowodów matematycznych ani przykładów. Zachowano wszystkie 46 etykiet i 24 wcześniejsze odsyłacze; dodano 2 odsyłacze do DT-09. Dwa istniejące atlasref DT-15 potwierdzone. Środowiska zrównoważone, wszystkie całki mają obszary. Workflow DT-24 dostosowany do kontekstu AF i DT-01–24 na wzór DT-23, bez osłabienia bramek; obejmuje także sprawdzenie celów DT-15. Automatyczna kompilacja po push nie jest dowodem odbioru.

## Zależności matematyczne w obrębie DT
chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
chapters/pl/distribution_theory/15-transformacja-fouriera-funkcji-radialnych.tex: 08bcdd95072e05301a79e0c3056bb2846f0146bd
Wykorzystane ogólne twierdzenia o całce Lebesgue'a, AC, zamianie zmiennych i holomorficzności należą do wcześniejszego materiału analizy; w tym przebiegu nie prowadzono ponownego audytu tych skryptów.

**Ogólny audyt po korektach: 0/2 czystych stabilizacji. Bezpośredni odbiór merytoryczny przykładów: PASS, techniczne E3 otwarte.** Nie dodano przykładów ani nie uruchamiano ręcznie CI.
