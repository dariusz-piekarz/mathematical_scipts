# DG4-15 — przygotowanie, część 1 (21.12.2026)

Baza: `0741bd967da0178e987f889b065aff254712fc13`; baza integracyjna: `cb5e5f0e33b121fa47585ab17cb72bf6b0506461`.
Wyłączny przydział: kontynuacja DG/TD, DG4-15. Po DG4-13, bez otwierania odebranych audytów.
Źródło: [DG4-15](DG4-15-geometria-symplektyczna-krzywe-i-minimalnosc.tex), blob `be7e168c2034db3155e2d38259d0b704094d4fc1`.
Rozpoznanie: [DG4-13/15](DG4-13-15-rozpoznanie.md).

## Zakres przygotowany

1. Krzywe pseudoholomorficzne: kontekst zamkniętej spójnej symplektycznej czterorozmaitości, zgodne J i klasa kanoniczna przez DG4-13; parowania i change of coefficients, warunek pseudoholomorficzności, energia Dirichleta i tożsamość energia–pole z obliczeniem punktowym, nietorsyjność klasy, równoważność powierzchni symplektycznej i zanurzonej krzywej dla pewnego zgodnego J (nie dowolnego ustalonego J). Ogólna teoria analityczna pozostaje w GSK/GAZ.
2. Przecięcia: znak przy transwersalności obliczony z liniowości zespolonej, wersja globalnej dodatniości dla dwóch różnych zanurzonych obrazów, jednoznaczność obrazu w klasie o kwadracie ujemnym przy ustalonym J; lokalny indeks przecięcia a samoprzecięcie przez klasę Eulera; adjunkcja z DG4-13 bez powtórzenia dowodu.
3. Sfery wyjątkowe: definicja i rozróżnienie od klas o kwadracie −1, trzy warunki konieczne, nietorsyjność i pierwotność z całkowitości formy przecięcia, kryterium wykluczenia dla klasy kanonicznej torsyjnej; rozliczenie istniejącego modelu K3, minimalność algebraiczna a symplektyczna oraz gładka; Taubes z rozdzieleniem b₂⁺>1 i komory b₂⁺=1.

## Źródła wyników zewnętrznych

- C. Wendl, *Contact 3-Manifolds, Holomorphic Curves and Intersection Theory*, [arXiv:1706.05540v2](https://arxiv.org/abs/1706.05540v2), przypis 1 w sekcji 1.2 (całkowalność na powierzchni), Thm. 2.3 i Cor. 2.4 (dodatniość lokalna i globalna). Przyjęto wynik o przecięciach nietranswersalnych jako twierdzenie zewnętrzne, nie zastąpiono dowodu analitycznego liniową algebrą.
- M. Usher, *Minimality and symplectic sums*, [arXiv:math/0606543v3](https://arxiv.org/abs/math/0606543v3), wstęp: równoważność minimalności symplektycznej i gładkiej z odsyłaczami [8] (T.-J. Li, Proc. AMS 127 (1999), 609–613) oraz [18] (Taubes). Nie przypisano twierdzenia o reprezentowalności dowolnej klasy −1. Thm. 1.1 sprawdzony jako wejście następnej części, jeszcze nie wprowadzony do źródła.
- GW-32: zachowano rzeczywistą konwencję komorową przez odsyłacz. DG4-13: adjunkcja, klasa kanoniczna, niezerowanie Taubesa, komory i zgodna struktura. ALG-06/08: K3 i definicja minimalności w sensie gładkich powierzchni, nie klasyfikacja.

## Kontrola źródłowa

- 466 wierszy, 10 jednostek, 6 dowodów, 3 sekcje, 11 unikatowych etykiet, 7/7 lokalnych i 14/14 kwalifikowanych wystąpień odsyłaczy źródłowo (w tym roboczy DG4-13).
- Zbilansowane nawiasy i środowiska; bez nowych przykładów; K3 to istniejący model z ALG-06/DG4-13. 5 bezpośrednio wykorzystywanych źródeł przypiętych; 12/12 źródeł rozpoznania z badanej części zgodnych z poprzednimi blobami. Nie zmieniano ich.
- Równoległe zmiany AZ1/HA: nie naruszają wejść; właściwe wpisy M/E z obu zmienionych rejestrów pozostają zgodne. Nie zmieniano rejestrów globalnych.
- Bez formalnego odbioru merytorycznego, CI/PDF i aktywacji; odsyłacze robocze nie są produkcyjnym resolverem.

Następnie: część 2 — suma symplektyczna, zachowanie liczby kanonicznej K² i ograniczenie do danych sklejenia, minimalność sum (Usher, wszystkie trzy przypadki, genus dodatni; wyjątek dla sum po sferach), odróżnienie od względnej minimalności rozwłóknienia. Po zakończeniu przygotowania jeden audyt naprawczy, jeden wspólny E3/DG-01 i jeden wspólny S3/R3, izolowany odbiór techniczny.
