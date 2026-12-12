# AT-18 — pierwszy czysty odczyt stabilizacyjny (2026-12-06)

Faza: stabilization; clean: true; stabilization: 1/2; blob: 826cfbcdf401673052ab17ffd746f3a87dd2db57 (5633286). Pełny odczyt 1198 wierszy bez zmian źródła i bez nadawania formalnych E3/DG-01.

## DG-01
- W. 1–252: lemat Morse'a, dopełnienie Schura, majoranty pochodnych szeregu macierzowego, przypadki skrajnych indeksów i n=0; skończoność Crit; zupełność przepływu, samosprzężoność liniaryzacji w metryce g i globalne rozmaitości stabilne/niestabilne; iloczyn włóknisty i gładki globalny przekrój ilorazu czasu.
- W. 253–415: orientacje jądra i przekroju, koorientacja normalnej wiązki stabilnej, zliczanie trajektorii i wspólny znak brzegu. Różnica indeksu jeden wyklucza przełamania; dla różnicy dwa jedyny pośredni indeks to k-1. Korzystamy z geometrycznego twierdzenia DG-18 o sklejaniu, nie wyprowadzamy go z samej zwartości. Sumowanie znaków brzegu daje d²=0.
- W. 416–535: wspólny model rozłącznych uchwytów na poziomie c, ich części przyczepiające i skierowanie pola do wnętrza na obu ścianach. Dopełnienie po zaokrągleniu jest regularnym pasem, zwartość i dodatnie minimum szybkości spadku dają skończony czas trafienia; kołnierze umożliwiają wycięcie. Indeksy 0 i n oraz n=0 działają z konwencją pustej sfery.
- W. 536–804: rozdzielenie wartości przy zachowaniu pola X, skończone usuwanie inwersji indeksów i realizacja X jako gradientu nowej funkcji. Sprawdzono dokładne wymagania definicji pola gradientopodobnego w DG-19: w otoczeniu zera F różni się od f o stałą, zatem zachowano tam pierwotną metrykę. Grupy względne skoncentrowane w jednym stopniu; ciągi trójek dają wolną grupę odpowiedniej rangi. Ciągi par identyfikują jądro d_k z H_k(N_k) i iloraz przez obraz d_{k+1} z H_k(M), także nad Z i dla k=0,n.
- Dyski rdzeni i współrdzeni: czas trafienia w regularny poziom jest gładki i ograniczony na lokalnej sferze; brak trajektorii między równymi indeksami zapewnia rozłączność odpowiednich rdzeni i współrdzeni. Względne klasy Thoma są dobrze określone przez wycięcie w parze z dopełnieniem współrdzenia; otoczenie zgodne z brzegiem i rozłączne z N_{k-2}. Ich wartości na rdzeniach tworzą macierz jednostkową: ponieważ grupa względna jest wolna o tej samej randze, wynik ten potwierdza bazę nad Z (lewostronna odwrotność i zerowe jądro dopełniającego składnika). Naturalność ewaluacji na brzegu i reguła przepływ-przekrój identyfikują współczynniki z n(p,q), także dla k=1 i nieorientowalnej M. Kontynuacja wyraźnie przywołana jako odrębne twierdzenie zewnętrzne, nie jako dowód przeprowadzony w rozdziale.
- W. 805–879: dokładność lokalizacji, zachowanie jąder i obrazów, formuła rang oraz teleskopowanie silnych nierówności i przypadek n=0.

## E3
Odczyt wszystkich 4 przykładów: sfera (hesjany i znaki dla n=1), torus (produktowa transwersalność i znikanie różniczek nad Z), okrąg z czterema ekstremami (macierz, jądro i iloraz bez torsji), RP2 (jawny przepływ, transwersalność komórek, dwa równo podpisane przejścia, torsja). Sprawdzono indeksy dla wysokości torusa i typy podpoziomów. Porównanie z c9d0ceaf: 6 z 10 bloków dowodowych, 4/4 przykładów, 2/2 schematów TikZ i listing identyczne; pozostałe cztery dowody ponownie odczytano. Wcześniejszy test wykonania listingu i 61 kroków suwaka zachowuje aktualność, nie powtarzano jego wykonania. Nie testowano interakcji w przeglądarce.

## Zależności i technika
DG-18 28c46447501f1bccb80d5ccf4b5eec34d47c92c5, DG-19 f585f65a9a43c38f3f3397729b31c46b821c45c7, DG-03 206cda331f391b2ae8f46fe23e27796c3f6ac14d, AT-17 adaa2c41ff42e048463350bdeb640555a23fc2ce. Dwie pierwsze zależności zachowują bloby ostatniego audytu naprawczego i wyniki weryfikacji 9 celów atlasref. Dodatkowo potwierdzono DG-03 sec:iloczyn-tensorowy oraz kontekst klasy Thoma w AT-17. Zwrotne odsyłacze DG-18 -> AT-18 są porównawcze; DG-19 w dowodzie przestawiania nie korzysta z twierdzenia o homologii Morse'a. Lokalna kontrola bez koła, globalna pozostaje otwarta.
13 unikatowych etykiet, brak brakujących lokalnych ref/eqref, poprawne zagnieżdżenie środowisk, zakazane wzorce terminologiczne nie występują.

CI na 5633286:
- AT-17–18 47637842622 PASS.
- AT-18–DG-18 47637842645 PASS.
- Bramka notacyjna 47637842626 PASS.
- Globalny AT 47637842559 FAIL.
Nie wykonano odbioru wizualnego PDF. Nie zmieniano innych rozdziałów ani rejestrów formalnych. Następnie drugi niezależny odczyt stabilizacyjny i odbiór sceptyczny.
