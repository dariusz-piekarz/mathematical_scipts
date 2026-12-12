# OP01 — odbiór archiwum i szczegółowości przykładów, 2026-11-29

## Rewizja i zakres
Źródło przed zmianą: b025f0f89bf57041cbe9908e110089525017753c. Archiwalny kandydat 149e172fb0a031edbf3ff7260e3dcc0440360d7b. Poprzednie dwa czyste przebiegi i kontrola matematyczna dotyczyły obecnego źródła przed zmianą. Pełne CI OP po aktywacji OP28, run 46312176278, PASS; globalna walidacja aplikacji na tym commicie anulowana.

## Porównanie archiwalne
Porównano wszystkie 11 oznaczonych środowisk matematycznych: 8 identycznych treści, 3 rozszerzone (odsyłacz do LA21 w definicji komutanta, jawne działanie przesunięcia i jego sprzężenia, oszacowanie ciągłości funkcjonału współrzędnej). Wszystkie 13 etykiet rozdziału/sekcji/środowisk zachowane. Usunięty dawniej dowód normy i zupełności jest w AM2-01, prop:operator-norm12, ze wszystkimi wymaganymi hipotezami. Sprawdzono AF13 thm:adjoint13 i thm:orth-decomposition13, AF04 def:operator-topologies, AF28 def:topologies-ap28 oraz LA21 def:lin21-commutant. Nie utracono twierdzeń ani przykładów przez deduplikację.

## Audyt aktualnego standardu przykładów
Dotychczasowe dwa przykłady z przesunięciem szczegółowo uzasadniają WOT/SOT/SOT*, brak łącznej ciągłości mnożenia w WOT i nieredukującą podprzestrzeń. Brakowało natomiast przykładu ilustrującego warunek zamknięcia rodziny na sprzężenie w twierdzeniu o komutancie. Dodano jawne obliczenie komutanta rodziny {S,S*}, równego C I, oraz kontrprzykład dla {S}. Dowód wykorzystuje bazę, jądro sprzężenia, indukcję i przejście od skończonych sum do dowolnego wektora; bez powielania teorii komutantów macierzy z LA21 i bez wyznaczania całego komutanta S (materiał OP21). Wykazano też ścisłą inkluzję komutantów.

## Stan
Archiwalny cross-check zamknięty. Nowa treść powoduje wyzerowanie licznika czystych stabilizacji OP01 (0/2). Wymagane CI, wizualny PDF i ponowna kontrola. Nie deklarujemy niezależnej recenzji zewnętrznej ani odbioru całej książki.
