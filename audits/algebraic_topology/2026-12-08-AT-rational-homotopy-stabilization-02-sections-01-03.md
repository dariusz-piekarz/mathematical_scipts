# AT — wymierna teoria homotopii: druga stabilizacja, sekcje 1–3

08.12.2026. Blob fdafd3cf04defd36a0b08174e290b512e2773c23; porównano sekcje 1–3 z commitem fb3f03e23eb22d8096e25cc72bf7093eaffacefb: identyczne bajtowo. Niezależny drugi odczyt teorii, bez zmian TeX.

| Jednostka | Kontrola |
|---|---|
| def:at-rat-equivalence | PASS: zerowa grupa jest jednoznacznie podzielna; zakres n≥2 i punktowanie. |
| lem:at-rat-divisibility | PASS: mianownik dodatni, iniekcja mnożenia przez bd, rozdzielność, zgodność z relacjami tensorowymi, odwrotności również dla grupy zerowej. |
| fact:at-rat-localization | PASS: rozdzielenie hipotezy skończonego typu od twierdzenia lokalizacyjnego; przedłużanie z ustalonymi końcami i zachowanie bazowego punktu. Odbiór źródłowy zachowany z pierwszej stabilizacji, nie deklaruje się nowej weryfikacji tekstu FHT. |
| thm:at-rat-local-unique | PASS: zastosowanie własności uniwersalnej do wymiernych celów, oba złożenia, Q-liniowość, Whitehead w stopniach 0 i 1 oraz wyższych. |
| def:at-rat-cdga | PASS: nieujemna gradacja, jednostka, różniczka i morfizmy. |
| lem:at-rat-coho-product | PASS: przypadek stopnia 0, obie niezależne zmiany reprezentantów, jednostka i naturalność. |
| def:at-rat-free | PASS: relacje jednorodne, znak w iloczynie tensorowym i własność uniwersalna; rozkład według parzystości również dla nieskończonej bazy (skończone monomiany). |
| lem:at-rat-extend-d | PASS: derywacja na algebrze tensorowej i zerowanie na całym ideale, nie tylko na generatorach relacji; d² jest derywacją parzystą. |
| Konstrukcja P_m | PASS: stopień 0 generatorów t_i, ideał stabilny, m=0, puste włókna indeksów, kompozycja cofnięć. |
| def:at-rat-apl | PASS: suma prosta po stopniach, warunek zgodności także dla degeneracji, kierunek funktora. |
| fact:at-rat-apl-derham | PASS: izomorfizm algebr dopiero na kohomologii; zachowany wcześniej zweryfikowany zakres FHT 10.9–10.10. |
| def:at-rat-minimal | PASS: nierówność stopnia czynnika ≤n−1, przypadek n=2 wymusza dv=0, dobry porządek także dla nieskończonej bazy, model określony bez użycia późniejszego twierdzenia o istnieniu. |

Dodatkowa kontrola obliczeniowa w JavaScript: 28 równości znakowych modulo 2 (12 dla przedłużenia derywacji i jej kwadratu oraz 16 dla przemienności iloczynu tensorowego), 0 błędów. Cztery różne wewnętrzne cele ref poprzedzają użycie. Osiem różnych zewnętrznych celów ref zachowano z wcześniejszego odbioru; nie przeprowadzono globalnego przeglądu archiwów ani resolvera.

Wynik: 12/12 jednostek, 4/4 dowodów, 3/3 sekcji. Pierwsza stabilizacja całego rozdziału 7/7, druga 3/7, sceptyczny odbiór 0/7. Całość: 43 unikalne etykiety, 13 dowodów, 7 przykładów, poprawne zagnieżdżenie środowisk. Odbiór przykładów 1+1, E3/DG-01, integracja, CI i PDF pozostają otwarte. Następnie druga stabilizacja sekcji 4–5.
