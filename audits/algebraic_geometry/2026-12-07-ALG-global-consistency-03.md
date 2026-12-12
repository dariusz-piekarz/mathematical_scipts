# ALG — globalny audyt spójności, partia 03 (07.12.2026)

Zakres ALG-11–16, migawka 77b947100a9f4c86df982a4e97eaca35af4728c6. Bez ponawiania E3 i DG-01.

| ALG | Etykiety | Zwykłe ref | atlasref | proof | Ref w proof |
|---|---:|---:|---:|---:|---:|
|11|24|30|12|14|20|
|12|34|32|15|15|27|
|13|27|45|24|15|53|
|14|69|131|65|35|123|
|15|67|64|6|26|41|
|16|73|43|18|34|43|
|Razem|294|345|140|139|307|

Odczytano sześć pełnych plików. Wszystkie 485 wystąpień odsyłaczy mają cele w sprawdzonych źródłach; 140 kwalifikowanych wystąpień wskazuje 76 różnych celów, właściciele zgodni (ALG-01,04,05,11–14, AA-12,13,18,24, CAT-23,24, TOP-23). Brak duplikatów etykiet w aktywnych plikach ALG-00–16. Pomocniczy graf odsyłaczy w dowodach ALG-11–16: 107 rozpoznanych wierzchołków źródłowych, brak cykli i samoodwołań. Brak lokalnych odsyłaczy w proof do etykiet po końcu tego dowodu. To skan statyczny, nie wykonanie resolvera i nie pełny audyt zależności niejawnych.

## Zależności

- ALG-11: przestrzenie lokalnie upierścienione ALG-04, mapy afiniczne ALG-05, lokalizacje i noetherowskość AA.
- ALG-12: iloczyny włókniste i morfizmy korzystają z ALG-05,11 i AA-18,24. ga:thm:projective-proper poprzedza użycie w ALG-14,16.
- ALG-13: równoważność afiniczna, dokładność, obraz odwrotny, wzór projekcji i płaska zmiana bazy odsyłają do ALG-04,11,12 i AA-13,18.
- ALG-14: TOP-23::def:sheaf-cohom-v12 jest porównaniem wersji topologicznej we wstępie (linia 16), nie przesłanką dowodu. Odsyłacze powrotne TOP-23 (linie 1618,1763) do ga:thm:projective-twist-cohomology i ga:thm:projective-twist-duality porównują rachunki algebraiczny i analityczny. Brak cyklu w tym łańcuchu. CAT-23/24 nie mają powrotnych odsyłaczy do ALG-11–16.
- ALG-15: odsyłacz do ALG-14 w przykładzie dywizora w nieskończoności (linia 377) potwierdza zgodność skręceń; konstrukcje korzystają z wcześniejszej teorii snopów i DVR.
- ALG-16: ga:lem:proj-coherent-graded-presentation korzysta z twierdzenia o generowaniu Serre'a ALG-14. Kryteria obfitości korzystają z wcześniejszego znikania i skończoności kohomologii; brak jawnego odsyłacza ALG-14 do ALG-16. Jawne zależności pomiędzy rozdziałami partii biegną do wcześniejszych numerów.

## Kolejka zbiorcza

- ALG-12: 9 wystąpień form tensorowanie/tensorowania/tensorowaniu/tensorowaniach (linie 1297,1318,1320,1349,1395,1397,1538,1544,1991).
- ALG-16: 7 wystąpień (linie 1328,2147,2213,2240,2243,2294,2301). Zastąpić kontekstowo sformułowaniami o iloczynie tensorowym lub funktorze iloczynu tensorowego, bez zmiany rachunku i etykiet.
- ALG-13/14: pullback występuje w identyfikatorach, zachować je.
- Zachować wszystkie zadania z partii 01–02. TeX niezmieniony. Korekty zbiorcze oraz rewalidacja zmienionych fragmentów na końcu.

Pierwsza kontrola statyczna i jawnych zależności: 17/25 na badanej migawce. E3/DG-01 pozostają na dotychczasowym poziomie 25/25, bez ponawiania. Następnie ALG-17–24 w kolejnych partiach. Pełne zależności niejawne, resolver, globalna kontrola duplikatów, korekty, CI i trzy PDF pozostają otwarte.
