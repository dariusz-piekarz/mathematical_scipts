# Grupy Liego — plan prowadzony rozdział po rozdziale

Na razie uzgodniony i szkicowany jest tylko GLR-01. Gałąź robocza, bez aktywacji w katalogu i bez zmian właścicieli źródeł. Baza odczytu `cd55787f1c2c73c91b8135a7aaaf4a2d67949356`. Materiał algebraiczny zostaje w LIE, różniczkowy w DG; geometrie Kleina, rzutowe i Thurstona są poza tomem. Dalsza numeracja według osobno ustalonego planu; jej treści nie przesuwamy automatycznie do 01.

## GLR-01 — Grupy Liego i podstawowe grupy macierzowe

**Cel czytelnika.** Z podanej grupy macierzy umieć otrzymać rzeczywistą strukturę gładką, obliczyć wymiar i przestrzeń styczną przy jedynce oraz wskazać, który argument nie wymaga jeszcze twierdzenia o podgrupie domkniętej.

### Materiał już dostępny i decyzja

| Materiał | Zweryfikowany właściciel | Co robimy w GLR-01 |
|---|---|---|
| Definicja grupy i homomorfizmu gładkiego, translacje, GL nad R/C, O/SO, torus, postać SU(2) | `sources/pl/dg_td_split_2026_12_16/raw/GLR/R29-29-grupy-liego.tex`, blob `a543a0765ade880b52162f396701e2021580529a`, w. 14–165 | Przenieść treściowo tylko pierwszy blok, dostosować oznaczenia i zależności; archiwum zachować. |
| Równania klasycznych grup i tabele wymiarów | `sources/pl/dg_td_split_2026_12_16/raw/appendices/C-c-algebry_grupy_macierzowe.tex`, blob `b2188d7eef0a1f248bec3da2ef287142d732a78f`; SL w. 98–150, U/SU w. 263–357, Sp w. 358ff | Wykorzystać konkretne dane i rachunki, nie kopiować 15 sekcji. Z wyprzedzeniem oznaczyć, gdzie jest wymiar rzeczywisty, a gdzie zespolony. |
| Rozmaitości, wartości regularne, O(n), Tⁿ | DG-01 `8a02c2470918ae2e6b8ed3adda11e00c2428d0bf`, `tw:przeciwobraz`, `prz:torus` | Podlinkować konstrukcję i wynik wartości regularnych; nie powtarzać wstępu do rozmaitości. |
| Wyznacznik i rachunek hermitowski | AL-06 `thm:lin6-laplace`, AL-12 `def:lin12-hermitowska` | Odsyłacze oraz jawna konwencja sprzężenia; bez powtarzania algebry liniowej. |
| Grupa abstrakcyjna, topologia grupy, składowa jedynki, twierdzenie o funkcji uwikłanej | AA-01, GRTOP-02/04, AM2-22 | Wiedza wejściowa; GRTOP ma oddzielnego kandydata, nie jest przesłanką techniczną do złożenia tego szkicu. |

### Pięć sekcji i własne uzupełnienia

1. **Definicja i pierwsze konstrukcje.** Z R29: gładkość działań i translacje. Dodać iloczyny, otwarte podgrupy i przypadek wymiaru zero z jawną przeliczalną bazą. Dyfeomorfizmy translacji dają identyfikację przestrzeni stycznych; nie wprowadzamy tu nawiasu.
2. **Macierze odwracalne i warunek wyznacznika.** Wykorzystać GL, dopisać pełny dowód regularności SL nad R i C z różniczki determinanty i jawnym argumentem na surjektywność; osobno rzeczywisty kowymiar 1 albo 2.
3. **Grupy ortogonalne i unitarne.** O/SO związać z DG-01. Dla U rozszerzyć ten sam argument o hermitowską przeciwdziedzinę i jawne rozwiązanie równania na różniczkę; dla SU zbadać determinantę U(n)→T i jej rzeczywistą surjektywną różniczkę. Dać tabelę przestrzeni stycznych i sprawdzić n=1.
4. **Przykłady geometryczne w toku.** Torus zestawić z odsyłaczem do DG-01; SU(2) opisać przez sferę S³, bez powtarzania pracy nad konstrukcją nakrycia SU(2)→SO(3).
5. **Rzeczywista grupa symplektyczna.** Jedno konkretne równanie zachowania formy i analogiczny dowód regularności, potrzebny geometrycznie. Na później: zespolona i zwarta grupa symplektyczna oraz pełne tabele; nie mylić oznaczeń Sp(2n,R) i Sp(n).

**Nie przenosić do rozdziału 01:** nawiasu, pól niezmienniczych ani Ad/ad (GLR-02), odwzorowania wykładniczego i BCH (GLR-03), twierdzenia o podgrupie domkniętej (GLR-04), gładkich grup rzutowych i ilorazów (GLR-05/06) ani nakrycia SU(2)→SO(3) (GLR-06). Nie zakładać żadnego z tych wyników w dowodach pierwszych przykładów.

**Stan:** pierwszy szkic `drafts/pl/lie_groups/01-grupy-liego-i-podstawowe-grupy-macierzowe.tex` zapisany. Następnie audyt naprawczy GLR-01 (hipotezy, pierwsze użycia symboli, dokładny typ przeciwdziedzin w dowodach regularności, rachunki wymiarów i zgodność odsyłaczy). Dopiero po odbiorze przejść do GLR-02. Nie przenoszono ani nie usuwano żadnego istniejącego źródła.
