# AZ1-01–03 — uporządkowanie redakcyjne i dydaktyczne

Wejście 9b7e702d51f9b891264ede92dba17d468afe2ceb; na polecenie użytkownika uporządkowano trzy aktywne rozdziały na gałęzi kandydującej, bez nowych twierdzeń ani usuwania odebranych wyników. Zachowano numerację rozdziałów oraz wszystkie identyfikatory etykiet. Numeracja wewnętrzna AZ1-02 ulegnie zmianie przez przeniesienie sekcji rachunku pochodnej.

| Rozdział | Stary blob | Nowy blob | Etykiety | Odsyłacze (wystąpienia) | Dowody | Przykłady |
|---|---|---|---:|---:|---:|---:|
| AZ1-01 | 5bf93e0221433f06078c123e8c6cf685d6531f34 | 14c1eda52c8ec4cbb773263453e587f094a5ff45 | 13 | 12 | 5 | 2 |
| AZ1-02 | 37ebc924caed3c015fecd07dc389f352a1c85267 | 5cde1393831bfd91502f6b5ab7d45dbd82367242 | 22 | 24 | 12 | 3 |
| AZ1-03 | 53fecafcd04559381c4ba8e535d43129f04918e1 | 3c9fd39458f028509255c533807f7daaf748b4df | 24 | 55 | 17 | 3 |

AZ1-01: uporządkowano geometrię, obszary, sferę Riemanna, metrykę cięciwową i zbieżność; nazwano anonimowe jednostki. AZ1-02: cały blok reguł różniczkowania, działań na O(U) i zerowej pochodnej przeniesiono przed CR i Wirtingera; nie ma zależności od późniejszych wyników. Kryterium CR i kontrprzykłady, zapis różniczki i sprzężenie, kryterium Wirtingera, lokalna odwrotność oraz reguła krzywej otrzymały czytelną hierarchię. Reguła krzywej zamyka rozdział jako przejście do całkowania. Uproszczono opis rodziny O(U) bez zmiany definicji. AZ1-03: cel rozdziału, nazwy twierdzeń, podsekcje geometrii wykładniczej, dziedzin funkcji ilorazowych, logarytmu, potęg i gałęzi odwrotnych. Ograniczono powtórzenie nieformalnej definicji argumentu, zachowując formalną definicję oraz odniesienie do AM I.

Wykonawcze porównanie źródeł: dla każdego rozdziału identyczne multizbiory całych środowisk proof i przyklad, etykiet i wystąpień ref/eqref/atlasref, również identyczne listy lokalnych odsyłaczy skierowanych w przód. Nie jest to pełny resolver ani kompilacja; semantyczna kontrola przeniesionego bloku obejmuje zależności od wcześniejszej charakterystyki różniczki, lokalne reguły i AM II; kontekst U i f pozostaje w pierwszej sekcji. Wszystkie wcześniejsze dowody i przykłady zachowują odbiory w zakresie niezmienionej treści; nowy materiał Błockiego nadal wymaga własnego 2+1. Nie zmieniano formalnych rejestrów ITER6 ani map aliasów. Nie wykonano oględzin nowego PDF ani dodatkowego CI; zmiana AZ1-03 uruchamia istniejący workflow automatycznie. Kontrola typografii i aktualnego spisu treści po kompilacji, nie deklarować PASS wcześniej. ZTA i położenie AZ1-04 pozostają odrębnymi otwartymi zadaniami.
