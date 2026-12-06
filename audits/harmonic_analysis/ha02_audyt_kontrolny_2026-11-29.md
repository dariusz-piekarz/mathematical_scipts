# HA-02 — drugi odczyt matematyczny i przygotowanie migracji

Data: 29.11.2026. Kandydat: `audits/harmonic_analysis/candidates/ha02-dirichlet.tex`, blob `f9c82a6dacc033131108f19b11088e8e520ae044`. Drugi odczyt przez tego samego asystenta, nie recenzja zewnętrzna.

## Dowody (8/8)
- Wzór Dirichleta: suma geometryczna, wartości w punktach 2πZ, zamiana skończonej sumy z całką, translacja i odbicie oraz normalizacja poprawne.
- Norma jądra: górne oszacowanie przez min(2N+1,π/t), dolne przez N pełnych półokresów modułu sinusa po podstawieniu, stałe i funkcja testowa do normy operatorowej poprawne. Granica przez zbieżność zmajoryzowaną.
- Nieograniczoność: normy rzeczywistych funkcjonałów ewaluacji rosną, Banach–Steinhaus daje istnienie funkcji o nieograniczonych sumach w zerze.
- Dini: symetryzacja, całkowalność ilorazu na (0,δ) i [δ,π], obie modulacje o półczęstotliwości oraz użycie lematu Riemanna–Lebesgue'a poprawne.
- Lokalizacja: różnica znika prawie wszędzie w otoczeniu, zatem spełnia warunek Diniego dla s=0.
- Hölder: dodatni wykładnik α zapewnia całkowalność t^(α−1), poprawny wybór średniej granic jednostronnych.
- Jednostajne ograniczenie całek z jądra: N=0 również objęty; przedział przy zerze długości co najwyżej 1/u; monotoniczność w i całkowanie przez części na pozostałym przedziale dają 3π.
- Dirichlet–Jordan: rozkład na monotoniczne składniki części rzeczywistej i urojonej, odjęcie granic w zerze, mierzalność i bezwzględna całkowalność na skończonym prostokącie, przedziały końcowe w Fubinim oraz wybór δ przed N poprawne. Granice jednostronne należy rozumieć dla reprezentanta BV, nie dowolnej wersji klasy L¹.

## Przykłady (2/2)
- Funkcja prostokątna i liniowa: lokalna wariacja, średnie granic jednostronnych, podstawienie π/2 i szereg Leibniza poprawne.
- Funkcja 1/log(e/|t|): ciągłość w zerze i na łączeniach, znak pochodnej, wariacja 2, podstawienie u=log(e/t), rozbieżność logarytmiczna w warunku Diniego poprawne.

## Relokacja
Manifest `catalog/ha02_relocation_draft.json` wskazuje dokładnie 9 zachowanych etykiet (3 z HA01, 6 z HA04), 2 nowe etykiety, 9 istniejących aliasów do retargetowania i 9 nowych aliasów ze starych numerów HA. Odczyt konfiguracji potwierdził obecność wszystkich dziewięciu historycznych aliasów i brak istniejących aliasów kolidujących z nowymi kluczami. Cztery odsyłacze zwykłe spoza kandydata prowadzą do HA01 i nie są relokowane.

Audyt integracyjny rozszerzono o obsługę manifestu wielu relokacji, zachowując istniejący mechanizm HA19 (commit f2931d94e365e9d4d09f253097602e1a712a5993). Manifest pozostaje w stanie draft, więc nie zmienia właścicieli etykiet aktywnego skryptu. Wymaga sprawdzenia CI. Przed aktywacją należy doprecyzować hipotezę dotyczącą reprezentanta BV oraz zapewnić lokalną definicję skończonego jądra używanego na torusie w HA01; następnie przygotować atomową zmianę katalogu, mastera, źródeł i aliasów.

Nie przeprowadzono kompilacji ani kontroli wizualnej PDF kandydata. Nie przyznano odbioru E3 ani statusu końcowej stabilizacji.
