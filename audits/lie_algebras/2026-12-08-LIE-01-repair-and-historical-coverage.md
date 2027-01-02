# LIE-01 — pokrycie historyczne i audyt naprawczy, 08.12.2026

Rozdział: `chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex`. Blob wejściowy 14300490b7d76c9588a2ad1ca0e9ad3cbb7c59ec, historycznie odebrany b75d8fac66195d710df141cdae3e3081b137d687 (różnica wyłącznie w komentarzu numeracyjnym). Blob po 13 lokalnych korektach f94f29b0d39dfb9645ab2faa7dcc05474d907318, commit d2338290714c08158019259feb3bf2955fee4cb5.

## Dowody historyczne

Odczytano wszystkie pięć raportów AA-56: `audits/abstract_algebra/ch56_iteration_01.md`–`ch56_iteration_05.md`. Raport I: dokładne minory i wyznaczniki 120 macierzy. II: korekta jednoznaczności klasyfikacji, dopracowanie argumentu ścieżki i dopełnienia Schura, 2448 par korzeni F4/G2. III: 23670 ważonych drzew, 348796 par ADE; IV: 43 układy klasyczne, 755808 par oraz 14 grup Weyla, 81424 elementy; dwa czyste odczyty III–IV w ówczesnym zakresie. V: historyczne CI 45359728972 i PDF (artefakt 14903848814, dziewięć stron rozdziału). Zachować te dowody, nie powtarzać enumeracji. Regresje skończone nie zastępują dowodów ogólnych. Nie przypisujemy historycznego CI nowej wersji.

## Odczyt aktualnego rozdziału (wszystkie 871 wierszy wersji wejściowej)

| Jednostka | Ocena i zakres |
|---|---|
| aa:prop:mckay-cartan, 28–65 | Symetria, brak pętli, dodatni d, rozwinięcie sumy kwadratów, jądro i dodatnia określoność po usunięciu indeksu poprawne. Zewnętrzny wynik z RT-05 sprawdzony; przypadek grupy trywialnej osobno. Doprecyzowano tylko wstęp i definicję A,I. |
| aa:lem:root-difference, 95–112 | Całkowitość dodatnich p,q, ścisły Cauchy–Schwarz, jeden współczynnik równy 1, znak przeciwny. Bez zmiany dowodu. |
| aa:tw:root-base, 128–179 | Skończona indukcja po wartościach (h,alpha), rozkład na nierozkładalne, niedodatnie iloczyny i rozdzielenie współczynników w dowodzie niezależności. Bez zmian. |
| aa:tw:weyl-chambers, 181–263 | Wierność permutacji korzeni, zmniejszanie wysokości, przypadek ujemny, komora wypukła, maksymalizacja i przejście od komór do baz. Nie zakłada się swobodnego działania na komorach. Bez zmian. |
| aa:tw:root-cartan, 267–314 | Symetryzator przez Gram, ograniczenie krotności, rozkład ortogonalny w obie strony. Bez zmian. |
| aa:tw:finite-dynkin, 330–498 | Wykluczone podgrafy, przypadki krawędzi potrójnej i podwójnej, ścieżka, rozgałęzienie, odwrotność T_m, warunki Schura, pełna lista i symetryzatory. Uzupełniono oznaczenie C, przeniesiono definicję i dowód kryterium dopełnienia Schura przed jego pierwszym użyciem; lokalne symbole H,J nie kolidują z P,Q macierzy sąsiedztwa. |
| aa:tw:root-uniqueness, 552–575 | Spójność, proporcjonalność symetryzatorów, podobieństwo i sprzężenie odbić. Bez zmian. |
| aa:tw:simply-laced-realization, 577–624 | Skończoność kraty o ograniczonej normie, całkowitość odbić, parzystość formy, rozłączne nośniki i znak współrzędnych. Bez zmian. |
| aa:cor:root-classification, 779–809 | Właściciele realizacji, nierozkładalność, niezależność typu od bazy, B2=C2. Bez zmian. |
| aa:cor:mckay-finite-dynkin, 837–864 | Jawne oznaczenia rodzin grup i zakresy indeksów, odsyłacz do klasyfikacji McKaya oraz sprawdzenie hipotezy nietrywialności. Usuwanie liścia i przypadki A1,D4,E6/E7/E8 bez zmiany matematycznej konkluzji. |

Odczytano również definicje, argumenty poza proof, podpisy diagramów i cztery przykłady. Nie zmieniano diagramów ani nie dodawano nowych wyników lub przykładów. Rachunki historyczne zachowano; nowe szczegóły sprawdzono algebraicznie: B ostatnia długość 1 i iloczyn -1 daje (-1,-2); C długość 4 i iloczyn -2 daje (-2,-1); D długość 2 i iloczyn -1 przy i=n-2, przy i=n-1 iloczyn 0. Macierz F4 zgodna z raportem II, e1-e2=2alpha4+e3+e4. W G2 niezależność wynika z trzeciej i pierwszej współrzędnej. W grupie podpisanych permutacji sprzężenie daje epsilon_{sigma^{-1}(i)}, normalność grupy parzystych znaków wynika z zachowania ich iloczynu, a ostatni znak jest iloczynem pierwszych n-1.

## Przykłady

1. aa:prz:classical-roots — jawne dziedziny indeksów, rozpisane wpisy macierzy Cartana we wszystkich typach; wcześniejsze obliczenia modeli i parowań pozostają ważne.
2. aa:prz:f4-roots — rozpisana różnica e1-e2 i wynikowa macierz 4x4; zachowano wszystkie wcześniejsze rachunki.
3. aa:prz:g2-roots — jawna niezależność bazy; lista sześciu korzeni i macierz bez zmian.
4. Grupy Weyla typów klasycznych (środowisko bez etykiety, ostatni przykład) — jawny normalny czynnik, działanie S_n na znakach, jednoznaczność rozkładu i parzysta podgrupa; wcześniejsze enumeracje grup bez zmian.

Wszystkie cztery przykłady dotknięte uzupełnieniem szczegółowości, wymagają czystego odczytu i sceptycznego potwierdzenia 1+1. Nie wykonywać od nowa całych obliczeń modeli ani enumeracji. Dla teorii rewalidować zmieniony wstęp, dowód aa:tw:finite-dynkin i wniosek aa:cor:mckay-finite-dynkin; pozostałych ośmiu dowodów nie otwierać mechanicznie, wykorzystać raporty i odczyt bieżący, uzupełniając tylko nieudokumentowane pokrycie DG-01.

## Zależność zewnętrzna

`chapters/pl/representation_theory/05-grafy-mckaya-i-afiniczne-diagramy-dynkina.tex`: e3f113a5d0ef9a5d2a89f0abbb43b3b19964292a. Porównanie ze źródłem historycznie odebranym 7e6c96ef96bd8f9d6a13b0443e357c738ff6743f (raport AA-55 IV) wykazało zgodność znak w znak poza komentarzem numeracyjnym. Odczytano definicję macierzy, twierdzenie o jej własnościach, klasyfikację grafów, wektory wartości własnej 2 i rozmieszczenie liści o wymiarze 1. Brak odsyłacza powrotnego do LIE-01 w tym źródle. Import w books/pl/lie_algebras.tex istnieje (blob c8246932f4b9c279479c617ba08bbac48d0c4238), kompilacja niepotwierdzona. Globalna weryfikacja zależności po zakończeniu rozbudowy.

## Kontrole i kolejka

Po zmianach: 955 wierszy, 10 dowodów, 4 przykłady, 18/18 zachowanych etykiet, 17/17 różnych celów odsyłaczy obecnych w źródłach lokalnym i RT-05, zrównoważone środowiska. Nie uruchomiono CI ani nie odebrano PDF. To audyt naprawczy, nie czysta stabilizacja. Nie nadano E3/DG-01. Następnie czysty odczyt zmienionych jednostek teorii i czterech przykładów, wykorzystanie historycznych dowodów, uzupełnienie brakującego pokrycia. Po odbiorze matematycznym odpowiedni lokalny zakres CI i PDF. Rozdział 18 pozostaje w szkicu.
