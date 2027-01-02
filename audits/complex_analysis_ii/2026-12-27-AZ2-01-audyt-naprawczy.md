# AZ2-01 — audyt naprawczy (27.12.2026)

Właściciel: AZ2-owner. Baza `3dd14001b81e57c06ac014b615c9a94ca59b4584`, uzgodniony rodzic `2579d131be092fab39260e99803f5cfddeb496f3`.
Szkic `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex`.
Blob przed: `67dcf9e7789b2d14577d3ce7731f7f1b9d282102` (606 wierszy); po: `21b8f3232ac21c7417169bc548dd1db9d87185b7` (666 wierszy).
Raport przygotowania: `audits/complex_analysis_ii/2026-12-26-AZ2-01-przygotowanie.md`.

Odczytano cały rozdział i kontrakty wykorzystywanych wyników. Jest to **jedna runda naprawcza**, nie końcowy E3/DG-01 ani DK-01. Nie zmieniono zatwierdzonego zakresu, liczby jednostek formalnych, przykładów ani etykiet. Poniżej zakresy odnoszą się do wierszy bloba przed naprawą.

## Wynik odczytu i naprawy

| Zakres | Odczyt i konkretna naprawa |
|---|---|
| 1–73, tekst ciągły i `az2:def:complex-atlas` | Kompletny kontrakt płaskiej funkcji; wzór na złożenie zmian dotyczy dokładnie obrazu przecięcia trzech dziedzin, nie całej pierwotnej dziedziny zmiany map. Wskazano kwantyfikację i dopuszczalność argumentów. Zgodność jest warunkiem w obu kierunkach, również na pustym przecięciu. |
| 75–114, `az2:prop:maximal-atlas` + dowód | Konstrukcja przez zgodność z atlasem wyjściowym prawidłowa; dwa dodatkowe atlasy są zgodne punktowo dzięki mapie pośredniej z atlasu wyjściowego. Rozróżniono wykorzystany schemat dowodu DG-01 od bezpośredniego zastosowania jego wyniku o atlasach gładkich; jawnie uzasadniono maksymalność i jednoznaczność przez inkluzję. Równoważność dwóch atlasów z istnieniem ich sumy jest bezcykliczna. |
| 116–141, `az2:def:riemann-surface` i składowe | Doprecyzowano, że mapą powierzchni jest członek ustalonego atlasu maksymalnego, nie dowolny homeomorfizm lokalny. Dowód otwartości składowych i ich przeliczalności poprawny (spójne koło lokalne, przeliczalna baza i rozłączność); uzupełniono własności odziedziczone oraz konstrukcję ograniczonych map. |
| 143–160, `az2:ex:plane-domain` | Sprawdzono Hausdorff, przeliczalną bazę, spójność z definicji obszaru i atlas generowany przez identyczność. Bez zmiany przykładu; pusty zbiór wykluczony z pojęcia powierzchni, nie z dziedziny funkcji. |
| 165–209, `az2:prop:canonical-orientation` + dowód | Analityczność daje rzeczywistą gładkość; pochodna zmiany map jest niezerowa z reguły łańcucha dla odwrotności. Macierz mnożenia przez a+ib oraz wyznacznik a^2+b^2 prawidłowe; wyjaśniono typ i dziedzinę h, relację zgodności atlasów zorientowanych, istnienie i jednoznaczność orientacji, niezależność od atlasu generującego. Nie rozszerzono twierdzenia na dowolną mapę gładką. |
| 211–248, `az2:def:holomorphic-function`, `az2:prop:function-chart-independence` i dowód | Warunek lokalny działa bez wstępnej ciągłości f, obie implikacje poprawne. W dowodzie ustalono dowolną mapę docelową oraz dokładny zbiór, na którym oba czynniki złożenia są holomorficzne; uwzględniono W pusty i niespójny. |
| 250–296, `az2:prop:structure-sheaf` i dowód | Działania punktowe i ograniczenia poprawne, jedyność i sklejanie przez wartość w punkcie dobrze określone z warunku zgodności. Uściślono typy f,g, pierścień zerowy na pustym zbiorze oraz zachowanie 0 i 1 przez ograniczenia, także do zbioru pustego. Nie korzystamy z twierdzeń kohomologicznych ALG-04. |
| 301–347, `az2:ex:riemann-sphere` | Kontrakty AZ1-01 i AZ1-15 zgodne; oba przejścia 1/w, w!=0, a topologiczne własności sfery uzasadnione przez model w R^3. Uzupełniono niezależnie od późniejszej definicji biholomorfizmu jednoznaczność postaci rzutowej, dokładne mapy rzutowe, reprezentacje J i odwrotności jako identyczności, także przy nieskończoności, oraz globalną ciągłość przez pokrycia. |
| 349–460, `az2:ex:complex-torus` | Relacja równoważności wynika z podgrupy addytywnej; translacje wolne, właściwie nieciągłe dzięki dokładnemu oszacowaniu kraty AZ1-49 i skończoności par całkowitych; rozliczono puste K,L. Sprawdzono otwartość q przez nasycenie zbioru, Hausdorff przez różnicę klas i nierówność 2r<delta, bazę przeliczalną jako obrazy bazy, spójność, różnowartościowość na kole promienia r, otwartość ograniczenia, zmiany map jako lokalne translacje (stała może zależeć od składowej), zwartość z domkniętego równoległoboku. Uściślono zakres zmiennych i eliminację potrzeby ponownego dowodu oszacowania kraty. |
| 465–564, `az2:def:holomorphic-map`, `az2:prop:map-calculus` i dowód oraz tekst o sferze | Definicja i warunek otwartości dziedziny przez ciągłość, równoważność z definicją funkcji skalarnej, lokalne podstawienia w obu parach map, reguła złożenia, odwrotność i stałe mają właściwe typy. Jawnie nazwano identyczność i przeciwdziedziny; przy porównaniu z AZ1-15 uniknięto kolizji oznaczenia V_0 z nazwą standardowej dziedziny mapy. Puste W oraz dowolny otwarty podzbiór sfery nie wymagają spójności. |
| 566–606, `az2:prop:torus-descent`, dowód i zakończenie | Rzutowanie w mapie ilorazowej ma reprezentację identyczności; doprecyzowano typ otwartego ograniczenia i jego odwrotności. Schodzenie funkcji okresowych: zgodność na całych włóknach, dobre określenie f, lokalna holomorficzność, jednoznaczność z surjektywności i kierunek odwrotny. Brak twierdzenia o istnieniu niestałych funkcji holomorficznych na całej płaszczyźnie okresowych względem kraty; nietrywialne funkcje eliptyczne pozostają meromorficzne. |

Nie dodano opcjonalnych twierdzeń, przykładów ani ilustracji. Żadne źródło właściciela nie zostało zmienione.

## Zależności i techniczne sprawdzenie

- 12/12 blobów rozpoznania z raportu przygotowania zgodnych zarówno na bazie, jak i uzgodnionym rodzicu, w tym 21 różnych rzeczywistych celów odsyłaczy. Sprawdzono lokalne hipotezy zastosowań AZ1-02 (składanie po ograniczeniu), AZ1-09 (analityczność), AZ1-01/15 (topologia i mapy sfery), AZ1-49 (dyskretność i oszacowanie), DG-01 (maksymalizacja atlasu i konstrukcja rzutowa), GT-05/09 (aksjomaty) i ALG-04 (aksjomaty snopa). Otwarty odbiór rozdziałów właścicieli nie jest utożsamiany z PASS.
- 18/18 etykiet identycznych i unikalnych, wszystkie 11 lokalnych wystąpień ma cel; 25 kwalifikowanych wystąpień, 21 różnych deklaracji znalezionych w przypiętych źródłach. To kontrola statyczna, nie wykonawczy resolver.
- `audit_unit_extract.mjs`, blob `5c582c0b7b16ba2f94eb6df56d98e00b826c9b13`: uruchomiono funkcję scan na rzeczywistej kopii źródła, self-test 21/21, 47 niepokrywających się segmentów z pełnym pokryciem znakowym, 0 diagnostyk; 4 definicje, 6 stwierdzeń, 6 dowodów, 3 przykłady i 4 węzły strukturalne. Brak formalnego manifestu P2: pokrycie leksykalne nie oznacza odbioru matematycznego.
- `check_chart_terminology.py --paths`: 1 plik, 0 naruszeń. `check_terminology.py --paths`: 1 plik, 0 naruszeń (identyczna niepublikowana kopia lokalna w chapters/pl, ponieważ skaner ogólny pomija szkice). Zgodność skrótów lokalnego wejścia i wyjścia sprawdzona przez git hash-object.
- Brak CI i PDF na etapie naprawczym. Nie aktywowano źródła, nie ma jeszcze mastera ani wpisu katalogowego AZ II.

## Uzgodnienie

Między bazą i rodzicem zapisu zmieniło się 13 pozycji drzewa (wraz z katalogami), bez zmian źródła AZ2-01, planu, 12 wejść właścicieli i skanerów. Ponownie odczytano zmienione rejestry przykładów i szczegółowości, 12/12 rekordów właścicieli zgodnych. Zachowano wszystkie zmiany innych kolejek.

**AZ2-01 — Następnie:** wspólny audyt E3/DG-01 wszystkich 4 sekcji, 3 przykładów, 6 dowodów i tekstu ciągłego na nowym blobie. Następnie jednorazowe S3/R3 z pełnymi zakresami, później odbiór techniczny i formalizacja zgodnie z AGENTS.
