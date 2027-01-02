# AP-09 — wstępny pakiet migracyjny i przekazanie właścicielskie, partia 05

Odebrany merytorycznie zakres nowy/adaptowany 2+1 na 61a1e135ca06f9b511ea790935bf879b7854497b, sceptyczny raport 182ddff. Migawka docelowa ca49300abdca951ead7bdc7dc33be7331478dd28. Projekt nieaktywny, bez zmian aktywnych źródeł i rejestrów.

## Mapa aliasów

29 proponowanych kluczy: AA-23 19, AA-24 5, ALG-04 2, ALG-17 3. 2 istniejące przekierowania historyczne wymagają przepięcia bezpośrednio do AP-09 (AA-39, AA-40). Wszystkie cele fizycznie w szkicu, 0 kolizji z 1f77d03121767fbfce632c5b9c8893a3620fcb1a. Projekt audits/commutative_algebra/2026-12-13-AP-09-alias-proposal-05.json. Zachować AA-23::aa:tw:krull-localization-primes -> AP-02::aa:tw:prime-local-correspondence oraz wcześniejsze migracje AA-24 -> AP-07. Alias ALG-04::tw:dim-trdeg prowadzi do wyniku ogólnego dla dziedzin; dla szczególnej tezy o wymiarze wielomianów należy sprawdzić kontekst i w razie potrzeby wskazać osobny AP-09::aa:tw:polynomial-krull-dimension. Etykieta ALG-04::wn:dim-integral przechodzi do mocniejszego wyniku dla niezerowych pierścieni, AP-09::aa:cor:integral-dimension.

## Odczyt importerów — niepełny, przypięty

Dwa podejścia do pełnego skanu 59 aktywnych plików AA (26), ALG (25), AP (8) przerwane limitem wywołań Code Mode; nie traktować części niewidocznych wyników jako PASS. Skutecznie odczytano 11 plików: AA-23–26, ALG-01/03/04/11/16/17/18. Wykryte konkretne miejsca:
- ALG-03 w.408: AA-24::aa:prz:integral-cusp-normalization.
- ALG-16 w.1316: ALG-04::wn:dim-integral.
- ALG-04 w.556: AA-23::aa:def:krull-dimension; w.790: lokalny tw:dim-trdeg w zachowywanym przykładzie; w.890: lokalny wn:dim-integral wewnątrz przenoszonego dowodu; w.926: lokalny wn:dim-integral w zachowywanym przykładzie normalizacji. Zastąpić te dwa zachowywane lokalne ref kwalifikowanymi, zachować wszystkie przykłady geometryczne.
- ALG-17 w.13,937,1479: AA-23::aa:def:krull-dimension, aa:cor:krull-height-local, aa:tw:krull-quotient-primes; w.101,1138: lokalny ga:st:local-maximal-generators; w.176: istniejący alias AA-23::aa:tw:krull-localization-primes do AP-02, poza migracją AP-09.
- AA-23/24: lokalne ref w treści przenoszonej; nie pozostawiać ich w rozdziałach nawigacyjnych. Pozostałe odczytane pliki nie zawierają badanych wzorców ref/atlasref/eqref/autoref/cref w tym skanie.

## Zakres ograniczonego przekazania

| Źródło i blob | Zakres proponowanej zmiany |
|---|---|
| AA-23 d3e5481c2d059a98050ce6865a054faabd25100a | Pozostała treść przechodzi do AP-09; zachować ścieżkę i numer przez rozdział nawigacyjny, analogicznie AA-22. Zarchiwizować dokładny blob przed zmianą. |
| AA-24 d9f26b95f60a0a8e125294b6eb556af98bb65d2d | Pozostałe 5 etykiet, 3 dowody, 2 przykłady przechodzą do AP-09; zachować nawigację do AP-07 i AP-09, nie usuwać ścieżki. Archiwum dokładnego blobu. |
| ALG-04 2accb34ffbb834f8f90eef03e2d175fbd770ed77 | W.762–773 definicja wymiaru (bez etykiety) do krótkiego przypomnienia z AP-09; w.813–905 dwa wyniki o wymiarze i dowody do odsyłaczy (granice po środowiskach, nie sztywne numery wierszy). Zachować punkty/krzywe/powierzchnie, łańcuchy geometryczne, przykład normalizacji i dalsze sekcje. Nie zmieniać innych dowodów. |
| ALG-17 9e568749c68127c0e39826ea2139b253609eec09 | Pierwsze trzy jednostki w.19–70: algebraiczna definicja i dwa dowody w AP-09. Zachować definicję regularnego schematu (lokalnie noetherowskiego, regularność każdego O_X,x), kontekst A,m,kappa oraz wszystkie dalsze dowody. Lokalnie przepiąć dwa odsyłacze do minimalnej liczby generatorów. Pełny dowód ga:cor:local-krull-height zostaje w ALG-17 do AP-16. Nie wydzielać stożka stycznego, pierścienia z gradacją ani dalszej regularności AP-18. |
| ALG-03/16 | Kwalifikowane odsyłacze powyżej — decyzja o przepięciu tekstu lub zachowaniu zgodnego aliasu po rozliczeniu importerów i reguł provenance. |

Archiwa historyczne odczytane w partii 02 zachować; nowe archiwa przed AP-09 muszą odzwierciedlać dokładnie aktualne wejściowe bloby, nie nadpisywać starszych. Katalog AP obecnie 8 rozdziałów, manifest 80c712bd19ba6f5240241acf91ec0c349c1add25; dopisać dziewiąty rozdział i master AP wyłącznie w atomowym kandydacie. Manifesty AA, ALG I, ALG II i ewentualne monolity według faktycznie zmienionych wejść. Rejestry i zatwierdzenia provenance wymagają odrębnej centralnej koordynacji. Projekt aliasów nie jest zatwierdzeniem qualified migration. Nie nadawano E3/DG-01/DK-01; nie uruchamiano CI/PDF/resolvera.

Następnie: pozostałe 48 plików z AA/ALG/AP w mniejszych partiach, pozostałe skrypty i globalny resolver/provenance według reguł; domknięcie pokrycia DK-01 (bez powtarzania odebranych rachunków), uzgodnienie ograniczonego przydziału w planach AA/ALG, atomowa migracja. Nie edytować aktywnych źródeł przed przekazaniem; nie powtarzać 2+1 nowej teorii.
