# DA-01 — sceptyczny odbiór teorii i przykładów (2026-12-07)

Źródło: 88b323410312d10d60d9fd39bf99ce2b6f4002b7. Zależności zgodne z pierwszą i drugą stabilizacją. TeX niezmieniony. Raport poprzedni: audits/differential_algebra/2026-12-07-DA-01-stabilization-02-examples.md.

## Odbiór teorii 2+1
- Sekcja 1: przypadek derywacji zerowej, odwrotności wyłącznie niezerowych elementów, charakterystyka 0, stałe różnicy funkcji pierwotnych. Nie ma założenia, że derywacja jest K-liniowa.
- Sekcja 2: separowalność daje niezerowy mianownik; konstrukcja w skończonych podrozszerzeniach nie wymaga normalności, zgodność na kompozycie zapewnia globalną derywację. Moniczność wielomianu minimalnego jest konieczna w argumencie o stałych i została uwzględniona.
- Sekcja 3: wartości pochodnych bazy mogą leżeć poza K(B); derywacja ma wartości w L, a argument elementu pierwotnego nie zakłada stabilności podciał. Suma formalna jest skończona dla pojedynczego wielomianu nawet przy nieskończonej bazie; pusta baza redukuje do rozszerzenia algebraicznego.
- Sekcja 4: wszystkie zanurzenia, a nie tylko automorfizmy, komutują z derywacją; norma niezerowego elementu jest niezerowa; podział przez normę i przez stopień w zastosowaniach jest legalny.
- Sekcja 5: formalny szereg w t^-1, nie szereg analityczny; odejmowanie stałej nie zeruje szeregu, bo R nie należy do C. Ponowne ustalenie najwyższego współczynnika usuwa lukę po zmianie m; znak i dzielenie przez m poprawne, również gdy a=0.
- Sekcja 6: kryterium wykładnicze uwzględnia m ujemne i h=0, odejmowanie r_0 zachowuje równanie DR=0. Wieża elementarna nie utożsamia dowolnej funkcji pierwotnej z logarytmem ani dowolnego Dt/t z pochodną wykładnika.

Wynik: 6/6 sekcji, 8/8 dowodów, sceptyczny odbiór bez zmian.

## Odbiór przykładów 1+1
Korzystając z udokumentowanego rachunku 10/10 z poprzedniego raportu, sprawdzono poprawność założeń, kompletność uzasadnień i wnioski. Przykłady 1–2: niezerowość licznika i mianownika oraz wyjątek charakterystyki p są jawne. Przykłady 3–4: nierozkładalność i dokładne ciało stałych wynikają z poprzednich twierdzeń. Przykład 5: oba ciała stałych są dokładne, nie tylko podciała stałych. Przykład 6: ślad skalara uwzględnia stopień 2. Przykłady 7–9: odróżniono przestępną zmienną formalną od zarodka analitycznego, a sprzeczność z resztami/pochodną logarytmiczną uzasadnia interpretację. Przykład 10: automorfizmy są odwracalne i zachowują derywację. Nie pojawiła się nowa wątpliwość rachunkowa, więc nie powtarzano obliczeń.

Wynik: 10/10 przykładów, sceptyczny odbiór bez zmian.

## Odbiór techniczny
CI dla commit b9ccbcc8ca151b6272a400d51b7ae239ba48ba62, run 47911771349: in_progress w chwili kontroli. Globalne kontrole terminologii i standardów FAIL, aplikacja cancelled na tym commicie. Nie przeprowadzono kontroli wizualnej PDF aktualnego blobu. Formalne E3 i DG-01 pozostają otwarte. Zachowano wszystkie 24 etykiety, manifest bez zmian.
