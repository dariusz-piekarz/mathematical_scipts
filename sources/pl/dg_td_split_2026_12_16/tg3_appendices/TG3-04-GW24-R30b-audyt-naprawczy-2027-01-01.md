# TG3-04 — audyt naprawczy (01.01.2027)

- Wejście: kandydat GW-24/R30b, blob `e2c32fcbe83f29d334451dccb3753566d2b8874b`.
- Wyjście: ten sam kandydat, blob `52f2a1a6a2f31ef812b88014c316b479c755b8bb`.
- Zakres: cały rozdział, 24 miejsc redakcyjnych i dowodowych; bez tworzenia nowego rozdziału lub nowych przykładów, bez zmian rozliczonego TG3-03.
- Status: audyt naprawczy zakończony; formalna recenzja E3/DG-01 oraz S3/R3 zmienionej delty, resolver produkcyjny, CI/PDF i aktywacja pozostają otwarte.

## Ustalenia i korekty

1. Model lokalny: całkowitość parametrów, wolne działanie zachowujące orientację, definicja otoczenia nasyconego; argument homologiczny odróżnia wyjątkowe włókno od zwykłego lokalnie trywialnego produktu także w kategorii topologicznej.
2. Sklejenia: konwencja komutatora, całkowitość znormalizowanych parametrów, zgodność nachylenia z modelem (q ≡ β modulo α), ekwiwariantne sklejenie i kołnierze.
3. Grupy i homologia: jawne ścieżki do punktu bazowego, generator włókna przed wypełnieniem, epimorfizm brzegu torusa pełnego, możliwość trywialnego obrazu włókna, oznaczenie kolumn macierzy relacji i moduł |b|.
4. Koneksja: uzasadnienie Stokesa dla form orbifoldowych z podziałem jedności; globalna forma kątowa, cofnięcie orbifoldowe do wiązki nad nakryciem powierzchniowym, zachowanie okresu.
5. Geometrie: sprawdzono istniejącą tabelę z P. Scott, *The geometries of 3-manifolds*, Bull. London Math. Soc. 15 (1983), tw. 5.3(ii), s. 477–478 ([tekst](https://sschleimer.warwick.ac.uk/Teach/2021_3MFDS/References/1983the_geometries_of_three-manifolds.pdf)); pozostaje wynikiem zewnętrznym. Doprecyzowano pojęcie realizacji geometrii oraz podnoszenie komórek i rachunek punktów stałych grupy rzędu sześć.
6. Znaki przewidywane przez ustalone orientacje i wzór e_Q = −b dla wiązek zwykłych:

| Model | b | e_Q | e_nabla |
|---|---:|---:|---:|
| Hopf (orientacja zespolona bazy, dodatnie obroty włókna) | −1 | 1 | −1 |
| Nil (orientacja dx ∧ dy, wzrost z) | 1 | −1 | 1 |
| T¹Σ_g (orientacja powierzchni i dodatnie obroty) | 2−2g | 2g−2 | 2−2g |

Znaki wyliczono ze stopnia funkcji przejścia Hopfa, jawnej koneksji Nil i istniejącego rachunku krzywizny jednostkowej wiązki stycznej. W ostatnim przykładzie doprecyzowano też argument o swobodnym działaniu PSL₂(R) na jednostkowych wektorach.

## Kontrole zakresowe

- 18/18 etykiet zachowanych i unikatowych, 9/9 lokalnych odsyłaczy rozwiązywalnych, 9/9 kwalifikowanych wystąpień ma dokładnie jeden fizyczny cel źródłowy (2 w kandydacie TG3-03, 5 w TGRF-13/16, 2 w starym aktywnym DG-14).
- Oba cele DG-14 pozostawiono do migracji właściciela podstawowego DG; nie zmieniono ich przed powstaniem celów DG-09.
- 2/2 TikZ, kolejność i typy wszystkich środowisk zachowane. Stos środowisk poprawnie domknięty.
- Izolowany check_math_standards.py: 0 unresolved/0 candidates; check_terminology.py i check_chart_terminology.py: po 0 naruszeń dla jednego pliku.
- Test arytmetyczny 3043 znormalizowanych par (2 ≤ α ≤ 100): wyznacznik −1 macierzy sklejenia, obraz kierunku włókna, q ≡ β i identyczność Bézouta; kontrola trzech charakterystyk orbifoldowych i zgodności znaków e_Q = −b: PASS.
- Nie oznacza to przejścia formalnej recenzji ani produkcyjnego resolvera. Nie uruchomiono pełnej kompilacji PDF, nie zmieniono mapy etapu 98, aktywnych rozdziałów ani manifestów.

Następnie: etap 108 — jedna recenzja E3/DG-01 kandydata TG3-04 po naprawie, następnie S3/R3 zmienionej delty. Nie powtarzać audytów TG3-03 bez zmiany wejścia.
